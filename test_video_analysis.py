import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

import video_analysis as va


class Analysis(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.inbox = self.root / "inbox"
        self.inbox.mkdir()

    def test_bad_input(self):
        for name in ("../secret.mp4", "https://example.org/x.mp4", "missing.mp4", "x.exe"):
            with self.assertRaises(ValueError):
                va.analyze(self.root, name)
        with self.assertRaises(ValueError):
            va.analyze(self.root, "x.mp4", 121)
        with self.assertRaises(ValueError):
            va.timeline(b"partial", [], 1)

    def test_silent_and_absent(self):
        self.assertIsNone(va.levels([]))
        self.assertTrue(va.levels([0, 0])["digital_silence"])
        self.assertEqual(va.levels([16384, -16384])["rms_dbfs"], -6.02)

    def test_motion_without_cut(self):
        dark = bytes(va.BYTES)
        patch = bytes([255]) * 300
        report = va.timeline(patch + dark[300:] + dark[:-300] + patch, [], .25)
        self.assertEqual(len(report), 1)
        self.assertGreater(report[0]["motion_proxy"], 0)

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg required")
    def test_real_cut_and_extract(self):
        clip = self.inbox / "two colors.mp4"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi", "-i",
            "color=red:s=90x160:r=24:d=1", "-f", "lavfi", "-i", "color=blue:s=90x160:r=24:d=1",
            "-f", "lavfi", "-i", "sine=frequency=440:duration=2",
            "-filter_complex", "[0:v][1:v]concat=n=2:v=1:a=0[out]", "-map", "[out]", "-map", "2:a",
            "-c:v", "mpeg4", "-c:a", "aac", str(clip)], check=True, timeout=20)
        report = va.analyze(self.root, clip.name, extract=True)
        self.assertEqual(report["cuts"], 1)
        first, second = report["scenes"]
        self.assertEqual(second["start_s"], 1)
        self.assertTrue(first["colors"][0]["rgb"].startswith("#f"))
        self.assertGreater(int(second["colors"][0]["rgb"][-2:], 16), 240)
        self.assertFalse(first["audio"]["digital_silence"])
        folder = self.root / report["folder"]
        html = (folder / "timeline.html").read_text(encoding="utf-8")
        self.assertEqual(html.count("<article>"), 2)
        self.assertIn('src="shot-02.jpg"', html)
        self.assertIn("1.000 – 2.000 s", html)
        self.assertEqual(json.loads((folder / "report.json").read_text()), report)
        for scene in report["scenes"]:
            self.assertEqual((folder / scene["image"]).read_bytes()[:2], bytes([255, 216]))
        self.assertEqual(va.analyze(self.root, clip.name, seconds=1)["cuts"], 0)

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg required")
    def test_webm_no_audio(self):
        clip = self.inbox / "silent.webm"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi", "-i",
                        "color=green:s=96x64:d=1", "-c:v", "libvpx-vp9", str(clip)],
                       check=True, timeout=20)
        report = va.analyze(self.root, clip.name)
        self.assertIsNone(report["audio_codec"])
        self.assertIsNone(report["scenes"][0]["audio"])
        self.assertEqual(report["cuts"], 0)
