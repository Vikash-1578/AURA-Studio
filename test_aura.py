import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent


class Studio(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "portable studio"
        self.path.mkdir()
        shutil.copy(ROOT / "aura.py", self.path)
        shutil.copy(ROOT / "planner.py", self.path)
        shutil.copytree(ROOT / "channels", self.path / "channels")

    def cli(self, *args, fail=False):
        run = subprocess.run([sys.executable, str(self.path / "aura.py"), *args],
                             capture_output=True, text=True, timeout=10)
        self.assertEqual(run.returncode == 0, not fail, run.stderr)
        if not fail:
            return json.loads(run.stdout)

    def test_transfer(self):
        self.cli("new", "film", "veriova", "Paper train")
        self.cli("save", "film", "--rev", "0", "--done", "Outline", "--next", "Check dates")
        self.path = self.path.rename(self.path.parent / "another folder")
        data = self.cli("resume", "film")
        self.assertEqual(data["current"]["next"], "Check dates")
        self.assertEqual(data["profile"]["name"], "Veriova")
        self.assertEqual(data["initial"]["budget_inr"], 0)
        self.assertFalse(data["initial"]["publish"])

    def test_conflict(self):
        self.cli("new", "one", "biz-blitz", "Trade")
        self.cli("new", "one", "veriova", "Overwrite", fail=True)
        args = ["save", "one", "--rev", "0", "--done", "Draft", "--next", "Review"]
        self.cli(*args)
        self.cli(*args, fail=True)
        self.assertEqual(self.cli("list")[0]["revision"], 1)

    def test_invalid(self):
        for key in ("../escape", "con", "a/b"):
            self.cli("new", key, "veriova", "Test", fail=True)
        self.assertEqual(self.cli("list"), [])

    def test_separate_channels(self):
        self.cli("new", "a", "veriova", "Train")
        self.cli("new", "b", "biz-blitz", "Ship")
        self.assertEqual(self.cli("resume", "b")["profile"]["references"], [3])
        self.assertEqual(len(self.cli("list")), 2)

    def test_broken_sequence(self):
        self.cli("new", "x", "veriova", "Test")
        folder = self.path / "projects/x.aura/checkpoints"
        (folder / "00000002.json").write_text('{"revision":2}')
        self.cli("resume", "x", fail=True)


if __name__ == "__main__":
    unittest.main(verbosity=2)
