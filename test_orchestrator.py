import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import aura
import orchestrator as studio
import planner


class ProductionTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        projects = patch.object(aura, "PROJECTS", self.root)
        projects.start()
        self.addCleanup(projects.stop)
        self.spec = self.root/"brief.json"
        self.data = aura.read(aura.ROOT/"examples/eclipse.json")
        aura.save(self.spec, self.data)
        aura.create(SimpleNamespace(id="demo", **self.data))

    def test_stop_and_reuse(self):
        first = studio.run("demo", self.spec, "script")
        self.assertEqual(first["executed"], ["research","factcheck","script"])
        self.assertEqual(studio.run("demo", self.spec, "storyboard")["executed"], ["storyboard"])
        self.assertEqual(studio.run("demo", self.spec, "storyboard")["executed"], [])

    def test_reject_modified_artifact_and_spec(self):
        studio.run("demo", self.spec, "script")
        raw = self.spec.read_bytes()
        self.spec.write_bytes(raw+b" ")
        with self.assertRaisesRegex(ValueError, "Different production"):
            studio.run("demo", self.spec)
        self.spec.write_bytes(raw)
        next(aura.project("demo").glob("script-*/script.json")).write_text("[]")
        with self.assertRaisesRegex(ValueError, "Reopen changed stage"):
            studio.run("demo", self.spec)

    def test_retry_without_overwriting(self):
        def fail(stage, data, prev, out):
            (out/"partial").write_text("unfinished")
            raise OSError("interrupted")
        studio.run("demo", self.spec, "factcheck")
        with patch.object(studio, "execute", fail), self.assertRaisesRegex(ValueError,"script failed"):
            studio.run("demo", self.spec)
        self.assertEqual(studio.run("demo", self.spec, "script")["executed"], ["script"])
        self.assertTrue(next(aura.project("demo").glob("script-*/partial")).is_file())

    def test_missing_source(self):
        self.data["sources"].clear()
        other = self.root/"missing.json"
        aura.save(other, self.data)
        with self.assertRaisesRegex(ValueError, "Missing source"):
            studio.run("demo", other)
        self.assertEqual(aura.state("demo")[1], [])

    def test_complete_handoff_with_standins(self):
        def simulate(stage, data, prev, out):
            (out/"result").write_text(stage)
        with patch.object(studio, "execute", simulate):
            studio.run("demo", self.spec, "voice")
            result = studio.run("demo", self.spec)
        self.assertEqual(result["executed"], list(planner.STEPS)[5:])
        self.assertFalse(result["publish"])
        self.assertEqual(studio.run("demo", self.spec)["executed"], [])

    def test_diagrams(self):
        import eclipse
        for beat in self.data["beats"]:
            frame = eclipse.frame(beat["visual"], .5)
            self.assertEqual(frame.size, (720,1280))
            self.assertEqual(frame.mode, "RGBA")
