"""Local speaker animation, keyed scene and resumable Cycles batches."""
from pathlib import Path
from math import radians,pi,sin,exp
import json
import hashlib
import subprocess
import shutil
import product

ROOT=Path(__file__).resolve().parent
KEYS=(1,36,61,85,125,161,192)


def pose(f):
    if not 1<=f<=192:
        raise ValueError("Invalid frame")
    def smooth(a,b):
        t=max(0,min(1,(f-a)/(b-a)))
        return t*t*(3-2*t)
    spread=smooth(39,82)-smooth(100,142)
    if f<=36:
        p=smooth(1,36)
        distance,height,angle=7.6+3*p,67-28*p,-27+36*p
    elif f<=144:
        p=smooth(37,144)
        distance,height,angle=13.2+3.7*spread,31-12*spread,-21+44*p
    else:
        p=smooth(145,192)
        distance,height,angle=10.8+2.1*p,57-27*p,21-28*p
    time=max(0,(f-145)/24)
    motion=.057*exp(-1.45*time)*sin(2*pi*3*time)
    return [distance,radians(height),radians(angle),radians(9*sin(f/35)),spread,motion]


def run(destination,preview=False,cpu=False):
    try:
        import PIL
        if not preview:
            import numpy
    except ImportError as exc:
        raise ValueError("Install Pillow and NumPy before rendering") from exc
    if not preview and not all(shutil.which(n) for n in ("ffmpeg","ffprobe")):
        raise ValueError("Install FFmpeg and FFprobe for final export")
    blender=shutil.which("blender")
    if not blender:
        raise ValueError("Blender is required")
    folder=Path(destination)
    if folder.is_symlink():
        raise ValueError("Redirected output")
    folder=folder.resolve()
    cfg=dict(frames=192,width=360 if preview else 720,samples=3 if preview else 8,
             gpu=not cpu,poses=[pose(i) for i in range(1,193)])
    scene=ROOT/"speaker_scene.py"
    signature=hashlib.sha256(scene.read_bytes()+json.dumps(cfg).encode()).hexdigest()
    marker=folder/"signature.txt"
    if folder.exists():
        if not marker.is_file() or marker.is_symlink() or marker.read_text()!=signature:
            raise ValueError("Choose a new folder for changed code or quality")
        if any(p.is_symlink() for p in folder.iterdir()):
            raise ValueError("Redirected output")
    else:
        folder.mkdir(parents=True)
        marker.write_text(signature)
    selected=sorted(set(product.missing(cfg,folder)).intersection(KEYS if preview else range(1,193)))
    if selected or not (folder/"Pulse.blend").exists():
        (folder/"job.json").write_text(json.dumps(dict(cfg,selected=selected)))
        with (folder/"blender.log").open("a",encoding="utf8") as log:
            proc=subprocess.run([blender,"-b","--factory-startup","--disable-autoexec","--python-exit-code","1",
                                 "-P",str(scene),"--",str(folder.resolve())],stdout=log,stderr=subprocess.STDOUT)
        if proc.returncode or set(selected).intersection(product.missing(cfg,folder)) or not (folder/"Pulse.blend").is_file():
            raise ValueError("Inspect blender.log, then retry the same job")
    if not preview and not (folder/"reel.mp4").exists():
        from pulse_finish import finish
        finish(folder)
    if not preview and not (folder/"explore.html").exists():
        from pulse_view import build
        build(folder,folder/"explore.html")
    return dict(rendered=len(selected),folder=str(folder),preview=preview,
                output="Pulse.blend" if preview else "reel.mp4")
