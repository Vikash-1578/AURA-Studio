import unittest
import test_aura


class Workflow(unittest.TestCase):
    cli = test_aura.Studio.cli

    def setUp(self):
        test_aura.Studio.setUp(self)
        self.cli("new", "film", "veriova", "Train")
        self.p = self.path / "projects/film.aura"
        self.rev = 0

    def act(self, name, action="finish", *options):
        if action == "finish":
            file = self.p / (name + ".txt")
            file.write_text("fixture for " + name)
            options = ("--evidence", file.name)
        result = self.cli("task", "film", name, action, "--rev", str(self.rev), *options)
        self.rev += 1
        self.assertEqual(result["revision"], self.rev)
        return result

    def test_full_flow(self):
        self.assertEqual(self.cli("plan", "film")["ready"], ["research"])
        for name in "research factcheck script storyboard voice assets scenes mix edit qa".split():
            result = self.act(name)
        self.assertEqual(result["status"], "review")
        plan = self.cli("plan", "film")
        self.assertFalse(plan["publish"])
        self.assertEqual(plan["budget_inr"], 0)
        self.assertEqual(self.cli("resume", "film")["current"], result)

    def test_parallel_and_reopen(self):
        self.act("research")
        self.act("factcheck")
        self.assertEqual(self.act("script")["ready"], ["storyboard"])
        self.act("storyboard")
        self.act("voice")
        self.act("assets")
        (self.p / "storyboard.txt").write_text("revision")
        self.assertEqual(self.cli("list")[0]["issues"], ["storyboard"])
        self.assertEqual(self.cli("resume", "film")["current"]["status"], "blocked")
        self.act("storyboard", "reopen", "--reason", "New shot")
        result = self.act("storyboard")
        self.assertEqual(result["ready"], ["voice", "assets"])
        self.assertEqual(self.cli("plan", "film")["tasks"]["voice"]["status"], "ready")

    def test_block_and_conflict(self):
        self.assertEqual(self.act("research", "block", "--reason", "No source")["status"], "blocked")
        self.cli("task", "film", "research", "unblock", "--rev", "0", "--reason", "Found", fail=True)
        self.assertEqual(self.act("research", "unblock", "--reason", "Found")["ready"], ["research"])
        self.act("research")
        (self.p / "research.txt").unlink()
        self.assertEqual(self.cli("plan", "film")["issues"], ["research"])

    def test_reject_bad_evidence_and_skips(self):
        (self.p / "empty").touch()
        (self.p / "ok").write_text("test")
        for name in ("empty", "missing", "../film.aura/ok", "project.json", str(self.p / "ok")):
            self.cli("task", "film", "research", "finish", "--rev", "0", "--evidence", name, fail=True)
        self.cli("task", "film", "qa", "finish", "--rev", "0", "--evidence", "ok", fail=True)
        self.assertEqual(self.cli("plan", "film")["revision"], 0)
