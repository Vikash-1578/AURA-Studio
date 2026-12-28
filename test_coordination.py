"""Exercise real project checkpoints, portable CLI and the production worker."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import aura
import orchestrator
import test_aura


class Coordination(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        projects = patch.object(aura, "PROJECTS", Path(tmp.name).resolve())
        projects.start()
        self.addCleanup(projects.stop)
        self.spec = aura.ROOT / "examples/eclipse.json"
        aura.create(SimpleNamespace(id="film", **aura.read(self.spec)))
        self.root = aura.project("film")

    def plan(self):
        return aura.dispatch(SimpleNamespace(op="plan", id="film"))

    def act(self, task="next", action="claim", agent="one", ticket=None, **extra):
        args = dict(op="task", id="film", task=task, action=action, agent=agent,
                    ticket=ticket, rev=self.plan()["revision"], evidence="", reason="", target="")
        return aura.dispatch(SimpleNamespace(**(args | extra)))

    def test_transfer_and_invalid_writes(self):
        result = self.act()
        self.assertEqual(result["assignment"]["task"], "research")
        self.assertEqual(result["assignment"]["downstream"], ["factcheck"])
        self.assertEqual((result["budget_inr"], result["publish"]), (0, False))
        self.assertEqual(result["status"], "active")
        with self.assertRaises(ValueError):
            self.act("research", agent="other")
        with self.assertRaises(ValueError):
            self.act("script")
        with self.assertRaises(ValueError):
            self.act("research", "release", "other", 1, reason="No")
        self.act("research", "handoff", ticket=1, target="two", reason="Read draft")
        with self.assertRaises(ValueError):
            self.act("research", "finish", "two", 1, evidence="draft.md")
        with self.assertRaises(ValueError):
            self.act("research", "finish", "two", 2, evidence="../outside")
        self.assertEqual(self.plan()["revision"], 2)
        self.assertEqual(self.plan()["tasks"]["research"]["note"], "Read draft")

    def test_crash_recovery_and_release(self):
        self.act()
        with self.assertRaises(ValueError):
            self.act("research", "recover", "other", 1)
        self.act("research", "recover", "other", 1, reason="Stopped worker")
        with self.assertRaises(ValueError):
            orchestrator.run("film", self.spec, "research", agent="one", ticket=1)
        self.act("research", "release", "other", 2, reason="Parked")
        self.assertEqual(self.plan()["ready"], ["research"])
        self.assertFalse(self.plan()["publish"])

    def test_worker_and_separate_reviewer(self):
        self.act()
        with self.assertRaises(ValueError):
            orchestrator.run("film", self.spec)
        result = orchestrator.run("film", self.spec, "research", agent="one", ticket=1)
        self.assertEqual(result["executed"], ["research"])
        with self.assertRaises(ValueError):
            self.act(agent="ONE")
        check = self.act(agent="two")["assignment"]
        self.assertTrue((self.root/check["inputs"]["research"]).is_file())
        self.act("factcheck", "block", "two", 3, reason="Source missing")
        self.assertEqual(self.plan()["issues"], ["factcheck"])

    def test_parallel_siblings_and_reopen(self):
        orchestrator.run("film", self.spec, "storyboard")
        voice = self.act()["assignment"]
        assets = self.act(agent="two")["assignment"]
        self.assertEqual(self.plan()["active"], {"voice":"one", "assets":"two"})
        result = orchestrator.run("film", self.spec, "assets", agent="two", ticket=assets["ticket"])
        self.assertEqual(result["executed"], ["assets"])
        self.assertEqual(self.plan()["tasks"]["scenes"]["status"], "waiting")
        self.act("storyboard", "reopen", "", reason="New cut")
        self.assertFalse(self.plan()["active"])
        with self.assertRaises(ValueError):
            self.act("voice", "release", ticket=voice["ticket"], reason="Late")

    def test_handoff_during_work_fences_old_result(self):
        self.act()
        execute = orchestrator.execute
        def interrupt(*args):
            execute(*args)
            self.act("research", "handoff", ticket=1, target="two", reason="Retry")
        with patch.object(orchestrator, "execute", interrupt), self.assertRaises(ValueError):
            orchestrator.run("film", self.spec, "research", agent="one", ticket=1)
        self.assertEqual(self.plan()["active"], {"research":"two"})

    def test_parallel_progress_does_not_invalidate_ticket(self):
        orchestrator.run("film", self.spec, "storyboard")
        v = self.act()["assignment"]
        a = self.act(agent="two")["assignment"]
        execute = orchestrator.execute
        def sibling(*args):
            self.act("voice", "block", ticket=v["ticket"], reason="Waiting for takes")
            execute(*args)
        with patch.object(orchestrator, "execute", sibling):
            orchestrator.run("film", self.spec, "assets", agent="two", ticket=a["ticket"])
        self.assertEqual(self.plan()["issues"], ["voice"])
        self.assertEqual(self.plan()["tasks"]["assets"]["completed_by"], "two")

    def test_missing_input_stops_worker(self):
        orchestrator.run("film", self.spec, "research")
        claim = self.act()["assignment"]
        (self.root/claim["inputs"]["research"]).unlink()
        with self.assertRaises(ValueError):
            orchestrator.run("film", self.spec, "factcheck", agent="one", ticket=claim["ticket"])
        self.assertEqual(self.plan()["issues"], ["research"])

    def test_claim_race_across_clients(self):
        # Run both processes in their own disposable studio, sharing its checkpoint directory.
        fixture = test_aura.Studio()
        fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        fixture.cli("new", "film", "veriova", "Lake")
        clients = [subprocess.Popen([sys.executable, str(fixture.path/"aura.py"), "task", "film",
                                     "next", "claim", "--agent", name, "--rev", "0"],
                                    stdout=subprocess.PIPE, stderr=subprocess.PIPE) for name in ("a","b")]
        for client in clients:
            client.communicate(timeout=15)
        self.assertEqual(sum(p.returncode == 0 for p in clients), 1)
        self.assertEqual(fixture.cli("resume","film")["current"]["revision"], 1)
