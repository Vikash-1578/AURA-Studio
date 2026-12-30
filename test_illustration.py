import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

from reel.illustrate import jobs, export

BRIEF = {"channel": "veriova", "for": "youtube"}


def cues(*lines):
    return [dict(text=text, start=i, end=i+.9) for i, text in enumerate((*lines, "Like comment subscribe"))]


class IllustrationTests(TestCase):
    def test_topic_and_voice(self):
        rows = jobs(BRIEF, cues("Why do glaciers move?", "Ice inside a valley"))
        self.assertEqual(len(rows), 2)
        self.assertIn("glaciers", rows[1]["prompt"])
        self.assertEqual(rows[1]["look"], "loupe")
        self.assertEqual(rows, jobs(BRIEF, cues("Why do glaciers move?", "Ice inside a valley")))

    def test_motion_and_literal(self):
        lines = cues("चमकने की लय", "no chemical reactions", "A chemical reaction", "not in unison")
        self.assertEqual([r["motion"] for r in jobs(BRIEF, lines)], ["rhythm", None, "reaction", None])
        brief = dict(BRIEF, directions={"1": {"literal": True}})
        self.assertIsNone(jobs(brief, lines)[0]["motion"])

    def test_queue_does_not_load_model(self):
        with TemporaryDirectory() as tmp, patch("reel.illustrate.local_generator") as load:
            path = Path(tmp)/"queue"
            row = export(BRIEF, cues("A deep ocean reef"), path, prompts_only=True)
            self.assertEqual(json.loads(Path(row["file"]).read_text())["jobs"][0]["target"], "01.png")
            load.assert_not_called()
            with self.assertRaises(ValueError):
                export(BRIEF, cues("other"), path, prompts_only=True)

    def test_no_filler(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp)/"unknown"
            with self.assertRaisesRegex(ValueError, "Line 1"):
                export(BRIEF, cues("A lighthouse"), path)
            self.assertFalse(path.exists())

    def test_duplicate_rejected(self):
        import cv2
        import numpy as np
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            for i in (1, 2):
                cv2.imwrite(str(root/f"{i:02d}.png"), np.tile(np.arange(540, dtype=np.uint8), (960, 1)))
            with self.assertRaisesRegex(ValueError, "Duplicate"):
                export(BRIEF, cues("A volcano", "An island"), root/"result", art=root)
            self.assertFalse((root/"result").exists())

    def test_motion_render(self):
        import cv2
        with TemporaryDirectory() as tmp:
            result = export(BRIEF, cues("Signal light"), Path(tmp)/"result")
            cap = cv2.VideoCapture(str(Path(tmp)/"result/01.mp4"))
            try:
                ok, first = cap.read()
                self.assertTrue(ok)
                self.assertGreaterEqual(cap.get(cv2.CAP_PROP_FRAME_COUNT), 30)
                cap.set(cv2.CAP_PROP_POS_FRAMES, 8)
                self.assertGreater(cv2.absdiff(first, cap.read()[1]).mean(), .1)
                self.assertEqual(result["generated"], 1)
            finally:
                cap.release()

    def test_local_adapter(self):
        import cv2
        import numpy as np
        with TemporaryDirectory() as tmp, patch("reel.illustrate.local_generator") as load:
            load.return_value = lambda job, path: cv2.imwrite(str(path), np.tile(np.arange(540, dtype=np.uint8), (960, 1)))
            info = export(BRIEF, cues("A new topic"), Path(tmp)/"result", model=Path(tmp))
            self.assertEqual(info["generated"], 1)
            self.assertEqual(info["imported"], 0)
            load.assert_called_once()

    def test_plain_topic_has_distinct_compositions(self):
        rows = jobs(BRIEF, cues("Harbour", "Ship", "Lighthouse", "Sunset", "Crashing waves"))
        self.assertGreaterEqual(len({r["look"] for r in rows}), 3)
        self.assertNotIn("loupe", [r["look"] for r in rows])

    def test_render_compositions(self):
        import numpy as np
        from reel.draw import Painter
        renderer = Painter(dict(words=[], end=dict(t=2)))
        renderer.photo = lambda shot: np.full((960, 544, 3), 127, np.uint8)
        a, b = [renderer.shot(dict(a=0, b=1, layout=look), .5) for look in ("print", "panorama")]
        self.assertEqual(a.shape, (1920, 1080, 3))
        self.assertFalse(np.array_equal(a, b))

    def test_script_only_keeps_the_last_line(self):
        from reel.illustrate import script_cues
        brief = dict(BRIEF, beats=[dict(text="Coral"), dict(text="A jellyfish", seconds=2)])
        rows = jobs(brief, script_cues(brief))
        self.assertEqual(rows[-1]["text"], "A jellyfish")
        self.assertEqual(rows[-1]["seconds"], 2)

    def test_select_best_of_two(self):
        import cv2
        import numpy as np
        with TemporaryDirectory() as tmp, patch("reel.illustrate.local_generator") as load, patch("reel.vision.Vision") as vision:
            load.return_value = lambda job, path: cv2.imwrite(str(path), np.tile(np.arange(540, dtype=np.uint8), (960, 1)))
            vision.return_value.prompt.return_value = np.array([1, 0])
            vision.return_value.encode.side_effect = [np.array([.1, .9]), np.array([.7, .3])]
            info = export(BRIEF, cues("Forest"), Path(tmp)/"art", model=Path(tmp), variants=2)
            row = json.loads(Path(info["file"]).read_text())["jobs"][0]
            self.assertEqual(row["chosen_seed"], row["seed"]+1)

    def test_bad_direction_is_blocked(self):
        with self.assertRaisesRegex(ValueError, "Invalid direction"):
            jobs(dict(BRIEF, directions={"1": {"look": "missing"}}), cues("Coral"))

    def test_withheld_images_never_enter_library(self):
        from reel.illustrate import RejectedImage
        with TemporaryDirectory() as tmp, patch("reel.illustrate.local_generator") as load, patch("reel.vision.Vision"):
            load.return_value.side_effect = RejectedImage("withheld")
            root = Path(tmp)/"art"
            with self.assertRaisesRegex(ValueError, "No usable output on line 1"):
                export(BRIEF, cues("Forest"), root, model=Path(tmp), variants=2)
            self.assertFalse(root.exists())
