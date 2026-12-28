"""Paper sounds made from noise and timed from the brief, mixed under a narration.

Every rip, slap and rustle comes from a cut or an entrance the brief already lists, so a
moved scene moves its sound. No samples and no downloads.
"""
from pathlib import Path
import subprocess
import wave

import numpy as np

RATE = 48000


def _band(x, low, high):
    f = np.fft.rfftfreq(len(x), 1/RATE)
    shape = 1/(1+(low/np.maximum(f, 1e-3))**4)/(1+(f/high)**4)
    return np.fft.irfft(np.fft.rfft(x)*shape, len(x))


def _peak(x):
    return x/max(1e-9, np.abs(x).max())


def make(kind, over=None, seed=1):
    """One effect as a mono array peaking at 1."""
    rng = np.random.default_rng(seed)
    size = lambda s: int((over or s)*RATE)
    if kind == "rip":
        n = size(.42)
        x = _band(rng.normal(size=n), 900, 9000)
        burst = np.repeat(rng.random(n//180+1)**3, 180)[:n]
        return _peak(x*(.25+burst*2)*np.sin(np.linspace(0, np.pi, n))**.6)
    if kind == "rustle":
        n = size(.5)
        x = _band(rng.normal(size=n), 500, 5000)
        burst = np.repeat(rng.random(n//700+1)**2, 700)[:n]
        return _peak(x*np.convolve(burst, np.ones(300)/300, "same")*np.sin(np.linspace(0, np.pi, n)))
    if kind == "slap":
        n = size(.16)
        t = np.arange(n)/RATE
        return _peak(np.sin(2*np.pi*(95-160*t)*t)*np.exp(-t*30)+.35*_peak(_band(rng.normal(size=n), 700, 6000))*np.exp(-t*60))
    if kind == "tick":
        n = size(.05)
        return _peak(_band(rng.normal(size=n), 1500, 8000)*np.exp(-np.arange(n)/RATE*120))
    if kind == "pen":
        n = size(.4)
        return _peak(_band(rng.normal(size=n), 1800, 7000)*(.4+.6*np.abs(np.sin(np.linspace(0, 16, n))))*np.sin(np.linspace(0, np.pi, n))**.4)
    if kind == "ping":
        t = np.arange(size(1.1))/RATE
        return _peak(np.sin(2*np.pi*1180*t)*np.exp(-t*5)+.4*np.sin(2*np.pi*2360*t)*np.exp(-t*9))
    if kind == "step":
        n = size(.13)
        t = np.arange(n)/RATE
        return _peak(_band(rng.normal(size=n), 180, 1500)*np.exp(-t*42)+.6*np.sin(2*np.pi*78*t)*np.exp(-t*38))
    if kind == "engine":
        n = size(1.2)
        t = np.arange(n)/RATE
        return _peak((_peak(_band(rng.normal(size=n), 60, 420))+.35*np.sin(2*np.pi*92*t)*(1+.4*np.sin(2*np.pi*11*t)))*np.minimum(1, np.minimum(t, t[::-1])/.25))
    if kind == "whoosh":
        n = size(.6)
        return _peak(_band(rng.normal(size=n), 250, 2200)*np.sin(np.linspace(0, np.pi, n))**2)
    if kind == "thunder":
        n = size(2.3)
        t = np.arange(n)/RATE
        body = _peak(_band(rng.normal(size=n), 20, 160)*np.exp(-t*1.5)*(1+.6*np.sin(2*np.pi*3.1*t)))
        return _peak(body+.35*_peak(_band(rng.normal(size=n), 300, 3500)*np.exp(-t*14)))
    if kind == "rain":
        n = size(2)
        return _peak(_band(rng.normal(size=n), 1200, 9000)*np.sin(np.linspace(0, np.pi, n))**.4)*.4
    raise ValueError("Unknown paper sound: "+str(kind))


def cues(brief):
    """(kind, time, gain, length) for everything the brief makes audible."""
    out = []
    add = lambda kind, t, gain=.4, over=None: out.append((kind, float(t), gain, over))
    for i, s in enumerate(brief["scenes"]):
        cut = s.get("cut") or {}
        kind, over = cut.get("type", "cut"), cut.get("over", .4)
        if kind != "cut":
            name, gain = {"rip": ("rip", .5), "peel": ("rustle", .5), "sweep": ("whoosh", .42), "drop": ("slap", .45)}[kind]
            add(name, s["start"]-(over/2 if kind != "drop" else -.1), gain, over if kind != "drop" else None)
        for key in ("items", "words", "type", "pins"):
            for m in s.get(key) or []:
                if m.get("t") is not None and m["t"] > s["start"]+.05:
                    add("slap", m["t"], .4)
        for key in ("marks", "strings", "routes"):
            for m in s.get(key) or []:
                add("pen", m["t"], .24, m.get("over"))
        for m in s.get("items") or []:
            if m.get("cross"):
                add("pen", m["cross"], .32, .3)
        for m in s.get("notes") or []:
            if s["style"] == "ransom":
                for j in range(len(m["text"].replace(" ", "").replace("\n", ""))):
                    add("tick", m["t"]+j*m.get("step", .045), .3)
            else:
                add("pen", m["t"], .22, m.get("over", .5))
        if s.get("stamp"):
            add("slap", s["stamp"]["t"], .75)
        for key, name in (("steps", "pen"), ("bars", "whoosh")):
            for m in s.get(key) or []:
                add(name, m["t"], .34, .45)
        if s.get("bubble"):
            add("slap", s["bubble"]["t"], .4)
        if s["style"] == "wall":
            for j in range(4):
                add("rip", s.get("tear", s["start"]+1.1)+j*.17, .42, .3)
        craft = {"quill": ("rustle", 7, .2), "weave": ("whoosh", 8, .24), "cutaway": ("rip", 5, .3), "star": ("rustle", 5, .3)}
        if s["style"] in craft:
            kind, count, gain = craft[s["style"]]
            for j in range(count):
                add(kind, s["start"]+.1+j*s.get("over", 1.5)/count, gain, .3)
        if s["style"] == "kirigami":
            add("rustle", s["start"]+.2, .5, .8)
        if s["style"] == "emboss":
            add("slap", s.get("press", s["start"]+.55), .95)
        if s["style"] == "flipbook":
            for j in range(int((s["end"]-s["start"]-.25)/.1333)):
                add("tick", s["start"]+.15+j*.1333, .5)
        if s["style"] == "mosaic":
            for j in range(24):
                add("tick", s["start"]+.12+j*s.get("over", 1.5)/24, .42)
        for key, name in (("turn", "rustle"), ("open", "rustle"), ("close", "slap"), ("lift", "whoosh")):
            if s.get(key) is not None:
                add(name, s[key]+(.5 if key == "close" else 0), .5 if key != "lift" else .3)
        if s["style"] == "calendar":
            n = abs(s["to"]-s["from"])
            first, last = s.get("first", s["start"]+.12), s.get("rest", s["end"]-.35)
            for j in range(n):
                add("rip", first+(last-first)*(j/n)**.8, .26, .14)
        if s["style"] == "mapjoin":
            for j in range(6):
                add("slap", s["start"]+.3+j*s.get("step", .09), .22)
    for m in brief.get("sounds") or []:
        add(m["kind"], m["t"], .6*m.get("gain", 1), m.get("over"))
    return out


def _read(path, seconds):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-t", str(seconds), "-ac", "1", "-ar", str(RATE), "-f", "s16le", "-"],
                         check=True, capture_output=True, timeout=120).stdout
    return np.frombuffer(raw, np.int16).astype(np.float64)/32768


def mix(brief, output, voice=None, listed=None):
    """Write one stereo WAV near -14 LUFS. Effects duck while the narrator speaks."""
    total = float(brief["scenes"][-1]["end"])
    n = int(total*RATE)
    bed = np.zeros((n, 2))
    for j, (kind, t, gain, over) in enumerate((listed or cues)(brief)):
        x = make(kind, over, j+1)
        i = max(0, int(t*RATE))
        x = x[:max(0, n-i)]
        pan = ((j*7) % 5-2)/8
        bed[i:i+len(x), 0] += x*gain*(1-max(0, pan))
        bed[i:i+len(x), 1] += x*gain*(1+min(0, pan))
    t = np.arange(n)/RATE
    low = sum(np.sin(2*np.pi*f*t+p) for f, p in ((55, 0), (82.4, 1), (110.2, 2)))*.02*(1+.5*np.sin(np.pi*t))
    bed += low[:, None]
    if voice:
        v = _read(voice, total)
        v = np.pad(v, (0, max(0, n-len(v))))[:n]
        level = np.convolve(np.abs(v), np.ones(4800)/4800, "same")
        out = _peak(v)[:, None]*.8+bed*.6*(1-.45*np.clip(level/.06, 0, 1))[:, None]
    else:
        out = bed
    fade = int(.2*RATE)
    out[-fade:] *= np.linspace(1, 0, fade)[:, None]
    raw = Path(output).with_suffix(".raw.wav")
    with wave.open(str(raw), "wb") as f:
        f.setnchannels(2)
        f.setsampwidth(2)
        f.setframerate(RATE)
        f.writeframes((np.clip(out/max(1e-9, np.abs(out).max())*.95, -1, 1)*32767).astype("<i2").tobytes())
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(raw), "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", str(RATE), str(output)], check=True, timeout=300)
    raw.unlink()
    return Path(output)
