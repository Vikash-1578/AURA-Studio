"""Script to rights-screened local visual candidates. Online requests are explicit."""
import json
from pathlib import Path
import re
from datetime import datetime, timezone
import fieldwork
from reel import casting, commons
from reel.vision import Vision


def percent(text):
    matches = re.findall(r"(?<![\w.,+−-])(\d+(?:\.\d+)?)\s*(?:%|percent\b|प्रतिशत)", text, re.I)
    if len(matches) != 1 or len(re.findall(r"\d+(?:\.\d+)?", text)) != 1:
        return None
    value = float(matches[0])
    return value if 0 <= value <= 100 else None


def interval(text):
    """Only explicitly stated ranges, never infer relationships between arbitrary dates."""
    match = re.search(r"(?<![.\d])([12१२]\d{3})\s*(?:to|से|–|—|-)\s*([12१२]\d{3})(?!\d|[.]\d)", text, re.I)
    if match and len(re.findall(r"\d+", text)) == 2:
        a, b = map(int, match.groups())
        if a < b:
            return a, b
    return None


def timeline(root, years):
    import cv2 as cv
    import numpy as np
    a, b = years
    path = root/f"interval-{a}-{b}.png"
    frame = np.full((1920, 1080, 3), (43, 24, 14), np.uint8)
    for y in range(0, 1920, 72):
        cv.line(frame, (0, y), (1080, y), (56, 33, 21))
    cv.line(frame, (245, 430), (245, 1230), (68, 186, 255), 5)
    for i in range(1, 20):
        y = 430+i*40
        cv.line(frame, (210 if i%5 else 175, y), (242, y), (160, 148, 101), 3)
    for y, year in [(430, a), (1230, b)]:
        cv.circle(frame, (245, y), 36, (68, 186, 255), 4, cv.LINE_AA)
        cv.circle(frame, (245, y), 20, (68, 186, 255), -1, cv.LINE_AA)
        cv.putText(frame, str(year), (350, y+48), 0, 5, (240, 244, 255), 8, cv.LINE_AA)
    if not cv.imwrite(str(path), frame):
        raise ValueError("Cannot write timeline")
    return dict(file=path.name, sha256=fieldwork.digest(path), heading=f"{a}-{b}", kind="illustration",
                license="Original", origin="AURA date interval", credit="AURA", look="scope")


def diagram(root, value):
    """Original proportion illustration. No generated evidence of an event."""
    import cv2 as cv
    import numpy as np
    path = root/f"proportion-{value:g}.png"
    y, x = np.ogrid[:1920, :1080]
    glow = np.exp(-((x-540)**2+(y-800)**2)/360000)
    frame = np.uint8([28, 14, 8]+glow[:, :, None]*[50, 36, 12])
    for i in range(100):
        angle = np.pi*(i/50-.5)
        def point(radius):
            return (round(540+radius*np.cos(angle)), round(815+radius*np.sin(angle)))
        cv.line(frame, point(387), point(416 if i%5 == 0 else 399), (174, 159, 110), 3, cv.LINE_AA)
    cv.circle(frame, (540, 815), 315, (93, 64, 42), 58, cv.LINE_AA)
    if value:
        cv.ellipse(frame, (540, 815), (315, 315), -90, 0, value*3.6, (57, 197, 255), 58, cv.LINE_AA)
    title = f"{value:g}%"
    scale = min(4, 440/cv.getTextSize(title, 0, 1, 3)[0][0])
    width = cv.getTextSize(title, 0, scale, 6)[0][0]
    cv.putText(frame, title, (540-width//2, 852), 0, scale, (247, 248, 255), 6, cv.LINE_AA)
    if not cv.imwrite(str(path), frame):
        raise ValueError("Cannot write diagram")
    return dict(file=path.name, sha256=fieldwork.digest(path), heading=title, kind="illustration",
                license="Original", origin="AURA proportion diagram", credit="AURA", look="scope")


def assess(model, query, assets, root, seconds, log):
    import numpy as np
    target = model.prompt(query)
    controls = np.stack([model.prompt(t) for t in ("unrelated scenery", "a page of text", "a logo or a map")])
    ranked = []
    for item in assets:
        try:
            checked = casting.inspect(root, item)
            if checked["duration"] is not None and checked["duration"] < seconds:
                raise ValueError("Clip too short")
            pixels, focus = model.frames(root/item["file"], seconds, query)
            score = float(np.median(pixels@target))
            margin = score-float(np.max(np.median(pixels@controls.T, axis=0)))
            accepted = bool(score >= .225 and margin >= .025)
            log.append(dict(file=item["file"], cosine=round(score, 4), margin=round(margin, 4),
                            samples=len(pixels), focus=focus, accepted=accepted))
            if accepted:
                ranked.append((score+.01*checked["quality"]+.012*bool(item.get("movie")), dict(item, focus=focus)))
        except (ValueError, OSError) as exc:
            log.append(f"{item['file']}: {exc}")
    return [a for _, a in sorted(ranked, key=lambda x: -x[0])]


def scout(config, lines, dest, online):
    root = Path(dest).resolve()
    if not online:
        raise ValueError("Use --online to send extracted subjects to Wikimedia")
    if not isinstance(lines, list) or not 1 <= len(lines) <= 30:
        raise ValueError("Use 1 to 30 lines")
    for line in lines:
        if not isinstance(line, dict) or not isinstance(line.get("text"), str) or not line["text"].strip():
            raise ValueError("Each beat needs script text")
        if "seconds" in line and (not isinstance(line["seconds"], (int, float)) or not 0 < line["seconds"] <= 60):
            raise ValueError("Invalid shot duration")
    model = None
    root.mkdir(parents=True, exist_ok=False)
    result = {k: config[k] for k in ("channel", "for", "captions", "mood") if k in config}
    result.update(assets=[], research=[], checked_at=datetime.now(timezone.utc).isoformat())
    used, cache = set(), {}
    for i, line in enumerate(lines, 1):
        text = line["text"]
        events = []
        report = dict(line=i, text=text, events=events, status="needs_media")
        result["research"].append(report)
        value, years = percent(text), interval(text)
        try:
            if value is not None:
                choices = [diagram(root, value)]
                report.update(method="script proportion", review="Check the source number and meaning")
            else:
                if model is None:
                    model = Vision()
                term = commons.subject(text)
                key = term.casefold()
                if key not in cache:
                    cache[key] = commons.collect(term, root, events)
                assets = cache[key]
                if config.get("no_attribution"):
                    assets = [item for item in assets if item["license"] == "CC0"]
                    events.append("Only CC0 external sources allowed by this brief")
                report["sources"] = assets
                report.update(subject=term, method="CLIP portrait crop", review="Check identity, context and attribution")
                choices = assess(model, term, assets, root, line.get("seconds", 0), events)
            selected = next((a for a in choices if a["sha256"] not in used), None)
            if selected:
                used.add(selected["sha256"])
                report.update(status="review", selected=selected["file"])
                if casting.hits(text, ["close-up", "closeup", "detail", "बारीक", "करीब से"]):
                    selected = dict(selected, look="loupe")
                result["assets"].append(dict(selected, tags=[text], cue=i, reviewed_seconds=line.get("seconds")))
        except (ValueError, OSError, RuntimeError) as exc:
            events.append(str(exc))
        if report["status"] == "needs_media" and years:
            picture = timeline(root, years)
            if picture["sha256"] not in used:
                used.add(picture["sha256"])
                report.update(status="review", method="date interval", selected=picture["file"],
                              review="Check the script dates. This is an illustration.")
                result["assets"].append(dict(picture, tags=[text], cue=i))
        (root/"library.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf8")
    return dict(library=str(root/"library.json"), selected=len(used),
                missing=[r["line"] for r in result["research"] if r["status"] == "needs_media"])
