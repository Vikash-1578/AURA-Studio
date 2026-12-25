import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import wave
import voice

try:
    import numpy as np
except ImportError:
    raise unittest.SkipTest("Voice WAV tests require NumPy")


class Voice(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = Path(tmp.name)/"take.wav"

    def test_both_engines_preserve_rate(self):
        for engine, rate in (("kokoro",24000),("voxcpm2",48000)):
            output = self.out.with_name(engine+".wav")
            with patch.object(voice, "synth", return_value=(np.linspace(-1,1,rate),rate)):
                result = voice.narrate(engine, "नमस्ते", output)
            self.assertEqual(result["seconds"], 1)
            with wave.open(str(output)) as stream:
                self.assertEqual(stream.getframerate(), rate)
                self.assertEqual(stream.getnchannels(), 1)
                self.assertEqual(stream.getsampwidth(), 2)

    def test_reject_bad_signal(self):
        for samples in (np.zeros(24000),np.full(5000,np.nan),np.ones((2,4000)),np.ones(2)):
            with self.assertRaises(ValueError):
                voice.export(samples,24000,self.out)
        self.assertFalse(self.out.exists())

    def test_keep_existing(self):
        self.out.write_bytes(b"original")
        with self.assertRaises(ValueError):
            voice.narrate("kokoro","Hello",self.out)
        self.assertEqual(self.out.read_bytes(), b"original")

    def test_bad_options(self):
        for engine, kw in (("kokoro",dict(style="deep")),("voxcpm2",dict(speaker="bad")),
                           ("kokoro",dict(language="unknown"))):
            with self.assertRaises(ValueError):
                voice.narrate(engine,"test",self.out,**kw)
        with self.assertRaises(ValueError):
            voice.narrate("voxcpm2"," ",self.out)
