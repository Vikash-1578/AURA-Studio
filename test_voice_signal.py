"""Measure that recorded voice direction survives into the final production mix."""
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch
import wave

import direction
import director
import sound_design

try:
    import numpy as np
except ImportError:
    raise unittest.SkipTest("Requires NumPy")

RATE = 24000
CUES = [dict(text="पहली पंक्ति", delivery="neutral", pause_ms=400),
        dict(text="दूसरी पंक्ति", delivery="suspense", pause_ms=600),
        dict(text="तीसरी पंक्ति", delivery="reveal", pause_ms=0)]


def burst(seconds=1.0, hz=220):
    t = np.arange(int(seconds*RATE))/RATE
    return .6*np.sin(2*np.pi*hz*t)*np.minimum(1, np.minimum(t, seconds-t)/.02)


def segments(x, rate, floor=.02):
    step = rate//100
    blocks = np.pad(x, (0, (-len(x)) % step)).reshape(-1, step)
    loud = np.sqrt((blocks**2).mean(axis=1)) > floor
    spans, start = [], None
    for i, on in enumerate(loud):
        if on and start is None:
            start = i
        if not on and start is not None:
            spans.append([start*step/rate, i*step/rate])
            start = None
    if start is not None:
        spans.append([start*step/rate, len(loud)*step/rate])
    return spans


def mono(path):
    with wave.open(str(path), "rb") as w:
        data = np.frombuffer(w.readframes(w.getnframes()), "<i2")
        return data.reshape(-1, w.getnchannels())[:, 0]/32768, w.getframerate()


def db(x):
    return 20*np.log10(max(1e-9, float(np.sqrt((x**2).mean()))))


@unittest.skipUnless(shutil.which("ffmpeg"), "Requires FFmpeg")
class Signal(unittest.TestCase):
    def chain(self, folder, cues=CUES, profile=None, takes_audio=None):
        takes = folder/"takes"
        audio = takes_audio or [(burst(), RATE)]*len(cues)
        with patch.object(direction.voice, "load_model"), \
             patch.object(direction.voice, "synth", side_effect=audio):
            report = direction.render("kokoro", list(cues), takes, profile=profile)
        _, _, score = director.plan("veriova", [c["text"] for c in cues], takes)
        return takes, report, score

    def test_direction_reaches_the_master(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            takes, report, score = self.chain(folder)
            self.assertIn("directed", score)
            self.assertTrue(all(tempo == 1 for _, tempo in score["lines"]),
                            "the mix must not re-apply tempo already baked into directed.wav")
            spec = folder/"sound.json"
            spec.write_text(json.dumps(score), encoding="utf8")
            result = sound_design.mix(spec, takes, folder/"mix")
            self.assertEqual(result["dialogue_source"], "directed.wav")

            speech, rate = mono(folder/"mix/voice.wav")
            spans = segments(speech, rate)
            self.assertEqual(len(spans), len(CUES))
            raw = len(burst())/RATE
            for span, cue in zip(spans, report["cues"]):
                # Tempo survived: the mix is as long as the directed take, not the raw take.
                self.assertAlmostEqual(span[1]-span[0], raw/cue["tempo"], delta=.04)
                self.assertAlmostEqual(span[0], score["directed"]["offset"]
                                       + cue["start_frame"]/report["rate"], delta=.02)
            self.assertNotAlmostEqual(spans[1][1]-spans[1][0], raw, delta=.04)

            # Emphasis survived: level differences match the directed gain, not a flat mix.
            levels = [db(speech[round(a*rate):round(b*rate)]) for a, b in spans]
            for level, cue in zip(levels, report["cues"]):
                self.assertAlmostEqual(level-levels[0], cue["gain_db"], delta=.35)
            self.assertGreater(max(levels)-min(levels), 1.5)

            # Pauses survived.
            for before, after, cue in zip(spans, spans[1:], report["cues"]):
                self.assertAlmostEqual(after[0]-before[1], cue["pause_ms"]/1000, delta=.05)

            self.assertAlmostEqual(result["master"]["lufs"], -16, delta=.5)
            with wave.open(str(folder/"mix/master.wav"), "rb") as w:
                self.assertEqual(w.getnframes(), round(score["seconds"]*sound_design.RATE))

    def test_double_tempo_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            takes, _, score = self.chain(folder)
            score["lines"][1][1] = 1.1
            spec = folder/"sound.json"
            spec.write_text(json.dumps(score), encoding="utf8")
            with self.assertRaises(ValueError):
                sound_design.mix(spec, takes, folder/"mix")
            self.assertFalse((folder/"mix").exists())

    def test_raw_line_fallback_is_refused_when_a_directed_take_exists(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            takes, _, score = self.chain(folder)
            score.pop("directed")
            spec = folder/"sound.json"
            spec.write_text(json.dumps(score), encoding="utf8")
            with self.assertRaises(ValueError):
                sound_design.mix(spec, takes, folder/"mix")

    def test_missing_or_edited_directed_take_stops_planning(self):
        lines = [c["text"] for c in CUES]
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            takes, report, _ = self.chain(folder)
            (takes/"directed.wav").unlink()
            with self.assertRaises(ValueError):
                director.plan("veriova", lines, takes)
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            takes, report, _ = self.chain(folder)
            report["cues"][1]["end_frame"] += 240
            (takes/"timeline.json").write_text(json.dumps(report, ensure_ascii=False), encoding="utf8")
            with self.assertRaises(ValueError):
                director.plan("veriova", lines, takes)


class Studio(unittest.TestCase):
    def test_pronunciation_dictionary(self):
        table = {"AI": "ए आई", "API": "ए पी आई", "Veriova": "वेरिओवा"}
        said = direction.pronounce("AI aur API ka farq, Veriova par.", table)
        self.assertEqual(said, "ए आई aur ए पी आई ka farq, वेरिओवा par.")
        # A longer entry wins over a shorter one it contains.
        self.assertEqual(direction.pronounce("GPU", {"GPU": "जी पी यू", "PU": "पु"}), "जी पी यू")
        # Whole words only: a word that merely contains the entry stays untouched.
        self.assertEqual(direction.pronounce("AIIMS", {"AI": "ए आई"}), "AIIMS")
        self.assertEqual(direction.pronounce("कुछ नहीं", {}), "कुछ नहीं")
        for bad in [{"": "x"}, {"word": ""}, {"word": 5}, {"x"*61: "y"}, {"x": "y"*121},
                    dict.fromkeys(map(str, range(201)), "a")]:
            with self.assertRaises(ValueError):
                direction.pronounce("text", bad)

    def test_channel_voice_profiles(self):
        for channel in ("veriova", "biz-blitz"):
            profile = json.loads((director.ROOT/"channels"/f"{channel}.json")
                                 .read_text(encoding="utf-8"))["voice"]
            kokoro = direction.speech("kokoro", profile)
            vox = direction.speech("voxcpm2", profile)
            self.assertEqual(kokoro["speaker"], profile["speaker"])
            self.assertIsNone(kokoro["style"], "Kokoro takes a speaker, never a style prompt")
            self.assertIsNone(vox["speaker"], "VoxCPM2 takes a style, never a speaker")
            # A channel with a fixed voice sends no description: it would change the speaker.
            self.assertEqual(vox["style"], None if profile.get("reference") else profile["style"])
            self.assertEqual(kokoro["process"], channel)
        self.assertEqual(direction.speech("voxcpm2", None)["style"], direction.STYLE)
        self.assertIsNone(direction.speech("kokoro", {"process": None})["process"])
        for bad in [{"speaker": "Bad Name"}, {"style": ""}, {"style": "x"*121},
                    {"process": "other"}, {"level": "yes"}, {"unknown": 1}]:
            with self.assertRaises(ValueError):
                direction.speech("kokoro", bad)

    @unittest.skipUnless(shutil.which("ffmpeg"), "Requires FFmpeg")
    def test_level_matching_removes_take_variance(self):
        # Both takes leave the engine at the same peak, but one speaks far quieter
        # around a single loud moment, which is what separately generated takes do.
        def spoken(level):
            wave = burst()*level
            wave[len(wave)//2:len(wave)//2+120] = .6
            return wave
        cues = [dict(CUES[0], pause_ms=200), dict(CUES[0], text="दूसरी पंक्ति", pause_ms=0)]
        uneven = [(spoken(.35), RATE), (spoken(.15), RATE)]
        spreads = {}
        for level in (True, False):
            with tempfile.TemporaryDirectory() as tmp:
                folder = Path(tmp)
                takes, report, _ = Signal().chain(folder, cues, dict(level=level), list(uneven))
                data, _ = mono(takes/"directed.wav")
                levels = [db(data[c["start_frame"]:c["end_frame"]]) for c in report["cues"]]
                spreads[level] = abs(levels[0]-levels[1])
                self.assertEqual(report["cues"][1]["level_db"] != 0, level)
        self.assertGreater(spreads[False], 6, "unmatched takes differ by engine chance")
        self.assertLess(spreads[True], .5, "matched cues should sit at one spoken level")

    @unittest.skipUnless(shutil.which("ffmpeg"), "Requires FFmpeg")
    def test_channel_processing_reaches_the_mix(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            takes, report, score = Signal().chain(folder, CUES, dict(process="veriova"))
            self.assertEqual(report["processed"]["file"], "directed-processed.wav")
            self.assertEqual(report["processed"]["preset"], "veriova")
            dry, rate = mono(takes/"directed.wav")
            wet, _ = mono(takes/"directed-processed.wav")
            self.assertEqual(len(dry), len(wet), "processing must not move any timing")
            self.assertTrue((takes/"directed.wav").is_file(), "the dry take stays")
            self.assertGreater(float(np.abs(wet-dry).mean()), 1e-4, "processing changed nothing")
            self.assertFalse(list(takes.glob("flat.wav")) + list(takes.glob("shaped.wav")))
            # The compressor must not flatten the delivery emphasis.
            levels = [db(wet[c["start_frame"]:c["end_frame"]]) for c in report["cues"]]
            for level, cue in zip(levels, report["cues"]):
                self.assertAlmostEqual(level-levels[0], cue["gain_db"], delta=.4)

            self.assertEqual(score["directed"]["file"], "directed-processed.wav")
            spec = folder/"sound.json"
            spec.write_text(json.dumps(score), encoding="utf8")
            result = sound_design.mix(spec, takes, folder/"mix")
            self.assertEqual(result["dialogue_source"], "directed-processed.wav")
            speech, srate = mono(folder/"mix/voice.wav")
            spans = segments(speech, srate)
            self.assertEqual(len(spans), len(CUES))
            for span, cue in zip(spans, report["cues"]):
                self.assertAlmostEqual(span[0], score["directed"]["offset"]
                                       + cue["start_frame"]/report["rate"], delta=.02)

    def test_unknown_narration_file_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            spec = folder/"sound.json"
            spec.write_text(json.dumps(dict(seconds=2, lines=[[0, 1]], effects=[],
                            directed=dict(offset=0, ends=[1], file="../secret.wav"))), encoding="utf8")
            with self.assertRaises(ValueError):
                sound_design.mix(spec, folder, folder/"mix")


if __name__ == "__main__":
    unittest.main(verbosity=2)
