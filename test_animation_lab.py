import json
import math
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from PIL import Image, ImageChops
import animation_lab as lab
import aura
import production
import tide


class AnimationTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name).resolve()

    def test_examples_and_discovery(self):
        for flat,name in [(True,"flat"),(False,"full")]:
            example = aura.ROOT/f"skills/animation-lab/examples/{name}.json"
            self.assertEqual(production.load(example),lab.timeline(flat))
        self.assertEqual(aura.skills("animation-lab")[0]["id"],"animation-lab")

    def test_parallax_and_ribbon(self):
        travel = [tide.offset(i,1)-tide.offset(i,0) for i in range(5)]
        self.assertTrue(all(0<a<b for a,b in zip(travel,travel[1:])))
        self.assertEqual(tide.ribbon(0).getextrema(),(0,0))
        self.assertEqual(tide.ribbon(1).getextrema(),(255,255))
        self.assertTrue(0<tide.ribbon(.5).histogram()[255]<720*1280)

    def test_pendulum_length_and_period(self):
        for i in range(11):
            length = .43+.077*i
            period = 2*math.pi*math.sqrt(length/9.81)
            self.assertAlmostEqual(tide.pendulum(i,period/4)[0],0)
            self.assertAlmostEqual(tide.pendulum(i,period)[0],tide.pendulum(i,0)[0])
            for step in range(72):
                self.assertAlmostEqual(math.hypot(*tide.pendulum(i,step/24)),length)

    def test_motion_and_repeatability(self):
        for key in ("coast","type","water","swing"):
            a,b,c = [tide.frame(key,t,self.folder).convert("RGB") for t in (.28,.65,.28)]
            self.assertIsNone(ImageChops.difference(a,c).getbbox())
            self.assertIsNotNone(ImageChops.difference(a,b).getbbox())

    def test_iris(self):
        spec = lab.timeline(True)
        old = Image.new("RGB",tide.SIZE,"red")
        new = Image.new("RGB",tide.SIZE,"blue")
        with patch.object(production,"compose",return_value=new):
            self.assertEqual(production.frame_image(spec,144,self.folder,old).tobytes(),old.tobytes())
            middle = production.frame_image(spec,149,self.folder,old)
            self.assertEqual(middle.getpixel((360,640)),(0,0,255))
            self.assertEqual(middle.getpixel((0,0)),(255,0,0))
            self.assertEqual(production.frame_image(spec,154,self.folder,old).tobytes(),new.tobytes())

    def test_frames_and_invalid_controls(self):
        with self.assertRaises(ValueError):
            tide.knot(.5,self.folder)
        with self.assertRaises(ValueError):
            lab.run(self.folder,True)
        spec = lab.timeline(True)
        path = self.folder/"bad.json"
        spec["scenes"][0]["layers"][0]["preset"] = "../bad"
        path.write_text(json.dumps(spec))
        with self.assertRaises(ValueError):
            production.load(path)

    def test_short_real_encode(self):
        spec = lab.timeline(True)
        for scene in spec["scenes"]:
            scene.update(frames=12,tear_in=3)
        path = self.folder/"timeline.json"
        path.write_text(json.dumps(spec))
        production.render(path,self.folder/"Tide.mp4")
        result = lab.benchmark(self.folder,spec)
        self.assertEqual(result["frames"],48)
        self.assertTrue(result["passed"],result)
        self.assertTrue((self.folder/"frames.jpg").is_file())

    def test_freeze_rejected(self):
        spec = lab.timeline(True)
        spec["scenes"] = spec["scenes"][:1]
        with patch("subprocess.check_output",return_value=bytes(144*256*3*72)):
            self.assertFalse(lab.benchmark(self.folder,spec)["passed"])
