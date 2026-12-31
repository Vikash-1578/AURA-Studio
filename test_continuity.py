import unittest
from unittest.mock import Mock, patch
import numpy as np
from reel import casting, firefly
from reel.continuity import condition, Continuity, palette


class ContinuityTests(unittest.TestCase):
    def test_condition(self):
        job = dict(motion=None, prompt="forest")
        brief = dict(continuity="a", subjects={"a": dict(identity="beetle", anatomy="six legs", avoid="tail")})
        condition(brief, {}, job)
        self.assertIn("six legs", job["prompt"])
        self.assertIn("tail", job["negative_prompt"])
        with self.assertRaises(ValueError):
            condition(brief, {"continuity":"b"}, job)
        untouched = {"motion":"chorus"}
        condition(brief, {}, untouched)
        self.assertEqual(untouched, {"motion":"chorus"})

    def test_reference(self):
        ranker = Continuity()
        vision = Mock()
        vision.prompt.return_value = np.array([1., 0.])
        job = dict(line=1, identity="forest", continuity="a")
        frame = np.zeros((20, 20, 3), np.uint8)
        def rank(vec, relevance=.3):
            return ranker.rank(vision, job, frame, np.array(vec), relevance)
        ranker.anchors["a"] = rank([1., 0.])[2]
        job["line"] = 3
        evidence = rank([.8, .6])[1]
        self.assertEqual(evidence["reference_line"], 1)
        self.assertAlmostEqual(evidence["palette"], 1.)
        for vec, score in [([0.,1.],.4), ([.3,.954],.5), ([1.,0.],.1)]:
            with self.assertRaises(ValueError):
                rank(vec, score)
        frame[:,:,2] = 255
        self.assertLess(rank([.8,.6])[1]["palette"], .5)

    def test_pose(self):
        for i in range(120):
            legs, antennae = firefly.pose(i/10)
            self.assertEqual(len(antennae), 2)
            self.assertEqual(sorted(l[0] for l in legs), sorted((s*29,y) for s in (-1,1) for y in (-102,-60,-18)))
            self.assertTrue(all(p[0]*leg[0][0]>0 for leg in legs for p in leg))

    def test_views(self):
        for views in [{"1":"unknown"}, {"2":"flight"}]:
            with self.assertRaisesRegex(ValueError, "Invalid firefly"):
                casting.direct(dict(firefly_views=views), [{},{}], ".")

    def test_evidence(self):
        pick = dict(asset=dict(file="x", duration=None, sha256="hash", kind="archive"))
        with patch.object(casting, "choose", return_value=([pick],[{}])), patch.object(casting,"plan"):
            with self.assertRaisesRegex(ValueError, "documentary evidence"):
                casting.direct(dict(firefly_views={"1":"flight"}, assets=[]), [{},{}], ".")
