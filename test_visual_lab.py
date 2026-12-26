import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import subprocess
import numpy as np

import aura
import lab_run
import production
try:
    import visual_lab as lab
except ImportError:
    lab = None


@unittest.skipIf(lab is None,"Install requirements-lab.txt")
class VisualTests(unittest.TestCase):
    def test_translation_and_blank(self):
        a = np.random.default_rng(2).integers(0,256,(120,120),dtype=np.uint8)
        self.assertEqual(lab.motion(a,np.roll(a,2,axis=1)),"right")
        self.assertEqual(lab.motion(a,a),"steady")
        self.assertEqual(lab.motion(a*0,a*0),"uncertain")

    def test_audio_offset_and_silence(self):
        x = np.zeros(16000)
        self.assertEqual(lab.onsets(x,0,1),[])
        x[3200:4800] = .3
        self.assertEqual(lab.onsets(x,.1,1),[.3])
        self.assertEqual(lab.onsets(x,-.3,1),[])

    def test_candidate_geometry(self):
        img = np.zeros((224,126),np.uint8)
        lab.cv.putText(img,"MOTION",(8,55),lab.cv.FONT_HERSHEY_SIMPLEX,.6,255,2)
        boxes = lab.text_bands(img)
        self.assertTrue(boxes)
        self.assertTrue(all(0<=v<=1 for b in boxes for v in b))
        self.assertEqual(lab.text_bands(img*0),[])

    def test_hard_and_gradual(self):
        values = [0]*12+[222]*14+[202,182,162,142,122,102]+[102]*10
        frames = np.array([np.full((48,48,3),v,np.uint8) for v in values])
        with patch.object(lab,"decode",return_value=(frames,np.arange(len(values))/30,len(values)/30,[],False)):
            result = lab.analyze(None,2)
        self.assertEqual([s["transition"] for s in result["scenes"]],["opening","hard","gradual"])
        self.assertEqual(result["frame_count"],len(values))
        for left,right in zip(result["scenes"],result["scenes"][1:]):
            self.assertEqual(left["end"],right["start"])

    def test_safe_inputs(self):
        with self.assertRaises(ValueError):
            lab_run.run(aura.ROOT,"../file.mp4","out")
        with self.assertRaises(ValueError):
            lab.decode("missing",41)
        with self.assertRaises(ValueError):
            lab_run.practice(dict(scenes=[{}]),"a",0,None,None,None)

    def test_reusable_example(self):
        spec = production.load(aura.ROOT/"skills/visual-lab/examples/scene.json")
        self.assertEqual(production.compose(spec,5,aura.ROOT).size,(720,1280))
        self.assertEqual(aura.skills("visual-lab")[0]["id"],"visual-lab")

    def test_real_decode_trials_and_reuse(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root/"inbox").mkdir()
            clip = root/"inbox"/"test.mp4"
            subprocess.run(["ffmpeg","-v","error","-f","lavfi","-i","color=blue:s=96x160:r=24:d=1",
                            "-c:v","libx264",str(clip)],check=True)
            out = root/"study"
            run = lab_run.run(root,clip.name,out,1)
            self.assertEqual(run["frames"],24)
            self.assertEqual(run["winner"],min(run["trials"],key=lambda k:run["trials"][k]["gap"]))
            self.assertEqual((out/"recipe.json").read_bytes(),(out/(run["winner"]+".json")).read_bytes())
            report = json.loads((out/"report.json").read_text())
            self.assertFalse(report["reference"]["has_audio"])
            self.assertTrue((out/report["reference"]["scenes"][0]["preview"]).is_file())
            with self.assertRaises(ValueError):
                lab_run.run(root,clip.name,out,1)
