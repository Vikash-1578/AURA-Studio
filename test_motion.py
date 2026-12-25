from pathlib import Path
import unittest
import production

try:
    from PIL import Image
    import motion
    import lunar_art
except ModuleNotFoundError as exc:
    if exc.name != "PIL":
        raise
    raise unittest.SkipTest("Install requirements-render.txt")


class Motion(unittest.TestCase):
    def test_masks(self):
        for kind in ("circle", "wipe", "tear"):
            self.assertEqual(motion.matte((120, 160), kind, 0).getextrema(), (0, 0))
            self.assertEqual(motion.matte((120, 160), kind, 1).getextrema(), (255, 255))
            self.assertEqual(motion.matte((120, 160), kind, .5).getextrema(), (0, 255))
        with self.assertRaises(ValueError):
            motion.matte((80, 80), "tear", 2)

    def test_stable_texture(self):
        im = Image.new("RGB", (64, 90), "grey")
        first = motion.grain(im, 15)
        motion.paper.cache_clear()
        self.assertEqual(first.tobytes(), motion.grain(im, 15).tobytes())
        self.assertNotEqual(first.tobytes(), im.tobytes())

    def test_transition_boundary(self):
        path = Path(__file__).resolve().parent / "examples/moon-phases.json"
        spec = production.load(path)
        def frame(n):
            return production.frame_image(spec, n, path.parent)
        self.assertEqual(frame(119).tobytes(), frame(120).tobytes())
        self.assertEqual(frame(136).tobytes(), production.compose(spec, 136, path.parent).tobytes())
        self.assertEqual(frame(128).tobytes(), production.frame_image(
            spec, 128, path.parent, frame(119)).tobytes())
        self.assertNotEqual(frame(128).tobytes(), frame(136).tobytes())

    def test_moon_illumination(self):
        day, night, disk = lunar_art.surface()
        total = disk.histogram()[255]
        for phase in (0, .25, .5, .75, 1):
            image = lunar_art.moon(phase).convert("RGB")
            from PIL import ImageChops
            delta = ImageChops.difference(image, night).convert("L")
            lit = total - delta.histogram(mask=disk)[0]
            self.assertAlmostEqual(lit/total, phase, delta=.006)

    def test_mask_preserves_transparency(self):
        im = Image.new("RGBA", (20,20))
        im.putpixel((2, 2), (255,255,255,255))
        masked = motion.decorate(im, {"mask":"wipe", "reveal":.5}, 0, production.value)
        self.assertEqual(masked.getchannel("A").histogram()[255], 1)
