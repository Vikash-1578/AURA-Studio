import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import aura


class Registry(unittest.TestCase):
    def test_cli(self):
        data = subprocess.check_output([sys.executable, str(aura.ROOT / "aura.py"),
                                        "skills", "RESUME project"])
        row = next(x for x in json.loads(data) if x["id"] == "project-handoff")
        self.assertEqual(row["guide"], "skills/project-handoff/SKILL.md")
        self.assertTrue((aura.ROOT / row["guide"]).is_file())

    def test_no_match(self):
        self.assertEqual(aura.skills("unavailable-test-skill-999"), [])

    def test_invalid_package(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(aura, "ROOT", Path(tmp).resolve()):
            folder = aura.ROOT / "skills" / "sample"
            folder.mkdir(parents=True)
            meta = folder / "skill.json"
            meta.write_text('{"id":"sample","description":"Example"}')
            with self.assertRaisesRegex(ValueError, "Missing"):
                aura.skills("")
            (folder / "SKILL.md").write_text("example")
            meta.write_text('{"id":"wrong","description":"Example"}')
            with self.assertRaisesRegex(ValueError, "Invalid"):
                aura.skills("")
