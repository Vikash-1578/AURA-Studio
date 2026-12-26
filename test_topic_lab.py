import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import aura
import orchestrator
import topic_lab as lab


class ResearchTests(unittest.TestCase):
    def setUp(self):
        self.source = aura.ROOT/"examples/apollo-notes.json"
        data = aura.read(self.source)
        self.records,self.claim = data["records"],data["claims"][0]
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dest = Path(tmp.name)/"report"

    def status(self):
        return lab.compare(self.claim,self.records)["status"]

    def test_conflict(self):
        self.assertEqual(self.status(),"candidate")
        self.records[1]["excerpt"] = self.records[1]["excerpt"].replace("1969","1979")
        self.assertEqual(self.status(),"conflict")

    def test_same_publisher(self):
        self.records[1]["publisher"] = " nasa "
        self.assertEqual(self.status(),"insufficient")

    def test_duplicate(self):
        self.records[1]["excerpt"] = self.records[0]["excerpt"]
        self.assertEqual(self.status(),"insufficient")

    def test_different_event(self):
        self.records[1]["excerpt"] = "Another flight launched in 1969"
        self.assertEqual(self.status(),"insufficient")

    def test_offline_review_gate(self):
        with patch.object(lab.research,"fetch",side_effect=AssertionError):
            self.assertTrue(lab.run("Apollo 11",self.dest,notes=self.source)["draft"])
        with self.assertRaisesRegex(ValueError,"Review"):
            orchestrator.run("demo",self.dest/"review-draft.json")
        with self.assertRaises(ValueError):
            lab.run("Apollo 11",self.dest,notes=self.source)

    def test_partial_outage_and_doi(self):
        responses = [OSError(),b'["t",[],[],[]]',b'{"results":[{"title":"P","doi":"https://doi.org/10.1234/p"}]}',
                     b'{"message":{"items":[{"title":["P"],"DOI":"10.1234/P"}]}}']
        with patch.object(lab.research,"fetch",side_effect=responses):
            report = lab.run("topic",self.dest,online=True)
        self.assertEqual(report["leads"],1)
        self.assertEqual(len(report["warnings"]),1)
        self.assertFalse(report["draft"])

    def test_withhold_on_disagreement(self):
        self.records[0]["excerpt"] += " or 1979"
        notes = self.dest.parent/"notes.json"
        notes.write_text(json.dumps(dict(topic="demo",claims=[self.claim],records=self.records)))
        result = lab.run("demo",self.dest,notes=notes)
        self.assertEqual(result["checks"],["conflict"])
        self.assertFalse(result["draft"])
