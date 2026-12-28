"""Small offline controls. Review decisions below are test fixtures only."""
from pathlib import Path
from types import SimpleNamespace
import tempfile
import unittest
from unittest.mock import patch

import aura
import evidence_review as er
import fieldwork
import orchestrator
import script_desk


class Evidence(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        projects = patch.object(aura,"PROJECTS",self.root)
        projects.start()
        self.addCleanup(projects.stop)
        self.data = aura.read(aura.ROOT/"examples/mercury-research.json")
        self.data["snapshots"] = {"nasa":"a.txt","esa":"b.txt"}
        for i,path in enumerate(self.data["snapshots"].values()):
            passages = [c["citations"][i]["support"] for c in self.data["claims"]]
            (self.root/path).write_text(". ".join(passages), encoding="utf8")

    def prepare(self):
        script_desk.collect(self.data,self.root,False,self.root)
        self.review = aura.read(self.root/"review-template.json")
        self.review["reviewer"] = "independent"
        for row in self.review["claims"].values():
            row.update(verdict="supported", reason="Fixture for regression checks",
                       countercheck="Checked distinction between orbit and spin")
            for item in row["sources"].values():
                item.update(stance="supports", reason="Matched the selected quantity")

    def blocked(self, reason):
        with self.assertRaisesRegex(ValueError,"Unresolved"):
            script_desk.check(self.data,self.review,self.root)
        self.assertIn(reason, str(aura.read(self.root/"blocked.json")["reasons"]))

    def test_live_path_rechecks_once_per_source(self):
        sources = {self.data["sources"][k]:(self.root/f).read_bytes()
                   for k,f in self.data.pop("snapshots").items()}
        with patch.object(fieldwork,"fetch",side_effect=sources.get) as fetch:
            script_desk.collect(self.data,self.root,True,self.root)
            er.recheck(self.data,self.root,True,self.root)
            self.assertEqual(fetch.call_count,4)
            self.assertEqual(len(aura.read(self.root/"rechecked.json")["checks"]),4)

    def test_offline_investigation_with_unavailable_source(self):
        self.data["snapshots"].pop("esa")
        aura.save(self.root/"q.json",self.data)
        with patch.object(fieldwork,"fetch") as fetch:
            result = er.investigate(self.root/"q.json",self.root/"report")
            fetch.assert_not_called()
        self.assertIn("esa",result["errors"])
        report = aura.read(Path(result["report"]))
        self.assertTrue(report["review_required"])
        self.assertTrue(report["sources"]["nasa"]["questions"][0]["candidates"])
        self.assertFalse(report["publish"])

    def test_wrong_unit(self):
        self.data["claims"][0]["fact"]="बुध लगभग 88 घंटे में सूर्य की परिक्रमा करता है"
        self.prepare()
        self.blocked("number or unit")

    def test_metric_swap_with_correct_number(self):
        self.data["claims"][0]["fact"]="बुध अपनी धुरी पर 88 दिन में घूमता है"
        self.prepare()
        self.blocked("different quantity")

    def test_disputed_value(self):
        self.data["claims"][0]["fact"]="सूर्य की परिक्रमा में 89 दिन लगते हैं"
        self.prepare()
        self.blocked("89")

    def test_same_reviewer(self):
        self.prepare()
        self.review["reviewer"]="  SOURCE-DESK "
        with self.assertRaisesRegex(ValueError,"different reviewer"):
            script_desk.check(self.data,self.review,self.root)

    def test_mirror(self):
        self.data["publishers"]["esa"]=" nasa "
        self.prepare()
        self.blocked("shared original publisher")

    def test_reformatted_copy(self):
        text = (self.root/"a.txt").read_text()+" "+(self.root/"b.txt").read_text()
        (self.root/"a.txt").write_text(text)
        (self.root/"b.txt").write_text(text.upper()+"   ")
        self.prepare()
        self.blocked("duplicate normalized text")

    def test_incomplete_and_disputed(self):
        self.prepare()
        row = self.review["claims"]["year"]
        row["sources"]["esa"]["stance"]="contradicts"
        row["countercheck"]=""
        self.blocked("unresolved source assessment")
        self.assertIn("missing counterevidence",str(aura.read(self.root/"blocked.json")))

    def test_publisher_edited(self):
        self.prepare()
        self.data["publishers"]["esa"]="Agency B"
        self.blocked("changed researcher or publisher")

    def test_changed_source_stops_before_script(self):
        spec = self.root/"input.json"
        aura.save(spec,self.data)
        aura.create(SimpleNamespace(id="demo",**self.data))
        orchestrator.run("demo",spec,"research")
        self.prepare()
        aura.save(self.root/"review.json",self.review)
        (self.root/"a.txt").write_text("Corrections to prior article")
        with self.assertRaisesRegex(ValueError,"Source changed"):
            orchestrator.run("demo",spec,"script",self.root/"review.json")
        self.assertEqual(len(aura.state("demo")[1]),1)
        self.assertFalse(list(aura.project("demo").glob("script-*")))

    def test_valid_hindi_and_checkpoint(self):
        spec = self.root/"input.json"
        aura.save(spec,self.data)
        aura.create(SimpleNamespace(id="demo",**self.data))
        self.prepare()
        aura.save(self.root/"review.json",self.review)
        result = orchestrator.run("demo",spec,"factcheck",self.root/"review.json")
        self.assertEqual(result["executed"],["research","factcheck"])
        self.assertTrue((Path(result["artifacts"]["factcheck"])/"rechecked.json").exists())
        self.assertFalse(result["publish"])

    def test_domain_grouping_and_quantities(self):
        self.assertEqual(er.domain("https://news.bbc.co.uk/demo"),"bbc.co.uk")
        self.assertEqual(list(er.quantities("−२.५ प्रतिशत")), [("-2.5","percent")])
        self.assertEqual(list(er.quantities("88 Earth days and 176 days")), [("88","day"),("176","day")])

    def test_no_automatic_approval(self):
        script_desk.collect(self.data,self.root,False,self.root)
        review = aura.read(self.root/"review-template.json")
        self.assertEqual(review["claims"]["year"]["sources"]["esa"]["stance"],"pending")
        with self.assertRaisesRegex(ValueError,"Review the research"):
            script_desk.check(self.data,review,self.root)

    def test_independent_project_cannot_downgrade(self):
        aura.create(SimpleNamespace(id="demo", independent=True, **self.data))
        self.data.pop("researcher")
        aura.save(self.root/"legacy.json",self.data)
        with self.assertRaisesRegex(ValueError,"require a researcher"):
            orchestrator.run("demo",self.root/"legacy.json","research")
        with self.assertRaisesRegex(ValueError,"Use produce"):
            aura.dispatch(SimpleNamespace(op="task",id="demo",task="research",action="finish"))

    def test_writer_rechecks_conflicts(self):
        self.prepare()
        self.review["claims"]["year"]["conflicts"]=["corrected measurement"]
        with self.assertRaisesRegex(ValueError,"Unresolved"):
            script_desk.write(self.data,self.review)

    def test_clipped_number(self):
        source = self.root/"b.txt"
        source.write_text("1"+source.read_text())
        with self.assertRaisesRegex(ValueError,"splits a number"):
            self.prepare()

    def test_reviewer_is_assigned_worker(self):
        spec = self.root/"input.json"
        aura.save(spec,self.data)
        aura.create(SimpleNamespace(id="demo",independent=True,**self.data))
        orchestrator.run("demo",spec,"research")
        aura.dispatch(SimpleNamespace(op="task",id="demo",task="factcheck",action="claim",
                                      agent="checker",rev=1,evidence="",reason=""))
        self.prepare()
        aura.save(self.root/"review.json",self.review)
        with self.assertRaisesRegex(ValueError,"Reviewer must match"):
            orchestrator.run("demo",spec,"factcheck",self.root/"review.json",agent="checker",ticket=2)
