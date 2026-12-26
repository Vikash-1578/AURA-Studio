import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from PIL import Image
import aura
import creative
import director
import documentary as doc
import doc_art
import production


class DocumentaryTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.brief = aura.read(aura.ROOT/"examples/footprint.json")

    def test_sources_and_manual_selection(self):
        beats = self.brief["beats"]
        board,_,_ = director.plan("veriova",[b["text"] for b in beats])
        creative.direct(board,beats)
        self.assertEqual(list(doc.SHOTS),[s["visual"] for s in board["shots"]])
        for shot in board["shots"]:
            self.assertIn(shot["source"],self.brief["sources"])
            self.assertEqual(shot["medium"],"documentary")
            self.assertEqual(shot["camera"],"hold")
        self.assertEqual(aura.skills("documentary")[0]["id"],"documentary")

    def test_orthographic_projection(self):
        self.assertEqual(doc_art.pin(100,30,40,0,0),(30,40))
        self.assertEqual(doc_art.pin(100,30,40,0,90),(130,40))
        x,y = doc_art.pin(1000,0,0)
        self.assertAlmostEqual(x,398.3,delta=.4)
        self.assertAlmostEqual(y,-11.76,delta=.02)
        for i in range(101):
            t = i/100
            x,y = doc_art.pin(306+454*t,360-225*t,632+16*t)
            self.assertTrue(40<x<680 and 40<y<1100)

    def test_changed_source_stops_before_render(self):
        (self.root/"apollo-print.jpg").write_bytes(b"wrong source")
        with patch.object(doc.subprocess,"run") as execute:
            with self.assertRaisesRegex(ValueError,"changed"):
                doc.prepare(self.root,self.root,[dict(kind="documentary",preset="archive-desk")])
            execute.assert_not_called()

    def test_no_substitution_for_missing_frames(self):
        with self.assertRaisesRegex(ValueError,"Missing"):
            doc_art.frame("lunar-soil",.4,self.root)

    def test_timing_and_score(self):
        lines = ["Opening","Map","Desk","Soil","Archive"]
        board,_,score = director.plan("veriova",lines)
        layers = [creative.layer(k,"veriova") for k in doc.SHOTS]
        doc.score_shots(board,layers,score)
        self.assertEqual(len(score["effects"]),6)
        self.assertEqual([v[0] for v in score["effects"][:5]],["impact","sweep","paper","impact","paper"])
        for shot,cue in zip(board["shots"],score["effects"]):
            self.assertAlmostEqual(cue[1],shot["start_frame"]/30,places=4)
            self.assertLess(cue[1]+cue[2],shot["end_frame"]/30)

    def test_stills_and_cgi_endpoints(self):
        Image.new("RGB",(256,128),"gray").save(self.root/"luna-map.jpg")
        Image.new("RGB",(600,600),"gray").save(self.root/"apollo-print.jpg")
        for key in ("archive-desk","lunar-soil"):
            (self.root/key).mkdir()
            for n in (1,2,71,72):
                Image.new("RGB",(54,96),(n*3,90,10)).save(self.root/key/f"shot-{n:03}.png")
        for key in doc.SHOTS:
            for t in (0,1):
                im = doc_art.frame(key,t,self.root)
                self.assertEqual(im.size,(720,1280))
                self.assertEqual(im.mode,"RGBA")

    def test_unknown_shot_rejected(self):
        bad = self.root/"bad.json"
        bad.write_text(json.dumps(dict(schema=1,fps=30,scenes=[
            dict(id="x",frames=24,layers=[dict(kind="documentary",preset="../escape")])])))
        with self.assertRaises(ValueError):
            production.load(bad)
