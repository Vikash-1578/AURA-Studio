import json
from pathlib import Path
import shutil
import tempfile
import unittest

import production as p

try:
    from PIL import Image
except ImportError:
    raise unittest.SkipTest("Install requirements-render.txt")


class Production(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.demo = Path(__file__).resolve().parent / "examples/night-mail.json"
        self.spec = p.load(self.demo)

    def test_keyframes(self):
        keys = [[0, 0], [8, 16]]
        self.assertEqual(p.value(keys, 2), 4)
        self.assertEqual(p.value(keys, 2, True), 2.5)
        self.assertEqual(p.value(keys, 9), 16)
        with self.assertRaises(ValueError):
            p.value([[3, 1], [3, 2]], 0)

    def test_boundaries(self):
        self.assertEqual(p.locate(self.spec, 119)[0]["id"], "crossing")
        self.assertEqual(p.locate(self.spec, 120)[0]["id"], "midnight")
        self.assertEqual(p.locate(self.spec, 225)[0]["id"], "dawn")
        with self.assertRaises(ValueError):
            p.locate(self.spec, 360)

    def test_still(self):
        target = self.root / "frame.png"
        p.render(self.demo, target, 65)
        with Image.open(target) as still:
            self.assertEqual(still.size, (720, 1280))
            self.assertEqual(still.tobytes(), p.frame_image(self.spec, 65, self.demo.parent).tobytes())
        with self.assertRaises(ValueError):
            p.render(self.demo, target, 100)

    def test_composite(self):
        Image.new("RGBA", (20, 20), "red").save(self.root / "red.png")
        layer = dict(kind="image", file="red.png", x=[[0, 50], [1, 100]], y=20)
        spec = dict(scenes=[dict(frames=2, layers=[layer], background="black")])
        im = p.frame_image(spec, 1, self.root)
        self.assertEqual(im.getpixel((100, 20)), (255, 0, 0))
        self.assertEqual(im.getpixel((50, 20)), (0, 0, 0))
        layer["file"] = "../outside.png"
        with self.assertRaises(ValueError):
            p.frame_image(spec, 0, self.root)

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "Requires FFmpeg")
    def test_export(self):
        shot = self.spec["scenes"][0]
        shot["frames"] = 6
        self.spec["scenes"] = [shot]
        path = self.root / "clip.json"
        path.write_text(json.dumps(self.spec))
        self.assertEqual(p.render(path, self.root / "clip.mp4")["frames"], 6)
