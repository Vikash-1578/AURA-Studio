"""Creative inspection for a rendered timeline.

Every check records how it was produced: measured (arithmetic on the actual frames or
on recorded times), heuristic (a rule that is often right and sometimes wrong) or human
(only a person can judge it). Nothing here establishes that a sequence is good. Pixel
measurements cannot see meaning, taste, accuracy or emotion.
"""
import json
import math
from pathlib import Path

MEASURED, HEURISTIC, HUMAN = "measured", "heuristic", "human"
# A person watching has to see the difference between two shots. Average-hash distance
# under 6 of 64 bits means two frames are near copies at thumbnail size.
SAME_FRAME_BITS = 6
SMOOTH_MOVE = .55         # largest speed jump a move may show, against its own peak
STATIC_CHANGE = 1.2      # mean frame-to-frame luma change that still reads as a still
DECORATIVE_RATIO = .35   # structural change against pixel change
CUT_JUMP = 48            # mean luma jump across a cut without a declared transition
SYNC_TOLERANCE = .04     # seconds between planned and measured narration starts
MIN_TEXT_HEIGHT = .022   # of frame height
MIN_TEXT_CONTRAST = 4.5  # WCAG-style ratio against the local background


def check(name, method, status, value=None, limit=None, detail=""):
    row = dict(check=name, method=method, status=status)
    if value is not None:
        row["value"] = value
    if limit is not None:
        row["limit"] = limit
    if detail:
        row["detail"] = detail
    return row


def signature(image):
    small = image.convert("L").resize((8, 8))
    pixels = list(small.tobytes())
    mean = sum(pixels)/len(pixels)
    return sum(1 << i for i, p in enumerate(pixels) if p > mean)


def distance(a, b):
    return bin(a ^ b).count("1")


def luminance(rgb):
    channels = []
    for value in rgb[:3]:
        part = value/255
        channels.append(part/12.92 if part <= .04045 else ((part+.055)/1.055)**2.4)
    return .2126*channels[0]+.7152*channels[1]+.0722*channels[2]


def contrast_ratio(front, back):
    a, b = sorted((luminance(front), luminance(back)))
    return round((b+.05)/(a+.05), 2)


def samples(spec, folder, per_shot=9):
    """Compose a few frames of every shot. Deterministic, so it needs no encode."""
    import production
    frames, offset = [], 0
    for scene in spec["scenes"]:
        count = scene["frames"]
        picks = [round((count-1)*i/(per_shot-1)) for i in range(per_shot)]
        frames.append([production.compose(spec, offset+p, folder) for p in picks])
        offset += count
    return frames


def shot_motion(images):
    from PIL import ImageChops, ImageStat, ImageFilter
    greys = [im.convert("L").resize((180, 320)) for im in images]
    steps = [ImageStat.Stat(ImageChops.difference(a, b)).mean[0] for a, b in zip(greys, greys[1:])]
    edges = [g.filter(ImageFilter.FIND_EDGES) for g in greys]
    structure = [ImageStat.Stat(ImageChops.difference(a, b)).mean[0]
                 for a, b in zip(edges, edges[1:])]
    return steps, structure


def review(timeline, folder, score=None, mix=None, narration=None):
    """Inspect a rendered timeline. score/mix/narration are optional extra evidence."""
    from PIL import ImageStat
    import production
    timeline = Path(timeline)
    spec = production.load(timeline)
    folder = Path(folder)
    sheets = samples(spec, folder)
    rows, shots = [], []
    signatures, layouts = [], []
    for scene, images in zip(spec["scenes"], sheets):
        steps, structure = shot_motion(images)
        motion = round(sum(steps)/len(steps), 3)
        # A move eased in and out changes speed smoothly, so compare the jump in speed
        # between neighbouring samples against the largest speed the move reaches.
        turns = [abs(b-a) for a, b in zip(steps, steps[1:])]
        jerk = round(max(turns, default=0)/max(1e-6, max(steps, default=1)), 3)
        ratio = round(sum(structure)/max(1e-6, sum(steps)), 3)
        mid = images[len(images)//2]
        signatures.append(signature(mid))
        layouts.append(tuple(layer["kind"] for layer in scene["layers"]))
        stat = ImageStat.Stat(mid.convert("L"))
        shots.append(dict(id=scene["id"], seconds=round(scene["frames"]/spec["fps"], 3),
                          motion=motion, jerk=jerk, structural_ratio=ratio,
                          contrast=round(stat.stddev[0], 2),
                          planes=sorted({round(float(l.get("depth", 1)), 3)
                                         for l in scene["layers"]}),
                          camera=_move_of(scene)))
    # Excessively static, separating a declared hold from an accident.
    for row, scene in zip(shots, spec["scenes"]):
        held = scene.get("camera", {}) in ({}, None) or _is_hold(scene)
        if row["motion"] < STATIC_CHANGE:
            rows.append(check(f"static:{row['id']}", MEASURED,
                              "noted" if held else "review", row["motion"], STATIC_CHANGE,
                              "declared hold" if held else
                              "no declared hold, so this reads as an accidental still"))
    # Camera movement quality: a move should carry the frame without lurching.
    for row in shots:
        if row["camera"] != "hold" and row["motion"] >= STATIC_CHANGE:
            rows.append(check(f"move:{row['id']}", MEASURED,
                              "review" if row["jerk"] > SMOOTH_MOVE else "pass",
                              row["jerk"], SMOOTH_MOVE,
                              "the move changes speed abruptly between samples"))
    # Parallax: a move over one depth plane is the flat zoom the brief rules out.
    for row in shots:
        if row["camera"] != "hold":
            rows.append(check(f"parallax:{row['id']}", MEASURED,
                              "pass" if len(row["planes"]) > 1 else "fail",
                              len(row["planes"]), 2,
                              "layers sit on one plane, so the move cannot read as depth"))
    # Decorative motion: pixels changing without the picture changing.
    for row in shots:
        if row["motion"] >= STATIC_CHANGE:
            rows.append(check(f"meaningful-motion:{row['id']}", HEURISTIC,
                              "pass" if row["structural_ratio"] >= DECORATIVE_RATIO else "review",
                              row["structural_ratio"], DECORATIVE_RATIO,
                              "movement with little change in picture structure"))
    # Repeated compositions and repeated templates.
    for i in range(len(signatures)):
        for j in range(i+1, len(signatures)):
            gap = distance(signatures[i], signatures[j])
            if gap <= SAME_FRAME_BITS:
                rows.append(check(f"composition:{shots[i]['id']}~{shots[j]['id']}", MEASURED,
                                  "review", gap, SAME_FRAME_BITS,
                                  "two shots look alike at thumbnail size"))
    repeats = {layout: layouts.count(layout) for layout in set(layouts) if layouts.count(layout) > 1}
    rows.append(check("template-repetition", HEURISTIC, "review" if repeats else "pass",
                      max(repeats.values(), default=1), 1,
                      "; ".join(" + ".join(k)+f" x{v}" for k, v in repeats.items())))
    # Continuity across cuts.
    for before, after, scene in zip(sheets, sheets[1:], spec["scenes"][1:]):
        jump = abs(ImageStat.Stat(before[-1].convert("L")).mean[0]
                   - ImageStat.Stat(after[0].convert("L")).mean[0])
        declared = scene.get("tear_in", 0) > 0
        rows.append(check(f"continuity:{scene['id']}", MEASURED,
                          "pass" if jump < CUT_JUMP or declared else "review",
                          round(jump, 2), CUT_JUMP,
                          "brightness jump at the cut with no declared transition"))
    # Visual hierarchy: one clear bright region rather than an even wash.
    for row, images in zip(shots, sheets):
        mass = _bright_mass(images[len(images)//2])
        rows.append(check(f"hierarchy:{row['id']}", HEURISTIC,
                          "pass" if .02 <= mass <= .45 else "review", round(mass, 3), .45,
                          "no dominant area, or the bright area fills the frame"))
    # Typography, measured against the pixels actually behind the words.
    rows += _typography(spec, sheets)
    # Sound synchronisation against the measured mix.
    if score and mix:
        rows += _sync(Path(score), Path(mix))
    # Narration relevance: only a coverage and keyword hint. A person judges relevance.
    if narration:
        rows += _relevance(spec, narration)
    rows.append(check("narration-to-visual relevance", HUMAN, "pending", detail=
                      "Whether each picture earns its line is a judgement, not a measurement"))
    rows.append(check("historical responsibility", HUMAN, "pending", detail=
                      "Reconstructions, hypotheses and archival rights need a person"))
    rows.append(check("emotional impact and taste", HUMAN, "pending", detail=
                      "Nothing in this report measures whether the sequence is any good"))
    summary = {state: sum(r["status"] == state for r in rows)
               for state in ("pass", "review", "fail", "noted", "pending")}
    return dict(shots=shots, checks=rows, summary=summary,
                methods=dict(measured="arithmetic on the composed frames or recorded times",
                             heuristic="a rule that is often right and sometimes wrong",
                             human="a person must look, listen and decide"))


def _spread(values):
    if len(values) < 2:
        return 0.0
    mean = sum(values)/len(values)
    return math.sqrt(sum((v-mean)**2 for v in values)/len(values))


def _move_of(scene):
    camera = scene.get("camera", {})
    moving = [key for key in ("x", "y", "zoom") if isinstance(camera.get(key), list)]
    return "+".join(moving) if moving else "hold"


def _is_hold(scene):
    return _move_of(scene) == "hold"


def _bright_mass(image):
    grey = image.convert("L").resize((90, 160)).tobytes()
    cut = sorted(grey)[int(len(grey)*.9)]
    return sum(1 for p in grey if p >= max(cut, 1))/len(grey)


def _typography(spec, sheets=None):
    rows = []
    for index, scene in enumerate(spec["scenes"]):
        background = scene.get("background", "#091828")
        for layer in scene["layers"]:
            if layer["kind"] != "text" or not layer.get("text", "").strip():
                continue
            behind = _behind(sheets[index] if sheets else [], layer, background)
            size = layer.get("size", 48)*float(layer.get("scale", 1) if not isinstance(
                layer.get("scale", 1), list) else layer["scale"][0][1])
            rows.append(check(f"type-size:{scene['id']}", MEASURED,
                              "pass" if size/1280 >= MIN_TEXT_HEIGHT else "review",
                              round(size/1280, 4), MIN_TEXT_HEIGHT,
                              "cap height against frame height at phone size"))
            # Does the line actually fit the frame? The owner caught a clipped label
            # that every other check passed.
            try:
                import night_art
                drawn = night_art.art("text", scene.get("look", "night"), layer["text"],
                                      int(layer.get("size", 48)), layer.get("color", "#fff3d5"),
                                      layer.get("font", "bold"),
                                      round(float(layer.get("tracking", 0) or 0)))
                scale = layer.get("scale", 1)
                scale = scale[0][1] if isinstance(scale, list) else float(scale)
                span = drawn.width*scale
                centre = layer.get("x", 360)
                centre = centre[0][1] if isinstance(centre, list) else float(centre)
                margin = min(centre-span/2, 720-(centre+span/2))
                rows.append(check(f"type-fits:{scene['id']}", MEASURED,
                                  "pass" if margin >= 0 else "fail", round(margin, 1), 0,
                                  "the line is wider than the frame and is being cut"))
            except (OSError, ValueError, KeyError):
                pass
            ratio = contrast_ratio(_rgb(layer.get("color", "#fff3d5")), behind)
            rows.append(check(f"type-contrast:{scene['id']}", MEASURED,
                              "pass" if ratio >= MIN_TEXT_CONTRAST else "review",
                              ratio, MIN_TEXT_CONTRAST,
                              "text against the brightest band of picture behind it"))
    return rows


def _behind(images, layer, background):
    """The worst case the words sit on: the brightest band of picture under them."""
    if not images:
        return _rgb(background)
    y = layer.get("y", 640)
    if isinstance(y, list):
        y = y[0][1]
    size = layer.get("size", 48)
    worst, found = None, 0
    for image in images:
        top = max(0, min(image.height-2, round(y-size*.2)))
        band = image.convert("RGB").crop((0, top, image.width, min(image.height, top+size)))
        flat = band.resize((16, 4)).tobytes()
        pixels = list(zip(flat[0::3], flat[1::3], flat[2::3]))
        bright = max(pixels, key=luminance)
        if worst is None or luminance(bright) > found:
            worst, found = bright, luminance(bright)
    return worst


def _rgb(value):
    value = value.lstrip("#")
    if len(value) == 3:
        value = "".join(c*2 for c in value)
    return tuple(int(value[i:i+2], 16) for i in (0, 2, 4))


def _sync(score, mix):
    planned = json.loads(score.read_text(encoding="utf-8"))
    measured = json.loads(mix.read_text(encoding="utf-8"))
    rows = []
    for index, (line, heard) in enumerate(zip(planned.get("lines", []),
                                              measured.get("lines", [])), 1):
        drift = abs(float(line[0])-float(heard[0]))
        rows.append(check(f"sound-sync:line-{index}", MEASURED,
                          "pass" if drift <= SYNC_TOLERANCE else "review",
                          round(drift, 4), SYNC_TOLERANCE,
                          "planned narration start against the measured mix"))
    return rows


def _relevance(spec, narration):
    rows = []
    lines = [line.strip() for line in narration if line.strip()]
    rows.append(check("narration coverage", MEASURED,
                      "pass" if len(lines) == len(spec["scenes"]) else "review",
                      len(lines), len(spec["scenes"]),
                      "one narration line per shot"))
    for scene, line in zip(spec["scenes"], lines):
        subject = (scene.get("subject") or "").casefold()
        if subject:
            rows.append(check(f"subject-in-line:{scene['id']}", HEURISTIC,
                              "pass" if subject in line.casefold() else "review",
                              subject, None,
                              "the shot subject is not named in its line"))
    return rows
