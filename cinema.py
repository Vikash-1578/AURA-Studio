"""Reusable cinematic shot building. Topic-free: subjects arrive as scene descriptions.

A scene description names layers, their depth and a camera move. This module turns that
into the timeline schema production.py already renders, so one renderer serves every
subject. See references/cinematography.md for why the move defaults are what they are.
"""
import json
import math
from pathlib import Path

FPS = 30
# Move: camera track builder. A dolly changes perspective because near layers travel
# further than far ones, which is what separates a push from a flat zoom.
MOVES = ("push-in", "pull-back", "track-left", "track-right", "crane-down",
         "crane-up", "drift", "hold")
# Framing: where the subject sits and how tight the shot is. Consecutive shots must
# differ, otherwise the sequence reads as one template repeated.
FRAMINGS = {
    "wide":        dict(zoom=1.00, x=0, y=0),
    "wide-left":   dict(zoom=1.04, x=-78, y=26),
    "wide-right":  dict(zoom=1.04, x=78, y=26),
    "medium":      dict(zoom=1.14, x=0, y=-34),
    "medium-low":  dict(zoom=1.16, x=-46, y=-96),
    "detail":      dict(zoom=1.34, x=42, y=70),
    "detail-high": dict(zoom=1.38, x=-54, y=-120),
}
# A slow push is about 1 to 3 feet over 6 to 10 seconds on a real dolly. Scaled to this
# 720x1280 frame that is a 6 to 14 per cent change, eased in and out at both ends.
TRAVEL = dict(gentle=.06, normal=.11, strong=.18)


def ease_track(start, end, frames, hold_in=.18, hold_out=.22):
    """Keyframes that start and stop softly. An abrupt start reads as a mistake."""
    if frames < 2:
        raise ValueError("A move needs at least two frames")
    lead = max(1, round(frames*hold_in))
    tail = max(1, round(frames*hold_out))
    if lead+tail >= frames:
        lead = tail = max(1, frames//3)
    return [[0, round(start, 5)], [lead, round(start, 5)],
            [frames-1-tail, round(end, 5)], [frames-1, round(end, 5)]]


def camera(move, frames, framing="wide", strength="normal", sway=0.0):
    """Build one camera track in the renderer's own schema."""
    if move not in MOVES:
        raise ValueError("Unknown camera move: " + str(move))
    if framing not in FRAMINGS:
        raise ValueError("Unknown framing: " + str(framing))
    if strength not in TRAVEL or not 0 <= sway <= 40:
        raise ValueError("Unknown move strength or sway outside 0-40")
    base = FRAMINGS[framing]
    travel = TRAVEL[strength]
    zoom, x, y = base["zoom"], float(base["x"]), float(base["y"])
    track = dict(ease="smooth")
    if move == "push-in":
        track["zoom"] = ease_track(zoom, zoom*(1+travel), frames)
    elif move == "pull-back":
        track["zoom"] = ease_track(zoom*(1+travel), zoom, frames)
    elif move in ("track-left", "track-right"):
        shift = 260*travel*(1 if move == "track-right" else -1)
        track["x"] = ease_track(x-shift/2, x+shift/2, frames)
        track["zoom"] = zoom
    elif move in ("crane-down", "crane-up"):
        rise = 300*travel*(1 if move == "crane-down" else -1)
        track["y"] = ease_track(y-rise/2, y+rise/2, frames)
        track["zoom"] = ease_track(zoom, zoom*(1+travel*.35), frames)
    elif move == "drift":
        track["x"] = ease_track(x-120*travel, x+120*travel, frames)
        track["y"] = ease_track(y, y+90*travel, frames)
        track["zoom"] = ease_track(zoom, zoom*(1+travel*.4), frames)
    else:
        track.update(zoom=zoom, x=x, y=y)
    for key, value in (("x", x), ("y", y), ("zoom", zoom)):
        track.setdefault(key, value)
    if sway:  # a breath of handheld, never enough to read as a wobble
        steps = max(4, frames//6)
        track["x"] = [[round(i*(frames-1)/steps), round(_at(track["x"], i*(frames-1)/steps, frames)
                       + sway*math.sin(i*2.1), 4)] for i in range(steps+1)]
    return track


def _at(track, frame, frames):
    if not isinstance(track, list):
        return float(track)
    for (a, x), (b, y) in zip(track, track[1:]):
        if frame <= b:
            span = max(1e-9, b-a)
            return x+(y-x)*max(0, min(1, (frame-a)/span))
    return track[-1][1]


def depths(layers):
    """Assign parallax depth when a layer does not state one: far sky to near detail."""
    ordered = [row for row in layers if "depth" not in row]
    for index, row in enumerate(ordered):
        row["depth"] = round(index/max(1, len(ordered)-1), 3) if len(ordered) > 1 else .5
    return layers


def shot(spec, fps=FPS):
    """One scene description to one renderable scene."""
    seconds = spec.get("seconds", 3.0)
    if not 0.8 <= seconds <= 10:
        raise ValueError("Keep a shot between 0.8 and 10 seconds")
    frames = round(seconds*fps)
    layers = depths([dict(row) for row in spec["layers"]])
    if not layers:
        raise ValueError("A shot needs at least one layer")
    planes = {round(float(row["depth"]), 3) for row in layers}
    moving = spec.get("move", "push-in") != "hold"
    if moving and len(planes) < 2 and not spec.get("flat_reason"):
        raise ValueError(f"Shot {spec.get('id','?')} has one depth plane, so a move would "
                         "read as a flat zoom. Separate the layers or give flat_reason.")
    scene = dict(id=spec["id"], frames=frames, layers=layers,
                 camera=camera(spec.get("move", "push-in"), frames,
                               spec.get("framing", "wide"), spec.get("strength", "normal"),
                               spec.get("sway", 0.0)))
    for key in ("background", "look", "grain", "tear_in", "transition", "shutter"):
        if key in spec:
            scene[key] = spec[key]
    return scene


def build(description, fps=FPS):
    """Whole sequence: validates variety, then emits the renderer's timeline."""
    shots = description["shots"]
    if not 1 <= len(shots) <= 24:
        raise ValueError("Use 1-24 shots")
    seen = []
    scenes = []
    for spec in shots:
        signature = (spec.get("framing", "wide"), spec.get("move", "push-in"))
        if seen and signature == seen[-1] and not spec.get("repeat_reason"):
            raise ValueError(f"Shot {spec['id']} repeats the framing and move of the shot "
                             "before it. Vary one, or give repeat_reason.")
        seen.append(signature)
        scenes.append(shot(spec, fps))
    timeline = dict(schema=1, fps=fps, scenes=scenes)
    for key in ("story", "foley"):
        if key in description:
            timeline[key] = description[key]
    return timeline


def write(description, target, fps=FPS):
    target = Path(target)
    if target.exists() or target.is_symlink():
        raise ValueError("Choose a new timeline path")
    data = build(description, fps)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf8")
    return dict(timeline=str(target), shots=len(data["scenes"]),
                seconds=round(sum(s["frames"] for s in data["scenes"])/fps, 3))
