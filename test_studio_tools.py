import json
from pathlib import Path
from types import SimpleNamespace
import struct
import tempfile
import unittest
from unittest.mock import patch

import studio_tools as t


class Tools(unittest.TestCase):
    def test_registry(self):
        entries=t.catalog()
        self.assertEqual(len({e["id"] for e in entries}),26)
        self.assertEqual(sum(bool(e["reel"]) for e in entries),25)
        for e in entries:
            self.assertTrue(e["url"].startswith("https://"))
            if e.get("revision"):
                self.assertRegex(e["revision"],r"^[a-f0-9]{40}$")

    def test_offline(self):
        with patch.object(t,"build_opener") as net:
            with self.assertRaises(ValueError):
                t.run(SimpleNamespace(action="search",online=False))
            net.assert_not_called()

    def test_asset_review(self):
        with patch.object(t,"build_opener") as op:
            body=op.return_value.open.return_value.__enter__.return_value
            body.read.return_value=b'{"results":[{"license":"by-nc"},{"license":"cc0"}]}'
            result=t.search("openverse","wind")
            self.assertTrue(result["review_required"])
            self.assertEqual(len(result["results"]),1)

    def test_no_overwrite(self):
        with tempfile.TemporaryDirectory() as temp:
            f=Path(temp)/"film.mp4"
            f.write_bytes(b"original")
            with self.assertRaises(ValueError):
                t.run(SimpleNamespace(action="motion",output=f))
            self.assertEqual(f.read_bytes(),b"original")

    def test_external_buffer(self):
        with tempfile.TemporaryDirectory() as temp:
            f=Path(temp)/"asset.glb"
            data=b'{"buffers":[{"uri":"external.bin"}]}'
            f.write_bytes(struct.pack("<4sIII4s",b"glTF",2,len(data)+20,len(data),b"JSON")+data)
            with self.assertRaisesRegex(ValueError,"embedded"):
                t.run(SimpleNamespace(action="model",source=f))

    @unittest.skipUnless((t.CACHE/"rigby2d/bin/rigby.js").exists() and
                         (t.HERE/"node_modules/three").exists(),"Run toolbridge/setup.py motion")
    def test_actual_rig_and_simulation(self):
        result=t.run(SimpleNamespace(action="rig",source=t.HERE/"wave.json"))
        self.assertEqual(result["project"]["counts"]["bones"],3)
        frames=json.loads(t.call(["node",t.HERE/"motion.mjs"]))
        self.assertEqual(len(frames),90)
        self.assertNotEqual(frames[0]["tip"],frames[15]["tip"])
        self.assertGreater(frames[0]["ball"][1]-frames[15]["ball"][1],.4)
