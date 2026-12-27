import unittest
import itertools
from unittest.mock import patch
from pathlib import Path
import json
import tempfile

import scene_geometry as geo
import asset_factory as factory
import aura
import creative


class SceneTests(unittest.TestCase):
    def test_extent_packing(self):
        for n in range(1,5):
            for sizes in itertools.product([(4,1,1),(1,2,5),(.1,.1,.1)],repeat=n):
                placed=geo.layout(sizes)
                self.assertEqual(len({p[2] for p in placed}),1)
                spans=sorted((x-w*s/2,x+w*s/2) for (x,y,s),(w,d,h) in zip(placed,sizes))
                self.assertTrue(all(b<c for (_,b),(c,_) in zip(spans,spans[1:])))
                self.assertTrue(all(-1.851<=a<b<=1.851 for a,b in spans))

    def test_language(self):
        for line,k in [("मेज़ पर फिल्म कैमरा","study"),("enamel mug in laboratory","lab"),
                       ("बगीचे में फूलदान","garden"),("workshop with copper flask","custom")]:
            self.assertEqual(factory.plan(line)["environment"],k)
        self.assertIsNone(factory.plan("a tent in snow")["environment"])

    def test_compound(self):
        row=factory.plan("In a workshop a copper flask and coffee mug")
        self.assertEqual(len(row["cast"]),1)
        self.assertEqual(factory.plan("A ceramic vase and film camera in a lab")["label"],"vase")
        self.assertTrue(any(p["form"]=="tube" for p in row["cast"][0]))
        self.assertTrue(len(row["dressing"])>40)
        board=dict(channel="veriova",shots=[dict(text="coffee mug in the lab",id="S01")])
        creative.direct(board,[{}])
        self.assertIn("lab",board["shots"][0]["action"])

    def test_arrays(self):
        p=dict(form="tube",material="steel",radius=.1,path=[[0,0,0],[0,1,2]])
        row=dict(p,repeat=dict(count=3,step=[1,0,0]))
        self.assertEqual(factory.validate_model([row])[2]["path"][0],[2,0,0])
        self.assertEqual(row["path"][0],[0,0,0])
        for args in (dict(radius=-1),dict(path=[[0,0,1]]*2),dict(path=[[0,0,0],[1,2,float("nan")]]),
                     dict(repeat=dict(count=3,step=[9,0,0])),dict(repeat=dict(count=10000,step=[1,0,0]))):
            with self.assertRaises(ValueError):
                factory.validate_model([dict(p,**args)])

    def test_foliage(self):
        verts,faces=geo.foliage(4)
        self.assertEqual((verts,faces),geo.foliage(4))
        self.assertTrue(all(len(set(f))==4 and min(f)>=0 and max(f)<len(verts) for f in faces))

    def test_architecture(self):
        for structure,furniture in itertools.product(("arcade","slats","panel"),("display","bench","cabinets")):
            scene=geo.interior(dict(wall="stone",floor="walnut",trim="brass",structure=structure,
                                    furnishing=furniture,light="day"))
            result=factory.plan("film camera",scene)
            self.assertTrue(result["dressing"])
            self.assertEqual(result["motion"],"still")

    def test_explicit_beats_prediction(self):
        style=geo.respect_script("Stone arches and brass trim at night",
                                 dict(structure="panel",wall="walnut",trim="steel",light="day"))
        self.assertEqual(style,dict(structure="arcade",wall="stone",trim="brass",light="night"))

    def test_replay(self):
        with tempfile.TemporaryDirectory() as folder,patch("scene_geometry.local_set") as ai:
            path=Path(folder).resolve()
            ai.return_value=geo.interior(dict(wall="stone",floor="walnut",trim="brass",
                                        structure="arcade",furnishing="display",light="sunset"))
            factory.run(aura.ROOT/"examples/gallery.txt",path/"a","plan","local",True)
            factory.run(path/"a/designed.json",path/"b","plan")
            self.assertEqual(aura.read(path/"a/plan.json"),aura.read(path/"b/plan.json"))
            ai.assert_called_once()
