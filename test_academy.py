from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import academy as a
import production


class Academy(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name).resolve()
        (self.root/"skills").mkdir()
        self.src=self.root/"lesson.vtt"
        self.src.write_text("WEBVTT\nRolling down an 18 degree ramp.\nNever copy SECRET into a skill.")

    def test_routes(self):
        data=a.study(self.root,str(self.src))
        self.assertEqual(data["angle"],18)
        self.assertEqual(data["matches"][0]["recipe"],"rolling-disc")
        (self.root/"README.md").write_text("Try easing curves")
        self.assertEqual(a.study(self.root,str(self.root))["kind"],"repository-readme")

    def test_no_match(self):
        self.src.write_text("Unrelated words")
        with self.assertRaises(ValueError):
            a.train(self.root,str(self.src),"rolling-disc",self.root/"run",True)
        self.assertFalse((self.root/"run").exists())

    def test_failed_gate(self):
        with patch.object(production,"render"),patch.object(a,"measure",return_value=dict(passed=False,failed=["motion"])):
            result=a.train(self.root,str(self.src),"rolling-disc",self.root/"fail",True)
        self.assertFalse(result["registered"])
        self.assertFalse(any((self.root/"skills").iterdir()))
        self.assertTrue((self.root/"fail/report.json").exists())

    def test_intake_bounds(self):
        self.src.write_text("Rolling, 66 degrees")
        self.assertIsNone(a.study(self.root,str(self.src))["angle"])
        self.src.write_bytes(b"\0")
        with self.assertRaises(ValueError):
            a.extract(self.src)

    def test_preserve_and_isolate(self):
        with patch.object(production,"render"),patch.object(a,"measure",return_value=dict(passed=True)):
            result=a.train(self.root,str(self.src),"rolling-disc",self.root/"first",True)
            self.assertTrue(result["registered"])
            pkg=Path(result["package"])
            for path in pkg.rglob("*"):
                if path.is_file():
                    self.assertNotIn("SECRET",path.read_text(encoding="utf8"))
            guide=pkg/"SKILL.md"
            guide.write_text("owner edit")
            retry=a.train(self.root,str(self.src),"rolling-disc",self.root/"retry",True)
            self.assertFalse(retry["registered"])
            self.assertEqual(guide.read_text(),"owner edit")
            self.assertTrue((self.root/"retry/rolling-disc/SKILL.md").exists())

    def test_priority(self):
        rows=[dict(id="rolling-disc",status="tested",next="review"),
              dict(id="animation",status="stale",next="verify"),
              dict(id="memory",status="failed",next="debug")]
        with patch.object(a.capabilities,"dashboard",return_value=rows):
            plan=a.curriculum(self.root,[],"veriova")
        self.assertEqual(plan["gaps"],2)
        self.assertEqual([x["skill"] for x in plan["lessons"]],["memory","animation","rolling-disc"])
