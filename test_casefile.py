import copy
import json
from pathlib import Path
import re
import tempfile
import unittest

import casefile
import papercraft as pc
from test_papercraft import browser

HERE = Path(__file__).resolve().parent
EXAMPLE = json.loads((HERE/"casefile/examples/cooper.json").read_text(encoding="utf-8"))
try:
    import cv2
    import numpy as np
except ImportError:
    cv2 = None


class BriefTests(unittest.TestCase):
    def test_example_names_twelve_different_shots(self):
        pc.validate(copy.deepcopy(EXAMPLE))
        named = [s["style"] for s in EXAMPLE["scenes"] if s.get("tag")]
        self.assertEqual(sorted(named), sorted(casefile.STYLES))
        self.assertEqual(len(named), 12)

    def test_shots_in_the_page_match_python(self):
        drawn = re.findall(r"^STYLES\.(\w+) =", (HERE/"casefile/shots.js").read_text(encoding="utf-8"), re.M)
        self.assertEqual(sorted(drawn), sorted(casefile.STYLES))
        self.assertEqual(sorted(casefile.NEEDS), sorted(casefile.STYLES))

    def test_the_two_looks_do_not_mix(self):
        for change in (lambda b: b.pop("look"), lambda b: b["scenes"][0].update(style="torn")):
            brief = copy.deepcopy(EXAMPLE)
            change(brief)
            with self.assertRaisesRegex(ValueError, "unknown style"):
                pc.validate(brief)

    def test_every_shot_has_a_photograph(self):
        for scene in EXAMPLE["scenes"]:
            files = [EXAMPLE["pictures"][n].get("file") for n in pc.names(scene)]
            self.assertTrue(set(files)-{None, "planks.jpg"}, scene["style"])

    def test_sounds_follow_typed_lines(self):
        ticks = [t for kind, t, *_ in casefile.cues(EXAMPLE) if kind == "tick"]
        self.assertTrue(any(abs(t-3.45) < .001 for t in ticks))


@unittest.skipUnless(cv2, "install requirements-papercraft.txt")
class PictureTests(unittest.TestCase):
    def test_cuts_join_the_two_scenes(self):
        a, b = np.full((480, 270, 3), 40, np.uint8), np.full((480, 270, 3), 210, np.uint8)
        for name, cut in casefile.LOOK["cuts"].items():
            self.assertLess(abs(np.median(cut(a, b, 0))-40), 4, name)
            self.assertLess(abs(np.median(cut(a, b, .9999))-210), 4, name)

    @unittest.skipUnless(browser(), "needs papercraft setup and Chromium")
    def test_every_shot_draws(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            y, x = np.mgrid[0:900, 0:900]
            for i, name in enumerate({s[k] for s in EXAMPLE["pictures"].values() for k in ("file", "cut") if s.get(k)}):
                image = np.dstack([127+90*np.sin(x/(23+i))*np.cos(y/(31+i))]*3).astype(np.uint8)
                if name.endswith(".png"):
                    image = np.dstack([image, ((x-450)**2/300**2+(y-450)**2/400**2 < 1)*255]).astype(np.uint8)
                cv2.imwrite(str(tmp/name), image)
            real = pc.prepare
            self.addCleanup(setattr, pc, "prepare", real)
            pc.prepare = lambda brief, media: real(brief, media, tmp/"cache")
            times = [(i, round((s["start"]+(s["end"]-s["start"])*.6)*30)) for i, s in enumerate(EXAMPLE["scenes"])]
            pc.sheet(EXAMPLE, tmp/"sheet.jpg", tmp, times=times)
            sheet = cv2.imread(str(tmp/"sheet.jpg"))
            for i, scene in enumerate(EXAMPLE["scenes"]):
                top, left = i//10*480, i % 10*270
                self.assertGreater(sheet[top+60:top+480, left:left+270].std(), 10, scene["style"]+" drew an empty frame")


if __name__ == "__main__":
    unittest.main()
