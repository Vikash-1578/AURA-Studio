import json
from pathlib import Path
import tempfile
import unittest
import shutil
import wave

import product
try:
    from PIL import Image
    import product_finish
except ModuleNotFoundError as exc:
    if exc.name != "PIL":
        raise
    raise unittest.SkipTest("Install requirements-render.txt")


class ProductTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name).resolve() / "job"
        self.cfg = json.loads((product.HERE / "examples/zest.json").read_text())
        self.cfg.update(frames=12, width=180, samples=1)
        self.cfg["shots"] = [[1,12,*self.cfg["shots"][0][2:]]]

    def test_inputs(self):
        product.validate(self.cfg)
        for bad in (dict(width=175), dict(brand=""), dict(samples=0), dict(fps=23),
                    dict(body="orange"), dict(frames=20), dict(shots=[])):
            with self.assertRaises(ValueError):
                product.validate(dict(self.cfg, **bad))

    def test_job_signature_and_label(self):
        product.prepare(self.cfg, self.folder)
        product.prepare(self.cfg, self.folder)
        with self.assertRaises(ValueError):
            product.prepare(dict(self.cfg, brand="OTHER"), self.folder)
        (self.folder / "label.png").write_bytes(b"wrong label")
        with self.assertRaises(ValueError):
            product.prepare(self.cfg, self.folder)

    def test_missing_and_damaged(self):
        self.folder.mkdir()
        Image.new("RGB",(180,320)).save(self.folder/"frame-0001.png")
        Image.new("RGB",(90,160)).save(self.folder/"frame-0002.png")
        (self.folder/"frame-0003.png").write_bytes(b"partial")
        self.assertEqual(product.missing(self.cfg,self.folder), list(range(2,13)))

    def test_timing(self):
        path = self.folder.parent/"fx.wav"
        product_finish.sound(path,self.cfg)
        with wave.open(str(path)) as audio:
            self.assertEqual(audio.getnframes(),16000)
            self.assertGreater(max(audio.readframes(16000)),0)

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg required")
    def test_mux_and_overwrite(self):
        self.folder.mkdir()
        for n in range(1,13):
            Image.new("RGB",(180,320),"orange").save(self.folder/f"frame-{n:04}.png")
        product_finish.finish(self.cfg,self.folder)
        self.assertGreater((self.folder/"reel.mp4").stat().st_size,0)
        with self.assertRaises(ValueError):
            product_finish.finish(self.cfg,self.folder)
