import shutil
import tempfile
import unittest
from pathlib import Path

import voice_edit as ve

try:
    import numpy as np
except ImportError:
    np = None


@unittest.skipUnless(np is not None and shutil.which("ffmpeg"), "Requires NumPy and FFmpeg")
class MasterTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.src = Path(tmp.name) / "take.wav"
        self.dest = self.src.parent / "result"
        burst = np.random.default_rng(7).normal(0, 1800, 24000)
        ve.write(self.src, np.concatenate([burst, np.zeros(24000), burst]), 24000)

    def test_export_and_match(self):
        original = self.src.read_bytes()
        report = ve.master(self.src, self.dest)
        self.assertEqual(original, self.src.read_bytes())
        self.assertAlmostEqual(report["master_seconds"], 2.55, delta=.01)
        self.assertLessEqual(report["comparison"]["difference_lu"], .2)
        self.assertLessEqual(report["master"]["true_peak_dbtp"], -2)
        self.assertAlmostEqual(report["master"]["lufs"], -18, delta=.5)
        ab, rate = ve.pcm(self.dest / "comparison.wav")
        self.assertFalse(ab[3*rate:round(3.8*rate)].any())
        self.assertTrue(ab[round(3.8*rate):].any())
        with self.assertRaises(ValueError):
            ve.master(self.src, self.dest)

    def test_keep_timing(self):
        report = ve.master(self.src, self.dest, "biz-blitz", keep_pauses=True)
        self.assertEqual(report["master_seconds"], 3)
        self.assertEqual(report["pause_edits"], [])

    def test_edges(self):
        data = np.ones(72000)
        result, edits = ve.pace(data, 24000, [(0, 1), (2, 3)], .4)
        np.testing.assert_array_equal(data, result)
        self.assertFalse(edits)

    def test_invalid_inputs_leave_no_export(self):
        ve.write(self.src, np.zeros(48000), 24000)
        with self.assertRaises(ValueError):
            ve.master(self.src, self.dest)
        self.src.write_bytes(b"bad")
        with self.assertRaises(ValueError):
            ve.master(self.src, self.dest)
        self.assertFalse(self.dest.exists())
