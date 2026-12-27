import math
import unittest
import numpy as np

import aura_physics as fx
import asset_factory as factory
import creative


class PhysicsTests(unittest.TestCase):
    def test_script(self):
        for line,effects,rig in [
            ("रात को आग और धुआँ",["fire","smoke"],"moon"),
            ("samundar ki waves at sunset",["water"],"amber"),
            ("Incense smoke in low-key lighting",["smoke"],"noir"),
            ("Lightning above the lake",["water"],"storm"),
            ("मेज़ पर मग से भाप",["smoke"],"amber")]:
            shot=factory.plan(line)
            self.assertEqual((shot["effects"],shot["rig"]),(effects,rig))
            self.assertTrue(factory.recognizes(line))

    def test_do_not_guess(self):
        for phrase in ("fire insurance","water bottle","without smoke","आग नहीं","a fireplace mantel","smoke detector"):
            self.assertFalse(fx.cues(phrase,factory.matches))
        self.assertEqual(factory.plan("lighthouse",dict(effects=[],rig="original"))["effects"],[])

    def test_overrides(self):
        r=factory.plan("tent",dict(effects=["fire"],rig="noir",source_xyz=[1,-2,0],intensity=.8,wind=-.2))
        self.assertEqual((r["effects"],r["rig"],r["source_xyz"]),(["fire"],"noir",[1,-2,0]))
        for opts in (dict(wind=math.inf),dict(intensity=-1),dict(rig="sun"),dict(effects="fire"),
                     dict(effects=["smoke","smoke"]),dict(source_xyz=[0,0,float("nan")])):
            with self.assertRaises(ValueError):factory.plan("tent",opts)

    def test_script_handoff(self):
        board=dict(channel="veriova",shots=[dict(id="S01",text="campfire at night")])
        creative.direct(board,[{}])
        shot=board["shots"][0]
        self.assertEqual(shot["plate"]["recipe"]["effects"],["fire"])
        self.assertIn("moon",shot["lighting"])
        self.assertEqual(shot["camera"],"hold")

    def test_wave_field(self):
        for x,y,w,a,phase in fx.wave_modes():
            self.assertAlmostEqual(w*w,9.81*math.hypot(x,y))
        x,y=np.meshgrid(np.linspace(-3,3,60),np.linspace(-2,2,40))
        z=fx.heights(x,y,0)
        np.testing.assert_array_equal(z,fx.heights(x,y,0))
        self.assertGreater(np.std(z),.01)
        self.assertLess(np.abs(z).max(),.5)
        self.assertGreater(np.std(fx.heights(x,y,1)-z),.02)
        np.testing.assert_allclose(2*z,fx.heights(x,y,0,power=2))

    def test_ember_drift(self):
        for i in range(100):
            a,s=fx.spark(i,.5,-.5)
            b,u=fx.spark(i,.5,.5)
            self.assertTrue(0<=s<=1 and s==u)
            self.assertGreaterEqual(b[0],a[0])
            self.assertTrue(0<=a[2]<4)
        samples=[fx.flicker(j/30) for j in range(300)]
        self.assertTrue(.7<min(samples)<.92<1.1<max(samples)<1.3)
