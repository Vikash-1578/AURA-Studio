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
    def chain(self, folder, cues=CUES):
        takes = folder/"takes"
        with patch.object(direction.voice, "load_model"), \
             patch.object(direction.voice, "synth", return_value=(burst(), RATE)):
            report = direction.render("kokoro", list(cues), takes)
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


if __name__ == "__main__":
    unittest.main(verbosity=2)
