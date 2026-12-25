import json
from pathlib import Path
import unittest
import production as p

try:
    import editorial as ed
except ImportError:
    raise unittest.SkipTest("Pillow required")

ROOT = Path(__file__).resolve().parent/"examples"


class Editorial(unittest.TestCase):
    def setUp(self):
        self.spec = p.load(ROOT/"can-story.json")
        self.data = self.spec["story"]

    def test_amounts(self):
        self.assertEqual(ed.remainder(self.data),15)
        self.data["price"]=120
        self.assertEqual(ed.remainder(self.data),35)
        self.data["price"]=80
        with self.assertRaises(ValueError):
            ed.validate(self.data,"chart")

    def test_alignment(self):
        score=json.loads((ROOT/"can-sound.json").read_text())
        self.assertEqual(sum(s["frames"] for s in self.spec["scenes"]),score["seconds"]*self.spec["fps"])
        for _,start,length,*rest in score["effects"]:
            self.assertLessEqual(start+length,score["seconds"])

    def test_places(self):
        (x,y),(a,b)=ed.project(self.data["route"])
        self.assertLess(x,a)
        self.assertGreater(y,b)
        for v in (x,a):
            self.assertTrue(150<v<570)
        with self.assertRaises(ValueError):
            ed.project([("a",0,0),("b",0,0)])

    def test_bad_input(self):
        self.data["history"].reverse()
        with self.assertRaises(ValueError):
            ed.validate(self.data,"timeline")
        with self.assertRaises(ValueError):
            ed.photo(ROOT,"../cover.png")
        with self.assertRaises(ValueError):
            ed.validate(self.data,"unknown")

    def test_all_scenes_move(self):
        start=0
        for key,scene in zip(ed.MODES,self.spec["scenes"],strict=True):
            self.assertEqual(key,scene["id"])
            frames=[p.frame_image(self.spec,start+i,ROOT).crop((0,115,720,1150))
                    for i in (13,77)]
            self.assertNotEqual(frames[0].tobytes(),frames[1].tobytes(),key)
            start+=scene["frames"]

    def test_chart_reacts_to_cost(self):
        a=ed.draw(self.data,"chart",1,ROOT)
        self.data["costs"][0][1]=35
        b=ed.draw(self.data,"chart",1,ROOT)
        self.assertNotEqual(a.getpixel((350,750)),b.getpixel((350,750)))
