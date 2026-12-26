"""Local reference coverage, chapter assembly and observed audience metrics."""
import csv
import json
import math
from pathlib import Path
import re
import subprocess
import tempfile

import aura


def references(root):
    import video_analysis
    notes = (root/"references/index.md").read_text(encoding="utf-8")
    items = []
    for num, key, summary in re.findall(r"(?m)^(\d+)\. \[([\w-]+)\]\([^)]+\) — (.+)$", notes):
        row = dict(id=int(num), code=key, note=summary, status="notes only")
        items.append(row)
        if (root/"inbox"/(key+".mp4")).is_file():
            try:
                row.update(measurements=video_analysis.analyze(root, key+".mp4"),
                           status="sample measured")
            except ValueError as exc:
                row.update(status="unreadable", error=str(exc))
    return dict(items=items, measured=sum(r["status"]=="sample measured" for r in items),
                pending="Review story, speech, asset rights and audience response separately.")


def growth(path):
    rows, seen = [], set()
    with path.open(encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            group = tuple(r[k].strip() for k in ("channel","format","window"))
            key = r["video"].strip()
            if not key or not all(group) or (group,key) in seen:
                raise ValueError("Missing or duplicate video/cohort")
            seen.add((group,key))
            views, shares, subs = (int(r[k]) for k in ("views","shares","subs_gained"))
            duration, average = (float(r[k]) for k in ("duration_s","avg_view_s"))
            if (views <= 0 or duration <= 0 or min(shares,subs) < 0 or average < 0
                    or not all(map(math.isfinite,(duration,average)))):
                raise ValueError("Invalid analytics or no views")
            rows.append(dict(video=key, cohort=group, views=views,
                             average_percent_viewed=round(100*average/duration,2),
                             shares_per_1000=round(1000*shares/views,2),
                             subs_per_1000=round(1000*subs/views,2)))
    if not rows:
        raise ValueError("No observations")
    return dict(observations=sorted(rows,key=lambda r:(r["cohort"],-r["average_percent_viewed"])),
                caveat="Compare within one cohort. Repeat views can exceed 100%. No causal inference.")


def inspect(path):
    proc = subprocess.run(["ffprobe","-v","error","-show_streams","-of","json",path],
                          capture_output=True, timeout=60)
    if proc.returncode:
        raise ValueError("Cannot probe chapter")
    streams = json.loads(proc.stdout)["streams"]
    if [s["codec_type"] for s in streams] != ["video","audio"]:
        raise ValueError("One picture and one audio track required")
    v,a = streams
    seconds = float(v["duration"])
    if (not math.isfinite(seconds) or seconds<=0 or abs(seconds-float(a["duration"]))>.06
            or (v["width"],v["height"],v["r_frame_rate"],a["sample_rate"])!=(720,1280,"30/1","48000")):
        raise ValueError("Expected synced AURA chapters 720x1280 at 30 fps and 48 kHz")
    return seconds


def chapters(paths, dest):
    if not 2<=len(paths)<=30 or dest.suffix.lower()!=".mp4" or dest.exists():
        raise ValueError("Supply 2–30 chapters and a new MP4 path")
    args, filters, entries, total = [], [], [], 0
    for i,p in enumerate(paths):
        if not p.is_file() or p.suffix.lower()!=".mp4":
            raise ValueError("Use local MP4 chapters")
        seconds = inspect(p.resolve())
        entries.append(dict(file=p.name, start_s=round(total,3), seconds=seconds))
        total += seconds
        args.extend(["-i",p.resolve()])
        filters.extend([f"[{i}:v]setpts=PTS-STARTPTS,setsar=1[v{i}]",
                        f"[{i}:a]aformat=channel_layouts=stereo,apad,atrim=duration={seconds},asetpts=PTS-STARTPTS[a{i}]"])
    inputs = "".join(f"[v{i}][a{i}]" for i in range(len(paths)))
    filters.append(inputs+f"concat=n={len(paths)}:v=1:a=1[v][a]")
    with tempfile.TemporaryDirectory(dir=dest.parent) as d:
        out = Path(d)/"preview.mp4"
        result = subprocess.run(["ffmpeg","-v","error","-n",*args,"-filter_complex",";".join(filters),
            "-map","[v]","-map","[a]","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p",
            "-c:a","aac","-b:a","224k","-movflags","+faststart",out])
        if result.returncode or abs(inspect(out)-total)>.06:
            raise ValueError("Chapter render or sync check failed")
        import os
        if os.name == "nt":
            os.rename(out, dest)
        else:
            os.link(out, dest)
    return dict(chapters=entries, seconds=round(total,3), preview=str(dest), publish=False)
