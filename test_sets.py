"""Engine bridges: 3D sets from configuration and HyperFrames graphics as plates.

These run without Blender or Node: the external command is stubbed, so what is tested is
the contract, the validation and the caching, not the renderers themselves. Real renders
are exercised by hand with the commands in the README.
"""
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import hyperframes_plate as hf
import set3d

ROOT = Path(__file__).resolve().parent
SETS = ("night-slope", "lake-shore")


def shipped(name):
    return json.loads((ROOT/"examples/sets"/f"{name}.json").read_text(encoding="utf-8"))


class Sets(unittest.TestCase):
    def test_shipped_descriptions_are_valid(self):
        for name in SETS:
            config = shipped(name)
            self.assertTrue(set3d.validate(config))
            self.assertEqual(config["id"], name)
            self.assertIn("note", config, "a reconstruction must say so in the file")

    def test_two_subjects_differ_only_in_description(self):
        slope, shore = (shipped(name) for name in SETS)
        self.assertNotEqual(slope["objects"], shore["objects"])
        self.assertNotEqual(set3d.fingerprint(slope, False),
                            set3d.fingerprint(shore, False))
        # The same shape library serves both.
        for config in (slope, shore):
            for item in config["objects"]:
                self.assertIn(item["shape"], set3d.SHAPES)

    def test_invalid_descriptions_are_refused(self):
        good = shipped("night-slope")
        for change in (dict(id="Bad Name"), dict(frames=0), dict(resolution=[10, 10]),
                       dict(materials={}),
                       dict(objects=[dict(shape="dragon", material="canvas")]),
                       dict(objects=[dict(shape="mound", material="absent")]),
                       dict(lights=[dict(type="laser")]),
                       dict(camera=dict(**{"from": [1, 2]}))):
            with self.assertRaises(ValueError):
                set3d.validate(dict(good, **change))

    def test_build_caches_on_the_description(self):
        calls = []

        def fake(command, **kwargs):
            calls.append(command)
            folder = Path(command[command.index("--")+2])
            folder.mkdir(parents=True, exist_ok=True)
            (folder/"night-slope-0001.png").write_bytes(b"\x89PNG stub")
            (folder/"set.blend").write_bytes(b"blend stub")
            return subprocess.CompletedProcess(command, 0, b"")

        with tempfile.TemporaryDirectory() as tmp, \
             patch.object(set3d.subprocess, "run", side_effect=fake), \
             patch.object(set3d.shutil, "which", return_value="blender"):
            out = Path(tmp)/"plate"
            first = set3d.build(shipped("night-slope"), out, draft=True)
            self.assertEqual(first["frames"], 1)
            self.assertFalse(first["cached"])
            second = set3d.build(shipped("night-slope"), out, draft=True)
            self.assertTrue(second["cached"])
            self.assertEqual(len(calls), 1, "an unchanged set must not render again")
            changed = dict(shipped("night-slope"), samples=9)
            third = set3d.build(changed, out, draft=True)
            self.assertFalse(third["cached"])
            self.assertEqual(len(calls), 2)
            self.assertFalse(list(out.parent.glob("*-set.json")), "the spec file is cleaned up")

    def test_build_refuses_an_unsafe_plate_name(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                set3d.build(shipped("night-slope"), Path(tmp)/"Plate Name", draft=True)


class Graphics(unittest.TestCase):
    def project(self, folder):
        folder.mkdir(parents=True, exist_ok=True)
        (folder/"index.html").write_text("<html><body>graphic</body></html>", encoding="utf8")
        (folder/"hyperframes.json").write_text("{}", encoding="utf8")
        return folder

    def test_fingerprint_follows_the_sources(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = self.project(Path(tmp))
            before = hf.fingerprint(folder)
            self.assertEqual(before, hf.fingerprint(folder))
            (folder/"index.html").write_text("<html><body>edited</body></html>", encoding="utf8")
            self.assertNotEqual(before, hf.fingerprint(folder))

    def test_audit_reads_the_frameworks_own_report(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = self.project(Path(tmp))
            checks = folder/".hyperframes/artifacts/checks"
            checks.mkdir(parents=True)
            report = dict(ok=True, lint=dict(errorCount=0, warningCount=2, findings=[
                dict(code="nested_structure_needs_subcomposition", message="nested")]),
                layout=dict(errorCount=0, warningCount=6, findings=[]))
            (checks/"run.json").write_text(json.dumps(report), encoding="utf8")
            with patch.object(hf, "run", return_value=""):
                result = hf.audit(folder)
            self.assertTrue(result["ok"])
            self.assertEqual(result["warnings"]["lint"], 2)
            self.assertEqual(result["findings"][0]["code"],
                             "nested_structure_needs_subcomposition")

    def test_a_failing_check_stops_the_render(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = self.project(Path(tmp))
            checks = folder/".hyperframes/artifacts/checks"
            checks.mkdir(parents=True)
            (checks/"run.json").write_text(json.dumps(
                dict(ok=False, lint=dict(errorCount=1, warningCount=0, findings=[]))),
                encoding="utf8")
            with patch.object(hf, "run", return_value=""):
                with self.assertRaises(ValueError) as caught:
                    hf.audit(folder)
            self.assertIn("lint:1", str(caught.exception))

    def test_plate_refuses_bad_inputs(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            with self.assertRaises(ValueError):
                hf.plate(folder, folder/"out")  # no index.html
            self.project(folder)
            with self.assertRaises(ValueError):
                hf.plate(folder, folder/"Out Folder")
            with self.assertRaises(ValueError):
                hf.plate(folder, folder/"out", quality="cinema")

    def test_cached_plate_skips_the_render(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = self.project(Path(tmp)/"project")
            destination = Path(tmp)/"graphic"
            destination.mkdir()
            (destination/"plate.json").write_text(json.dumps(
                dict(fingerprint=hf.fingerprint(folder), quality="looks", frames=120)),
                encoding="utf8")
            with patch.object(hf, "run", side_effect=AssertionError("must not render")):
                result = hf.plate(folder, destination)
            self.assertTrue(result["cached"])
            self.assertEqual(result["frames"], 120)


if __name__ == "__main__":
    unittest.main(verbosity=2)
