"""Render a 3D set from a JSON description through Blender, into a plate folder.

The description names terrain, a ridge, objects from a small shape library, lights and a
camera move. Subjects differ by description, not by code. Output is a PNG sequence plus
the editable set.blend, so the set can be opened and changed by hand afterwards.
"""
from hashlib import sha256
import json
from pathlib import Path
import re
import shutil
import subprocess

SHAPES = ("a-frame", "mound", "pole", "block", "guyline")
LIGHTS = ("sun", "area", "point", "spot")
ROOT = Path(__file__).resolve().parent


def validate(config):
    if not isinstance(config, dict) or not re.fullmatch("[a-z0-9][a-z0-9-]{0,40}",
                                                        str(config.get("id", ""))):
        raise ValueError("A set needs a simple lowercase id")
    for key, limit in (("frames", 600), ("samples", 512), ("fps", 60)):
        value = config.get(key)
        if value is not None and (type(value) is not int or not 1 <= value <= limit):
            raise ValueError(f"{key} must be 1-{limit}")
    size = config.get("resolution", [432, 768])
    if (not isinstance(size, list) or len(size) != 2
            or not all(type(v) is int and 64 <= v <= 2160 for v in size)):
        raise ValueError("resolution is [width, height] between 64 and 2160")
    materials = config.get("materials", {})
    if not isinstance(materials, dict) or not materials:
        raise ValueError("Describe at least one material")
    for spec in config.get("objects", []):
        if spec.get("shape") not in SHAPES:
            raise ValueError("Unknown shape: " + str(spec.get("shape")))
        if spec.get("material", "ground") not in materials:
            raise ValueError("Object uses an undeclared material")
    for spec in config.get("lights", []):
        if str(spec.get("type", "sun")).lower() not in LIGHTS:
            raise ValueError("Unknown light: " + str(spec.get("type")))
    for key in ("terrain", "ridge"):
        spec = config.get(key)
        if spec and spec.get("material", "ground") not in materials:
            raise ValueError(f"{key} uses an undeclared material")
    camera = config.get("camera", {})
    for key in ("from", "to", "target"):
        point = camera.get(key)
        if point is not None and (not isinstance(point, list) or len(point) != 3):
            raise ValueError(f"camera {key} is [x, y, z]")
    return True


def fingerprint(config, draft):
    """The description and the builder together: editing either must force a rebuild."""
    digest = sha256(json.dumps(config, sort_keys=True).encode())
    digest.update(b"|draft" if draft else b"|full")
    builder = ROOT/"set_builder.py"
    if builder.is_file():
        digest.update(builder.read_bytes())
    return digest.hexdigest()


def build(description, destination, *, draft=False, blender="blender", timeout=5400):
    """Render the set. An unchanged description with a finished plate is reused."""
    config = (json.loads(Path(description).read_text(encoding="utf-8"))
              if isinstance(description, (str, Path)) else dict(description))
    validate(config)
    destination = Path(destination).absolute()
    if not re.fullmatch("[a-z0-9][a-z0-9-]{0,40}", destination.name):
        raise ValueError("Use a simple lowercase plate folder name")
    stamp = fingerprint(config, draft)
    manifest = destination/"set.json"
    if manifest.is_file():
        kept = json.loads(manifest.read_text(encoding="utf-8"))
        if kept.get("fingerprint") == stamp:
            return dict(kept, cached=True)
    if not shutil.which(blender):
        raise ValueError("Blender is required to build a 3D set")
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.exists():
        shutil.rmtree(destination)
    spec_file = destination.parent/(destination.name+"-set.json")
    spec_file.write_text(json.dumps(config, ensure_ascii=False, indent=2), encoding="utf8")
    try:
        command = [blender, "-b", "--factory-startup", "--disable-autoexec",
                   "--python-exit-code", "1", "--python", str(ROOT/"set_builder.py"),
                   "--", str(spec_file), str(destination)]
        if draft:
            command.append("--draft")
        job = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                             timeout=timeout)
        if job.returncode:
            raise ValueError(job.stdout[-900:].decode(errors="replace"))
    finally:
        spec_file.unlink(missing_ok=True)
    frames = sorted(destination.glob("*.png"))
    if not frames:
        raise ValueError("The set produced no frames")
    result = dict(plate=str(destination), id=config["id"], frames=len(frames),
                  draft=draft, fingerprint=stamp,
                  blend=str(destination/"set.blend"), cached=False)
    manifest.write_text(json.dumps(result, indent=2), encoding="utf8")
    return result
