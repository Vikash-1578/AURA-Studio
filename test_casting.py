import tempfile
from pathlib import Path
import unittest

import fieldwork
from reel.casting import candidates, choose, hits, inspect


def asset(name, tags, **kwargs):
    return dict(file=name, tags=tags, sha256=name, quality=1, duration=None) | kwargs


def line(n, text):
    return dict(line=n, text=text, seconds=2)


class CastingTests(unittest.TestCase):
    def test_boundaries(self):
        self.assertEqual(hits("A cart, artist", ["art"]), [])
        self.assertEqual(hits("हवा, के कण?", ["हवा के", "कण", "हव"]), ["कण", "हवा के"])

    def test_auto_design(self):
        for text, tag, expected in [("Inside a cell", "cell", "loupe"), ("लागत दस प्रतिशत", "लागत", "scope"),
                                    ("Distant ship", "ship", "photo")]:
            self.assertEqual(candidates(line(1, text), [asset("a", [tag])])[0]["asset"]["look"], expected)

    def test_reserve_unique_evidence(self):
        lines = [line(1, "Coral reef"), line(2, "Inside coral"), line(3, "Warming by ten percent")]
        pool = [asset("rare", ["coral reef", "coral"]), asset("wide", ["reef"]), asset("chart", ["warming"])]
        for library in (pool, pool[::-1]):
            self.assertEqual([p["asset"]["file"] for p in choose(lines, library)[0]], ["wide", "rare", "chart"])

    def test_no_filler_or_relabelled_duplicates(self):
        with self.assertRaisesRegex(ValueError, "Need relevant"):
            choose([line(1, "Crash")], [asset("a", ["clock"])])
        a = asset("a", ["lake"])
        with self.assertRaisesRegex(ValueError, "diverse"):
            choose([line(1, "Lake"), line(2, "Inside lake"), line(3, "Lake km")], [a, dict(a, file="copy")])

    def test_exclusions_and_duration(self):
        pool = [asset("a", ["bank"], avoid=["river"]), asset("b", ["bank"], subjects=["loan"]),
                asset("c", ["bank"], duration=1)]
        self.assertFalse(candidates(line(1, "river bank"), pool))

    def test_reviewed_media(self):
        try:
            import cv2
            import numpy as np
        except ImportError:
            self.skipTest("OpenCV unavailable")
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            path = root/"demo.png"
            pixels = np.zeros((960, 540, 3), np.uint8)
            cv2.imwrite(str(path), pixels)
            a = asset(path.name, ["reef"], kind="illustration", heading="reef", credit="test", license="original", origin="fixture")
            a.update(sha256=fieldwork.digest(path))
            with self.assertRaisesRegex(ValueError, "blank"):
                inspect(root, a)
            pixels[:480] = 230
            cv2.imwrite(str(path), pixels)
            with self.assertRaisesRegex(ValueError, "hash"):
                inspect(root, a)
            a.update(sha256=fieldwork.digest(path))
            self.assertGreater(inspect(root, a)["quality"], 0)
            with self.assertRaisesRegex(ValueError, "rights"):
                inspect(root, dict(a, license="unknown"))

    def test_cli_rechecks_media_and_timing(self):
        try:
            import cv2
            import numpy as np
        except ImportError:
            self.skipTest("OpenCV unavailable")
        import json
        import reel
        from types import SimpleNamespace
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            names = ["orchard", "seed", "yield", "tree", "root", "cost", "fruit", "cell", "profit"]
            assets, cues = [], []
            for i, tag in enumerate(names):
                p = root/(tag+".png")
                pixels = np.zeros((960, 540, 3), np.uint8)
                pixels[:500+i] = (220, 120, 40)
                cv2.imwrite(str(p), pixels)
                assets.append(dict(file=p.name, tags=[tag], kind="illustration", heading=tag,
                                   credit="tests", license="original", origin="test", sha256=fieldwork.digest(p)))
                text = ["The ", "Inside ", "Ten percent "][i%3]+tag+"?"
                cues.append(dict(text=text, start_frame=i*250, end_frame=i*250+230))
            cues.append(dict(text="Like comment subscribe", start_frame=2250, end_frame=2450))
            timeline = root/"timeline.json"
            timeline.write_text(json.dumps(dict(cues=cues, rate=100)))
            a = SimpleNamespace(action="direct", brief=root/"library.json", output=root/"cut.json", voice=root, media=root)
            a.brief.write_text(json.dumps({"channel":"veriova", "for":"youtube", "assets":assets[::-1]}))
            self.assertEqual(len(reel.command(a)["decisions"]), 9)
            a.action, a.brief = "check", a.output
            self.assertTrue(reel.command(a)["ok"])
            p.write_bytes(b"changed")
            with self.assertRaisesRegex(ValueError, "media changed"):
                reel.command(a)
            cues[2]["start_frame"] += 1
            timeline.write_text(json.dumps(dict(cues=cues, rate=100)))
            with self.assertRaisesRegex(ValueError, "Narration changed"):
                reel.command(a)
