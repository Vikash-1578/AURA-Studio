"""Exercise the actual stdio transport against a disposable checkout."""
from contextlib import asynccontextmanager
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import json

try:
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client
except ModuleNotFoundError as error:
    if error.name != "mcp":
        raise
    raise unittest.SkipTest("Install requirements-mcp.txt for transport tests")

ROOT = Path(__file__).resolve().parent


def failed(result):
    """mcp 1.x reports isError, mcp 2.x reports is_error."""
    return getattr(result, "isError", None) or getattr(result, "is_error", False)


def payload(result):
    return getattr(result, "structuredContent", None) or getattr(result, "structured_content", None)


class Transport(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name).resolve() / "AURA test"
        self.path.mkdir()
        for name in ("aura", "aura_mcp", "planner", "hardware", "capabilities", "learning"):
            shutil.copy(ROOT / (name + ".py"), self.path)
        for name in ("channels", "skills", "references"):
            shutil.copytree(ROOT / name, self.path / name)

    @asynccontextmanager
    async def client(self, write=False):
        args = [str(self.path / "aura_mcp.py")]
        if write:
            args.append("--allow-writes")
        params = StdioServerParameters(command=sys.executable, args=args)
        async with stdio_client(params) as (reader, writer):
            async with ClientSession(reader, writer) as client:
                await client.initialize()
                yield client

    async def invoke(self, client, name, **args):
        result = await client.call_tool("aura_" + name, args)
        self.assertFalse(failed(result), result.content)
        return payload(result)

    async def test_read_only(self):
        async with self.client() as c:
            names = {t.name for t in (await c.list_tools()).tools}
            self.assertEqual(names, {"aura_" + n for n in (
                "list_projects", "resume_project", "plan", "skills", "capabilities", "hardware", "learn")})
            (self.path / "inbox").mkdir()
            (self.path / "inbox/private.txt").write_text("private-test-note")
            self.assertEqual((await self.invoke(c, "learn", query="private-test-note"))["matches"], 0)
            self.assertEqual((await self.invoke(c, "learn", query="surat"))["matches"], 1)
            self.assertTrue(failed(await c.call_tool("aura_create_project", {
                "project_id": "film", "channel": "veriova", "brief": "Demo"})))
            self.assertEqual((await self.invoke(c, "list_projects"))["projects"], [])
            self.assertTrue((await self.invoke(c, "skills", query="resume"))["skills"])
            self.assertIn("capabilities", await self.invoke(c, "capabilities"))
            self.assertEqual((await self.invoke(c, "hardware"))["benchmark"]["status"], "not-run")

    async def test_cross_session(self):
        async with self.client(True) as c:
            self.assertEqual(len((await c.list_tools()).tools), 11)
            await self.invoke(c, "create_project", project_id="film", channel="veriova", brief="Train")
            note = dict(project_id="film", revision=0, done="Outline", next_action="Find sources")
            await self.invoke(c, "checkpoint", **note)
            self.assertTrue(failed(await c.call_tool("aura_checkpoint", note)))
            await self.invoke(c, "save_memory", project_id="film", scope="project",
                              revision=0, key="tone", note="Quiet", source="Brief")
            await self.invoke(c, "task", project_id="film", revision=1, task="research",
                              action="block", reason="Need source")
        cli = json.loads(subprocess.check_output([sys.executable, str(self.path / "aura.py"),
                                                  "resume", "film"]))
        async with self.client() as c:
            state = await self.invoke(c, "resume_project", project_id="film")
            self.assertEqual(state, cli)
            self.assertEqual(state["current"]["revision"], 2)
            self.assertEqual(state["memory"]["project"]["entries"][0]["note"], "Quiet")
            self.assertEqual((await self.invoke(c, "plan", project_id="film"))["issues"], ["research"])

    async def test_agent_handoff(self):
        async with self.client(True) as c:
            await self.invoke(c, "create_project", project_id="film", channel="veriova", brief="Lake")
            result = await self.invoke(c, "task", project_id="film", task="next",
                                       action="claim", revision=0, agent="a")
            await self.invoke(c, "task", project_id="film", task="research", revision=1,
                              action="handoff", agent="a", target="b", reason="Check notes",
                              ticket=result["assignment"]["ticket"])
        async with self.client() as c:
            task = (await self.invoke(c, "plan", project_id="film"))["tasks"]["research"]
            self.assertEqual((task["owner"], task["ticket"], task["note"]), ("b", 2, "Check notes"))

    async def test_invalid_writes(self):
        async with self.client(True) as c:
            for key, channel in [("../escape", "veriova"), ("film", "unknown")]:
                result = await c.call_tool("aura_create_project", dict(
                    project_id=key, channel=channel, brief="Sample"))
                self.assertTrue(failed(result))
            self.assertFalse((self.path / "projects").exists())
