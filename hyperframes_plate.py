"""Render a local HyperFrames project into a plate folder the AURA timeline can play.

HyperFrames is an HTML, CSS and GSAP film framework with a local CLI: it renders through
headless Chrome and FFmpeg on this machine, with its own lint, layout, safe-area and
contrast audits. It is the better engine for documentary graphics, typography, maps and
overlays; Blender stays the engine for 3D sets. Both arrive here as plates, so one
timeline composes them under one camera.

Nothing in this module is topic-specific. A project folder plus a plate name is all it
takes, and the result is cached against the project's own files so an unchanged graphic
is never re-rendered.
"""
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

SKILL = Path.home()/".claude/skills/hyperframes/scripts/plugin-cli.mjs"
SOURCES = ("*.html", "compositions/*.html", "compositions/components/*.html",
           "assets/*", "hyperframes.json")


def cli():
    """The launcher to run. Set AURA_HYPERFRAMES_CLI to override."""
    override = os.environ.get("AURA_HYPERFRAMES_CLI")
    if override:
        path = Path(override)
        if not path.is_file():
            raise ValueError("AURA_HYPERFRAMES_CLI does not point at a file")
        return [shutil.which("node") or "node", str(path)]
    if not SKILL.is_file():
        raise ValueError("HyperFrames CLI not found. Install the hyperframes skill, "
                         "or set AURA_HYPERFRAMES_CLI to its plugin-cli.mjs")
    if not shutil.which("node"):
        raise ValueError("Node.js is required to run HyperFrames")
    return [shutil.which("node"), str(SKILL)]


def run(project, *args, timeout=900):
    result = subprocess.run(cli()+list(args), cwd=str(project), capture_output=True,
                            timeout=timeout, encoding="utf-8", errors="replace")
    if result.returncode:
        tail = (result.stdout or result.stderr or "")[-700:]
        raise ValueError(f"HyperFrames {args[0]} failed: {tail}")
    return result.stdout


def fingerprint(project):
    """Hash the project's own sources, so an unchanged graphic is not re-rendered."""
    digest = sha256()
    for pattern in SOURCES:
        for path in sorted(Path(project).glob(pattern)):
            if path.is_file():
                digest.update(path.relative_to(project).as_posix().encode())
                digest.update(path.read_bytes())
    return digest.hexdigest()


def audit(project):
    """Run the framework's own gate. Errors stop the render; warnings are returned."""
    run(project, "check", "--json")
    reports = sorted((Path(project)/".hyperframes/artifacts/checks").glob("*.json"))
    if not reports:
        raise ValueError("HyperFrames check produced no report")
    report = json.loads(reports[-1].read_text(encoding="utf-8"))
    sections = {name: report.get(name) or {} for name in
                ("lint", "runtime", "layout", "contrast", "craft", "motion", "audio")}
    errors = {name: part.get("errorCount", 0) for name, part in sections.items()}
    if not report.get("ok") or any(errors.values()):
        failures = [f"{name}:{count}" for name, count in errors.items() if count]
        raise ValueError("HyperFrames check failed (" + ", ".join(failures or ["ok=false"]) + ")")
    return dict(ok=True, warnings={name: part.get("warningCount", 0)
                                   for name, part in sections.items()},
                findings=[dict(section=name, code=row.get("code"),
                               message=str(row.get("message"))[:160])
                          for name, part in sections.items()
                          for row in part.get("findings", [])][:40])


def plate(project, destination, *, quality="looks", check=True, fps=30):
    """Render the project and lay its frames out as a plate folder."""
    project = Path(project).resolve()
    if not (project/"index.html").is_file():
        raise ValueError("Not a HyperFrames project: " + str(project))
    destination = Path(destination).absolute()
    if not re.fullmatch("[a-z0-9][a-z0-9-]{0,40}", destination.name):
        raise ValueError("Use a simple lowercase plate folder name")
    if quality not in ("draft", "looks", "delivery"):
        raise ValueError("Quality is draft, looks or delivery")
    stamp = fingerprint(project)
    manifest = destination/"plate.json"
    if manifest.is_file():
        kept = json.loads(manifest.read_text(encoding="utf-8"))
        if kept.get("fingerprint") == stamp and kept.get("quality") == quality:
            return dict(kept, cached=True)
    report = audit(project) if check else dict(ok=None, warnings={}, findings=[])
    if not shutil.which("ffmpeg"):
        raise ValueError("FFmpeg is required to split the render into frames")
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=destination.parent) as tmp:
        work = Path(tmp)
        movie = work/"graphic.mp4"
        run(project, "render", "--quality", quality, "-o", str(movie), timeout=1800)
        if not movie.is_file() or not movie.stat().st_size:
            raise ValueError("HyperFrames produced no file")
        frames = work/"frames"
        frames.mkdir()
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(movie),
                        "-fps_mode", "passthrough", "-start_number", "0",
                        str(frames/"frame-%04d.png")], check=True, timeout=900)
        count = len(list(frames.glob("*.png")))
        if not count:
            raise ValueError("No frames came out of the render")
        (frames/"plate.json").write_text(json.dumps(
            dict(source=str(project), fingerprint=stamp, quality=quality, frames=count,
                 fps=fps, check=report), indent=2), encoding="utf8")
        if destination.exists():
            shutil.rmtree(destination)
        frames.rename(destination)
    return dict(plate=str(destination), frames=count, fps=fps, quality=quality,
                fingerprint=stamp, check=report, cached=False)
