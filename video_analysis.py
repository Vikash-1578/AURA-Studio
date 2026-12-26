"""Bounded offline measurements for owner-provided clips."""
from array import array
from collections import Counter
import json
import math
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

FPS = 8
BYTES = 64 * 36 * 3
RATE = 8000
THRESHOLD = 0.23  # Legacy experiment baseline
DEFAULT_PROFILE = {"floor": .055, "ratio": 3}


def run(cmd):
    try:
        return subprocess.run(cmd, check=True, capture_output=True, timeout=90).stdout
    except (OSError, subprocess.SubprocessError) as exc:
        raise ValueError("Media probe or decode failed: " + type(exc).__name__) from None


def source(root, name):
    if (not name or any(c in name for c in "/\\:") or
            Path(name).suffix.lower() not in {".mp4", ".mov", ".mkv", ".webm"}):
        raise ValueError("Use a single local MP4, MOV, MKV or WebM filename in inbox/")
    path = root / "inbox" / name
    if path.resolve() != path or not path.is_file():
        raise ValueError("Missing or redirected inbox video")
    return path


def palette(frame):
    pixels = list(zip(frame[::3], frame[1::3], frame[2::3]))
    bins = Counter((r >> 5, g >> 5, b >> 5) for r, g, b in pixels)
    colors = []
    for bucket, count in bins.most_common(4):
        group = [p for p in pixels if tuple(v >> 5 for v in p) == bucket]
        colors.append(dict(rgb="#" + "".join(f"{round(sum(c)/count):02x}" for c in zip(*group)),
                           fraction=round(count / len(pixels), 3)))
    return colors


def levels(samples):
    if not samples:
        return None
    rms = math.sqrt(sum(v*v for v in samples) / len(samples))
    peak = max(abs(v) for v in samples)
    def db(value):
        return round(20 * math.log10(value / 32768), 2) if value else None
    return dict(rms_dbfs=db(rms), peak_dbfs=db(peak), digital_silence=peak == 0)


def peaks(changes, threshold, merge=False):
    groups=[]
    for i,delta in enumerate(changes):
        if i and delta>=threshold:
            if merge and groups and i==groups[-1][-1]+1:
                groups[-1].append(i)
            else:
                groups.append([i])
    return [max(group,key=changes.__getitem__) for group in groups]


def adaptive(changes, floor, ratio):
    from statistics import median
    strong = peaks(changes,.18,True)
    candidates = []
    for i in peaks(changes,floor,True):
        if any(abs(i-j)<=3 for j in strong):
            continue
        nearby = changes[max(1,i-5):i]+changes[i+1:i+6]
        if nearby and changes[i]>=ratio*max(.005,median(nearby)):
            candidates.append(i)
    return sorted(strong+candidates)


def timeline(raw, audio, duration, scores=None, merge=False, profile=None):
    if not raw or len(raw) % BYTES:
        raise ValueError("No complete sampled frames")
    frames = [raw[i:i+BYTES] for i in range(0, len(raw), BYTES)]
    changes = [0.0]
    for i in range(1, len(frames)):
        delta = sum(abs(a-b) for a, b in zip(frames[i-1], frames[i])) / (255 * BYTES)
        changes.append(delta)
    if profile is None and not merge:
        profile = DEFAULT_PROFILE
    cuts = [0]+(adaptive(changes,**profile) if profile else peaks(changes,.18 if merge else THRESHOLD,merge))
    if scores is not None:
        scores.extend(changes)
    scenes = []
    ends = cuts[1:] + [len(frames)]
    for start, end in zip(cuts, ends):
        begin = start / FPS
        stop = min(duration, end / FPS) if end < len(frames) else duration
        if begin >= stop:
            continue
        mid = (start + end - 1) // 2
        inside = changes[start+1:end]
        scenes.append(dict(start_s=begin, end_s=round(stop, 4), duration_s=round(stop-begin, 4),
                           cut_delta=round(changes[start], 4), sample_s=mid/FPS,
                           motion_proxy=round(sum(inside)/len(inside), 4) if inside else None,
                           colors=palette(frames[mid]),
                           audio=levels(audio[round(begin*RATE):round(stop*RATE)])))
    return scenes


def analyze(root, name, seconds=60, extract=False, scores=None, merge=False, profile=None):
    if not 1 <= seconds <= 120:
        raise ValueError("Choose 1 to 120 seconds")
    path = source(root, name)
    ff, probe = shutil.which("ffmpeg"), shutil.which("ffprobe")
    if not ff or not probe:
        raise ValueError("Install FFmpeg and FFprobe for local video analysis")
    flags = ["-v", "error", "-protocol_whitelist", "file", "-format_whitelist",
             "mov,mp4,m4a,3gp,3g2,mj2,matroska,webm"]
    data = json.loads(run([probe, *flags, "-show_entries",
        "stream=index,codec_type,codec_name,width,height,duration,start_time:stream_disposition=attached_pic:format=duration",
        "-of", "json", str(path)]))
    streams = data.get("streams", [])
    video = next((s for s in streams if s["codec_type"] == "video"
                  and not s.get("disposition", {}).get("attached_pic")), None)
    if not video:
        raise ValueError("No video stream")
    track = next((s for s in streams if s["codec_type"] == "audio"), None)
    base = [ff, "-nostdin", "-xerror", *flags, "-i", str(path), "-t", str(seconds)]
    vcmd = base + ["-map", f"0:{video['index']}"]
    sample = f"setpts=PTS-STARTPTS,fps={FPS}:round=up"
    raw = run(vcmd + ["-vf", sample + ",scale=64:36:flags=area", "-frames:v", str(seconds*FPS),
                      "-pix_fmt", "rgb24", "-f", "rawvideo", "pipe:1"])
    duration = float(video.get("duration") or data.get("format", {}).get("duration") or len(raw)/BYTES/FPS)
    if not math.isfinite(duration) or duration <= 0:
        raise ValueError("Invalid duration")
    stop = min(seconds, duration, len(raw)/BYTES/FPS)
    samples = array("h")
    if track:
        samples.frombytes(run(base + ["-map", f"0:{track['index']}", "-ac", "1", "-ar", str(RATE),
                                      "-f", "s16le", "pipe:1"]))
        if sys.byteorder == "big":
            samples.byteswap()
        offset = round((float(track.get("start_time", 0))-float(video.get("start_time", 0))) * RATE)
        offset = max(-seconds*RATE, min(seconds*RATE, offset))
        samples = array("h", [0])*max(offset, 0) + samples[max(-offset, 0):]
    if profile is None and not merge:
        profile = DEFAULT_PROFILE
    scenes = timeline(raw, samples, stop, scores, merge, profile)
    merge = merge or bool(profile)
    report = dict(file=name, width=video["width"], height=video["height"], codec=video["codec_name"],
                  audio_codec=track["codec_name"] if track else None, analyzed_s=stop,
                  sample_fps=FPS, threshold=.18 if merge else THRESHOLD, merge=merge, cuts=len(scenes)-1, scenes=scenes,
                  note="Candidate cuts and pixel change only. Audio is downmixed mono. No speech analysis.")
    if profile:
        report["adaptive"]=profile
    if extract:
        from timeline_view import render
        folder = root / ".aura-local" / "analysis"
        if folder.resolve() != folder:
            raise ValueError("Redirected output folder")
        folder.mkdir(parents=True, exist_ok=True)
        dest = Path(tempfile.mkdtemp(prefix="clip-", dir=folder))
        try:
            chosen = scenes[:12]
            select = "+".join(f"eq(n,{int(s['sample_s']*FPS)})" for s in chosen)
            run(vcmd + ["-vf", sample + ",select='" + select + "',scale=480:480:force_original_aspect_ratio=decrease",
                        "-fps_mode", "vfr", "-frames:v", str(len(chosen)), "-q:v", "3", str(dest/"shot-%02d.jpg")])
            for i, scene in enumerate(chosen, 1):
                file = dest / f"shot-{i:02}.jpg"
                if not file.is_file() or not file.stat().st_size:
                    raise ValueError("Incomplete frame extraction")
                scene["image"] = file.name
            report["folder"] = dest.relative_to(root).as_posix()
            (dest / "timeline.html").write_text(render(report), encoding="utf-8")
            (dest / "report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
        except Exception:
            shutil.rmtree(dest)
            raise
    return report
