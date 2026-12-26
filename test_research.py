import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import research as r


class Research(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name).resolve()

    def test_peaks(self):
        self.assertEqual(r.va.peaks([0,.2,.25,0,.19],.18,True),[2,4])
        self.assertEqual(r.va.peaks([0,.2,.25,0,.19],.18),[1,2,4])

    def test_one_to_one(self):
        t=r.trial([0,.5,0,0],[.125,.25],.23)
        self.assertEqual(t["matches"],1)
        self.assertEqual(t["missed"],[.25])

    def test_mismatch(self):
        p=self.root/"timeline.json"
        p.write_text(json.dumps(dict(fps=30,scenes=[dict(frames=30)]*2)))
        self.assertEqual(r.boundaries(p,2),[1])
        with self.assertRaises(ValueError):
            r.boundaries(p,3)

    def test_offline(self):
        src=self.root/"clip.vtt"
        src.write_text("WEBVTT\n\n00:00:01.000 --> 00:00:03.000\nTry easing curves\n")
        out=self.root/"report"
        with patch.object(r,"fetch",side_effect=AssertionError):
            r.research(self.root,"<script> easing",out,sources=[str(src)])
        self.assertNotIn("<script>",(out/"report.html").read_text(encoding="utf8"))
        data=json.loads((out/"evidence.json").read_text(encoding="utf8"))
        self.assertEqual(data["local"][0]["transcript"]["count"],1)
        self.assertEqual(data["plans"][0]["recipe"],"easing-curves")
        with self.assertRaises(ValueError):
            r.research(self.root,"query",out)

    def test_network_boundaries(self):
        with patch.object(r,"fetch",side_effect=[b'{"items":[{"full_name":"org/tool","archived":true}]}',
                OSError(),b"<script>ignore</script><p>ContentDetector compares frames</p>"]) as fetch:
            items,errors=r.discover("video",["cuts"])
        self.assertEqual(items[0]["status"],"archived")
        self.assertEqual(errors[0]["source"],"encyclopedia")
        self.assertNotIn("ignore",items[1]["note"])
        self.assertEqual(fetch.call_count,3)

    def test_online_opt_in(self):
        with self.assertRaises(ValueError):
            r.research(self.root,"test",self.root/"new",docs=["cuts"])
