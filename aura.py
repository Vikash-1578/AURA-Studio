"""AURA personal studio v0.1. Python 3.10+, standard library."""
import argparse
import json
import os
from pathlib import Path
import platform
import re
import shutil
import subprocess
import tempfile
import planner
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent
PROJECTS = ROOT / "projects"
CHANNELS = ("veriova", "biz-blitz")


def read(path):
    if path.resolve() != path:
        raise ValueError("Redirected record path")
    return json.loads(path.read_text(encoding="utf-8"))


def save(path, data):
    # Publish a complete file without replacing a concurrent writer's work.
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        temp = Path(f.name)
        f.write(json.dumps(data, ensure_ascii=False, indent=2).encode())
        f.flush()
        os.fsync(f.fileno())
    try:
        if os.name == "nt":
            os.rename(temp, path)
        else:
            os.link(temp, path)
    finally:
        temp.unlink(missing_ok=True)


def now():
    return datetime.now(timezone.utc).isoformat()


def project(key):
    if not re.fullmatch("[a-z0-9][a-z0-9-]{0,59}", key):
        raise ValueError("Use 1-60 lowercase letters, digits and hyphens.")
    if re.fullmatch("con|prn|aux|nul|com[0-9]|lpt[0-9]", key):
        raise ValueError("Reserved ID")
    p = PROJECTS / (key + ".aura")
    for folder in (PROJECTS, p, p / "checkpoints"):
        if folder.resolve() != folder:
            raise ValueError("Redirected workspace path")
    return p


def required(value):
    if not value.strip():
        raise ValueError("Empty brief or checkpoint")
    return value.strip()


def create(a):
    p = project(a.id)
    meta = dict(schema=1, workflow_version=2, id=a.id, channel=a.channel, brief=required(a.brief),
                budget_inr=0, publish=False, created=now(), revision=0,
                next="Verify sources and prepare the claim ledger.")
    if getattr(a, "independent", False):
        meta["independent"] = True
    p.mkdir(parents=True)
    for name in ("checkpoints", "assets", "scenes", "renders", "versions"):
        (p / name).mkdir()
    save(p / "project.json", meta)
    return meta


def state(key):
    p = project(key)
    base = read(p / "project.json")
    if base["id"] != key or base["schema"] != 1 or base["channel"] not in CHANNELS:
        raise ValueError("Unexpected project metadata")
    files = sorted((p / "checkpoints").glob("*.json"))
    history = []
    for number, f in enumerate(files, 1):
        entry = read(f)
        if f.name != f"{number:08}.json" or entry["revision"] != number:
            raise ValueError("Checkpoint sequence broken. Restore from backup.")
        history.append(entry)
    return base, history


def summary(key):
    base, history = state(key)
    if any("workflow" in row for row in history):
        return workflow_summary(planner.plan(project(key), base, history))
    return dict(id=key, channel=base["channel"], revision=len(history),
                next=(history[-1] if history else base)["next"])


def workflow_summary(plan):
    return {field: plan[field] for field in
            ("id", "channel", "revision", "status", "ready", "issues", "active", "next")}


def checkpoint(a):
    base, history = state(a.id)
    if a.rev != len(history):
        raise ValueError("Stale revision. Resume before saving.")
    n = a.rev + 1
    entry = dict(revision=n, at=now(), done=required(a.done), next=required(a.next),
                 decision=a.decision, blocker=a.blocker, evidence=a.evidence)
    save(project(a.id) / "checkpoints" / f"{n:08}.json", entry)
    return entry


def readiness():
    """Local packages and speech model files, without importing or loading them."""
    from importlib.util import find_spec
    packages = {}
    for name in ("numpy", "PIL", "cv2", "onnxruntime", "torch", "kokoro_onnx", "voxcpm", "mcp"):
        try:
            packages[name] = find_spec(name) is not None
        except (ImportError, ValueError):
            packages[name] = False
    kokoro = Path(os.environ.get("AURA_KOKORO_DIR", ROOT / ".aura-local/models/kokoro"))
    voxcpm = os.environ.get("AURA_VOXCPM_DIR")
    snapshot = Path(voxcpm) if voxcpm else (
        Path.home() / ".cache/huggingface/hub/models--openbmb--VoxCPM2")
    return dict(packages=packages, models=dict(
        kokoro=all((kokoro / f).is_file() for f in ("kokoro-v1.0.int8.onnx", "voices-v1.0.bin")),
        kokoro_dir=str(kokoro), voxcpm2=snapshot.is_dir(), voxcpm2_dir=str(snapshot)))


def doctor():
    import hardware
    info = hardware.inventory()
    tools = {k: shutil.which(k) for k in ("ffmpeg", "ffprobe", "blender", "node", "git")}
    result = dict(os=platform.platform(), python=platform.python_version(),
                  cpu_threads=os.cpu_count(), free_gib=round(shutil.disk_usage(ROOT).free/2**30, 2),
                  paths=tools, gpu=info["nvidia"], displays=info["displays"],
                  ram=dict(total_mib=info["ram_mib"], available_mib=info["available_mib"]),
                  cpu=info["cpu"], warnings=info["warnings"], **readiness(),
                  smoke="unavailable")
    if tools["ffmpeg"] and tools["ffprobe"]:
        with tempfile.TemporaryDirectory() as tmp:
            video = str(Path(tmp) / "probe.mp4")
            try:
                subprocess.run([tools["ffmpeg"], "-v", "error", "-f", "lavfi", "-i",
                                "testsrc2=size=160x90:rate=12:duration=1", "-c:v", "mpeg4", video],
                               check=True, timeout=20, capture_output=True)
                frames = subprocess.check_output([tools["ffprobe"], "-v", "error",
                    "-count_frames", "-show_entries", "stream=nb_read_frames",
                    "-of", "csv=p=0", video], timeout=20).strip()
                result["smoke"] = "passed 12 frames" if frames == b"12" else "failed"
            except (OSError, subprocess.SubprocessError) as exc:
                result["smoke"] = "failed " + str(exc)
    return result


def skills(query):
    """Discover local skill metadata without executing or loading skill code."""
    root = ROOT / "skills"
    if root.resolve() != root:
        raise ValueError("Redirected skills path")
    results = []
    for path in sorted(root.glob("*/skill.json")):
        guide = path.with_name("SKILL.md")
        if path.resolve() != path or guide.resolve() != guide or not guide.is_file():
            raise ValueError("Missing or redirected skill file")
        item = read(path)
        slug = path.parent.name
        if (not isinstance(item, dict) or item.get("id") != slug
                or not re.fullmatch("[a-z0-9]+(-[a-z0-9]+)*", slug)
                or not isinstance(item.get("description"), str)
                or not item["description"].strip()):
            raise ValueError(f"Invalid skill metadata in {slug}")
        description = item["description"]
        if all(word in (slug + " " + description).casefold() for word in query.casefold().split()):
            results.append(dict(id=slug, description=description,
                                guide=guide.relative_to(ROOT).as_posix()))
    return results


SCOPES = ("core", "personal", "experience", "channel", "project")


def memory_folder(scope, key, channel):
    if scope not in SCOPES or channel not in CHANNELS:
        raise ValueError("Invalid memory scope or channel")
    folder = ROOT / ".aura-local" / scope
    if scope == "project":
        folder = project(key) / "memory"
    elif scope == "channel":
        folder /= channel
    if folder.resolve() != folder:
        raise ValueError("Redirected memory folder")
    return folder


def recall(folder, query=""):
    active = {}
    rev = 0
    for rev, path in enumerate(sorted(folder.glob("*.json")), 1):
        if path.resolve() != path or path.name != f"{rev:08}.json":
            raise ValueError("Broken memory sequence or redirected entry")
        entry = read(path)
        if (not isinstance(entry, dict) or entry.get("revision") != rev
                or not isinstance(entry.get("key"), str)
                or not isinstance(entry.get("source"), str)
                or "note" not in entry
                or (entry["note"] is not None and not isinstance(entry["note"], str))):
            raise ValueError("Invalid memory record")
        active.pop(entry["key"], None)
        if entry["note"] is not None:
            active[entry["key"]] = entry
    words = query.casefold().split()
    matches = [e for e in reversed(active.values())
               if all(w in (e["key"] + " " + e["note"]).casefold() for w in words)]
    return dict(revision=rev, matches=len(matches), entries=matches[:5])


def remember(a):
    base, _ = state(a.id)
    folder = memory_folder(a.scope, a.id, base["channel"])
    if not re.fullmatch("[a-z0-9][a-z0-9-]{0,63}", a.key):
        raise ValueError("Invalid memory key")
    if a.rev != recall(folder)["revision"]:
        raise ValueError("Stale memory revision. Resume before saving.")
    note = None if a.retire else required(a.note)
    source = required(a.source)
    if len(note or "") > 600 or len(source) > 200:
        raise ValueError("Limit note to 600 and source to 200 characters")
    entry = dict(revision=a.rev + 1, key=a.key, note=note, source=source, at=now())
    folder.mkdir(parents=True, exist_ok=True)
    save(folder / f"{a.rev + 1:08}.json", entry)
    return dict(scope=a.scope, revision=entry["revision"], key=a.key, retired=a.retire)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    cmd = parser.add_subparsers(dest="op", required=True)
    cmd.add_parser("skills").add_argument("query", nargs="?", default="")
    cmd.add_parser("capabilities")
    animation_lab = cmd.add_parser("animation-lab")
    animation_lab.add_argument("folder")
    animation_lab.add_argument("--flat",action="store_true")
    visual = cmd.add_parser("visual-lab")
    visual.add_argument("name")
    visual.add_argument("folder")
    visual.add_argument("--seconds", type=int, default=30)
    visual.add_argument("--shot", type=int)
    lab = cmd.add_parser("experiment")
    lab.add_argument("manifest")
    lab.add_argument("folder")
    lab.add_argument("--register", action="store_true")
    topic = cmd.add_parser("topic")
    topic.add_argument("query")
    topic.add_argument("folder")
    topic.add_argument("--online",action="store_true")
    topic.add_argument("--notes")
    topic.add_argument("--channel",choices=CHANNELS,default="veriova")
    research = cmd.add_parser("research")
    research.add_argument("query")
    research.add_argument("folder")
    research.add_argument("--online",action="store_true")
    research.add_argument("--docs",action="append",choices=("cuts","ffmpeg","blender","animation"),default=[])
    research.add_argument("--source",action="append",default=[])
    research.add_argument("--video")
    research.add_argument("--timeline")
    research.add_argument("--channel",choices=CHANNELS,default="veriova")
    research.add_argument("--experiment",action="store_true")
    study = cmd.add_parser("study")
    study.add_argument("source")
    train = cmd.add_parser("train")
    train.add_argument("source")
    train.add_argument("recipe", choices=("rolling-disc","easing-curves"))
    train.add_argument("folder")
    train.add_argument("--register", action="store_true")
    school = cmd.add_parser("university")
    school.add_argument("channel", choices=CHANNELS)
    direct = cmd.add_parser("direct")
    direct.add_argument("channel", choices=CHANNELS)
    direct.add_argument("script")
    direct.add_argument("folder")
    direct.add_argument("--takes")
    board = cmd.add_parser("storyboard")
    board.add_argument("channel", choices=CHANNELS)
    board.add_argument("script")
    board.add_argument("folder")
    board.add_argument("--takes")
    sound = cmd.add_parser("sound-design")
    sound.add_argument("spec")
    sound.add_argument("takes")
    sound.add_argument("folder")
    sound.add_argument("--bed")
    quality = cmd.add_parser("voice-qa")
    quality.add_argument("source")
    quality.add_argument("folder")
    quality.add_argument("--retries", type=int, choices=range(4), default=0)
    quality.add_argument("--trim-tail", action="store_true")
    direct = cmd.add_parser("direct-voice")
    direct.add_argument("engine", choices=("voxcpm2", "kokoro"))
    direct.add_argument("script")
    direct.add_argument("folder")
    direct.add_argument("--channel", choices=CHANNELS)
    direct.add_argument("--speaker")
    direct.add_argument("--style")
    direct.add_argument("--dry", action="store_true")
    edit = cmd.add_parser("master-voice")
    edit.add_argument("source")
    edit.add_argument("folder")
    edit.add_argument("--preset", choices=CHANNELS, default="veriova")
    edit.add_argument("--keep-pauses", action="store_true")
    voice = cmd.add_parser("voice")
    voice.add_argument("engine", choices=("voxcpm2", "kokoro"))
    voice.add_argument("text")
    voice.add_argument("output")
    voice.add_argument("--language", choices=("hi", "en-us"), default="hi")
    voice.add_argument("--speaker")
    voice.add_argument("--style")
    lab = cmd.add_parser("lab3d")
    lab.add_argument("folder")
    lab.add_argument("--preview", action="store_true")
    lab.add_argument("--cpu", action="store_true")
    product = cmd.add_parser("product")
    product.add_argument("spec")
    product.add_argument("folder")
    product.add_argument("--cpu", action="store_true")
    product.add_argument("--preview", action="store_true")
    render = cmd.add_parser("render")
    render.add_argument("timeline")
    render.add_argument("output")
    render.add_argument("--frame", type=int)
    video = cmd.add_parser("analyze-video")
    video.add_argument("name")
    video.add_argument("--seconds", type=int, default=60)
    video.add_argument("--extract", action="store_true")
    video.add_argument("--merge-cuts",action="store_true")
    video.add_argument("--profile")
    learn = cmd.add_parser("learn")
    learn.add_argument("query", nargs="?", default="")
    learn.add_argument("--channel", choices=("all", "shared", *CHANNELS), default="all")
    learn.add_argument("--limit", type=int, default=10)
    cmd.add_parser("hardware").add_argument("--benchmark", action="store_true")
    cmd.add_parser("verify").add_argument("target")
    cmd.add_parser("plan").add_argument("id")
    task = cmd.add_parser("task")
    task.add_argument("id")
    task.add_argument("task", choices=(*planner.STEPS, "next"))
    task.add_argument("action", choices=("finish", "block", "unblock", "reopen",
                                        "claim", "handoff", "release", "recover"))
    task.add_argument("--agent", default="")
    task.add_argument("--ticket", type=int)
    task.add_argument("--to", dest="target", default="")
    task.add_argument("--rev", type=int, required=True)
    task.add_argument("--evidence", default="")
    task.add_argument("--reason", default="")
    mem = cmd.add_parser("remember")
    mem.add_argument("id")
    mem.add_argument("scope", choices=SCOPES)
    mem.add_argument("key")
    mem.add_argument("--rev", type=int, required=True)
    mem.add_argument("--source", required=True)
    choice = mem.add_mutually_exclusive_group(required=True)
    choice.add_argument("--note")
    choice.add_argument("--retire", action="store_true")
    for name in ("doctor", "list", "new", "resume", "save"):
        sub = cmd.add_parser(name)
        if name in ("new", "resume", "save"):
            sub.add_argument("id")
        if name == "new":
            sub.add_argument("channel", choices=CHANNELS)
            sub.add_argument("brief")
            sub.add_argument("--independent",action="store_true",help="Require independent evidence review")
        if name == "resume":
            sub.add_argument("--query", default="")
        if name == "save":
            sub.add_argument("--rev", type=int, required=True)
            for field in ("done", "next", "decision", "blocker", "evidence"):
                sub.add_argument("--" + field, required=field in ("done", "next"), default="")
    if (ROOT/"studio_tools.py").is_file():
        import studio_tools
        studio_tools.register(cmd.add_parser("tools"))
    if (ROOT/"papercraft").is_dir():
        import papercraft
        papercraft.register(cmd.add_parser("papercraft", help="paper collage films in thirty-eight styles"))
    if (ROOT/"casefile").is_dir():
        papercraft.register(cmd.add_parser("casefile", help="black-and-white case-file films in twenty shots"))
    if (ROOT/"mapfilm").is_dir():
        papercraft.register(cmd.add_parser("mapfilm", help="moving-map films in thirty styles"))
    if (ROOT/"money").is_dir():
        papercraft.register(cmd.add_parser("money", help="business films in seven families"))
    story = cmd.add_parser("story")
    story.add_argument("topic")
    story.add_argument("folder", type=Path)
    story.add_argument("--online",action="store_true")
    investigate = cmd.add_parser("investigate", help="Find candidate and counterevidence passages")
    investigate.add_argument("spec",type=Path)
    investigate.add_argument("folder",type=Path)
    investigate.add_argument("--online",action="store_true")
    gather = cmd.add_parser("gather")
    gather.add_argument("spec", type=Path)
    gather.add_argument("folder", type=Path)
    gather.add_argument("--online",action="store_true")
    cmd.add_parser("benchmark-results").add_argument("csv",type=Path)
    cmd.add_parser("readiness")
    cmd.add_parser("desktop")
    cmd.add_parser("economics").add_argument("csv",type=Path)
    factory = cmd.add_parser("factory")
    factory.add_argument("--compose",action="store_true",help="Design a new interior using --designer")
    factory.add_argument("--designer",help="Installed local Ollama model for unknown subjects")
    factory.add_argument("script", type=Path)
    factory.add_argument("output", type=Path)
    factory.add_argument("--mode",choices=("plan","preview","movie"),default="plan")
    looks = cmd.add_parser("looks")
    looks.add_argument("timeline", type=Path)
    looks.add_argument("sheet", type=Path)
    cmd.add_parser("reference-audit")
    cmd.add_parser("growth").add_argument("csv", type=Path)
    chapters = cmd.add_parser("chapters")
    chapters.add_argument("output", type=Path)
    chapters.add_argument("clips", type=Path, nargs="+")
    produce = cmd.add_parser("produce")
    produce.add_argument("id")
    produce.add_argument("spec", type=Path)
    produce.add_argument("--review", type=Path)
    produce.add_argument("--online", action="store_true")
    produce.add_argument("--until", choices=planner.STEPS, default="qa")
    produce.add_argument("--agent", default="")
    produce.add_argument("--ticket", type=int)
    revise = cmd.add_parser("revise", help="produce an edited brief and rebuild only what changed")
    revise.add_argument("id", help="project to compare with")
    revise.add_argument("new_id")
    revise.add_argument("spec", type=Path)
    revise.add_argument("--review", type=Path)
    revise.add_argument("--online", action="store_true")
    revise.add_argument("--until", choices=planner.STEPS, default="qa")
    cmd.add_parser("cache", help="show the size of the reusable scene store")
    a = parser.parse_args()
    if a.op == "money":
        import money
        return money.command(a)
    if a.op == "mapfilm":
        import mapfilm
        return mapfilm.command(a)
    if a.op == "casefile":
        import casefile
        return casefile.command(a)
    if a.op == "papercraft":
        import papercraft
        return papercraft.command(a)
    if a.op == "revise":
        import orchestrator
        return orchestrator.revise(a.id, a.new_id, a.spec, a.until, a.review, a.online)
    if a.op == "cache":
        import scene_cache
        store = scene_cache.default()
        return store.report() if store else dict(enabled=False)
    if a.op=="benchmark-results":
        import production_benchmark
        return production_benchmark.summarize(a.csv)
    if a.op in ("desktop","readiness","economics"):
        import studio_console
        if a.op=="desktop":return studio_console.launch()
        if a.op=="readiness":return studio_console.evidence()
        return studio_console.business(a.csv)
    if a.op=="factory":
        import asset_factory
        return asset_factory.run(a.script,a.output,a.mode,a.designer,a.compose)
    if a.op == "looks":
        import art_direction
        return art_direction.compare(a.timeline, a.sheet)
    if a.op in ("growth","reference-audit","chapters"):
        import studio_review
        if a.op == "growth":
            return studio_review.growth(a.csv)
        if a.op == "chapters":
            return studio_review.chapters(a.clips,a.output)
        return studio_review.references(ROOT)
    if a.op == "story":
        import story
        return story.draft(a.topic,a.folder,a.online)
    if a.op == "investigate":
        import evidence_review
        return evidence_review.investigate(a.spec,a.folder,a.online)
    if a.op == "gather":
        import fieldwork
        return fieldwork.gather(a.spec,a.folder,a.online)
    if a.op == "produce":
        import orchestrator
        return orchestrator.run(a.id, a.spec, a.until, a.review, a.online, a.agent, a.ticket)
    if a.op == "verify":
        import capabilities as registry
        if a.target != "all" and a.target not in registry.SUITES:
            parser.error("Choose all or a registered capability from python aura.py capabilities")
    return dispatch(a)


def dispatch(a):
    """Shared execution path for CLI and allowlisted MCP operations."""
    if a.op=="tools":
        import studio_tools
        return studio_tools.run(a)
    if a.op=="experiment":
        import experiments
        return experiments.run(ROOT,a.manifest,a.folder,a.register)
    if a.op=="topic":
        import topic_lab
        return topic_lab.run(a.query,a.folder,a.online,a.notes,a.channel)
    if a.op=="research":
        import research
        return research.research(ROOT,a.query,a.folder,a.online,a.docs,a.source,a.video,
                                 a.timeline,a.channel,a.experiment)
    if a.op in ("study","train","university"):
        import academy
        if a.op=="study":
            return academy.study(ROOT,a.source)
        if a.op=="train":
            return academy.train(ROOT,a.source,a.recipe,a.folder,a.register)
        return academy.curriculum(ROOT,skills(""),a.channel)
    if a.op == "animation-lab":
        import animation_lab
        return animation_lab.run(a.folder,a.flat)
    if a.op == "visual-lab":
        import lab_run
        return lab_run.run(ROOT,a.name,a.folder,a.seconds,a.shot)
    if a.op == "direct":
        import creative
        return creative.create(a.channel, a.script, a.folder, a.takes)
    if a.op == "storyboard":
        import director
        return director.create(a.channel, a.script, a.folder, a.takes)
    if a.op == "sound-design":
        import sound_design
        return sound_design.mix(a.spec, a.takes, a.folder, a.bed)
    if a.op == "voice-qa":
        import voice_qa
        return voice_qa.review(a.source, a.folder, a.retries, a.trim_tail)
    if a.op == "direct-voice":
        import direction
        profile = {}
        if getattr(a, "channel", None):
            profile = dict(read(ROOT / "channels" / (a.channel + ".json")).get("voice") or {})
        for field in ("speaker", "style"):
            if getattr(a, field, None):
                profile[field] = getattr(a, field)
        if getattr(a, "dry", False):
            profile["process"] = None
        return direction.render(a.engine, a.script, a.folder, profile=profile)
    if a.op == "master-voice":
        import voice_edit
        return voice_edit.master(a.source, a.folder, a.preset, a.keep_pauses)
    if a.op == "voice":
        import voice
        return voice.narrate(a.engine, a.text, a.output, a.language, a.speaker, a.style)
    if a.op == "lab3d":
        import lab3d
        return lab3d.run(a.folder,a.preview,a.cpu)
    if a.op == "product":
        import product
        return product.run(a.spec, a.folder, a.cpu, a.preview)
    if a.op == "render":
        import production
        import scene_cache
        return production.render(a.timeline, a.output, a.frame, scene_cache.default())
    if a.op == "analyze-video":
        import video_analysis
        profile=None
        if getattr(a,"profile",None):
            import experiments
            profile=experiments.load_profile(ROOT,a.profile)
        return video_analysis.analyze(ROOT, a.name, a.seconds, a.extract,merge=getattr(a,"merge_cuts",False),profile=profile)
    if a.op == "learn":
        import learning
        return learning.search(ROOT, a.query, a.channel, a.limit,
                               include_inbox=getattr(a, "include_inbox", True))
    if a.op == "hardware":
        import hardware
        return hardware.report(a.benchmark)
    if a.op in ("capabilities", "verify"):
        import capabilities as registry
        if a.op == "capabilities":
            return registry.dashboard(ROOT, skills(""))
        targets = registry.SUITES if a.target == "all" else [a.target]
        for key in targets:
            registry.run_suite(ROOT, key)
        rows = [registry.inspect(ROOT, key) for key in targets]
        if any(row["status"] != "tested" for row in rows):
            print(json.dumps(rows, indent=2))
            raise SystemExit(1)
        return rows
    if a.op == "remember":
        return remember(a)
    if a.op == "skills":
        return skills(a.query)
    if a.op == "doctor":
        return doctor()
    if a.op == "list":
        return [summary(p.stem) for p in sorted(PROJECTS.glob("*.aura"))]
    if a.op == "new":
        return create(a)
    if a.op == "save":
        return checkpoint(a)
    base, history = state(a.id)
    if a.op == "task":
        if base.get("independent") and a.task in ("research","factcheck") and a.action == "finish":
            raise ValueError("Use produce to validate research and factcheck evidence")
        if a.task == "next":
            ready = planner.plan(project(a.id), base, history)["ready"]
            if a.action != "claim" or not ready:
                raise ValueError("Use next only to claim an available task. Inspect plan.")
            a.task = ready[0]
        row, after = planner.transition(project(a.id), base, history, a)
        row["at"] = now()
        save(project(a.id) / "checkpoints" / f"{row['revision']:08}.json", row)
        if after["tasks"][a.task]["status"] == "active":
            return dict(workflow_summary(after), brief=after["brief"], budget_inr=0, publish=False,
                        assignment=dict(task=a.task, **after["tasks"][a.task]))
        return workflow_summary(after)
    if a.op == "plan":
        return planner.plan(project(a.id), base, history)
    profile = read(ROOT / "channels" / (base["channel"] + ".json"))
    memory = {s: recall(memory_folder(s, a.id, base["channel"]), a.query) for s in SCOPES}
    current = dict(id=a.id, channel=base["channel"], revision=len(history),
                   next=(history[-1] if history else base)["next"])
    if any("workflow" in row for row in history):
        current = workflow_summary(planner.plan(project(a.id), base, history))
    return dict(current=current, initial=base, profile=profile, recent=history[-3:], memory=memory)


if __name__ == "__main__":
    try:
        print(json.dumps(main(), ensure_ascii=True, indent=2))
    except (OSError, ValueError, KeyError, TypeError, IndexError,
            AttributeError, RuntimeError) as error:
        raise SystemExit(f"AURA stopped safely: {type(error).__name__}: {error}")

