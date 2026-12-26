import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import experiments as ex


def clip(name,weak=.069,extra=0):
    scores=[.013]*32
    scores[0]=0
    scores[8]=weak
    scores[16]=extra
    scores[24]=.3
    return dict(video=name,expected=[1,3],scores=scores,video_sha256=name,timeline_sha256="spec")


class Experiments(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name).resolve()
        for name in ("experiments.py","research.py","video_analysis.py"):
            (self.root/name).write_text("version-one")
        self.manifest=self.root/"plan.json"
        self.manifest.write_text(json.dumps(dict(training={},validation=[{},{}])))

    def execute(self,validation):
        with patch.object(ex,"sample",side_effect=[clip("train"),clip("other"),validation]), patch("experiment_view.preview",return_value=""):
            return ex.run(self.root,self.manifest,self.root/"out",True)

    def test_selection(self):
        base,trials,params=ex.select(clip("a"))
        self.assertEqual(base["matches"],1)
        self.assertEqual(len(trials),18)
        self.assertEqual(params["floor"],.06)
        self.assertEqual(ex.assess(clip("a"),params)["matches"],2)

    def test_regression_prevents_registration(self):
        result=self.execute(clip("bad",extra=.12))
        self.assertFalse(result["approved"])
        self.assertFalse((self.root/".aura-local").exists())
        self.assertTrue((self.root/"out/results.json").is_file())

    def test_stale(self):
        key=self.execute(clip("test"))["profile"]
        self.assertEqual(ex.load_profile(self.root,key)["floor"],.06)
        (self.root/"video_analysis.py").write_text("different")
        with self.assertRaises(ValueError):
            ex.load_profile(self.root,key)

    def test_tamper(self):
        key=self.execute(clip("test"))["profile"]
        path=ex.profile_path(self.root,key)
        data=json.loads(path.read_text())
        data["params"]["ratio"]=1
        path.write_text(json.dumps(data))
        with self.assertRaises(ValueError):
            ex.load_profile(self.root,key)
        with self.assertRaises(ValueError):
            ex.load_profile(self.root,"../test")

    def test_duplicate(self):
        inbox=self.root/"inbox"
        inbox.mkdir()
        path=inbox/"repeat.mp4"
        path.write_bytes(b"same content")
        row=dict(video=path.name,timeline="plan.json")
        with self.assertRaisesRegex(ValueError,"distinct"):
            ex.sample(self.root,self.root,row,{ex.digest(path)})

    def test_no_improvement(self):
        with patch.object(ex,"sample",return_value=clip("test",.3)), patch("experiment_view.preview",return_value=""):
            result=ex.run(self.root,self.manifest,self.root/"out",True)
        self.assertFalse(result["approved"])

    def test_camera_boundaries(self):
        self.manifest.write_text(json.dumps(dict(shots=[[1,36],[37,72]],fps=24)))
        self.assertEqual(ex.expected(self.manifest,3),[1.5])
        with self.assertRaises(ValueError):
            ex.expected(self.manifest,4)

    def test_no_double_count(self):
        self.assertEqual(ex.va.adaptive([0,.01,.07,.35,.09,.01],.06,3),[3])
        self.assertEqual(ex.va.adaptive([0]+[.09]*18,.06,3),[])
