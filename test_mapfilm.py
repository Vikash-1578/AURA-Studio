import copy
import json
from pathlib import Path
import re
import tempfile
import unittest

import mapfilm
import papercraft as pc
from test_papercraft import browser

HERE = Path(__file__).resolve().parent
EXAMPLE = json.loads((HERE/"mapfilm/examples/thirty.json").read_text(encoding="utf-8"))
NINE = json.loads((HERE/"mapfilm/examples/nine.json").read_text(encoding="utf-8"))
try:
    import cv2
    import numpy as np
except ImportError:
    cv2 = None


class BriefTests(unittest.TestCase):
    def test_the_examples_show_every_map_once(self):
        for brief in (EXAMPLE, NINE):
            pc.validate(copy.deepcopy(brief))
        self.assertEqual([s["style"] for s in EXAMPLE["scenes"]+NINE["scenes"]], list(mapfilm.STYLES))
        self.assertEqual(len(mapfilm.STYLES), 39)

    def test_maps_in_the_page_match_python(self):
        code = "".join((HERE/"mapfilm"/n).read_text(encoding="utf-8") for n in ("relief.js", "travel.js", "places.js", "world.js"))
        self.assertEqual(sorted(re.findall(r"^STYLES\.(\w+) =", code, re.M)), sorted(mapfilm.STYLES))
        self.assertEqual(sorted(mapfilm.NEEDS), sorted(mapfilm.STYLES))

    def test_mistakes_are_named(self):
        cases = [("longitude", 0, lambda s: s["path"][0].update(at=[40.7, -173])), ("rising times", 0, lambda s: s["path"][1].update(t=s["path"][0]["t"])),
                 ("by must be", 2, lambda s: s["path"][0].update(by="rocket")), ("country with the code", 21, lambda s: s["union"].append("XXQ")),
                 ("unknown style", 0, lambda s: s.update(style="torn"))]
        for words, n, change in cases:
            brief = copy.deepcopy(EXAMPLE)
            change(brief["scenes"][n])
            with self.assertRaisesRegex(ValueError, words):
                pc.validate(brief)
        brief = copy.deepcopy(EXAMPLE)
        brief["pictures"]["world"].pop("bounds")
        with self.assertRaisesRegex(ValueError, "needs bounds"):
            pc.validate(brief)

    def test_both_editions_hold_the_example_countries(self):
        india, world = mapfilm.codes("india"), mapfilm.codes("world")
        used = {i["id"] for s in EXAMPLE["scenes"] for i in s.get("items", []) if "id" in i}
        self.assertTrue(used <= india and used <= world)
        self.assertGreater(len(india), 200)

    def test_every_map_has_a_real_picture(self):
        for scene in EXAMPLE["scenes"]:
            self.assertTrue([n for n in pc.names(scene) if EXAMPLE["pictures"][n].get("file")], scene["style"])

    def test_steps_and_pings_are_heard(self):
        kinds = {c[0] for c in mapfilm.cues(EXAMPLE)}
        self.assertTrue({"step", "ping", "engine", "whoosh"} <= kinds)


@unittest.skipUnless(cv2, "install requirements-papercraft.txt")
class PictureTests(unittest.TestCase):
    def test_cuts_join_the_two_scenes(self):
        a, b = np.full((480, 270, 3), 40, np.uint8), np.full((480, 270, 3), 210, np.uint8)
        for name, cut in mapfilm.LOOK["cuts"].items():
            self.assertLess(abs(np.median(cut(a, b, 0))-40), 4, name)
            self.assertLess(abs(np.median(cut(a, b, .9999))-210), 4, name)

    @unittest.skipUnless(browser() and (HERE/"mapfilm/node_modules/topojson-client").is_dir(), "needs mapfilm setup and Chromium")
    def test_every_map_draws(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            y, x = np.mgrid[0:600, 0:900]
            for i, name in enumerate(sorted({s["file"] for s in EXAMPLE["pictures"].values() if s.get("file")})):
                cv2.imwrite(str(tmp/name), np.dstack([127+90*np.sin(x/(23+i))*np.cos(y/(31+i))]*3).astype(np.uint8))
            real = pc.prepare
            self.addCleanup(setattr, pc, "prepare", real)
            pc.prepare = lambda brief, media: real(brief, media, tmp/"cache")
            for example, edition in ((EXAMPLE, "india"), (EXAMPLE, "world"), (NINE, "india")):
                brief = copy.deepcopy(example) | dict(borders=edition)
                times = [(i, round((s["start"]+(s["end"]-s["start"])*.6)*30)) for i, s in enumerate(brief["scenes"])]
                pc.sheet(brief, tmp/"sheet.jpg", tmp, times=times)
                sheet = cv2.imread(str(tmp/"sheet.jpg"))
                for i, scene in enumerate(brief["scenes"]):
                    top, left = i//10*480, i % 10*270
                    self.assertGreater(sheet[top+60:top+480, left:left+270].std(), 10, scene["style"]+" drew an empty frame")


if __name__ == "__main__":
    unittest.main()
