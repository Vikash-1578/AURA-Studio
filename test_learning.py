from pathlib import Path
import shutil
import tempfile
import unittest

import learning


class Learning(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.inbox = self.root / "inbox"
        self.inbox.mkdir()
        (self.root / "references").mkdir()
        shutil.copy(Path(__file__).parent / "references/index.md", self.root / "references")

    def test_owner_set(self):
        result = learning.search(self.root, limit=50)
        self.assertEqual(result["indexed"], 16)
        self.assertEqual(len({r["practice"] for r in result["cards"]}), 16)
        self.assertTrue(all(c["status"] == "unverified" for c in result["cards"]))
        for name, number in (("veriova", 2), ("biz-blitz", 1), ("shared", 13)):
            self.assertEqual(learning.search(self.root, channel=name)["matches"], number)

    def test_dedupe_and_provenance(self):
        (self.inbox / "links.txt").write_text(
            "https://instagram.com/reels/DgSInDYhTgc/?utm_source=test\n")
        result = learning.search(self.root, "Surat DIAMOND")
        self.assertEqual(result["indexed"], 16)
        self.assertIn("inbox/links.txt:1", result["cards"][0]["sources"])

    def test_refresh_private_notes(self):
        path = self.inbox / "note.md"
        path.write_text("Test fixture\nTest  fixture", encoding="utf-8")
        self.assertEqual(learning.search(self.root, "fixture")["matches"], 1)
        self.assertEqual(learning.search(self.root, "fixture", include_inbox=False)["matches"], 0)
        path.unlink()
        self.assertEqual(learning.search(self.root, "fixture")["matches"], 0)

    def test_invalid_sources(self):
        (self.inbox / "links.txt").write_text("file:///test\nhttps://user:secret@example.org")
        (self.inbox / "binary.txt").write_bytes(b"abc\x00")
        (self.inbox / "big.md").write_bytes(b"x" * (learning.LIMIT + 1))
        result = learning.search(self.root)
        self.assertEqual(len(result["warnings"]), 4)
        self.assertNotIn("secret", str(result))

    def test_missing_index(self):
        (self.root / "references/index.md").unlink()
        result = learning.search(self.root)
        self.assertEqual(result["indexed"], 0)
        self.assertTrue(result["warnings"])

    def test_bounds(self):
        self.assertEqual(len(learning.search(self.root, limit=2)["cards"]), 2)
        with self.assertRaises(ValueError):
            learning.search(self.root, limit=0)
