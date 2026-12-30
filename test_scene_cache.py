import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import aura
import direction
import director
import orchestrator
import production
import scene_cache as sc

try:
    import numpy as np
    from PIL import Image
except ImportError:
    raise unittest.SkipTest("Requires NumPy and Pillow")

HAVE_FFMPEG = shutil.which("ffmpeg") and shutil.which("ffprobe")


def layer(text, **more):
    return dict(dict(kind="text", text=text, x=360, y=[[0, 500], [9, 700]], size=60), **more)


def film(*texts, frames=10):
    return dict(schema=1, fps=30, scenes=[
        dict(id=f"S{i}", frames=frames, background="#091828", layers=[layer(t)])
        for i, t in enumerate(texts, 1)])


class Case(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.store = sc.Store(self.root/"cache")
        self.count = 0

    def render(self, spec, cache=True):
        self.count += 1
        path = self.root/f"cut-{self.count}.json"
        path.write_text(json.dumps(spec), encoding="utf8")
        out = self.root/f"cut-{self.count}.mp4"
        return production.render(path, out, cache=self.store if cache else None), out


@unittest.skipUnless(HAVE_FFMPEG, "Requires FFmpeg")
class Scenes(Case):
    def test_only_the_edited_scene_is_rendered(self):
        first, old = self.render(film("one", "two", "three"))
        self.assertEqual((first["rendered"], first["reused"]), (3, 0))
        kept = sc.digest(old)
        second, new = self.render(film("one", "changed", "three"))
        self.assertEqual([r["reused"] for r in second["scenes"]], [True, False, True])
        for i in (0, 2):
            self.assertEqual(first["scenes"][i]["sha256"], second["scenes"][i]["sha256"])
        self.assertNotEqual(first["scenes"][1]["sha256"], second["scenes"][1]["sha256"])
        self.assertEqual(sc.digest(old), kept)

    def test_joined_film_matches_a_full_render(self):
        spec = film("one", "two", "three")
        spec["scenes"][1]["tear_in"] = 4
        self.render(spec)
        _, joined = self.render(spec)
        _, whole = self.render(spec, cache=False)
        def pixels(path):
            raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", path, "-f", "rawvideo",
                                           "-pix_fmt", "gray", "-s", "180x320", "-"])
            return np.frombuffer(raw, np.uint8).reshape(-1, 320, 180).astype(int)
        a, b = pixels(joined), pixels(whole)
        self.assertEqual(a.shape, b.shape)
        self.assertLess(abs(a-b).mean(axis=(1, 2)).max(), 1.5)
        stamps = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v",
            "-show_entries", "packet=pts_time", "-of", "csv=p=0", joined], text=True)
        times = [float(t.strip(",")) for t in stamps.split()]
        self.assertTrue(all(abs(y-x-1/30) < 1e-4 for x, y in zip(times, times[1:])))

    def test_changed_length_keeps_later_scenes(self):
        spec = film("one", "two", "three")
        self.render(spec)
        spec["scenes"][0]["frames"] = 17
        self.assertEqual([r["reused"] for r in self.render(spec)[0]["scenes"]], [False, True, True])

    def test_wipe_follows_the_frame_it_covers(self):
        spec = film("one", "two", "three")
        spec["scenes"][1]["tear_in"] = 4
        self.render(spec)
        spec["scenes"][0]["layers"][0]["text"] = "edited"
        self.assertEqual([r["reused"] for r in self.render(spec)[0]["scenes"]], [False, False, True])

    def test_changed_picture_is_noticed(self):
        spec = film("one", "two")
        spec["scenes"][1]["layers"] = [dict(kind="image", file="photo.png", x=360, y=640)]
        Image.new("RGB", (80, 80), "red").save(self.root/"photo.png")
        self.render(spec)
        Image.new("RGB", (80, 80), "blue").save(self.root/"photo.png")
        self.assertEqual([r["reused"] for r in self.render(spec)[0]["scenes"]], [True, False])

    def test_snow_depends_on_its_place_in_the_film(self):
        spec = film("one", "two")
        spec["scenes"][1]["layers"].append(dict(kind="snow", count=20))
        a = sc.scene(spec, 1, self.root)
        spec["scenes"][0]["frames"] = 12
        self.assertNotEqual(a, sc.scene(spec, 1, self.root))

    def test_new_drawing_code_invalidates(self):
        spec = film("one")
        a = sc.scene(spec, 0, self.root)
        with patch.object(sc, "renderer", lambda: "other"):
            self.assertNotEqual(a, sc.scene(spec, 0, self.root))

    def test_damaged_entry_is_rendered_again(self):
        first, _ = self.render(film("one"))
        clip = next((self.root/"cache").glob("??/*/file"))
        clip.write_bytes(clip.read_bytes()[:-9])
        again, _ = self.render(film("one"))
        self.assertEqual(again["rendered"], 1)
        self.assertEqual(again["scenes"][0]["sha256"], first["scenes"][0]["sha256"])


class Keys(Case):
    def test_code_covers_nested_imports_but_not_commands(self):
        source = {p.stem for p in sc.ROOT.glob("*.py")}
        self.assertLessEqual(sc.WORKFLOW, source)
        read = []
        original = Path.read_bytes
        def spy(path):
            read.append(path.stem)
            return original(path)
        sc.code.cache_clear()
        with patch.object(Path, "read_bytes", spy):
            sc.code("production")
        self.assertIn("night_art", read)   # imported inside a function
        self.assertIn("bench_shader", read)  # imported by an import
        self.assertFalse(sc.WORKFLOW.intersection(read))

    def test_plates_compare_by_pixels_not_folder(self):
        spec = film("one", "two")
        for name in ("world-01", "world-02"):
            (self.root/name).mkdir()
            Image.new("RGB", (72, 128), "green").save(self.root/name/"shot-0001.png")
        for shot, name in zip(spec["scenes"], ("world-01", "world-02")):
            shot["layers"] = [dict(kind="plate", sequence=name)]
        self.assertEqual(sc.scene(spec, 0, self.root), sc.scene(spec, 1, self.root))

    def test_oldest_entries_go_first(self):
        store = sc.Store(self.root/"small", limit=2500)
        for i in range(3):
            (self.root/f"f{i}").write_bytes(bytes([i])*1000)
            store.put(sc.key(n=i), self.root/f"f{i}")
            manifest = store.base/sc.key(n=i)[:2]/sc.key(n=i)/"manifest.json"
            os.utime(manifest, (1000+i, 1000+i))
        store.trim()
        self.assertFalse(store.get(sc.key(n=0), self.root/"a"))
        self.assertTrue(store.get(sc.key(n=2), self.root/"c"))

    def test_can_be_switched_off(self):
        # Restoring the whole process environment drops empty Git values on Windows.
        with patch.object(sc, "os", SimpleNamespace(environ={"AURA_CACHE": "off"})):
            self.assertIsNone(sc.default())


class Plates(Case):
    def test_blender_only_receives_new_scenes(self):
        import asset_factory
        asked = []
        def blender(args, **_):
            out = Path(args[-1])
            jobs = json.loads((out/"sets.json").read_text(encoding="utf8"))
            asked.append([j["recipe"]["name"] for j in jobs])
            for job in jobs:
                (out/job["folder"]).mkdir()
                for n in range(1, job["frames"]+1):
                    Image.new("RGB", (720, 1280), "navy").save(out/job["folder"]/f"shot-{n:04}.png")
            return SimpleNamespace(returncode=0)
        def build(folder, *names):
            out = self.root/folder
            out.mkdir()
            spec = dict(scenes=[dict(frames=2, layers=[dict(kind="factory", recipe=dict(name=n))])
                                for n in names])
            asset_factory.materialize(spec, out, cache=self.store)
            return out
        with patch.object(asset_factory.subprocess, "run", blender), \
                patch.object(shutil, "which", lambda _: "blender"), \
                patch.object(sc, "version", lambda _: "Blender 5.3"):
            build("a", "boat", "tent", "truck")
            out = build("b", "boat", "rocket", "truck")
            build("c", "boat", "rocket", "truck")
        self.assertEqual(asked, [["boat", "tent", "truck"], ["rocket"]])
        self.assertTrue((out/"world-03"/"shot-0002.png").is_file())
        self.assertEqual([j["reused"] for j in aura.read(out/"plates.json")], [True, False, True])


@unittest.skipUnless(HAVE_FFMPEG, "Requires FFmpeg")
class Voice(Case):
    LINES = ["पहली पंक्ति यहाँ है", "दूसरी पंक्ति", "तीसरी पंक्ति भी है"]

    def speak(self, name, lines):
        spoken = []
        def synth(engine, text, language, speaker=None, style=None, *, model=None):
            spoken.append(text)
            n = 9001+len(text)*733  # deliberately off the video frame grid
            return .5*np.sin(np.arange(n)*.06), 24000
        cues = [dict(text=t, delivery="neutral", pause_ms=533) for t in lines]
        with patch.object(direction.voice, "synth", synth), \
                patch.object(direction.voice, "load_model", lambda _: "model"), \
                patch.object(sc, "model", lambda _: "installed"):
            direction.render("kokoro", cues, self.root/name, cache=self.store)
        return spoken, director.plan("veriova", lines, self.root/name)[0]["shots"]

    def test_one_line_changes_one_take_and_one_shot_length(self):
        spoken, before = self.speak("a", self.LINES)
        self.assertEqual(spoken, self.LINES)
        for extra in range(1, 6):
            edited = [self.LINES[0], "दूसरी पंक्ति"+" नई"*extra, self.LINES[2]]
            spoken, after = self.speak(f"b{extra}", edited)
            self.assertEqual(spoken, [edited[1]])
            length = lambda s: s["end_frame"]-s["start_frame"]
            self.assertGreater(length(after[1]), length(before[1]))
            for i in (0, 2):
                self.assertEqual(length(after[i]), length(before[i]))

    def test_unidentified_model_is_never_cached(self):
        with patch.object(sc, "model", lambda _: None):
            self.assertIsNone(sc.take("kokoro", "text", None, None))


class Revise(Case):
    def setUp(self):
        super().setUp()
        projects = patch.object(aura, "PROJECTS", self.root/"projects")
        projects.start()
        self.addCleanup(projects.stop)
        self.data = aura.read(aura.ROOT/"examples/eclipse.json")
        self.spec = self.root/"brief.json"
        aura.save(self.spec, self.data)
        aura.create(SimpleNamespace(id="first", channel=self.data["channel"], brief=self.data["brief"]))

    def test_new_wording_still_needs_evidence(self):
        self.data["beats"][2]["text"] = "यह दावा जाँचा नहीं गया।"
        aura.save(self.root/"edited.json", self.data)
        with self.assertRaisesRegex(ValueError, "lacks matching evidence"):
            orchestrator.revise("first", "second", self.root/"edited.json", "script")
        # Fixing the brief lets the same command continue.
        result = orchestrator.revise("first", "second", self.spec, "script")
        self.assertEqual(result["executed"], ["research", "factcheck", "script"])
        self.assertEqual(aura.state("first")[1], [])

    def test_previous_project_cannot_be_overwritten(self):
        with self.assertRaisesRegex(ValueError, "new project ID"):
            orchestrator.revise("first", "first", self.spec)

    def test_reports_which_scenes_match(self):
        texts = {"first": "aa", "second": "ab"}
        def simulate(stage, data, prev, out):
            if stage != "scenes":
                (out/"result").write_text(stage)
                return
            name = "second" if "second.aura" in str(out) else "first"
            aura.save(out/"render.json", dict(scenes=[dict(id=f"S{i}", sha256=h)
                      for i, h in enumerate(texts[name], 1)]))
        with patch.object(orchestrator, "execute", simulate):
            orchestrator.run("first", self.spec)
            result = orchestrator.revise("first", "second", self.spec)
        self.assertEqual(result["changes"], dict(unchanged=["S1"], changed=["S2"]))
