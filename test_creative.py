import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from PIL import Image
import aura
import creative
import director
import production


def plan(lines, channel="veriova", beats=None):
    board = director.plan(channel,lines)[0]
    return creative.direct(board,beats or [{} for _ in lines])


class DirectionTests(unittest.TestCase):
    def test_distinct_capability(self):
        import capabilities
        self.assertEqual(capabilities.SUITES["shot-direction"][0],"test_creative")
        self.assertEqual(capabilities.SUITES["creative-director"][0],"test_director")

    def test_automatic_eclipse(self):
        beats = aura.read(aura.ROOT/"examples/eclipse.json")["beats"]
        board = plan([b["text"] for b in beats])
        self.assertEqual([s["visual"] for s in board["shots"]],[b["visual"] for b in beats])
        self.assertEqual(board["shots"][2]["emotion"],"tension")
        self.assertEqual(board["shots"][-1]["camera"],"hold")

    def test_manual_lock_and_unknown(self):
        board = plan(["Time","Time"], beats=[{"visual":"fork"}]*2)
        self.assertEqual([s["visual"] for s in board["shots"]],["fork","fork"])
        self.assertTrue(board["critique"]["review"])
        with self.assertRaises(ValueError):
            plan(["Time"],beats=[{"visual":"unknown"}])

    def test_repair_and_camera(self):
        board = plan(["Decision","Decision","Time","The impact"])
        self.assertEqual([s["visual"] for s in board["shots"]],["fork","lens","clock","echo"])
        self.assertEqual(board["shots"][2]["camera"],"hold")
        self.assertEqual(len(board["critique"]["adjustments"]),2)
        for move in ["push","pull","drift","hold"]:
            cam = creative.camera(move,110,"veriova")
            for f in range(110):
                zoom = production.value(cam.get("zoom",1),f,True)
                self.assertLessEqual(abs(production.value(cam.get("x",0),f,True)),360*(zoom-1))

    def test_business_render_and_output_protection(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp).resolve()/"art"
            script = aura.ROOT/"examples/biz-direction.txt"
            result = creative.create("biz-blitz",script,dest)
            spec = production.load(dest/"timeline.json")
            self.assertEqual([s["layers"][0]["preset"] for s in spec["scenes"]],
                             ["tag","receipt","parcel","coin"])
            self.assertEqual(len(result["critique"]["frames"]),4)
            with Image.open(dest/"frames.jpg") as im:
                self.assertEqual(im.size,(540,1280))
            with self.assertRaises(ValueError):
                creative.create("biz-blitz",script,dest)

    def test_blank_frames_flagged(self):
        spec = dict(scenes=[dict(id="x",frames=32)])
        with tempfile.TemporaryDirectory() as tmp, patch.object(
                production,"compose",return_value=Image.new("RGB",(720,1280))):
            self.assertEqual(len(creative.inspect(spec,Path(tmp))[0]["review"]),2)

    def test_generic_motifs(self):
        import motifs
        for key in creative.MOTIFS:
            self.assertEqual(motifs.frame(key,"veriova",.4).size,(720,1280))
        self.assertTrue(plan(["Unclassified topic"])["critique"]["review"])

    def test_production_brief(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp).resolve()/"art"
            script = aura.ROOT/"examples/eclipse.json"
            with self.assertRaises(ValueError):
                creative.create("biz-blitz",script,dest)
            creative.create("veriova",script,dest)
            self.assertTrue(all(s["selection"]=="manual" for s in aura.read(dest/"direction.json")["shots"]))
