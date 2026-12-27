import unittest
from unittest.mock import patch
from pathlib import Path
import tempfile
import json

import asset_design as design
import asset_factory as factory


class Designer(unittest.TestCase):
    def setUp(self):
        self.part=dict(form="lathe",profile=[[.7,0],[1,.5],[.4,1]],
                       material="glaze",at=[0,0,0],size=[1,1,2])

    def test_surfaces(self):
        for name in design.MATERIALS:
            self.assertTrue(factory.validate_model([dict(self.part,material=name)]))
        for change in [dict(material="download"),dict(flutes=-1),dict(bevel=5),
                       dict(profile=[[1,0]]*4),dict(profile=[[1,0],[1,.5],[float("nan"),1]]),
                       dict(form="box"),dict(path="C:/temp")]:
            with self.assertRaises(ValueError):
                factory.validate_model([dict(self.part,**change)])

    def test_library(self):
        for line,label in [("a film camera","camera"),("फूलदान","vase"),("a copper flask","flask")]:
            plan=factory.plan(line)
            self.assertEqual(plan["label"],label)
            self.assertTrue(all(p["material"] in design.MATERIALS for p in plan["model"]))

    def test_local_handoff(self):
        with tempfile.TemporaryDirectory() as tmp,patch("asset_design.local") as local:
            root=Path(tmp).resolve()
            src=root/"input.txt"
            src.write_text("film camera\ncustom spindle",encoding="utf8")
            local.return_value=dict(label="spindle",model=[self.part])
            factory.run(src,root/"output","plan","model")
            local.assert_called_once_with("custom spindle","model")
            data=json.loads((root/"output/designed.json").read_text())
            self.assertEqual(data[1]["scene"]["model"],[self.part])

    def test_invalid_geometry_blocked(self):
        with tempfile.TemporaryDirectory() as tmp,patch("asset_design.local") as local:
            root=Path(tmp).resolve()
            path=root/"script.txt"
            path.write_text("unseen subject",encoding="utf8")
            local.return_value=dict(model=[dict(self.part,code="unexpected")])
            with self.assertRaisesRegex(ValueError,"Resolve"):
                factory.run(path,root/"out","movie","model")
            self.assertTrue((root/"out/design-request.json").exists())
            self.assertFalse((root/"out/sets.json").exists())

    def test_turning(self):
        model=design.turned(dict(material="walnut",sections=["foot","neck","collar","ball"]))["model"]
        profile=factory.validate_model(model)[0]["profile"]
        self.assertEqual(profile[0][1],0)
        self.assertEqual(profile[-1][1],1)
        self.assertEqual(sorted(z for r,z in profile),[z for r,z in profile])

    def test_geometry_checks(self):
        for p in [self.part,dict(self.part,at=[0,0,5])]:
            with self.assertRaises(ValueError):
                design.check_assembly([self.part,p])
        for n in (1,3,4):
            obj=design.supported(dict(legs=str(n),shape="wide",surface="walnut",support="steel",top="round"))
            self.assertEqual(len(obj["model"]),2+3*n)
            design.check_assembly(factory.validate_model(obj["model"]))

    def test_reject_remote(self):
        for name in ["http://remote","cloud:test","example-cloud"]:
            with self.assertRaises(ValueError):
                design.local("subject",name)
