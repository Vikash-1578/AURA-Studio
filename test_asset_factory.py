from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import asset_factory as factory
import aura
import creative
import orchestrator


class Factory(unittest.TestCase):
    def test_language(self):
        a=factory.plan("raat mein samundar ke paas lighthouse")
        self.assertEqual((a["objects"],a["light"],a["place"]),(["lighthouse"],"night","coast"))
        self.assertEqual(factory.plan("बर्फ में तंबू।")["objects"],["tent"])
        self.assertEqual(factory.plan("रॉकेट की उड़ान")["motion"],"rise")
        self.assertEqual(factory.plan("warehouse with truck and parcel")["objects"],["warehouse","truck","parcel"])
        for text in ("I can do this", "intentional", "only a glacier"):
            with self.assertRaisesRegex(ValueError,"Missing relevant"):
                factory.plan(text)

    def test_continuity(self):
        first=factory.plan("tent in forest at night")
        later=factory.plan("tent",previous=first)
        self.assertEqual((later["place"],later["light"],later["camera"]),("forest","night","push"))

    def test_no_execution(self):
        p=dict(form="box",at=[0,0,0],size=[1,1,1],color="dd0000")
        for bad in [dict(p,script="x"),dict(p,size=[0,1,2]),dict(p,color=None),
                    dict(p,rotation=[0,float("nan"),0]),dict(p,form="python")]:
            for key in ("model","dressing"):
                with self.assertRaises(ValueError):
                    factory.plan("tent",{key:[bad]})

    def test_new_model(self):
        example=aura.read(aura.ROOT/"examples/observatory.json")[0]
        r=factory.plan(example["text"])
        self.assertEqual((r["objects"],len(r["model"]),r["place"]),([],6,"forest"))
        self.assertEqual(len(r["dressing"]),3)

    def test_unresolved_does_not_render(self):
        with tempfile.TemporaryDirectory() as tmp, patch("asset_factory.subprocess.run") as run:
            root=Path(tmp).resolve()
            f=root/"lines.txt"
            f.write_text("tent\nlevitating piano",encoding="utf8")
            with self.assertRaisesRegex(ValueError,"Resolve"):
                factory.run(f,root/"study","movie")
            self.assertEqual(aura.read(root/"study/plan.json")["missing"][0]["line"],2)
            run.assert_not_called()

    def test_auto_direction(self):
        board=dict(channel="veriova",shots=[dict(id="S01",text="The lighthouse")])
        creative.direct(board,[{}])
        self.assertEqual(board["shots"][0]["plate"]["recipe"]["objects"],["lighthouse"])
        with self.assertRaisesRegex(ValueError,"Choose one"):
            creative.direct(board,[dict(visual="clock",scene={})])

    def test_checked_script_to_storyboard(self):
        src=aura.ROOT/"examples/desk"
        with tempfile.TemporaryDirectory() as tmp, patch.object(aura,"PROJECTS",Path(tmp).resolve()):
            root=Path(tmp).resolve()
            spec=root/"example.json"
            data=aura.read(src/"shop.json")
            for name in data["snapshots"].values():
                (root/name).write_bytes((src/name).read_bytes())
            first=data["claims"][0]
            first.pop("visual")
            first["scene"]=dict(objects=["warehouse","truck"])
            aura.save(spec,data)
            aura.create(SimpleNamespace(id="settest",**data))
            result=orchestrator.run("settest",spec,"storyboard",src/"shop-review.json")
            board=aura.read(Path(result["artifacts"]["storyboard"])/"board.json")
            self.assertEqual(board["shots"][0]["plate"]["recipe"]["objects"],["warehouse","truck"])
            self.assertNotEqual(board["shots"][1]["visual"],"factory")
