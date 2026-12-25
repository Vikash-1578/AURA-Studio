from pathlib import Path
import json
import unittest

import animation as a
import production as p

try:
    from PIL import Image
    from studies import NAMES
except ImportError:
    raise unittest.SkipTest("Pillow required")

ROOT = Path(__file__).resolve().parent


class Animation(unittest.TestCase):
    def test_curves(self):
        for name in a.CURVES:
            self.assertEqual(a.curve(name,0),0)
            self.assertEqual(a.curve(name,1),1)
        self.assertGreater(p.value([[0,0],[100,100]],18,"spring"),125)
        self.assertAlmostEqual(a.curve("quint",.5),.5)
        with self.assertRaises(ValueError):
            p.value(0,0,"bad")

    def test_slats(self):
        size = (53,71)
        self.assertEqual(a.blinds(size,0).getextrema(),(0,0))
        self.assertEqual(a.blinds(size,1).getextrema(),(255,255))
        self.assertEqual(a.blinds(size,.5).getextrema(),(0,255))

    def test_exposure(self):
        frame = a.shutter(lambda u: Image.new("L",(1,1),round(200*u)),.5,.8,8)
        self.assertAlmostEqual(frame.getpixel((0,0)),100,delta=3)
        with self.assertRaises(ValueError):
            a.shutter(None,0,1,1000)

    def test_particles(self):
        self.assertEqual(list(a.particles(.4)),list(a.particles(.4)))
        self.assertNotEqual(list(a.particles(.4)),list(a.particles(.5)))
        with self.assertRaises(ValueError):
            list(a.particles(.4,count=4000))

    def test_atlas(self):
        spec = p.load(ROOT/"examples/motion-atlas.json")
        self.assertEqual(list(NAMES),[s["id"] for s in spec["scenes"]])
        duration = sum(s["frames"] for s in spec["scenes"])/spec["fps"]
        self.assertEqual(duration,json.loads((ROOT/"examples/atlas-sound.json").read_text())["seconds"])
        for i in range(9):
            x = p.frame_image(spec,i*90+14,ROOT)
            y = p.frame_image(spec,i*90+57,ROOT)
            self.assertNotEqual(x.crop((0,160,720,920)).tobytes(),y.crop((0,160,720,920)).tobytes())

    def test_user_layers_and_shutter_bounds(self):
        shot = dict(frames=4,shutter=.75,layers=[
            dict(kind="particles",end=3,count=40),
            dict(kind="kinetic",text="ARC",mask="blinds",reveal=[[0,0],[3,1]])])
        spec = dict(scenes=[shot,dict(frames=2,layers=[dict(kind="text",text="NEXT")])])
        for i in [0,2,3]:
            self.assertEqual(p.frame_image(spec,i,ROOT).size,(720,1280))
        shot["shutter"]=2
        with self.assertRaises(ValueError):
            p.frame_image(spec,0,ROOT)
