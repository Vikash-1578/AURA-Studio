"""The case file: black-and-white photographs, amber on what matters, red for danger.

Twenty-nine shots drawn by casefile/shots.js, more.js and lab.js. The brief format, picture making and renderer are
papercraft's; this folder only adds the look. Set "look": "casefile" in the brief.

    python aura.py casefile styles
    python aura.py casefile still casefile/examples/cooper.json renders/case.jpg --media inbox/cooper
    python aura.py casefile render casefile/examples/cooper.json renders/case.mp4 \
        --media inbox/cooper --voice inbox/cooper/voice.wav
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
STYLES = {
    "projector": "Slides dropping into a projector in a dark room",
    "report": "A typed report with a clipped photograph and amber marker",
    "lineup": "A height chart with a name board",
    "pages": "File pages turning over, a photograph on each",
    "contact": "A strip of negatives with a camera hunting along it",
    "flash": "Darkness that a flashbulb opens for a moment",
    "torch": "A torch beam searching a dark photograph",
    "redact": "Blacked-out lines that slide open",
    "bag": "An evidence bag with a written tag",
    "loupe": "A magnifier travelling over the real detail",
    "prints": "An identity card filled in line by line",
    "stamp": "A folder closed by a heavy stamp",
    "cctv": "A wall of security screens, one opening to the full frame",
    "tape": "A reel-to-reel recorder with its waveform and transcript",
    "wanted": "A poster nailed to a wall",
    "exposure": "Two pictures in one body, dissolving slowly",
    "sketch": "A charcoal drawing that scribbles itself in",
    "telex": "A teleprinter message, then the wire photograph",
    "statement": "A handwritten statement on ruled paper",
    "timeline": "Photographs pinned along a thread of years",
    "vhs": "An old video tape with its counter running",
    "tower": "Circles from phone towers closing in on one spot",
    "uv": "An ultraviolet lamp that finds hidden writing",
    "dna": "Bars on a glowing plate and the two that agree",
    "xray": "A film hung on a light box",
    "polygraph": "Pens on moving paper that jump at the answer",
    "milk": "A missing person on the side of a milk carton",
    "microfilm": "Old film racing past and stopping on one page",
    "markers": "Numbered markers set down beside what was found",
}
NEEDS = {"projector": ("items",), "report": ("ground", "sheet", "print", "lines"), "lineup": ("photo", "print"),
         "pages": ("ground", "sheet", "items"), "contact": ("items", "path"), "flash": ("items",),
         "torch": ("photo", "path"), "redact": ("photo", "lines"), "bag": ("ground", "print"),
         "loupe": ("photo", "path"), "prints": ("ground", "sheet", "print", "lines"),
         "stamp": ("ground", "sheet", "print", "stamp"),
         "cctv": ("items",), "tape": ("photo", "print"), "wanted": ("ground", "sheet", "print"),
         "exposure": ("print", "items"), "sketch": ("ground", "sheet", "print"), "telex": ("photo", "lines"),
         "statement": ("ground", "sheet", "title", "notes"), "timeline": ("ground", "items"),
         "vhs": ("items",), "tower": ("photo", "items"), "uv": ("photo", "path", "lines"), "dna": ("photo", "lanes"),
         "xray": ("print",), "polygraph": ("print",), "milk": ("ground", "print"), "microfilm": ("items",), "markers": ("photo", "items")}
UNTIMED = {"microfilm"}


def _mix(a, b, k):
    import cv2
    return cv2.addWeighted(a, 1-k, b, k, 0)


def burn(a, b, p):
    """The frame overexposes to white and the next one cools out of it."""
    import cv2
    frame, heat = (a, p*2) if p < .5 else (b, (1-p)*2)
    return cv2.convertScaleAbs(frame, alpha=1+heat*2.2, beta=heat*heat*190)


def slide(a, b, p):
    """One slide is pushed out by the next, past the dark frame between them."""
    import cv2
    import numpy as np
    h, w = a.shape[:2]
    gap, k = 90, p*p*(3-2*p)
    shift = int(k*(w+gap))
    out = np.zeros_like(a)
    if shift < w:
        out[:, :w-shift] = a[:, shift:]
    at = w+gap-shift
    if at < w:
        out[:, max(0, at):] = b[:, :w-max(0, at)]
    blur = 1+int(70*(1-abs(p-.5)*2))
    return cv2.blur(out, (blur, 1))


def negative(a, b, p):
    """The next photograph shows as its negative before it turns."""
    import cv2
    return _mix(a, cv2.bitwise_not(b), min(1, p*4)) if p < .55 else _mix(cv2.bitwise_not(b), b, min(1, (p-.55)/.45))


def cues(brief):
    out = []
    add = lambda kind, t, gain=.4, over=None: out.append((kind, float(t), gain, over))
    for s in brief["scenes"]:
        cut = s.get("cut") or {}
        kind = cut.get("type", "cut")
        if kind in ("burn", "negative"):
            add("whoosh", s["start"]-.2, .3, .4)
        elif kind != "cut":
            add("rustle", s["start"]-.2, .4)
        for m in s.get("items") or []:
            if m.get("t") is None:
                continue
            if s["style"] == "projector":
                add("slap", m["t"], .6)
                add("tick", m["t"]+.09, .6)
            elif s["style"] == "pages":
                add("rustle", m["t"]-.1, .5)
            elif s["style"] == "flash":
                add("tick", m["t"], .8)
                add("whoosh", m["t"], .4, .45)
        for m in s.get("lines") or []:
            if s["style"] == "redact":
                add("whoosh", m["t"], .32, .3)
                continue
            for j in range(0, len(m["text"]), 2):
                add("tick", m["t"]+j*m.get("step", .03), .26)
            if m.get("mark"):
                add("pen", m.get("at", m["t"]+.6), .3, .3)
        for m in s.get("path") or []:
            add("whoosh", m["t"], .22, .5)
        for m in s.get("words") or []:
            add("slap", m["t"], .34)
        for m in s.get("notes") or []:
            add("pen", m["t"], .45, .5)
        if s["style"] == "cctv" and s.get("pick"):
            add("tick", s["pick"]["t"], .9)
        if s["style"] == "wanted":
            add("slap", s["start"]+.2, .95)
        if s["style"] == "sketch":
            for j in range(9):
                add("pen", s["start"]+.1+j*s.get("over", 1.7)/9, .34, .2)
        if s["style"] == "timeline":
            for m in s["items"]:
                add("slap", m["t"], .5)
        if s["style"] == "telex" and s.get("print"):
            for j in range(20):
                add("tick", s.get("printAt", s["lines"][-1]["t"]+.7)+j*s.get("over", .9)/20, .5)
        if s.get("ring"):
            add("pen", s["ring"]["t"], .4, .4)
        if s.get("stamp"):
            add("slap", s["stamp"]["t"], .95)
    for m in brief.get("sounds") or []:
        add(m["kind"], m["t"], .6*m.get("gain", 1), m.get("over"))
    return out


LOOK = dict(styles=STYLES, needs=NEEDS, timed=("lines", "path", "notes"), untimed=UNTIMED, page=HERE/"page.html", cues=cues, grain=6, shade=.5, flicker=.025,
            cuts={"burn": burn, "slide": slide, "negative": negative})


def command(a):
    import papercraft
    if a.action == "styles":
        return STYLES
    if a.action not in ("setup", "fonts") and json.loads(a.brief.read_text(encoding="utf-8")).get("look") != "casefile":
        raise ValueError('Set "look": "casefile" in this brief')
    return papercraft.command(a)
