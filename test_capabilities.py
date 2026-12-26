import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import capabilities as cap


class CapabilityTests(unittest.TestCase):
    key = "memory"

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        for name in ("aura.py", "planner.py", "capabilities.py", "test_memory.py",
                     "test_aura.py", "channels/veriova.json", "channels/biz-blitz.json"):
            path = self.root / name
            path.parent.mkdir(exist_ok=True)
            path.write_text("fixture")

    def check(self, status, level="L2"):
        row = cap.inspect(self.root, self.key)
        self.assertEqual((row["status"], row["level"]), (status, level))

    def simulate(self, log="Ran 1 test in 0.01s\n\nOK", code=0):
        result = subprocess.CompletedProcess([], code, stderr=log)
        with patch.object(cap, "run_tests", return_value=result):
            cap.run_suite(self.root, self.key)

    def test_lifecycle(self):
        self.check("untested")
        self.simulate()
        self.check("tested", "L3")
        (self.root / "planner.py").write_text("changed")
        self.check("stale")
        self.simulate()
        self.check("tested", "L3")
        (self.root / "planner.py").unlink()
        self.check("missing-input", "L0")

    def test_failed_rerun_replaces_success(self):
        self.simulate()
        self.simulate("Ran 1 test in 0.2s\nFAILED", 1)
        self.check("failed")
        self.simulate("Ran 0 tests in 0.0s\nOK")
        self.check("failed")
        # A run that only skipped is missing evidence, not a failure, and must say so.
        self.simulate("Ran 1 test in 0.0s\nOK (skipped=1)")
        self.check("incomplete")
        row = cap.inspect(self.root, self.key)
        self.assertEqual(row["skipped"], 1)
        self.assertIn("skipped", row["next"])
        self.simulate("Ran 2 tests in 0.0s\nOK (expected failures=1, unexpected successes=1)")
        self.check("failed")

    def test_timeout(self):
        with patch.object(cap, "run_tests", side_effect=subprocess.TimeoutExpired("test", 120)):
            cap.run_suite(self.root, self.key)
        self.check("failed")

    def test_damaged_and_missing_report(self):
        self.simulate()
        path = cap.report_path(self.root, self.key)
        path.write_text("{")
        self.check("invalid-evidence")
        path.unlink()
        self.check("untested")

    def test_discovery_does_not_run_code(self):
        with patch.object(cap, "run_tests") as runner:
            rows = cap.dashboard(self.root, [{"id": "new-skill"}])
            runner.assert_not_called()
        new = next(r for r in rows if r["id"] == "new-skill")
        self.assertEqual(new["level"], "L0")

    def test_unknown_target_rejected(self):
        result = subprocess.run([sys.executable, str(Path(__file__).with_name("aura.py")),
                                 "verify", "../other"], capture_output=True)
        self.assertEqual(result.returncode, 2)
