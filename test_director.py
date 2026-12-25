import json
from pathlib import Path
import tempfile
import unittest
import wave

import direction
import director as d
import planner


class Director(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.src = self.root/"script.txt"
        self.out = self.root/"board"

    def test_example(self):
        lines = d.parse(d.ROOT/"examples/margin.txt")
        board, cues, score = d.plan("biz-blitz",lines)
        direction.validate(cues)
        self.assertEqual([s["subject"] for s in board["shots"]],["sale","cost","shipping","balance"])
        self.assertEqual(len(score["quiet"]),1)
        self.assertEqual([row["task"] for row in board["production"]],list(planner.STEPS))
        self.assertEqual(board["timing"],"estimated")
        for a,b in zip(board["shots"],board["shots"][1:]):
            self.assertEqual(a["end_frame"],b["start_frame"])
        self.assertAlmostEqual(score["seconds"],board["frames"]/30,places=5)

    def test_moon(self):
        lines = d.parse(d.ROOT/"examples/moon-hindi.json")
        board,_,_ = d.plan("veriova",lines)
        self.assertEqual([s["subject"] for s in board["shots"]],["moon","light","orbit"])
        self.assertEqual(board["shots"][1]["transition"],"Paper wipe")

    def test_escape_and_handoff(self):
        self.src.write_text("<script>alert(1)</script>? Next subject.")
        d.create("veriova",self.src,self.out)
        html = (self.out/"storyboard.html").read_text(encoding="utf8")
        self.assertNotIn("<script>",html)
        self.assertIn("&lt;script&gt;",html)
        self.assertEqual(html.count("<article>"),2)
        self.assertEqual(len(planner.fingerprint(self.root.resolve(),"board/plan.json")),64)
        with self.assertRaises(ValueError):
            d.create("veriova",self.src,self.out)

    def test_recorded(self):
        (self.root/"timeline.json").write_text(json.dumps({"cues":[{"text":"Why?"}]}))
        with wave.open(str(self.root/"line-01.wav"),"wb") as w:
            w.setparams((1,2,24000,0,"NONE","NONE"))
            w.writeframes(bytes(48000))
        board,_,score = d.plan("veriova",["Why?"],self.root)
        self.assertEqual(board["timing"],"recorded")
        self.assertEqual(board["frames"],8+30+18)
        self.assertGreater(score["seconds"],score["lines"][0][0]+1)
        with self.assertRaises(ValueError):
            d.plan("veriova",["Other"],self.root)

    def test_invalid(self):
        for text in (" ", "x"*301,"word\n"*31):
            self.src.write_text(text)
            with self.assertRaises(ValueError):
                d.create("veriova",self.src,self.out)
            self.assertFalse(self.out.exists())
        with self.assertRaises(ValueError):
            d.plan("veriova",["questions "*20]*12)
        with self.assertRaises(ValueError):
            d.plan("../x",["test"])

    def test_style_and_repeated_subject(self):
        v,_,_ = d.plan("veriova",["Moon","Moon"])
        b,_,_ = d.plan("biz-blitz",["Moon","Moon"])
        self.assertNotEqual(v["shots"][0]["view"],v["shots"][1]["view"])
        self.assertNotEqual(v["shots"][0]["lighting"],b["shots"][0]["lighting"])
