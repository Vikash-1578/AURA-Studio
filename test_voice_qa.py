import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch, Mock
from types import SimpleNamespace

import voice_qa as qa


class Alignment(unittest.TestCase):
    def test_cut_requires_matching_prefix_and_gap(self):
        text = "one two three four"
        tokens = [dict(word=w,start=i,end=i+.9) for i,w in
                  enumerate((text+" five six seven").split())]
        check = dict(retry=True,tokens=tokens)
        self.assertIsNone(qa.tail_cut(text,check,[(3.8,3.9)]))
        self.assertEqual(qa.tail_cut(text,check,[(3.7,4.3)]),4)
        tokens[3]["word"] = "wrong"
        self.assertIsNone(qa.tail_cut(text,check,[(3.7,4.3)]))

    def test_differences(self):
        self.assertFalse(qa.compare("चाँद का आकार?", "चाँद का आकार।")["changes"])
        self.assertFalse(qa.compare("सूरज की रोशनी में","सूरज की रोषनी में")["retry"])
        self.assertTrue(qa.compare("one two three four","one two")["retry"])
        self.assertEqual(qa.compare("one two three","one three")["changes"][0]["kind"],"missing")
        self.assertTrue(qa.compare("हाँ","")["retry"])
        with self.assertRaises(ValueError):
            qa.compare("!!!","word")

    def test_suffix(self):
        diff = qa.compare("आज रात","आज रात आज फिर कुछ")
        self.assertEqual(diff["changes"][0]["kind"],"extra")
        self.assertTrue(diff["retry"])


try:
    import numpy as np
except ImportError:
    np = None


@unittest.skipUnless(np is not None,"NumPy required")
class Takes(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.out = self.home/"out"
        self.out.mkdir()
        self.samples = np.random.default_rng(42).normal(size=24000)
        self.raw = self.out/"line-01.wav"
        qa.voice.export(self.samples,24000,self.home/self.raw.name)

    def test_internal_pause(self):
        path = self.home/"pause.wav"
        silence = np.zeros(24000)
        qa.voice.export(np.concatenate([silence,self.samples,silence,self.samples,silence]),24000,path)
        self.assertEqual(qa.acoustic(path)["pauses"],[{"start_s":2,"seconds":1}])

    def selector(self, texts):
        asr = Mock()
        asr.transcribe.side_effect = [([SimpleNamespace(words=[
            SimpleNamespace(word=w,start=0,end=.5) for w in t.split()])],None) for t in texts]
        return qa.Selector(self.home,"kokoro",2,asr)

    def test_retry_and_stop(self):
        s = self.selector(["one two three extra extra", "one two three"])
        with patch.object(qa.voice,"load_model"), patch.object(qa.voice,"synth",return_value=(-self.samples,24000)) as synth:
            s.pick(1,{"text":"one two three"},None,self.raw)
        synth.assert_called_once()
        self.assertEqual(s.save(self.out)["matched"],1)
        self.assertEqual(s.rows[0]["selected"],1)
        self.assertNotEqual(self.raw.read_bytes(),(self.home/self.raw.name).read_bytes())
        self.assertEqual(json.loads((self.out/"quality.json").read_text())["lines"],s.rows)

    def test_exhaustion(self):
        s = self.selector(["one two x y","bad",""])
        with patch.object(qa.voice,"load_model"), patch.object(qa.voice,"synth",return_value=(-self.samples,24000)) as synth:
            s.pick(1,{"text":"one two"},None,self.raw)
        self.assertEqual(synth.call_count,2)
        self.assertEqual(s.save(self.out)["unresolved"],1)
        self.assertEqual(self.raw.read_bytes(),(self.home/self.raw.name).read_bytes())

    def test_pitch_flag_without_retry(self):
        s = self.selector(["hello"])
        s.anchor = 100
        with patch.object(qa,"acoustic",return_value=dict(rate=24000,pitch_hz=210,pauses=[])):
            s.pick(1,{"text":"hello"},None,self.raw)
        self.assertEqual(s.rows[0]["status"],"review")
