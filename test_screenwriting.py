"""Script, editorial and sound contract tests using disposable source excerpts."""
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
import tempfile
import unittest

import aura
import creative
import director
import evidence_review
import orchestrator
import screenwriting as sw
import script_desk


class Writing(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        work = patch.object(aura, "PROJECTS", self.root)
        work.start()
        self.addCleanup(work.stop)
        self.data = aura.read(aura.ROOT/"examples/mercury-film.json")
        self.data["snapshots"] = {"nasa":"a.txt","esa":"b.txt"}
        for i,name in enumerate(self.data["snapshots"].values()):
            passages = [c["citations"][i]["support"] for c in self.data["claims"]]
            (self.root/name).write_text(". ".join(passages), encoding="utf8")

    def prepare(self):
        spec = self.root/"brief.json"
        aura.save(spec,self.data)
        aura.create(SimpleNamespace(id="film", independent=True, **self.data))
        run = orchestrator.run("film",spec,"research")
        self.ledger = aura.read(Path(run["artifacts"]["research"])/"ledger.json")
        self.review = aura.read(Path(run["artifacts"]["research"])/"review-template.json")
        self.review["reviewer"]="test-review"
        for r in self.review["claims"].values():
            r.update(verdict="supported",reason="Fixture for offline tests",countercheck="Regression fixture for the alternative value")
            for item in r["sources"].values():
                item.update(stance="supports",reason="Checked example fixture")
        aura.save(self.root/"review.json",self.review)
        return spec

    def test_cards_to_board_and_voice(self):
        run = orchestrator.run("film",self.prepare(),"storyboard",self.root/"review.json")
        out = Path(run["artifacts"]["script"])
        board = aura.read(Path(run["artifacts"]["storyboard"])/"board.json")
        voice = aura.read(Path(run["artifacts"]["storyboard"])/"voice.json")
        cards = aura.read(out/"script.json")
        self.assertEqual(len(cards),5)
        for card,shot,cue in zip(cards,board["shots"],voice,strict=True):
            self.assertEqual(card["sound"],shot["sound_cue"])
            self.assertEqual(card["picture"]["camera"],shot["camera"])
            self.assertEqual(card["performance"]["spoken"],cue["text"])
            self.assertEqual(card["performance"]["pause_ms"],cue["pause_ms"])
            self.assertTrue(card["claim_ids"] and card["citations"] and card["picture"]["action"])
        self.assertIn("अट्ठासी",voice[1]["text"])
        self.assertEqual(voice[2]["delivery"],"suspense")
        self.assertEqual(len(aura.read(out/"writing-review.json")["asset_requests"]),5)
        self.assertEqual((out/"script.md").read_text(encoding="utf8").count("**Sound**"),5)
        with self.assertRaisesRegex(ValueError,"approved visuals"):
            orchestrator.finish("assets",self.data,{"storyboard":out},self.root)

    def test_auto_without_dialogue(self):
        self.data.pop("screenplay")
        run = orchestrator.run("film",self.prepare(),"script",self.root/"review.json")
        out = Path(run["artifacts"]["script"])
        report = aura.read(out/"writing-review.json")
        self.assertEqual(report["roles"],["hook","setup","turn","reveal","payoff"])
        self.assertEqual(len(report["hook_options"]),2)
        self.assertTrue(all(b["picture"]["visual"]=="pending" for b in aura.read(out/"script.json")))

    def test_business_question_preserves_answer(self):
        self.data.pop("screenplay")
        self.data["channel"]="biz-blitz"
        self.data["claims"][0]["fact"]="दुकान में डिलीवरी के लिए लगभग 12 दिन लगते हैं"
        self.data["claims"][1]["fact"]="दुकान का मुनाफ़ा 5 प्रतिशत रहा"
        result = sw.draft(self.data)
        self.assertIn("कितने दिन",result[0]["text"])
        self.assertIn("12 दिन",result[1]["text"])
        self.assertIn("5 प्रतिशत",result[2]["text"])
        self.assertIn("currency",result[2]["action"])

    def test_no_false_comparison(self):
        self.data["claims"][1]["fact"]="शुक्र पर एक सौर दिन 176 दिन का है"
        self.assertNotIn("payoff",[b["role"] for b in sw.draft(self.data)])

    def test_edited_lines_need_review(self):
        self.prepare()
        self.ledger["screenplay"][1]["text"]="कुछ और कहा।"
        with self.assertRaisesRegex(ValueError,"Unresolved"):
            script_desk.write(self.ledger,self.review)

    def test_edited_pronunciation_needs_review(self):
        self.prepare()
        self.ledger["pronunciations"]["88"]="नब्बे"
        with self.assertRaisesRegex(ValueError,"Unresolved"):
            script_desk.write(self.ledger,self.review)

    def test_no_custom_cut_without_review(self):
        self.data.pop("researcher")
        with self.assertRaisesRegex(ValueError,"independent review"):
            script_desk.collect(self.data,self.root,False,self.root)

    def test_missing_or_invented_claim(self):
        for ids in ([],["imaginary"],["year","year"]):
            self.data["screenplay"][0]["claims"]=ids
            with self.assertRaisesRegex(ValueError,"claim IDs"):
                sw.author(self.data)

    def test_quantity_guard(self):
        self.assertEqual(list(evidence_review.quantities("१७६ दिन।")),[("176","day")])
        for text in ("बुध पर 88 घंटे।","वहाँ 89 दिन।"):
            self.data["screenplay"][1]["text"]=text
            with self.assertRaisesRegex(ValueError,"changed unit"):
                sw.author(self.data)

    def test_repeated_sentence(self):
        self.data["screenplay"][2]["text"]=self.data["screenplay"][0]["text"]
        with self.assertRaisesRegex(ValueError,"repeated"):
            sw.author(self.data)

    def test_camera_and_framing(self):
        for name,value in (("camera","spin"),("framing"," ")):
            self.data["screenplay"][1][name]=value
            with self.assertRaisesRegex(ValueError,"camera"):
                sw.author(self.data)
            self.data["screenplay"][1].pop(name)

    def test_sound_limits(self):
        for raw in (dict(kind="missing"),dict(kind="paper",db=2),dict(kind="fan",duration=0),
                    dict(kind="sweep",pan=-2),dict(kind="impact",anchor="unknown")):
            with self.assertRaises(ValueError):
                sw.cue(raw)

    def test_actual_timing_replaces_estimates(self):
        shots = [dict(id="A",sound_cue=dict(kind="impact",anchor="speech",duration=.5)),
                 dict(id="B",sound_cue=dict(kind="none")),
                 dict(id="C",sound_cue=dict(kind="riser",anchor="tail",duration=.75))]
        board = dict(fps=30,shots=[dict(start_frame=i*90,end_frame=(i+1)*90,voice_start=3*i+.3) for i in range(3)])
        score = dict(seconds=9,effects=[["old"]],quiet=[[3,1]])
        sw.score(dict(shots=shots),board,score)
        self.assertEqual([e[1] for e in score["effects"]],[.3,8.25])
        self.assertEqual([e[0] for e in score["effects"]],["impact","riser"])
        self.assertFalse(score["quiet"])

    def test_old_board_preserves_score(self):
        score = dict(effects=[["old"]])
        sw.score(dict(shots=[{}]),{},score)
        self.assertEqual(score["effects"],[["old"]])

    def test_camera_reaches_timeline(self):
        lines = ["पहला सवाल?", "जवाब।"]
        board,_,_ = director.plan("veriova",lines)
        board["shots"][0]["camera"]="hold"
        board["shots"][1]["camera"]="pull"
        spec = creative.timeline(board,board,[{"kind":"motif"}]*2)
        self.assertEqual(spec["scenes"][0]["camera"],{})
        self.assertGreater(spec["scenes"][1]["camera"]["zoom"][0][1],1)
