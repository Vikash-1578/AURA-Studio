import copy
import json
from pathlib import Path
import re
import shutil
import tempfile
import unittest

import papercraft as pc
from papercraft import fonts

HERE = Path(__file__).resolve().parent
EXAMPLE = json.loads((HERE/"papercraft/examples/cooper.json").read_text(encoding="utf-8"))
CRAFT = json.loads((HERE/"papercraft/examples/apollo-craft.json").read_text(encoding="utf-8"))
PLAY = json.loads((HERE/"papercraft/examples/apollo-play.json").read_text(encoding="utf-8"))
MORE = json.loads((HERE/"papercraft/examples/apollo.json").read_text(encoding="utf-8"))
try:
    import cv2
    import numpy as np
    from papercraft import sound, stock, transitions
except ImportError:
    cv2 = None


def browser():
    if not (HERE/"papercraft/node_modules/gsap").is_dir():
        return False
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as play:
            return Path(play.chromium.executable_path).exists()
    except Exception:
        return False


class BriefTests(unittest.TestCase):
    def broken(self, change):
        brief = copy.deepcopy(EXAMPLE)
        change(brief)
        with self.assertRaises(ValueError) as caught:
            pc.validate(brief)
        return str(caught.exception)

    def test_the_examples_show_every_style_once(self):
        shown = []
        for brief in (EXAMPLE, MORE, CRAFT, PLAY):
            pc.validate(copy.deepcopy(brief))
            shown += [s["style"] for s in brief["scenes"]]
        self.assertEqual(sorted(shown), sorted(pc.STYLES))
        self.assertEqual(len(pc.STYLES), 42)

    def test_styles_named_in_python_exist_in_the_page(self):
        code = "".join((HERE/"papercraft"/n).read_text(encoding="utf-8") for n in ("styles.js", "more.js", "craft.js", "play.js"))
        self.assertEqual(sorted(re.findall(r"^STYLES\.(\w+) =", code, re.M)), sorted(pc.STYLES))
        self.assertEqual(sorted(pc.NEEDS), sorted(pc.STYLES))

    def test_a_photograph_without_a_credit_is_refused(self):
        self.assertIn("credits", self.broken(lambda b: b["credits"].pop("fbi-sketch.jpg")))

    def test_gaps_unknown_pictures_and_stray_times_are_refused(self):
        self.assertIn("must start at", self.broken(lambda b: b["scenes"][3].update(start=11)))
        self.assertIn("no picture called", self.broken(lambda b: b["scenes"][0].update(plates=["nobody"])))
        self.assertIn("needs a time t", self.broken(lambda b: b["scenes"][3]["items"][0].update(t=99)))
        self.assertIn("unknown style", self.broken(lambda b: b["scenes"][0].update(style="vapour")))
        self.assertIn("plain filename", self.broken(lambda b: b["pictures"]["man"].update(file="../secret.jpg")))

    def test_every_problem_is_listed_at_once(self):
        def change(b):
            b["scenes"][0]["style"] = "vapour"
            b["scenes"][1].pop("print")
        self.assertGreaterEqual(len(self.broken(change).splitlines()), 2)

    def test_cut_windows_sit_on_the_boundary(self):
        self.assertEqual(pc.at(EXAMPLE, 1.0), (0, None, 0))
        now, coming, p = pc.at(EXAMPLE, EXAMPLE["scenes"][1]["start"])
        self.assertEqual((now, coming), (0, 1))
        self.assertAlmostEqual(p, .5)
        self.assertEqual(pc.at(EXAMPLE, 47.69)[0], 14)

    def test_credits_list_only_pictures_on_screen(self):
        brief = copy.deepcopy(EXAMPLE)
        brief["scenes"] = brief["scenes"][:1]
        rows = pc.credits(brief)
        self.assertEqual(len(rows), 1)
        self.assertIn("Federal Bureau of Investigation", rows[0])


class FontTests(unittest.TestCase):
    def test_pairings_and_roles_name_known_fonts(self):
        for _, default, hindi in fonts.ROLES.values():
            self.assertIn(default, fonts.CATALOGUE)
            self.assertTrue(fonts.CATALOGUE[hindi][2])
        for name, pairing in fonts.PRESETS.items():
            self.assertEqual(set(pairing), set(fonts.ROLES), name)
            self.assertLessEqual(set(pairing.values()), set(fonts.CATALOGUE), name)

    def test_every_font_is_pinned(self):
        pinned = json.loads((HERE/"papercraft/package.json").read_text(encoding="utf-8"))["dependencies"]
        self.assertEqual({"@fontsource/"+row[0] for row in fonts.CATALOGUE.values()}, set(pinned)-{"gsap"})

    def test_a_wrong_choice_is_explained(self):
        for value, message in (("disco", "no pairing"), ({"headlin": "bebas"}, "unknown role"),
                               ({"headline": "../x.ttf"}, "asks for"), (["bebas"], "must be"), ({"hand": 4}, "asks for")):
            with self.assertRaisesRegex(ValueError, message):
                pc.validate(copy.deepcopy(EXAMPLE) | {"fonts": value})

    def test_nothing_changes_without_a_choice(self):
        self.assertEqual(fonts.faces(EXAMPLE), {})

    @unittest.skipUnless((HERE/"papercraft/node_modules/@fontsource/khand").is_dir(), "needs papercraft setup")
    def test_files_exist_and_hindi_is_always_covered(self):
        for name in fonts.CATALOGUE:
            brief = {"scenes": [{"text": "\u091a\u093e\u0901\u0926"}], "fonts": {"headline": name}}
            got = fonts.faces(brief)
            self.assertEqual(len(got), len(fonts.ROLES))
            self.assertTrue(all(any(r.get("range") for r in rows) for rows in got.values()))
        with tempfile.TemporaryDirectory() as tmp:
            brief = {"scenes": [], "fonts": {"headline": "Mine.ttf"}}
            with self.assertRaisesRegex(ValueError, "Missing font"):
                fonts.faces(brief, tmp)
            (Path(tmp)/"Mine.ttf").write_bytes(b"x")
            self.assertEqual(list(fonts.faces(brief, tmp)), ["Anton"])


@unittest.skipUnless(cv2, "install requirements-papercraft.txt")
class StockTests(unittest.TestCase):
    def setUp(self):
        y, x = np.mgrid[0:400, 0:300]
        self.photo = np.dstack([x*.8, y*.6, 255-x*.8]).astype(np.uint8)
        mask = ((x-150)**2/90**2+(y-200)**2/140**2 < 1).astype(np.uint8)*255
        self.subject = np.dstack([self.photo, mask])

    def test_same_seed_same_paper(self):
        for make in (lambda s: stock.torn(self.photo, seed=s), lambda s: stock.cutout(self.subject, 240, seed=s),
                     lambda s: stock.strip([200, 40, 40], 300, 90, s)):
            self.assertTrue(np.array_equal(make(4), make(4)))
            self.assertFalse(np.array_equal(make(4), make(5)))

    def test_cutout_keeps_the_subject_and_adds_a_white_margin(self):
        out = stock.cutout(self.subject, 240, border=20)
        h, w = out.shape[:2]
        self.assertEqual(out[h//2, w//2, 3], 255)
        self.assertEqual(out[2, 2, 3], 0)
        self.assertGreater((out[..., 3] > 200).sum(), (self.subject[..., 3] > 0).sum()*(240/180)**2*1.05)

    def test_an_empty_mask_is_an_error(self):
        with self.assertRaises(ValueError):
            stock.cutout(np.zeros((40, 40, 4), np.uint8), 100)

    def test_torn_pieces_cover_the_whole_print(self):
        seen = np.zeros(self.photo.shape[:2])
        tiles = stock.pieces(self.photo, 6)
        self.assertEqual(len(tiles), 6)
        for tile, x, y in tiles:
            seen[y:y+tile.shape[0], x:x+tile.shape[1]] += tile[..., 3] > 100
        self.assertGreater((seen > 0).mean(), .985)

    def test_crumpled_paper_opens(self):
        area = [(f[..., 3] > 128).sum() for f in stock.crumple(self.photo, 5)]
        self.assertLess(area[0], area[-1]*.4)
        self.assertEqual(area, sorted(area))

    def test_cuts_begin_on_the_old_scene_and_end_on_the_new_one(self):
        a, b = np.full((480, 270, 3), 40, np.uint8), np.full((480, 270, 3), 210, np.uint8)
        thing = np.full((200, 120, 4), 255, np.uint8)
        c = transitions.Cutter(270, 480)
        for cut in (c.rip, c.peel, c.drop, lambda a, b, p: c.sweep(a, b, p, thing)):
            self.assertLess(np.abs(np.median(cut(a, b, .0))-40), 4)
            self.assertLess(np.abs(np.median(cut(a, b, .999))-210), 4)

    def test_sounds_follow_the_brief(self):
        cues = sound.cues(EXAMPLE)
        self.assertTrue(any(k == "rip" and abs(t-2.75) < .01 for k, t, *_ in cues))
        moved = copy.deepcopy(EXAMPLE)
        moved["scenes"][10]["stamp"]["t"] += .5
        self.assertNotEqual(cues, sound.cues(moved))
        for kind in {k for k, *_ in cues}:
            x = sound.make(kind)
            self.assertTrue(np.isfinite(x).all() and np.abs(x).max() <= 1.0001)

    def test_a_missing_photograph_stops_the_film(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaisesRegex(ValueError, "Missing photograph"):
                pc.prepare(EXAMPLE, tmp, Path(tmp)/"cache")


@unittest.skipUnless(cv2 and shutil.which("ffmpeg") and browser(), "needs papercraft setup and Chromium")
class FilmTests(unittest.TestCase):
    """Synthetic pictures under the example's filenames: this tests drawing, not the photos."""
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.media = Path(cls.tmp.name)
        y, x = np.mgrid[0:900, 0:900]
        for i, name in enumerate({s[k] for b in (EXAMPLE, MORE, CRAFT, PLAY) for s in b["pictures"].values() for k in ("file", "cut") if s.get(k)}):
            wave = 127+90*np.sin(x/(23+i)+i)*np.cos(y/(31+i))
            image = np.dstack([wave, 255-wave, (x+y)/7.1]).clip(0, 255).astype(np.uint8)
            if name.endswith(".png"):
                image = np.dstack([image, ((x-450)**2/300**2+(y-450)**2/400**2 < 1)*255]).astype(np.uint8)
            cv2.imwrite(str(cls.media/name), image)
        cls.cache, pc.CACHE = pc.CACHE, cls.media/"cache"
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.addClassCleanup(setattr, pc, "CACHE", cls.cache)

    def setUp(self):
        real = pc.prepare
        self.addCleanup(setattr, pc, "prepare", real)
        pc.prepare = lambda brief, media: real(brief, media, self.media/"cache")

    def test_all_sets_draw_a_picture(self):
        for name, brief in (("first", EXAMPLE), ("more", MORE), ("craft", CRAFT), ("play", PLAY)):
            out = self.media/(name+".jpg")
            times = [(i, round((s["start"]+(s["end"]-s["start"])*.6)*30)) for i, s in enumerate(brief["scenes"])]
            self.assertEqual(pc.sheet(brief, out, self.media, times=times)["frames"], len(times))
            sheet = cv2.imread(str(out))
            for i, scene in enumerate(brief["scenes"]):
                y, x = i//10*480, i % 10*270
                self.assertGreater(sheet[y+60:y+480, x:x+270].std(), 12, scene["style"]+" drew an empty frame")

    def test_fonts_change_the_words_and_nothing_else_breaks(self):
        shots = []
        own = HERE/"papercraft/node_modules/@fontsource/bangers/files/bangers-latin-400-normal.woff2"
        shutil.copy(own, self.media/"Mine.woff2")
        for choice in (None, "classic", "hindi", {"headline": "Mine.woff2"}):
            brief = copy.deepcopy(MORE)
            brief["scenes"] = brief["scenes"][:1]
            if choice:
                brief["fonts"] = choice
            if choice == "hindi":
                brief["scenes"][0]["words"][0]["text"] = "\u0924\u0940\u0928 \u0932\u094b\u0917"
            pc.sheet(brief, self.media/"font.png", self.media, workers=1, times=[(0, 75)])
            shots.append(cv2.imread(str(self.media/"font.png"))[360:460])
        for i in range(4):
            for j in range(i):
                self.assertGreater(np.abs(shots[i].astype(int)-shots[j]).mean(), 1)

    def test_a_short_film_has_the_right_length_and_sound(self):
        import subprocess
        brief = copy.deepcopy(EXAMPLE)
        brief["scenes"], brief["sounds"] = brief["scenes"][:1], []
        brief["scenes"][0].update(end=1.0, type=[])
        out = self.media/"film.mp4"
        result = pc.render(brief, out, self.media)
        self.assertEqual(result["frames"], 30)
        probe = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height,nb_frames",
                                "-of", "json", str(out)], capture_output=True, check=True)
        streams = {s["codec_type"]: s for s in json.loads(probe.stdout)["streams"]}
        self.assertEqual((streams["video"]["width"], streams["video"]["height"], streams["video"]["nb_frames"]), (1080, 1920, "30"))
        self.assertIn("audio", streams)
        with self.assertRaisesRegex(ValueError, "new output"):
            pc.render(brief, out, self.media)


if __name__ == "__main__":
    unittest.main()
