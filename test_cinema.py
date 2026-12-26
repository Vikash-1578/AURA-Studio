"""The reusable cinematic layer: shot building, plates, maps and creative inspection."""
import json
from pathlib import Path
import shutil
import tempfile
import unittest

import cinema
import inspection
import mapping
import plates
import production

try:
    from PIL import Image
except ImportError:
    raise unittest.SkipTest("Requires Pillow")

ROOT = Path(__file__).resolve().parent


def description(**changes):
    base = dict(id="probe", shots=[
        dict(id="A", seconds=1.2, framing="wide", move="push-in", background="#06101e",
             layers=[dict(kind="sky", x=360, y=600, scale=1.0, depth=.1),
                     dict(kind="ridge", x=360, y=980, scale=1.0, depth=.6),
                     dict(kind="text", text="One", size=60, font="serif",
                          color="#ffffff", y=340, depth=0.0)]),
        dict(id="B", seconds=1.2, framing="detail", move="track-left",
             layers=[dict(kind="ridge", x=360, y=1000, scale=1.4, depth=.5),
                     dict(kind="forest", x=300, y=1180, scale=1.2, depth=1.3)])])
    base.update(changes)
    return base


class Shots(unittest.TestCase):
    def test_moves_ease_and_land(self):
        track = cinema.camera("push-in", 90, "wide", "normal")
        zoom = track["zoom"]
        self.assertEqual(zoom[0][1], zoom[1][1], "a move must start from rest")
        self.assertEqual(zoom[-2][1], zoom[-1][1], "a move must settle before the cut")
        self.assertAlmostEqual(zoom[-1][1]/zoom[0][1], 1+cinema.TRAVEL["normal"], places=3)
        self.assertEqual(zoom[-1][0], 89)
        self.assertEqual(cinema.camera("hold", 40)["zoom"], 1.0)
        for bad in (("unknown", 40), ("push-in", 1)):
            with self.assertRaises(ValueError):
                cinema.camera(*bad)
        with self.assertRaises(ValueError):
            cinema.camera("push-in", 40, "nowhere")

    def test_travel_strength_is_ordered(self):
        widths = [cinema.camera("push-in", 60, "wide", s)["zoom"][-1][1]
                  for s in ("gentle", "normal", "strong")]
        self.assertEqual(widths, sorted(widths))

    def test_depth_planes_are_required_for_a_move(self):
        flat = description(shots=[dict(id="A", seconds=1.2, move="push-in", layers=[
            dict(kind="sky", x=360, y=600, depth=.5),
            dict(kind="ridge", x=360, y=900, depth=.5)])])
        with self.assertRaises(ValueError) as caught:
            cinema.build(flat)
        self.assertIn("flat zoom", str(caught.exception))
        flat["shots"][0]["flat_reason"] = "single archival plate, deliberate"
        self.assertEqual(len(cinema.build(flat)["scenes"]), 1)

    def test_repeated_framing_and_move_is_refused(self):
        twice = description()
        twice["shots"][1]["framing"] = twice["shots"][0]["framing"]
        twice["shots"][1]["move"] = twice["shots"][0]["move"]
        with self.assertRaises(ValueError):
            cinema.build(twice)
        twice["shots"][1]["repeat_reason"] = "matched pair by design"
        self.assertEqual(len(cinema.build(twice)["scenes"]), 2)

    def test_missing_depths_are_assigned_far_to_near(self):
        rows = cinema.depths([dict(kind="sky"), dict(kind="ridge"), dict(kind="forest")])
        self.assertEqual([row["depth"] for row in rows], [0.0, 0.5, 1.0])

    def test_build_output_is_renderable(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            result = cinema.write(description(), folder/"timeline.json")
            self.assertEqual(result["shots"], 2)
            spec = production.load(folder/"timeline.json")
            self.assertEqual(spec["fps"], 30)
            self.assertEqual([s["frames"] for s in spec["scenes"]], [36, 36])
            production.compose(spec, 10, folder)
            with self.assertRaises(ValueError):
                cinema.write(description(), folder/"timeline.json")


class Maps(unittest.TestCase):
    def test_distance_and_projection_agree(self):
        # Kholat Syakhl to the tent site, from published coordinates.
        self.assertAlmostEqual(mapping.haversine((61.7568, 59.4542), (61.7640, 59.4518)),
                               0.81, places=2)
        self.assertAlmostEqual(mapping.haversine((30.0836, 79.6097), (30.2622, 79.7319)),
                               23.07, places=1)
        centre, span = (61.76, 59.45), 16
        north = mapping.project((61.80, 59.45), centre, span)
        south = mapping.project((61.72, 59.45), centre, span)
        self.assertLess(north[1], south[1], "north must be up")
        self.assertAlmostEqual(north[0], south[0], places=6)
        east = mapping.project((61.76, 59.55), centre, span)
        self.assertGreater(east[0], mapping.project(centre, centre, span)[0])

    def test_invalid_maps_are_refused(self):
        good = dict(centre=[61.76, 59.45], span_km=16,
                    points=[dict(lat=61.7, lon=59.4, label="Site", mark="peak")])
        self.assertTrue(mapping.validate(good))
        for bad in (dict(good, centre=[200, 0]), dict(good, span_km=9000),
                    dict(good, route=[[0]]), dict(good, note="x"*120),
                    dict(good, points=[dict(lat=0, lon=0, label="x", mark="unknown")])):
            with self.assertRaises(ValueError):
                mapping.validate(bad)

    def test_route_reveals_by_length(self):
        pixels = [(0, 0), (100, 0), (100, 100)]
        self.assertEqual(mapping._partial(pixels, 0)[0], (0, 0))
        half = mapping._partial(pixels, .5)
        self.assertAlmostEqual(half[-1][0], 100, places=3)
        self.assertEqual(mapping._partial(pixels, 1), pixels)


class Plates(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root/"slope").mkdir()
        for index in range(4):
            Image.new("RGB", (16, 28), (index*40, 20, 30)).save(
                self.root/"slope"/f"slope-{index:04}.png")
        plates.clear()

    def test_sequence_plays_in_order(self):
        first = plates.frame(self.root, "slope", 0)
        last = plates.frame(self.root, "slope", 1)
        self.assertEqual(first.getpixel((1, 1))[0], 0)
        self.assertEqual(last.getpixel((1, 1))[0], 120)
        self.assertEqual(plates.frame(self.root, "slope", .34).getpixel((1, 1))[0], 40)

    def test_unsafe_names_and_missing_folders(self):
        for name in ("../secret", "Slope", "slope/..", ""):
            with self.assertRaises(ValueError):
                plates.folder_for(self.root, name)
        with self.assertRaises(ValueError):
            plates.folder_for(self.root, "absent")


class Inspect(unittest.TestCase):
    def build(self, folder, data):
        cinema.write(data, folder/"timeline.json")
        return inspection.review(folder/"timeline.json", folder)

    def test_declared_hold_is_not_an_accident(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            still = description()
            for shot in still["shots"]:
                shot["move"] = "hold"
            still["shots"][1]["repeat_reason"] = "held pair"
            still["shots"][1]["framing"] = still["shots"][0]["framing"]
            report = self.build(folder, still)
            statics = [row for row in report["checks"] if row["check"].startswith("static:")]
            self.assertTrue(statics)
            self.assertTrue(all(row["status"] == "noted" for row in statics),
                            "a declared hold is noted, not reported as an accident")
            self.assertFalse([r for r in report["checks"] if r["check"].startswith("parallax:")],
                             "a hold needs no parallax")

    def test_repeated_composition_is_found(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            twins = description()
            twins["shots"][1]["layers"] = [dict(row) for row in twins["shots"][0]["layers"]]
            report = self.build(folder, twins)
            repeats = [row for row in report["checks"] if row["check"].startswith("composition:")]
            self.assertTrue(repeats, "two identical shots must be reported")
            self.assertEqual(repeats[0]["status"], "review")
            template = next(r for r in report["checks"] if r["check"] == "template-repetition")
            self.assertEqual(template["status"], "review")

    def test_type_contrast_uses_the_picture_behind_the_words(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            washed = description()
            washed["shots"][0]["background"] = "#f4f7fb"
            washed["shots"][0]["layers"] = [
                dict(kind="sky", x=360, y=600, depth=.1),
                dict(kind="ridge", x=360, y=980, depth=.6),
                dict(kind="text", text="Pale", size=60, font="serif",
                     color="#ffffff", y=340, depth=0.0)]
            report = self.build(folder, washed)
            row = next(r for r in report["checks"] if r["check"] == "type-contrast:A")
            self.assertEqual(row["status"], "review")
            self.assertLess(row["value"], inspection.MIN_TEXT_CONTRAST)

    def test_sound_sync_drift_is_measured(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder/"score.json").write_text(json.dumps(dict(lines=[[1.0, 1], [2.0, 1]])))
            (folder/"mix.json").write_text(json.dumps(dict(lines=[[1.01, 1.9], [2.4, 3.0]])))
            rows = inspection._sync(folder/"score.json", folder/"mix.json")
            self.assertEqual([row["status"] for row in rows], ["pass", "review"])

    def test_report_states_how_each_check_was_made(self):
        with tempfile.TemporaryDirectory() as tmp:
            report = self.build(Path(tmp), description())
            methods = {row["method"] for row in report["checks"]}
            self.assertEqual(methods, {inspection.MEASURED, inspection.HEURISTIC,
                                       inspection.HUMAN})
            human = [row for row in report["checks"] if row["method"] == inspection.HUMAN]
            self.assertTrue(all(row["status"] == "pending" for row in human),
                            "no measurement may close a human judgement")
            self.assertIn("human", report["methods"])


class Subjects(unittest.TestCase):
    """The same renderer must serve a second subject from configuration alone."""

    def test_two_subjects_share_one_renderer(self):
        built = {}
        for name in ("dyatlov-concept-b", "roopkund-sequence"):
            data = json.loads((ROOT/"examples"/f"{name}.json").read_text(encoding="utf-8"))
            with tempfile.TemporaryDirectory() as tmp:
                folder = Path(tmp)
                for shot in data["shots"]:  # stand in for every plate the film names
                    for layer in shot["layers"]:
                        if layer["kind"] != "plate":
                            continue
                        stub = folder/layer["sequence"]
                        stub.mkdir(exist_ok=True)
                        for index in range(6):
                            Image.new("RGB", (72, 128), (20, 24, 36)).save(
                                stub/f"frame-{index:04}.png")
                cinema.write(data, folder/"timeline.json")
                spec = production.load(folder/"timeline.json")
                production.compose(spec, 4, folder)
                built[name] = [scene["id"] for scene in spec["scenes"]]
        self.assertEqual(len(built), 2)
        self.assertNotEqual(built["dyatlov-concept-b"], built["roopkund-sequence"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
