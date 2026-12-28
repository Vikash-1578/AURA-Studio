import copy
import json
from pathlib import Path
import re
import tempfile
import unittest
import wave

import papercraft as pc
import toon
from test_papercraft import browser

HERE = Path(__file__).resolve().parent/"toon"
DEMO, STORY = (json.loads((HERE/f"examples/{n}.json").read_text(encoding="utf-8")) for n in ("demo", "story"))
try:
    import cv2
    import numpy as np
except ImportError:
    cv2 = None


class PartTests(unittest.TestCase):
    def test_a_hundred_parts_and_each_one_is_drawn_in_code(self):
        self.assertEqual({k: len(v) for k, v in toon.PARTS.items()}, dict(skin=5, cast=10, face=30, act=30, place=25))
        code = {k: (HERE/f"{f}.js").read_text(encoding="utf-8") for k, f in (("skin", "skins"), ("cast", "cast"), ("face", "moves"), ("act", "moves"), ("place", "places"))}
        for kind, names in toon.PARTS.items():
            for name in names:
                self.assertRegex(code[kind], rf'(?m)^  (?:"{re.escape(name)}"|{re.escape(name)}): ', name)

    def test_the_demo_uses_every_part(self):
        pc.validate(copy.deepcopy(DEMO))
        cast = [m for s in DEMO["scenes"] for m in s["cast"]]
        self.assertEqual({s["place"] for s in DEMO["scenes"]}, set(toon.PARTS["place"]))
        self.assertEqual({s["skin"] for s in DEMO["scenes"]}-{"soft"}, set(toon.PARTS["skin"]))
        self.assertEqual({m["who"] for m in cast}, set(toon.PARTS["cast"]))
        self.assertEqual({d["act"] for m in cast for d in m.get("do", [])}, set(toon.PARTS["act"]))
        self.assertEqual({d["face"] for m in cast for d in m.get("feel", [])}, set(toon.PARTS["face"]))

    def test_mistakes_are_explained(self):
        def broken(change):
            brief = copy.deepcopy(STORY)
            change(brief["scenes"][0])
            return brief
        for change, message in ((lambda s: s.update(place="moon base"), "no place called"), (lambda s: s.update(skin="oil"), "no skin called"),
                                (lambda s: s["cast"][0].update(who="tom"), "no cast called"), (lambda s: s["cast"][0]["do"][0].update(act="teleport"), "no act called"),
                                (lambda s: s["cast"][0]["feel"][0].update(face="odd"), "no face called"), (lambda s: s["cast"][0]["feel"][0].update(t=99), "inside the scene"),
                                (lambda s: s["cast"][0]["say"][0].pop("end"), "later end"), (lambda s: s["cast"][0]["do"].append(dict(t=0, act="walk")) or s["cast"][0]["do"][0].update(t=1), "order of time")):
            with self.assertRaisesRegex(ValueError, message):
                pc.validate(broken(change))

    def test_actions_are_heard(self):
        kinds = {c[0] for c in toon.cues(DEMO)}
        self.assertLessEqual({"step", "slap", "whoosh", "rustle", "rain"}, kinds)


@unittest.skipUnless(cv2, "needs numpy")
class VoiceTests(unittest.TestCase):
    def test_a_mouth_follows_the_recording(self):
        with tempfile.TemporaryDirectory() as tmp:
            t = np.arange(48000)/24000
            sound = np.where(t < 1, np.sin(t*900), 0)
            with wave.open(str(Path(tmp)/"v.wav"), "wb") as f:
                f.setparams((1, 2, 24000, 0, "NONE", "NONE"))
                f.writeframes((sound*20000).astype("<i2").tobytes())
            brief = dict(scenes=[dict(cast=[dict(say=[dict(t=0, end=2, text="अ")])])])
            loud = toon.lips(brief, Path(tmp)/"v.wav")["scenes"][0]["cast"][0]["say"][0]["loud"]
            self.assertEqual(len(loud), 60)
            self.assertGreater(min(loud[2:28]), .8)
            self.assertLess(max(loud[33:]), .05)

    def test_long_lines_push_the_story_along(self):
        import voice
        real = voice.load_model, voice.synth
        self.addCleanup(lambda: (setattr(voice, "load_model", real[0]), setattr(voice, "synth", real[1])))
        voice.load_model, voice.synth = lambda e: None, lambda *a, **k: (np.sin(np.arange(24000*5)/9).astype(np.float32), 24000)
        with tempfile.TemporaryDirectory() as tmp:
            done = toon.speak(copy.deepcopy(STORY), Path(tmp)/"out")
            brief = json.loads(Path(done["brief"]).read_text(encoding="utf-8"))
            pc.validate(brief)
            self.assertGreater(brief["scenes"][-1]["end"], STORY["scenes"][-1]["end"])
            lines = sorted((d["t"], d["end"]) for s in brief["scenes"] for m in s["cast"] for d in m.get("say", []))
            self.assertTrue(all(a[1] <= b[0] for a, b in zip(lines, lines[1:])))


@unittest.skipUnless(cv2 and browser(), "needs papercraft setup and Chromium")
class PictureTests(unittest.TestCase):
    def test_every_scene_draws_and_moves(self):
        with tempfile.TemporaryDirectory() as tmp:
            times = [(i, round((s["start"]+k)*30)) for i, s in enumerate(DEMO["scenes"]) for k in (.9, 1.6)]
            pc.sheet(copy.deepcopy(DEMO), Path(tmp)/"s.jpg", times=times)
            sheet = cv2.imread(str(Path(tmp)/"s.jpg"))
            cell = lambda n: sheet[n//10*480+110:n//10*480+470, n % 10*270:n % 10*270+270].astype(int)
            for i, s in enumerate(DEMO["scenes"]):
                a, b = cell(i*2), cell(i*2+1)
                self.assertGreater(a.std(), 15, s["title"])
                self.assertGreater(abs(a-b).mean(), .5, s["title"])


if __name__ == "__main__":
    unittest.main()
