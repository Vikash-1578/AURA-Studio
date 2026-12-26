"""Build, decode and benchmark the local Tide animation reel."""
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

import production


def timeline(flat):
    from tide import PLATES
    scenes = []
    for i,key in enumerate(PLATES):
        if flat and key=="knot":
            continue
        scenes.append(dict(id=key,frames=72,tear_in=10 if i else 0,
                           transition="iris" if i in (2,4) else "tear",
                           layers=[dict(kind="tide",preset=key)]))
    return dict(schema=1,fps=24,scenes=scenes)


def benchmark(folder,spec):
    import numpy as np
    from PIL import Image
    raw = subprocess.check_output(["ffmpeg","-nostdin","-v","error","-xerror","-i",folder/"Tide.mp4",
        "-vf","scale=144:256:flags=area","-fps_mode","passthrough","-pix_fmt","rgb24",
        "-f","rawvideo","pipe:1"],timeout=90)
    frames = np.frombuffer(raw,np.uint8).reshape(-1,256,144,3)
    scenes = spec["scenes"]
    if len(frames)!=sum(s["frames"] for s in scenes):
        raise ValueError("Frame count mismatch")
    sheet = Image.new("RGB",(144*len(scenes),256*3))
    offset, checks = 0, {}
    for i,scene in enumerate(scenes):
        stop = offset+scene["frames"]
        clip = frames[offset+scene["tear_in"]:stop]
        for row,idx in enumerate((3,len(clip)//2,-4)):
            sheet.paste(Image.fromarray(clip[idx]),(144*i,256*row))
        luma = clip.astype(np.float32) @ np.array([.299,.587,.114],np.float32)
        contrast = float(luma.std(axis=(1,2)).min())
        change = float(np.abs(np.diff(luma,axis=0)).mean())
        checks[scene["id"]] = dict(frames=scene["frames"],minimum_contrast=round(contrast,3),
                                   mean_motion=round(change,3),passed=contrast>=12 and change>=.08)
        offset = stop
    sheet.save(folder/"frames.jpg",quality=95)
    result = dict(frames=len(frames),seconds=len(frames)/spec["fps"],checks=checks,
                  passed=all(row["passed"] for row in checks.values()))
    (folder/"benchmark.json").write_text(json.dumps(result,indent=2),encoding="utf8")
    return result


def run(destination,flat=False):
    try:
        import cv2
        import numpy
        import PIL
    except ImportError as exc:
        raise ValueError("Install requirements-lab.txt") from exc
    dest = Path(destination).absolute()
    if dest.exists() or dest.is_symlink():
        raise ValueError("Choose a new animation folder")
    for exe in (["ffmpeg","ffprobe"] if flat else ["ffmpeg","ffprobe","blender"]):
        if not shutil.which(exe):
            raise ValueError("Missing "+exe)
    dest.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        out = Path(tmp).resolve()/"study"
        out.mkdir()
        spec = timeline(flat)
        scene = out/"timeline.json"
        scene.write_text(json.dumps(spec,indent=2),encoding="utf8")
        if not flat:
            script = Path(__file__).resolve().with_name("tide_blender.py")
            job = subprocess.run(["blender","-b","--factory-startup","--disable-autoexec",
                                  "--python-exit-code","1","--python",script,"--",out/"forms"],
                                 stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
            if job.returncode or not (out/"forms/Tide.blend").is_file():
                raise ValueError("Blender failed. "+job.stdout[-900:].decode(errors="replace"))
        production.render(scene,out/"Tide.mp4")
        report = benchmark(out,spec)
        out.rename(dest)
    return dict(folder=str(dest.resolve()),**report)
