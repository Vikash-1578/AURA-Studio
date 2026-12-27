"""Independent checks of the renderer inputs and the real production handoff."""
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np

import aura
import bench_mesh
import creative
import orchestrator
import sound_design
import workbench


class Workbench(unittest.TestCase):
    def test_caption_contrast_is_local(self):
        from PIL import Image
        from render_product import product_captions
        canvas=Image.new("RGB",(720,1280),"white")
        layer=dict(channel="veriova",captions=["garmi ko"],lead=3)
        product_captions(canvas,layer,0,30)
        self.assertEqual(canvas.getextrema()[0],(255,255))
        product_captions(canvas,layer,12,30)
        self.assertLess(canvas.getpixel((360,173))[0],130)
        self.assertEqual(canvas.getpixel((360,300)),(255,255,255))

    def test_props_on_table_and_clear_of_card(self):
        import bench_props
        self.assertEqual(set(bench_props.PROPS), {"driver","tray","memory","bits"})
        bounds=[]
        for name in bench_props.PROPS:
            points=np.array([tri for tri,_ in bench_props.placed(name)]).reshape(-1,3)
            self.assertTrue(np.isfinite(points).all())
            lo,hi=points.min(axis=0),points.max(axis=0)
            self.assertAlmostEqual(lo[2],.098,places=5)
            self.assertTrue(lo[1]>1.43 or hi[1]<-1.43)
            for a,b in bounds:
                self.assertTrue(np.any(hi[:2]<a[:2]) or np.any(lo[:2]>b[:2]))
            bounds.append((lo,hi))

    def test_set_selection(self):
        from render_product import describe
        spec=dict(fps=30,scenes=[dict(frames=30,layers=[dict(kind="bench",preset="gpu-die")])])
        self.assertEqual(describe(spec,10)["set"],"slate")
        self.assertEqual(describe(spec,10,"workshop")["set"],"workshop")
        with self.assertRaises(ValueError):
            describe(spec,10,"unknown")

    def test_product_contract(self):
        from render_product import describe
        scene = dict(frames=120,layers=[dict(kind="bench",preset="gpu-open")])
        spec = dict(fps=30,scenes=[scene])
        self.assertEqual(describe(spec,10)["shots"],[dict(name="gpu-open",frames=120)])
        for bad in (0,257):
            with self.assertRaises(ValueError):
                describe(spec,bad)
        scene["camera"] = {"zoom":1.2}
        with self.assertRaises(ValueError):
            describe(spec,10)

    def test_studio_details(self):
        detailed = bench_mesh.build(studio=True)
        original = bench_mesh.build()
        self.assertGreater(len(detailed),len(original))
        self.assertTrue(np.isfinite(detailed).all())
        np.testing.assert_allclose(np.linalg.norm(detailed[:,3:6],axis=1),1,atol=.0001)
        for joint in (1,6,7):
            self.assertGreater(sum(detailed[:,9]==joint),sum(original[:,9]==joint))

    def test_finish_handoff(self):
        folder = aura.ROOT/"examples/desk"
        with tempfile.TemporaryDirectory() as tmp, patch.object(aura,"PROJECTS",Path(tmp).resolve()):
            spec = Path(tmp)/"studio.json"
            data = aura.read(folder/"gpu.json")
            data["claims"][0]["finish"] = "studio"
            for name in data["snapshots"].values():
                (Path(tmp)/name).write_bytes((folder/name).read_bytes())
            aura.save(spec,data)
            aura.create(SimpleNamespace(id="studio",**data))
            result = orchestrator.run("studio",spec,"storyboard",folder/"gpu-review.json")
            board = aura.read(Path(result["artifacts"]["storyboard"])/"board.json")
            layers = [creative.layer(s["visual"],board["channel"]) for s in board["shots"]]
            scenes = creative.timeline(board,board,layers)["scenes"]
            self.assertEqual([s["layers"][0]["finish"] for s in scenes],["studio","toon","toon","toon"])

    def test_rig(self):
        v = bench_mesh.build()
        self.assertEqual(v.shape[1],11)
        self.assertTrue(np.isfinite(v).all())
        self.assertEqual(set(v[:,9]),set(range(12)))
        np.testing.assert_allclose(np.linalg.norm(v[:,3:6],axis=1),1,atol=.0001)

    def test_screw_clearance_and_reassembly(self):
        def z(key,t):
            return workbench.pose(key,t,t*4)[2][:,2,3]
        self.assertGreater(z("gpu-open",.5)[8]-z("gpu-open",.5)[5],.5)
        self.assertGreater(z("gpu-open",1)[5],z("gpu-open",1)[4])
        self.assertAlmostEqual(z("gpu-die",1)[2],0)
        np.testing.assert_allclose(z("gpu-flow",1),0,atol=1e-6)

    def test_cameras_and_centres(self):
        for key in creative.BENCH:
            for t in np.linspace(0,1,21):
                vp,eye,bones,heat,flow = workbench.pose(key,t,t*4)
                self.assertTrue(np.isfinite(vp).all())
                for i,x in enumerate((-1.225,1.225)):
                    hub = [x,0,1.3,1]
                    np.testing.assert_allclose((bones[6+i]@hub)[:2],hub[:2],atol=1e-6)
                point = vp@[0,0,.4,1]
                self.assertLess(abs(point[1]),point[3])
        with self.assertRaises(ValueError):
            workbench.pose("unknown",0,0)

    def test_sound_bounds(self):
        spec = dict(fps=30,scenes=[dict(frames=90,layers=[dict(preset=k)]) for k in creative.BENCH])
        score = dict(effects=[])
        workbench.sound(spec,score)
        for kind,start,duration,level,left,right in score["effects"]:
            self.assertLessEqual(start+duration,12)
            self.assertIn(kind,sound_design.KINDS)
        self.assertIn("fan",{r[0] for r in score["effects"]})

    def test_checked_brief_to_scene(self):
        folder = aura.ROOT/"examples/desk"
        with tempfile.TemporaryDirectory() as tmp, patch.object(aura,"PROJECTS",Path(tmp).resolve()):
            spec = folder/"gpu.json"
            aura.create(SimpleNamespace(id="bench",**aura.read(spec)))
            result = orchestrator.run("bench",spec,"storyboard",folder/"gpu-review.json")
            board = aura.read(Path(result["artifacts"]["storyboard"])/"board.json")
            layers = [creative.layer(s["visual"],board["channel"]) for s in board["shots"]]
            scenes = creative.timeline(board,board,layers)["scenes"]
            self.assertEqual([s["layers"][0]["preset"] for s in scenes],list(creative.BENCH))
            for s in scenes:
                self.assertTrue(s["layers"][0]["captions"])
                self.assertEqual(s["camera"],{})
            self.assertFalse(result["publish"])
