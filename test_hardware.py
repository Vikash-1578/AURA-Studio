import json
import subprocess
import unittest
from unittest.mock import patch

import hardware as h


class Hardware(unittest.TestCase):
    def test_multiple_adapters_and_missing_data(self):
        rows = h.parse_gpu("GPU A, 8192, 4000\nGPU B, N/A, N/A\nGPU C, 100, 200\njunk")
        self.assertEqual(len(rows), 3)
        self.assertEqual(rows[0]["free_mib"], 4000)
        self.assertIsNone(rows[1]["total_mib"])
        self.assertIsNone(rows[2]["free_mib"])

    @patch.object(h, "benchmark")
    @patch.object(h, "inventory", return_value={"available_mib": None})
    def test_inventory_only(self, inventory, benchmark):
        result = h.report()
        benchmark.assert_not_called()
        self.assertIsNone(result["suggested"]["encoder"])

    @patch.object(h.shutil, "which", return_value=None)
    def test_no_ffmpeg(self, which):
        self.assertEqual(h.benchmark()["status"], "unavailable")

    @patch.object(h.shutil, "which", return_value="fixture")
    @patch.object(h, "trial", side_effect=[1, 3, 2, subprocess.TimeoutExpired("gpu", 60)])
    def test_cpu_fallback(self, trial, which):
        bench = h.benchmark()
        self.assertEqual(bench["results"]["libx264"]["median_fps"], 45)
        self.assertEqual(bench["results"]["h264_nvenc"]["status"], "failed")
        result = h.recommend({"available_mib": 8192}, bench)
        self.assertEqual(result["encoder"], "libx264")
        self.assertEqual(result["preview"], "1080x1920")
        self.assertEqual(h.recommend({"available_mib": 2000}, bench)["preview"], "540x960")

    @patch.object(h.subprocess, "run")
    @patch.object(h.subprocess, "check_output")
    def test_reject_partial_encode(self, probe, run):
        probe.return_value = json.dumps({"streams": [dict(codec_name="h264", width=1080,
                                                         height=1920, nb_read_frames="89")]})
        with self.assertRaises(ValueError):
            h.trial("ffmpeg", "ffprobe", "libx264", "unused")

    @patch.object(h, "cpu", return_value="unknown")
    @patch.object(h, "displays", return_value=[])
    @patch.object(h, "memory", side_effect=OSError)
    @patch.object(h.shutil, "which", return_value=None)
    def test_inventory_without_permissions(self, *_):
        info = h.inventory()
        self.assertIsNone(info["available_mib"])
        self.assertIn("ram unavailable", info["warnings"])
        self.assertEqual(info["nvidia"], [])
