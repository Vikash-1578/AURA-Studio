import json
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

import direction as d

try:
    import numpy as np
except ImportError:
    raise unittest.SkipTest("Requires NumPy")


class Direction(unittest.TestCase):
    def test_invalid(self):
        for value in [[], [{}], [{"delivery":"neutral","text":"yes","pause_ms":True}],
                      [{"delivery":"fake","text":"yes","pause_ms":100}]]:
            with self.assertRaises(ValueError):
                d.validate(value)

    @unittest.skipUnless(shutil.which("ffmpeg"), "Needs FFmpeg")
    def test_cues(self):
        from voice_edit import pcm
        script = Path(__file__).parent/"examples/direction.json"
        for engine in ("kokoro", "voxcpm2"):
            with tempfile.TemporaryDirectory() as tmp, patch.object(d.voice,"load_model") as load, patch.object(d.voice,"synth") as synth:
                synth.return_value = (np.random.default_rng(1).normal(size=24000),24000)
                dest = Path(tmp)/"new"
                report = d.render(engine, script, dest)
                load.assert_called_once_with(engine)
                self.assertEqual(bool(synth.call_args.kwargs["style"]),engine=="voxcpm2")
                a,b = report["cues"]
                data,rate = pcm(dest/"directed.wav")
                gap = data[a["end_frame"]:b["start_frame"]]
                self.assertEqual(len(gap),round(.55*rate))
                self.assertFalse(gap.any())
                self.assertEqual(len(data),b["end_frame"])
                self.assertEqual(json.loads((dest/"timeline.json").read_text(encoding="utf8")),report)
                with self.assertRaises(ValueError):
                    d.render(engine,script,dest)

    def test_failure_leaves_no_output(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(d.voice,"load_model"), patch.object(d.voice,"synth",return_value=(np.zeros(48000),48000)):
            dest = Path(tmp)/"new"
            with self.assertRaises(ValueError):
                d.render("kokoro", Path(__file__).parent/"examples/direction.json", dest)
            self.assertFalse(dest.exists())
