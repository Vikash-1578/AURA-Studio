import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import aura
import orchestrator
import planner
import script_desk
import studio_review


class Desk(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        p = patch.object(aura, "PROJECTS", self.root)
        p.start()
        self.addCleanup(p.stop)
        self.folder = aura.ROOT/"examples/desk"
        self.spec = self.folder/"brief.json"
        self.review = self.folder/"review.json"
        self.data = aura.read(self.spec)
        aura.create(SimpleNamespace(id="pilot", **self.data))

    def test_stop_before_writer_and_resume(self):
        with self.assertRaisesRegex(ValueError, "factcheck failed"):
            orchestrator.run("pilot",self.spec)
        self.assertFalse(list(aura.project("pilot").glob("script-*")))
        result = orchestrator.run("pilot",self.spec,"storyboard",self.review)
        self.assertEqual(result["executed"],["factcheck","script","storyboard"])
        path = Path(result["artifacts"]["script"])
        beats = aura.read(path/"script.json")
        cues = aura.read(Path(result["artifacts"]["storyboard"])/"voice.json")
        for beat, cue in zip(beats,cues,strict=True):
            self.assertEqual(beat["delivery"],cue["delivery"])
            self.assertEqual(beat["performance"]["spoken"],cue["text"])
            self.assertTrue(beat["picture"]["camera"])
            self.assertEqual(len(beat["citations"]),2)
        self.assertEqual(orchestrator.run("pilot",self.spec,"storyboard")["executed"],[])

    def test_altered_fact(self):
        script_desk.collect(self.data,self.folder,False,self.root)
        self.data["claims"][0]["fact"] = "Other claim"
        with self.assertRaisesRegex(ValueError,"Unresolved"):
            script_desk.check(self.data,aura.read(self.review),self.root)

    def test_rejected_conflict(self):
        decision = aura.read(self.review)
        decision["claims"]["tilt"]["conflicts"] = ["different angle"]
        aura.save(self.root/"decision.json",decision)
        with self.assertRaisesRegex(ValueError,"tilt"):
            orchestrator.run("pilot",self.spec,"script",self.root/"decision.json")
        self.assertEqual(len(aura.state("pilot")[1]),1)

    def test_duplicate_source(self):
        c = self.data["claims"][0]
        c["citations"][1] = c["citations"][0].copy()
        script_desk.collect(self.data,self.folder,False,self.root)
        review = aura.read(self.review)
        review["claims"][c["id"]]["binding"] = script_desk.fingerprint(c)
        with self.assertRaisesRegex(ValueError,"Unresolved"):
            script_desk.check(self.data,review,self.root)

    def test_missing_passage(self):
        self.data["claims"][0]["citations"][0]["support"] = "made up source passage"
        with self.assertRaisesRegex(ValueError,"passage"):
            script_desk.collect(self.data,self.folder,False,self.root)

    def test_legacy_reopen(self):
        row = dict(workflow=dict(task="script",version=1,action="finish"))
        self.assertNotIn("factcheck",planner.steps_for({},[row]))
        reopen = dict(workflow=dict(task="research",version=1,action="reopen"))
        self.assertIn("factcheck",planner.steps_for({},[row,reopen]))

    def test_shop_and_art(self):
        import art_direction
        import creative
        from PIL import Image
        images = [art_direction.apply(Image.new("RGB",(720,1280),"orange"),k)
                  for k in art_direction.LOOKS]
        self.assertEqual(len({i.tobytes() for i in images}),3)
        data = aura.read(self.folder/"shop.json")
        data["claims"][1]["look"] = "print"
        script_desk.collect(data,self.folder,False,self.root)
        review = aura.read(self.folder/"shop-review.json")
        script_desk.check(data,review,self.root)
        beats = script_desk.write(data,review)
        self.assertEqual(beats[1]["look"],"print")
        self.assertEqual(creative.layer(beats[1]["visual"],data["channel"])["kind"],"motif")

    def test_asset_match(self):
        claim = self.data["claims"][1]
        claim.pop("visual")
        self.data["library"] = [dict(tags=["अमावस्या"],file="still.jpg",credit="artist",
                               license="CC0",kind="illustration",origin="artist",heading="orbit")]
        script_desk.collect(self.data,self.folder,False,self.root)
        self.assertEqual(claim["media"]["file"],"still.jpg")

    def test_analytics(self):
        csv = self.root/"data.csv"
        header = "channel,format,window,video,views,shares,subs_gained,duration_s,avg_view_s\n"
        csv.write_text(header+"one,short,7d,a,100,2,1,20,15")
        row = studio_review.growth(csv)["observations"][0]
        self.assertEqual((row["average_percent_viewed"],row["shares_per_1000"]),(75,20))
        csv.write_text(header+"one,short,7d,a,0,2,1,20,15")
        with self.assertRaises(ValueError):
            studio_review.growth(csv)

    def test_no_measurements_from_notes(self):
        (self.root/"references").mkdir()
        (self.root/"references/index.md").write_bytes((aura.ROOT/"references/index.md").read_bytes())
        ref = studio_review.references(self.root)
        self.assertEqual((len(ref["items"]),ref["measured"]),(16,0))

    def test_chapter_guard(self):
        with self.assertRaises(ValueError):
            studio_review.chapters([],self.root/"output.mp4")
