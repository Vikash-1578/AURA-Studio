import copy
import json
from pathlib import Path
import re
import tempfile
import unittest

import papercraft as pc
import tech
from test_papercraft import browser

HERE = Path(__file__).resolve().parent
BRIEFS = {f: json.loads((HERE/"tech"/f/"examples/demo.json").read_text(encoding="utf-8")) for f in tech.FAMILIES}
try:
    import cv2
    import numpy as np
except ImportError:
    cv2 = None


class BriefTests(unittest.TestCase):
    def test_every_family_shows_all_its_shots(self):
        for family, brief in BRIEFS.items():
            pc.validate(copy.deepcopy(brief))
            self.assertEqual([s["style"] for s in brief["scenes"]], list(tech.FAMILIES[family]["styles"]), family)
        self.assertEqual(len(tech.FAMILIES), 14)
        self.assertEqual(sum(len(f["styles"]) for f in tech.FAMILIES.values()), 120)

    def test_shots_in_the_pages_match(self):
        for family, meta in tech.FAMILIES.items():
            code = (HERE/"tech"/family/"shots.js").read_text(encoding="utf-8")
            self.assertEqual(sorted(re.findall(r"^STYLES\.(\w+) =", code, re.M)), sorted(meta["styles"]), family)

    def test_output_must_come_from_a_real_run(self):
        for family, meta in tech.FAMILIES.items():
            for i, scene in enumerate(BRIEFS[family]["scenes"]):
                if scene["style"] in meta["tested"]:
                    brief = copy.deepcopy(BRIEFS[family])
                    brief["scenes"][i].pop("tested")
                    with self.assertRaisesRegex(ValueError, "run the code first"):
                        pc.validate(brief)

    def test_python_in_the_demos_prints_what_the_screen_says(self):
        import contextlib
        import io
        for scene in BRIEFS["code"]["scenes"]:
            if scene["style"] in ("fix", "split"):
                code = list(scene["code"])
                if scene["style"] == "fix":
                    code[scene["line"]-1] = scene["good"]
                said = io.StringIO()
                with contextlib.redirect_stdout(said):
                    exec("\n".join(code), {})
                self.assertEqual(said.getvalue().split("\n")[:-1], scene["out"])

    def test_figures_need_a_source_and_families_do_not_mix(self):
        brief = copy.deepcopy(BRIEFS["security"])
        brief["scenes"][1].pop("source")
        with self.assertRaisesRegex(ValueError, "say where this comes from"):
            pc.validate(brief)
        brief = copy.deepcopy(BRIEFS["code"])
        brief["scenes"][0]["style"] = "crash"
        with self.assertRaisesRegex(ValueError, "unknown style"):
            pc.validate(brief)
        with self.assertRaisesRegex(ValueError, "Unknown tech family"):
            tech.look("tech-nothing")

    def test_every_scene_has_a_real_picture_and_a_sound(self):
        for family, brief in BRIEFS.items():
            for scene in brief["scenes"]:
                self.assertTrue([n for n in pc.names(scene) if brief["pictures"][n].get("file")], scene["style"])
            self.assertGreater(len(tech.cues(brief)), len(brief["scenes"]), family)


@unittest.skipUnless(cv2 and browser(), "needs papercraft setup and Chromium")
class PictureTests(unittest.TestCase):
    def test_every_shot_draws(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            y, x = np.mgrid[0:600, 0:600]
            names = sorted({s[k] for b in BRIEFS.values() for s in b["pictures"].values() for k in ("file", "cut") if s.get(k)})
            for i, name in enumerate(names):
                image = np.dstack([127+90*np.sin(x/(23+i))*np.cos(y/(31+i))]*3).astype(np.uint8)
                if name.endswith(".png"):
                    image = np.dstack([image, ((x-300)**2+(y-300)**2 < 250**2)*255]).astype(np.uint8)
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


if __name__ == "__main__":
    unittest.main()
