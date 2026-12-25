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
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent
PROJECTS = ROOT / "projects"
CHANNELS = ("veriova", "biz-blitz")


def read(path):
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
    meta = dict(schema=1, id=a.id, channel=a.channel, brief=required(a.brief),
                budget_inr=0, publish=False, created=now(), revision=0,
                next="Verify sources and prepare the claim ledger.")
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
    return dict(id=key, channel=base["channel"], revision=len(history),
                next=(history[-1] if history else base)["next"])


def checkpoint(a):
    base, history = state(a.id)
    if a.rev != len(history):
        raise ValueError("Stale revision. Resume before saving.")
    n = a.rev + 1
    entry = dict(revision=n, at=now(), done=required(a.done), next=required(a.next),
                 decision=a.decision, blocker=a.blocker, evidence=a.evidence)
    save(project(a.id) / "checkpoints" / f"{n:08}.json", entry)
    return entry


def doctor():
    tools = {k: shutil.which(k) for k in ("ffmpeg", "ffprobe", "blender", "node", "git")}
    result = dict(os=platform.platform(), python=platform.python_version(),
                  cpu_threads=os.cpu_count(), free_gib=round(shutil.disk_usage(ROOT).free/2**30, 2),
                  paths=tools, gpu="unmeasured", ram="unmeasured", smoke="unavailable")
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    cmd = parser.add_subparsers(dest="op", required=True)
    cmd.add_parser("skills").add_argument("query", nargs="?", default="")
    for name in ("doctor", "list", "new", "resume", "save"):
        sub = cmd.add_parser(name)
        if name in ("new", "resume", "save"):
            sub.add_argument("id")
        if name == "new":
            sub.add_argument("channel", choices=CHANNELS)
            sub.add_argument("brief")
        if name == "save":
            sub.add_argument("--rev", type=int, required=True)
            for field in ("done", "next", "decision", "blocker", "evidence"):
                sub.add_argument("--" + field, required=field in ("done", "next"), default="")
    a = parser.parse_args()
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
    profile = read(ROOT / "channels" / (base["channel"] + ".json"))
    return dict(current=summary(a.id), initial=base, profile=profile, recent=history[-3:])


if __name__ == "__main__":
    try:
        print(json.dumps(main(), ensure_ascii=True, indent=2))
    except (OSError, ValueError, KeyError, TypeError) as error:
        raise SystemExit(f"AURA stopped safely: {error}")

