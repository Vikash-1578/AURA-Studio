"""Content-addressed reuse of finished scenes, 3D plates and voice takes.

A key covers everything that can change the result: the data, the bytes of every asset it
reads, the source of the code that draws it, and the tool versions. An unchanged key means
the stored file can stand in for a fresh render. Stored bytes are re-hashed before use.
"""
import ast
from functools import lru_cache
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parent
LIMIT = 8*1024**3  # oldest entries are dropped beyond this
IMAGES = (".png", ".jpg", ".jpeg", ".webp")
# These draw only from the timeline JSON. Every other kind has its files hashed.
SELF_CONTAINED = {"text", "sky", "ridge", "bridge", "train", "snow", "forest", "print", "moon",
                  "study", "kinetic", "particles", "rolling", "eclipse", "motif",
                  "orbit-study", "map", "scrim", "bench"}

# Workflow and command modules. They pass data along but draw nothing, so editing them
# must not discard finished scenes.
WORKFLOW = {"aura", "aura_mcp", "orchestrator", "planner", "capabilities", "script_desk"}


def default():
    """The shared store, or None when AURA_CACHE=off."""
    if os.environ.get("AURA_CACHE", "").lower() == "off":
        return None
    return Store(os.environ.get("AURA_CACHE_DIR") or ROOT/".aura-local"/"cache")


def digest(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024*1024), b""):
            h.update(chunk)
    return h.hexdigest()


def key(**parts):
    raw = json.dumps(parts, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(raw.encode()).hexdigest()


@lru_cache(None)
def code(*entries):
    """Hash the given modules and every local drawing module they import, at any depth."""
    seen, queue = {}, list(entries)
    while queue:
        name = queue.pop()
        path = ROOT/(name+".py")
        if name in seen or name in WORKFLOW or not path.is_file():
            continue
        raw = path.read_bytes().replace(b"\r\n", b"\n")
        seen[name] = hashlib.sha256(raw).hexdigest()
        for node in ast.walk(ast.parse(raw)):
            if isinstance(node, ast.Import):
                queue += [a.name.split(".")[0] for a in node.names]
            elif isinstance(node, ast.ImportFrom) and node.module and not node.level:
                queue.append(node.module.split(".")[0])
    return key(files=seen)


@lru_cache(None)
def version(tool):
    path = shutil.which(tool)
    if not path:
        return None
    flag = "-version" if tool.startswith("ff") else "--version"
    out = subprocess.run([path, flag], capture_output=True, text=True, errors="replace").stdout
    return out.strip().split("\n")[0]


@lru_cache(None)
def renderer():
    """Identity of the 2D compositor on this computer, including the fonts it finds."""
    from importlib import metadata
    import night_art
    import workbench
    fonts = {}
    for name, face in [(s, night_art.font(s, 20)) for s in ("bold", "serif", "mono")]+[
            ("bench", workbench.font(20))]:
        path = getattr(face, "path", None)
        fonts[name] = digest(path) if isinstance(path, str) and Path(path).is_file() else str(path)
    packages = {}
    for name in ("pillow", "numpy", "opencv-python-headless", "opencv-python", "scipy"):
        try:
            packages[name] = metadata.version(name)
        except metadata.PackageNotFoundError:
            pass
    return key(code=code("production"), fonts=fonts, packages=packages,
               python=list(sys.version_info[:2]), ffmpeg=version("ffmpeg"))


def scene(spec, index, folder, before=None):
    """Key for one scene. `before` is the last frame it wipes in from, if any."""
    shot = spec["scenes"][index]
    folder = Path(folder)
    sequences = {l["sequence"] for s in spec["scenes"] for l in s["layers"] if l.get("sequence")}
    assets, extra = [], {}
    for layer in shot["layers"]:
        kind = layer["kind"]
        if layer.get("sequence"):
            import plates
            files = plates.listing(str(plates.folder_for(folder, layer["sequence"])))
            assets.append([digest(p) for p in files])
        elif kind == "image":
            assets.append(digest(folder/layer["file"]))
        elif kind == "field":
            assets.append(digest(folder/layer["media"]["file"]))
        elif kind not in SELF_CONTAINED:
            # Unknown reach: any picture beside the timeline may be used.
            # Contact sheets and other scenes' plates are outputs, never inputs.
            assets.append([[p.relative_to(folder).as_posix(), digest(p)]
                           for p in sorted(folder.rglob("*"))
                           if p.is_file() and p.suffix.lower() in IMAGES and p.name != "frames.jpg"
                           and p.relative_to(folder).parts[0] not in sequences])
        if kind == "editorial":
            extra["story"] = spec.get("story")
        if kind == "snow":  # drifts across cuts, so its position in the film matters
            extra["offset"] = sum(s["frames"] for s in spec["scenes"][:index])
    # A plate is identified by its pixels. Its folder name only says where the scene sits.
    body = dict(shot, layers=[{k: v for k, v in l.items() if k != "sequence"}
                              for l in shot["layers"]])
    body.pop("id")
    return key(kind="scene", scene=body, fps=spec["fps"], assets=assets, extra=extra,
               before=hashlib.sha256(before.tobytes()).hexdigest() if before is not None else None,
               renderer=renderer())


def plate(recipe, frames):
    """Key for one Blender scene, or None when Blender is unavailable to identify."""
    blender = version("blender")
    return blender and key(kind="plate", recipe=recipe, frames=frames, blender=blender,
                           code=code("world_cycles"))


@lru_cache(None)
def model(engine):
    """Identity of the installed speech model, or None when it cannot be established."""
    if engine == "kokoro":
        folder = Path(os.environ.get("AURA_KOKORO_DIR", ROOT/".aura-local/models/kokoro"))
        names = ("kokoro-v1.0.int8.onnx", "voices-v1.0.bin")
        if not all((folder/n).is_file() for n in names):
            return None
        return key(files=[digest(folder/n) for n in names])
    base = os.environ.get("AURA_VOXCPM_DIR")
    if not base:
        hub = Path(os.environ.get("HF_HUB_CACHE") or
                   Path(os.environ.get("HF_HOME") or Path.home()/".cache"/"huggingface")/"hub")
        base = hub/"models--openbmb--VoxCPM2"
    files = [p for p in sorted(Path(base).rglob("*")) if p.is_file()] if Path(base).is_dir() else []
    return key(files=[[p.relative_to(base).as_posix(), p.stat().st_size] for p in files]) if files else None


def take(engine, text, speaker, style):
    identity = model(engine)
    return identity and key(kind="take", engine=engine, text=text, speaker=speaker, style=style,
                            model=identity, code=code("voice"))


class Store:
    def __init__(self, base, limit=LIMIT):
        self.base, self.limit = Path(base).absolute(), limit

    def get(self, name, dest):
        """Copy a stored entry to dest. False when absent; damaged entries are discarded."""
        if not name:
            return False
        home, dest = self.base/name[:2]/name, Path(dest)
        try:
            files = json.loads((home/"manifest.json").read_text(encoding="utf8"))["files"]
            single = list(files) == ["file"]
            with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
                out = Path(tmp)/"entry"
                out.mkdir()
                for part, expected in files.items():
                    shutil.copyfile(home/part, out/part)
                    if digest(out/part) != expected:
                        raise ValueError("Damaged cache entry")
                if dest.exists():
                    raise FileExistsError(dest)
                os.rename(out/"file" if single else out, dest)
            os.utime(home/"manifest.json")
            return True
        except FileExistsError:
            raise
        except (OSError, ValueError, KeyError, TypeError, AttributeError):
            shutil.rmtree(home, ignore_errors=True)
            return False

    def put(self, name, source):
        """Store a file or a flat folder. Caching is optional, so a full disk is not an error."""
        if not name:
            return
        source, home = Path(source), self.base/name[:2]/name
        try:
            home.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.TemporaryDirectory(dir=home.parent) as tmp:
                out = Path(tmp)/"entry"
                out.mkdir()
                parts = {"file": source} if source.is_file() else {
                    p.name: p for p in sorted(source.iterdir()) if p.is_file()}
                for part, path in parts.items():
                    shutil.copyfile(path, out/part)
                (out/"manifest.json").write_text(json.dumps(dict(
                    files={part: digest(out/part) for part in parts})), encoding="utf8")
                if not home.exists():
                    os.rename(out, home)
            self.trim()
        except OSError:
            pass

    def entries(self):
        rows = []
        for manifest in self.base.glob("??/*/manifest.json"):
            size = sum(p.stat().st_size for p in manifest.parent.iterdir())
            rows.append((manifest.stat().st_mtime, size, manifest.parent))
        return sorted(rows, key=lambda r: r[0])

    def trim(self):
        rows = self.entries()
        total = sum(r[1] for r in rows)
        for stamp, size, home in rows[:-1]:
            if total <= self.limit:
                break
            if time.time()-stamp > 3600:  # never drop work from a run in progress
                shutil.rmtree(home, ignore_errors=True)
                total -= size

    def report(self):
        rows = self.entries()
        return dict(folder=str(self.base), entries=len(rows),
                    megabytes=round(sum(r[1] for r in rows)/1e6, 1), limit_megabytes=self.limit//10**6)
