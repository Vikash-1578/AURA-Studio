import test_aura
import unittest


class Memory(unittest.TestCase):
    cli = test_aura.Studio.cli

    def setUp(self):
        test_aura.Studio.setUp(self)
        self.cli("new", "film", "veriova", "Train")

    def put(self, scope, rev=0, key="tone", note="Slow reveal", fail=False):
        edit = ["--retire"] if note is None else ["--note", note]
        return self.cli("remember", "film", scope, key, "--rev", str(rev),
                        "--source", "review", *edit, fail=fail)

    def test_scope_boundaries(self):
        self.cli("new", "two", "veriova", "Two")
        self.cli("new", "three", "biz-blitz", "Three")
        shared = {"core", "experience", "personal"}
        for scope in shared | {"project", "channel"}:
            self.put(scope)
        for key, expected in [("film", shared | {"project", "channel"}),
                              ("two", shared | {"channel"}), ("three", shared)]:
            result = self.cli("resume", key)
            self.assertEqual({s for s, m in result["memory"].items() if m["entries"]}, expected)
            self.assertEqual(result["current"]["revision"], 0)

    def test_update_and_retire(self):
        self.put("project")
        self.put("project", fail=True)
        self.put("project", 1, note="Updated")
        result = self.cli("resume", "film")["memory"]["project"]
        self.assertEqual([e["note"] for e in result["entries"]], ["Updated"])
        self.put("project", 2, note=None)
        self.assertEqual(self.cli("resume", "film")["memory"]["project"],
                         {"revision": 3, "matches": 0, "entries": []})

    def test_filter_and_limit(self):
        for i in range(6):
            self.put("experience", i, f"fix-{i}", f"Lighting sample {i}")
        result = self.cli("resume", "film")["memory"]["experience"]
        self.assertEqual((result["matches"], len(result["entries"])), (6, 5))
        filtered = self.cli("resume", "film", "--query", "LIGHTING fix-0")["memory"]["experience"]
        self.assertEqual(filtered["entries"][0]["key"], "fix-0")

    def test_invalid_and_damaged_records(self):
        self.put("core", key="../bad", fail=True)
        self.put("core", note=" ", fail=True)
        self.put("core", note="a" * 601, fail=True)
        self.put("core")
        file = self.path / ".aura-local/core/00000001.json"
        file.write_text("{}")
        self.cli("resume", "film", fail=True)
        self.put("core", 1, fail=True)
