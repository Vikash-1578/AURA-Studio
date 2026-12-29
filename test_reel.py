import copy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import wave

import direction
import reel
import voice
from test_papercraft import browser

try:
    import cv2
    import numpy as np
except ImportError:
    cv2 = None

LINES = ["They call her a ghost ship.", "She drifted for five weeks.", "The boat could not sink.", "So why did they leave?", "Like, comment and subscribe."]
OWN = dict(title="Test picture", author="AURA tests", licence="CC0", source="https://example.org/test")


def spoken(folder, lines=LINES, long=5.5, rate=16000):
    rows, t = [], 0.
    for text in lines:
        rows.append(dict(text=text, start_frame=int(t*rate), end_frame=int((t+long-.3)*rate)))
        t += long
    n = np.arange(int(t*rate))/rate
    with wave.open(str(folder/"directed.wav"), "wb") as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(rate)
        f.writeframes((np.sin(2*np.pi*120*n)*8000).astype("<i2").tobytes())
    (folder/"timeline.json").write_text(json.dumps(dict(rate=rate, cues=rows)), encoding="utf-8")


def pictures(folder):
    rng = np.random.default_rng(4)
    for i in range(6):
        small = rng.integers(0, 255, (6, 5, 3), dtype=np.uint8)
        if i == 5:
            small = np.repeat(small[..., :1], 3, 2)
        cv2.imwrite(str(folder/f"p{i}.jpg"), cv2.resize(small, (900, 1200), interpolation=cv2.INTER_CUBIC))


def brief():
    two = lambda a, b: dict(shots=[dict(photo=a), dict(photo=b, zoom=[1.1, 1])])
    return {
        "channel": "veriova", "for": "youtube", "credits": {f"p{i}.jpg": OWN for i in range(6)},
        "pictures": {"wire": dict(make="photo", file="p5.jpg", size=[760, 780]), "back": dict(make="photo", file="p5.jpg", size=[1080, 1920]),
                     "sea": dict(make="photo", file="p4.jpg", tone="colour", bounds=[170, -20, 180, -5])},
        "parts": [
            dict(line=1, **two("p0.jpg", "p1.jpg"), words=[dict(text="GHOST SHIP", t=.2)]),
            dict(line=2, look="map", step=15, scenes=[
                dict(style="adrift", start=0, end=2.6, base="sea", view=dict(at=[175, -12], span=9), path=[dict(at=[178, -9], t=.2, name="A"), dict(at=[172, -14], t=2.2, name="B")]),
                dict(style="adrift", start=2.6, end=5.5, base="sea", view=dict(at=[175, -12], span=7), path=[dict(at=[178, -9], t=2.8, name="A"), dict(at=[172, -14], t=5, name="B")])]),
            dict(line=3, look="casefile", step=15, capY=1700, scenes=[
                dict(style="telex", start=0, end=2.7, photo="back", print="wire", lines=[dict(text="FOUND", t=.2)], printAt=1.2),
                dict(style="telex", start=2.7, end=5.5, photo="back", print="wire", lines=[dict(text="EMPTY", t=2.9)], printAt=3.9)]),
            dict(line=4, **two("p2.jpg", "p3.jpg"))]}


@unittest.skipIf(cv2 is None, "needs OpenCV")
class RuleTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        spoken(self.root)
        pictures(self.root)
        self.cues = reel.cues(self.root)[0]

    def tearDown(self):
        self.tmp.cleanup()

    def wrong(self, change=None, cues=None):
        b = brief()
        if change:
            change(b)
        return "\n".join(reel.problems(b, cues or self.cues, self.root))

    def test_a_good_brief_passes(self):
        self.assertEqual(self.wrong(), "")

    def test_parts_follow_the_voice(self):
        rows = reel.plan(self.cues)
        self.assertEqual([r["line"] for r in rows], [1, 2, 3, 4])
        self.assertAlmostEqual(sum(r["seconds"] for r in rows), self.cues[-1]["start"], 2)

    def test_the_owners_rules(self):
        def one_look(b):
            for i in (1, 2):
                b["parts"][i] = dict(line=i+1, shots=[dict(photo="p0.jpg"), dict(photo="p1.jpg")])
        cases = [
            (one_look, "Use at least 3"),
            (one_look, "Twice is the most"),
            (lambda b: b["parts"][0]["shots"].pop(), "stays 5.5 s"),
            (lambda b: b["parts"][0]["words"][0].update(text="FOLLOW @veriova.official"), "handle"),
            (lambda b: b["parts"][0]["words"][0].update(y=1500), "captions are below"),
            (lambda b: b["parts"][2]["scenes"].pop(), "at most 4.6 s"),
            (lambda b: b["parts"][2]["scenes"].append(dict(b["parts"][2]["scenes"][1], start=5.5, end=6)), "style telex is used 3 times"),
            (lambda b: [b["parts"][i].update(look="casefile") for i in (0, 1, 2)], "Two in a row"),
            (lambda b: b["credits"].pop("p0.jpg"), "add p0.jpg to credits"),
            (lambda b: b["parts"].pop(), "one part for each line"),
            (lambda b: b.update({"for": "meta"}), "follow"),
            (lambda b: [s.update(grade="mono") for p in (0, 3) for s in b["parts"][p]["shots"]], "in colour"),
        ]
        for change, said in cases:
            self.assertIn(said, self.wrong(change), said)

    def test_the_ending_is_its_own_line_after_a_question(self):
        cues = copy.deepcopy(self.cues)
        cues[-1]["text"] = "Why leave a ship that stayed afloat, and where did they go? Like, comment and subscribe."
        cues[-2]["text"] = "Nobody knows."
        found = self.wrong(cues=cues)
        self.assertIn("must be only the ending", found)
        self.assertIn("must be a question", found)

    def test_a_grey_photograph_is_not_colour(self):
        self.assertTrue(reel.vivid(self.root, "p0.jpg"))
        self.assertFalse(reel.vivid(self.root, "p5.jpg"))
        flat = np.full((60, 60, 3), (170, 130, 90), np.uint8)
        cv2.imwrite(str(self.root/"sea.png"), flat)
        cv2.imwrite(str(self.root/"sepia.png"), flat[..., ::-1])
        self.assertTrue(reel.vivid(self.root, "sea.png"))
        self.assertFalse(reel.vivid(self.root, "sepia.png"))

    def test_captions_keep_the_script_and_take_the_heard_times(self):
        cue = [dict(text="MV Joyita drifted, empty.", start=0, end=3)]
        got = reel.align(cue, [("MV", .1, .4), ("Joy", .5, .7), ("Eater", .7, 1), ("drifted", 1.2, 1.8), ("empty.", 2, 2.6)])
        self.assertEqual([w[0] for w in got], ["MV", "Joyita", "drifted,", "empty."])
        self.assertEqual(got[2][1:], [1.2, 1.8])
        self.assertTrue(all(a[1] <= b[1] for a, b in zip(got, got[1:])))
        self.assertEqual(len(reel.align(cue, [])), 4)


@unittest.skipUnless(cv2 and browser(), "needs OpenCV, Playwright and the installed fonts")
class FilmTests(unittest.TestCase):
    def test_a_reel_is_filmed_with_sound(self):
        import argparse
        with tempfile.TemporaryDirectory() as tmp, patch.object(reel, "hear", lambda path: []):
            root = Path(tmp)
            spoken(root, long=4.2)
            pictures(root)
            b = brief()
            for i, cut in ((1, 2.1), (2, 2.1)):
                a, z = b["parts"][i]["scenes"]
                a["end"] = z["start"] = cut
                for key in ("path", "lines"):
                    for m, t in zip(a.get(key, []), (.2, 1.8)):
                        m["t"] = t
                    for m, t in zip(z.get(key, []), (2.3, 3.8)):
                        m["t"] = t
                if "printAt" in a:
                    a["printAt"], z["printAt"] = 1, 3
            (root/"b.json").write_text(json.dumps(b), encoding="utf-8")
            args = dict(brief=root/"b.json", voice=root, media=root, workers=2)
            sheet = reel.command(argparse.Namespace(action="still", output=root/"s.jpg", **args))
            self.assertEqual(sheet["frames"], 13)
            made = reel.command(argparse.Namespace(action="render", output=root/"r.mp4", **args))
            film = cv2.VideoCapture(str(root/"r.mp4"))
            self.assertAlmostEqual(film.get(cv2.CAP_PROP_FRAME_COUNT)/30, made["seconds"], 1)
            film.set(cv2.CAP_PROP_POS_FRAMES, int((made["seconds"]-.3)*30))
            ok, last = film.read()
            film.release()
            self.assertTrue(ok)
            # The subscribe button is red once it has been said.
            blue, green, red = last[1320, 260]
            self.assertTrue(red > 180 and green < 90 and blue < 90, last[1320, 260])


class FixedVoiceTests(unittest.TestCase):
    def test_every_line_uses_the_same_recording(self):
        calls = []

        class Model:
            class tts_model:
                sample_rate = 48000

            def generate(self, **given):
                calls.append(given)
                t = np.arange(48000)/48000
                # The first try of the second line drifts an octave up.
                return np.sin(2*np.pi*(200 if len(calls) == 2 else 97)*t)
        cues = [dict(text=x, delivery="neutral", pause_ms=100) for x in ("One line.", "Two lines.")]
        with tempfile.TemporaryDirectory() as tmp, patch.object(voice, "load_model", lambda engine: Model()):
            made = direction.render("voxcpm2", cues, Path(tmp)/"out", profile=dict(reference="veriova-en.wav"))
        self.assertEqual(len(calls), 3)
        self.assertEqual({c["reference_wav_path"] for c in calls}, {voice.reference("veriova-en.wav")["file"]})
        self.assertFalse(any(c["text"].startswith("(") for c in calls))
        self.assertIsNone(made["voice"]["style"])
        self.assertLess(max(made["drift"].values()), direction.DRIFT)

    def test_an_unlisted_voice_is_refused(self):
        with self.assertRaises(ValueError):
            direction.speech("voxcpm2", dict(reference="somebody.wav"))


if __name__ == "__main__":
    unittest.main()
