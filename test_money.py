import copy
import json
from pathlib import Path
import re
import tempfile
import unittest

import money
import papercraft as pc
from test_papercraft import browser

HERE = Path(__file__).resolve().parent
BRIEFS = {f: json.loads((HERE/"money"/f/"examples/demo.json").read_text(encoding="utf-8")) for f in money.FAMILIES}
try:
    import cv2
    import numpy as np
except ImportError:
    cv2 = None


class BriefTests(unittest.TestCase):
    def test_every_family_shows_all_its_shots(self):
        for family, brief in BRIEFS.items():
            pc.validate(copy.deepcopy(brief))
            self.assertEqual([s["style"] for s in brief["scenes"]], list(money.FAMILIES[family]["styles"]), family)
        self.assertEqual({f: len(v["styles"]) for f, v in money.FAMILIES.items()},
                         dict(charts=21, papers=12, cinema=15, cartoon=15, brands=10, flow=10, sketch=10))

    def test_shots_in_the_pages_match(self):
        for family, meta in money.FAMILIES.items():
            code = (HERE/"money"/family/"shots.js").read_text(encoding="utf-8")
            self.assertEqual(sorted(re.findall(r"^STYLES\.(\w+) =", code, re.M)), sorted(meta["styles"]), family)

    def test_figures_need_a_source(self):
        brief = copy.deepcopy(BRIEFS["charts"])
        brief["scenes"][0].pop("source")
        with self.assertRaisesRegex(ValueError, "say where this comes from"):
            pc.validate(brief)

    def test_families_do_not_mix(self):
        brief = copy.deepcopy(BRIEFS["charts"])
        brief["scenes"][0]["style"] = "office"
        with self.assertRaisesRegex(ValueError, "unknown style"):
            pc.validate(brief)
        with self.assertRaisesRegex(ValueError, "Unknown money family"):
            money.look("money-nothing")

    def test_every_scene_has_a_real_picture_and_a_sound(self):
        for family, brief in BRIEFS.items():
            for scene in brief["scenes"]:
                self.assertTrue([n for n in pc.names(scene) if brief["pictures"][n].get("file")], scene["style"])
            self.assertGreater(len(money.cues(brief)), len(brief["scenes"]), family)


@unittest.skipUnless(cv2, "install requirements-papercraft.txt")
class PictureTests(unittest.TestCase):
    def test_flash_starts_and_ends_clean(self):
        a, b = np.full((48, 27, 3), 40, np.uint8), np.full((48, 27, 3), 210, np.uint8)
        self.assertLess(abs(np.median(money.flash(a, b, 0))-40), 4)
        self.assertLess(abs(np.median(money.flash(a, b, .9999))-210), 4)

    @unittest.skipUnless(browser(), "needs papercraft setup and Chromium")
    def test_every_shot_draws(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            y, x = np.mgrid[0:500, 0:700]
            for i, name in enumerate(sorted({s[k] for b in BRIEFS.values() for s in b["pictures"].values() for k in ("file", "cut") if s.get(k)})):
                image = np.dstack([127+90*np.sin(x/(23+i))*np.cos(y/(31+i))]*3).astype(np.uint8)
                if name.endswith(".png"):
                    image = np.dstack([image, ((x-350)**2/200**2+(y-250)**2/220**2 < 1)*255]).astype(np.uint8)
                cv2.imwrite(str(tmp/name), image)
            real = pc.prepare
            self.addCleanup(setattr, pc, "prepare", real)
            pc.prepare = lambda brief, media: real(brief, media, tmp/"cache")
            for family, brief in BRIEFS.items():
                times = [(i, round((s["start"]+(s["end"]-s["start"])*.6)*30)) for i, s in enumerate(brief["scenes"])]
                pc.sheet(brief, tmp/"sheet.jpg", tmp, times=times)
                sheet = cv2.imread(str(tmp/"sheet.jpg"))
                for i, scene in enumerate(brief["scenes"]):
                    top, left = i//10*480, i % 10*270
                    self.assertGreater(sheet[top+60:top+480, left:left+270].std(), 10, scene["style"]+" drew an empty frame")
                # The first instants are where a size can come out just below zero
                pc.sheet(brief, tmp/"sheet.jpg", tmp, times=[(i, round(s["start"]*30)+n) for i, s in enumerate(brief["scenes"]) for n in (0, 4, 9, 18, 30)])


if __name__ == "__main__":
    unittest.main()
