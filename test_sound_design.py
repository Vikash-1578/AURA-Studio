import json
from pathlib import Path
import shutil
import tempfile
import unittest
import wave

import sound_design as sd

try:
    import numpy as np
except ImportError:
    raise unittest.SkipTest("Requires NumPy")


class Sound(unittest.TestCase):
    def test_library(self):
        for kind in sd.KINDS:
            x = sd.effect(kind,.25,7)
            self.assertEqual(len(x),12000)
            self.assertAlmostEqual(abs(x).max(),1)
            np.testing.assert_array_equal(x,sd.effect(kind,.25,7))

    def test_pan(self):
        x = sd.stereo(np.ones(100),-1,1)
        np.testing.assert_allclose((x*x).sum(axis=1),1)
        self.assertAlmostEqual(x[0,1],0)
        self.assertAlmostEqual(x[-1,0],0)

    def test_duck_and_release(self):
        x = np.zeros(sd.RATE)
        x[12000:24000] = .3
        gain = sd.duck(x)
        self.assertEqual(gain[0],1)
        self.assertLess(gain[11999],1)
        self.assertAlmostEqual(gain[18000],10**(-9/20))
        self.assertGreater(gain[26000],gain[24000])
        self.assertEqual(gain[-1],1)

    def test_limits(self):
        for args in [(-.01,1,10),(0,11,10),(0,0,10)]:
            with self.assertRaises(ValueError):
                sd.region(*args)
        with self.assertRaises(ValueError):
            sd.effect("unknown",1,0)
        with self.assertRaises(ValueError):
            sd.stereo(np.ones(10),0,2)

    @unittest.skipUnless(shutil.which("ffmpeg"),"Requires FFmpeg")
    def test_export(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            x = np.random.default_rng(1).normal(0,.08,(2*sd.RATE,2))
            sd.save(folder/"bed.wav",x)
            sd.save(folder/"line-01.wav",x[:24000])
            spec = folder/"spec.json"
            spec.write_text(json.dumps(dict(seconds=2,lines=[[.25,1]],
                effects=[["paper",1,.4,-18,-1,1]],quiet=[[1.5,.25]])))
            dest = folder/"mix"
            result = sd.mix(spec,folder,dest,folder/"bed.wav")
            self.assertLessEqual(result["master"]["true_peak_dbtp"],-1.5)
            self.assertAlmostEqual(result["master"]["lufs"],-16,delta=.5)
            for name in ["background","voice","effects","master"]:
                with wave.open(str(dest/(name+".wav"))) as w:
                    self.assertEqual(w.getnchannels(),2)
                    self.assertEqual(w.getnframes(),96000)
                    w.setpos(75000)
                    self.assertFalse(any(w.readframes(2000)))
            with self.assertRaises(ValueError):
                sd.mix(spec,folder,dest)
