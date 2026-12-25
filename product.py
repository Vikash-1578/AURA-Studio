"""Create or resume a local Blender can study from a constrained JSON spec."""
import hashlib
import json
import math
from pathlib import Path
import re
import shutil
import subprocess

HERE = Path(__file__).resolve().parent


def validate(cfg):
    if not isinstance(cfg, dict):
        raise ValueError("Expected a product object")
    if "headline" in cfg and (not isinstance(cfg["headline"],str) or not cfg["headline"].strip()
                              or len(cfg["headline"]) > 40 or not cfg["headline"].isprintable()):
        raise ValueError("Invalid headline")
    for name, maximum in (("brand", 12), ("flavour", 32), ("volume", 12)):
        text = cfg.get(name)
        if not isinstance(text, str) or not text.strip() or len(text) > maximum or not text.isprintable():
            raise ValueError("Invalid text: " + name)
    for name in ("body", "cream", "ink"):
        if not re.fullmatch("#[0-9a-fA-F]{6}", str(cfg.get(name))):
            raise ValueError("Expected #RRGGBB for " + name)
    for name, maximum in (("frames", 1440), ("width", 1080), ("samples", 128), ("fps", 60)):
        if type(cfg.get(name)) is not int or not 1 <= cfg[name] <= maximum:
            raise ValueError("Invalid " + name)
    if cfg["width"] < 90 or cfg["width"] % 18 or cfg["fps"] not in (24, 25, 30, 60):
        raise ValueError("Use a width divisible by 18 and 24, 25, 30 or 60 fps")
    if not isinstance(cfg.get("shots"), list):
        raise ValueError("Expected a list of shots")
    cursor = 1
    for start, end, first, last in cfg["shots"]:
        if type(start) is not int or type(end) is not int or start != cursor or end <= start:
            raise ValueError("Shots must be contiguous and contain at least two frames")
        for pose in (first, last):
            if (len(pose) != 6 or any(type(v) not in (float, int) or not math.isfinite(v)
                                      or abs(v) > 1000 for v in pose) or pose[1] <= 0):
                raise ValueError("Invalid six-value camera pose")
        cursor = end + 1
    if cursor != cfg["frames"] + 1:
        raise ValueError("Shot coverage differs from total frames")


def prepare(cfg, folder):
    from can_label import label
    validate(cfg)
    payload = json.dumps(cfg, sort_keys=True, allow_nan=False).encode()
    h = hashlib.sha256(payload)
    for src in ("blender_product.py", "can_label.py", "night_art.py", "product_finish.py"):
        h.update((HERE/src).read_bytes())
    signature = h.hexdigest()
    marker = folder/"aura-job.json"
    if folder.exists():
        if not marker.is_file() or json.loads(marker.read_text(encoding="utf-8"))["signature"] != signature:
            raise ValueError("Choose a new directory for different inputs or code")
        for child in folder.iterdir():
            if child.resolve() != child:
                raise ValueError("Redirected job file")
    else:
        folder.mkdir(parents=True)
        marker.write_text(json.dumps(dict(signature=signature, spec=cfg), indent=2), encoding="utf-8")
    target = folder/"label.png"
    if not target.exists():
        label(cfg, target)
    digest = hashlib.sha256(target.read_bytes()).hexdigest()
    check = folder/"label.sha256"
    if check.exists() and check.read_text() != digest:
        raise ValueError("Label changed. Start a new job to avoid mixing different artwork")
    check.write_text(digest)


def missing(cfg, folder):
    from PIL import Image
    result = []
    for n in range(1, cfg["frames"]+1):
        try:
            with Image.open(folder/f"frame-{n:04}.png") as im:
                if im.format != "PNG" or im.size != (cfg["width"], cfg["width"]*16//9):
                    raise ValueError("Wrong frame format")
                im.verify()
        except (OSError, ValueError, SyntaxError):
            result.append(n)
    return result


def run(spec, destination, cpu=False, preview=False):
    try:
        import PIL
    except ModuleNotFoundError as exc:
        raise ValueError("Install requirements-render.txt") from exc
    blender = shutil.which("blender")
    if not blender or not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        raise ValueError("Need Blender, FFmpeg and FFprobe on PATH")
    cfg = json.loads(Path(spec).read_text(encoding="utf-8-sig"))
    validate(cfg)
    if preview:
        cfg.update(width=360, samples=3)
    cfg["gpu"] = not cpu
    folder = Path(destination).resolve()
    prepare(cfg, folder)
    selected = missing(cfg, folder)
    if preview:
        selected = sorted(set(selected) & {(start+end)//2 for start,end,*_ in cfg["shots"]})
    save_blend = not (folder/"product.blend").exists()
    if selected or save_blend:
        job = dict(cfg, render_frames=selected, save_blend=save_blend)
        (folder/"job.json").write_text(json.dumps(job), encoding="utf-8")
        cmd = [blender, "-b", "--factory-startup", "--disable-autoexec", "--python-exit-code",
               "1", "-P", str(HERE/"blender_product.py"), "--", str(folder)]
        with (folder/"blender.log").open("a",encoding="utf-8") as log:
            result = subprocess.run(cmd, stdout=log, stderr=subprocess.STDOUT)
        if result.returncode or set(selected).intersection(missing(cfg, folder)):
            raise ValueError("Blender failed. Inspect blender.log and retry the same job.")
    if not (folder/"product.blend").is_file():
        raise ValueError("Missing Blender project")
    if not preview:
        from product_finish import finish
        finish(cfg, folder)
    return dict(folder=str(folder), rendered=len(selected), preview=preview,
                frames=cfg["frames"], output="product.blend" if preview else "reel.mp4")
