"""Moving maps: thirty-nine ways to tell a story on real satellite pictures.

Drawn by core.js, relief.js, travel.js, places.js and world.js. The brief format, picture making and renderer are
papercraft's; this folder only adds the look. Set "look": "map" in the brief.

    python aura.py mapfilm setup
    python aura.py mapfilm styles
    python aura.py mapfilm still mapfilm/examples/thirty.json renders/maps.jpg --media inbox/maps
    python aura.py mapfilm render mapfilm/examples/thirty.json renders/maps.mp4 --media inbox/maps
"""
import json
import math
from pathlib import Path
import re
import shutil
import subprocess

HERE = Path(__file__).resolve().parent
STYLES = {
    "flight": "A plane flies and draws its route",
    "walk": "A person walks the route and leaves footprints",
    "ride": "Car, train and ship take over from each other",
    "meet": "Two routes run towards each other and meet",
    "stops": "Every stop opens a real photograph",
    "clock": "The route with hours and distance running",
    "globe": "The Earth turns and stops at a place",
    "dive": "From space down to one spot",
    "relief": "A flat map whose mountains rise",
    "orbit": "The camera circles a peak",
    "section": "The ground is cut open to show its height",
    "antique": "An old sea chart with a sailing ship",
    "treasure": "A burnt treasure map with a cross",
    "thennow": "An old map wiped away by the present",
    "warroom": "Blocks and arrows pushed over a table",
    "newsmap": "A map printed in a newspaper",
    "radar": "A radar sweep that lights up what it passes",
    "radius": "A circle spreading over real distance",
    "grid": "A search, square by square",
    "lens": "A magnifier showing sharper pictures",
    "threads": "Pins, red thread and photographs",
    "borders": "One country breaking into many",
    "storm": "A storm along its track, with its strength",
    "nightlights": "Night falls and the cities light up",
    "depth": "A fall from the surface to the sea floor",
    "spread": "A disease or a fire creeping over land",
    "fill": "Countries filling with colour, year by year",
    "dots": "One dot for so many people",
    "swell": "Countries growing and shrinking by a figure",
    "trade": "Goods flowing along their lines",
    "empire": "An empire taking land and losing it",
    "wind": "The wind as moving streaks",
    "adrift": "Things floating away on a current",
    "quake": "An earthquake wave reaching towns one by one",
    "truesize": "One country laid on another at true size",
    "daylight": "Night crossing the Earth with a clock in each city",
    "metro": "A journey drawn like an underground map",
    "heat": "Where it happened most, as heat",
    "lift": "One country cut out and lifted off the map",
}
NEEDS = {k: ("base", "view") for k in STYLES}
NEEDS.update(flight=("base", "view", "path"), walk=("base", "view", "path"), ride=("base", "view", "path"), clock=("base", "view", "path", "clock"),
             meet=("base", "view", "paths"), stops=("base", "view", "items"), globe=("base", "at"), dive=("levels", "at"),
             relief=("base", "height"), orbit=("base", "height", "at"), section=("base", "height", "at"),
             antique=("base", "view"), treasure=("base", "view", "path", "ground"), thennow=("base", "old", "view", "items"),
             warroom=("base", "view", "ground", "moves"), newsmap=("base", "view", "title"), radar=("base", "view", "at", "items"),
             radius=("base", "view", "at", "km"), grid=("base", "view", "at", "area", "cells"), lens=("base", "view", "at"),
             threads=("base", "view", "items"), borders=("base", "view", "union"), storm=("base", "view", "path", "print"),
             nightlights=("base", "night", "view"), depth=("base", "at", "print", "items"), spread=("base", "view", "items"),
             fill=("base", "view", "items"), dots=("base", "view", "items"), swell=("base", "view", "items"), trade=("base", "view", "flows"),
             empire=("base", "view", "items"), wind=("base", "view", "flow"), adrift=("base", "view", "path"), quake=("base", "view", "at"),
             truesize=("base", "view", "carry", "to"), daylight=("base", "night", "view", "hours", "places"), metro=("base", "view", "path"),
             heat=("base", "view", "items"), lift=("base", "view", "mark"))
MOVERS = ("plane", "car", "train", "ship", "walk", "arrow")
UNTIMED = {"radar", "depth", "thennow", "borders"}  # their items carry no time of their own


def codes(edition="india"):
    """The three-letter country codes in a set of borders."""
    return set(re.findall(r'"id":"([A-Z0-9]{3})"', (HERE/f"borders-{edition}.js").read_text(encoding="utf-8")))


def check(brief):
    """What only a map can get wrong: places off the Earth, unknown countries, pictures without bounds."""
    wrong, known = [], None
    edition = brief.get("borders", "india")
    if edition not in ("india", "world"):
        return ["borders must be india or world"]
    pictures = brief.get("pictures") or {}
    spot = lambda p: isinstance(p, list) and len(p) == 2 and all(isinstance(v, (int, float)) and math.isfinite(v) for v in p) and abs(p[0]) <= 180 and abs(p[1]) <= 90
    for i, s in enumerate(brief["scenes"]):
        where = f"scene {i+1}"
        rows = [m for k in ("path", "places", "items", "view") for m in ([s[k]] if isinstance(s.get(k), dict) else s.get(k) or [])]
        rows += [m for p in s.get("paths") or [] for m in p]
        points = [m["at"] for m in rows if "at" in m]+([s["at"]] if "at" in s else [])
        points += [m[k] for m in s.get("moves") or [] for k in ("from", "to")]+[p for f in s.get("flows") or [] for p in f["path"]]+[f["at"] for f in s.get("flow") or []]+([s["to"]] if s.get("style") == "truesize" else [])
        wrong += [f"{where}: {p} is not a [longitude, latitude]" for p in points if not spot(p)]
        for route in [s["path"]] if s.get("path") else s.get("paths") or []:
            if len(route) < 2 or any(b.get("t", 0) <= a.get("t", 0) for a, b in zip(route, route[1:])):
                wrong.append(f"{where}: a route needs two or more points with rising times")
            wrong += [f"{where}: by must be one of {', '.join(MOVERS)}" for p in route if p.get("by", "car") not in MOVERS]
        for name in [s[k] for k in ("base", "night", "old") if s.get(k)]+(s.get("levels") if s.get("style") in ("dive", "lens") and s.get("levels") else []):
            b = (pictures.get(name) or {}).get("bounds")
            if not (isinstance(b, list) and len(b) == 4 and b[0] < b[2] and b[1] < b[3]):
                wrong.append(f"{where}: picture {name} needs bounds as [west, south, east, north]")
        ids = [m["id"] for m in s.get("items") or [] if "id" in m]+[c for m in s.get("items") or [] for c in m.get("ids", [])]+(s.get("union") or [])
        ids += [s["mark"]] if isinstance(s.get("mark"), str) else s.get("mark") or []
        ids += [s["carry"]] if s.get("carry") else []
        if ids:
            known = known or codes(edition)
            wrong += [f"{where}: no country with the code {c}" for c in ids if c not in known]
    return wrong


def zoom(a, b, p):
    """The camera rushes in and comes out over the next map."""
    import cv2
    frame, k = (a, 1+p*p*5) if p < .5 else (b, 1+(1-p)**2*5)
    h, w = frame.shape[:2]
    out = cv2.warpAffine(frame, cv2.getRotationMatrix2D((w/2, h/2), 0, k), (w, h), flags=cv2.INTER_LINEAR)
    blur = 1+int(38*(1-abs(p-.5)*2))
    return cv2.blur(out, (blur, blur))


def whip(a, b, p):
    """A fast pan from one map to the next."""
    import cv2
    import numpy as np
    w = a.shape[1]
    shift = int(w*p*p*(3-2*p))
    out = np.concatenate([a[:, shift:], b[:, :shift]], 1)
    return cv2.blur(out, (1+int(120*(1-abs(p-.5)*2)), 1))


def fade(a, b, p):
    import cv2
    return cv2.addWeighted(a, 1-p, b, p, 0)


def cues(brief):
    out = []
    add = lambda kind, t, gain=.4, over=None: out.append((kind, float(t), gain, over))
    for s in brief["scenes"]:
        kind, style = (s.get("cut") or {}).get("type", "cut"), s["style"]
        if kind in ("zoom", "whip"):
            add("whoosh", s["start"]-.25, .45, .5)
        long = s["end"]-s["start"]
        route = s.get("path") or []
        if route:
            over = route[-1]["t"]-route[0]["t"]
            if style == "adrift":
                add("rain", route[0]["t"], .25, over)
            elif style == "walk":
                for j in range(int(over*7.5/math.pi)):
                    add("step", route[0]["t"]+j*math.pi/7.5, .5)
            elif style in ("antique", "treasure"):
                add("pen", route[0]["t"], .3, over)
            else:
                add("engine", route[0]["t"], .3, over)
        for p in s.get("paths") or []:
            add("engine", p[0]["t"], .24, p[-1]["t"]-p[0]["t"])
        for m in (s.get("places") or [])+route:
            if m.get("name") and m.get("t") is not None:
                add("tick", m["t"], .55)
        for m in s.get("words") or []:
            add("whoosh", m["t"], .3, .3)
        for m in s.get("items") or []:
            if m.get("t") is None:
                continue
            add({"stops": "slap", "threads": "slap", "spread": "thunder", "fill": "whoosh", "swell": "whoosh"}.get(style, "tick"), m["t"], .4, 1 if style == "spread" else .4)
        for m in s.get("moves") or []:
            add("slap", m["t"], .5)
            add("whoosh", m["t"], .35, m.get("over", .8))
        if style == "radar":
            for j in range(int(long/s.get("every", 1.7))+1):
                add("ping", s["start"]+j*s.get("every", 1.7), .6)
        if style in ("globe", "dive", "depth", "section", "relief", "orbit"):
            add("whoosh", s["start"]+.05, .5, max(.8, long*.75))
        if style == "radius":
            add("whoosh", s.get("from", s["start"]+.35), .5, s.get("over", 1.2))
        if style == "grid":
            for j in range(int((s.get("found", s["end"]-.9)-s["start"]-.25)*12)):
                add("tick", s["start"]+.25+j/12, .3)
            add("ping", s.get("found", s["end"]-.9), .8)
        if style in ("nightlights", "lens", "thennow"):
            add("whoosh", s.get("dusk", s.get("wipe", s["start"]+.3)), .4, .9)
        if style == "borders":
            add("rip", s.get("split", s["start"]+.9), .6, .5)
        if style == "meet":
            add("slap", max(p[-1]["t"] for p in s["paths"]), .9)
        if style == "treasure":
            add("pen", route[-1]["t"], .6, .3)
        if style == "quake":
            add("thunder", s.get("hit", s["start"]+.5), .9, 1.8)
        if style in ("wind", "daylight"):
            add("whoosh", s["start"]+.1, .4, max(.8, long*.8))
        if style in ("truesize", "lift"):
            add("whoosh", s.get("move", s.get("rise", s["start"]+.5)), .5, .8)
        if style == "storm":
            add("rain", s["start"], .35, long)
    for m in brief.get("sounds") or []:
        add(m["kind"], m["t"], .6*m.get("gain", 1), m.get("over"))
    return out


LOOK = dict(styles=STYLES, needs=NEEDS, timed=("path", "moves", "flows"), untimed=UNTIMED, page=HERE/"page.html", cues=cues,
            grain=2, shade=.22, flicker=0, cuts={"zoom": zoom, "whip": whip, "fade": fade}, check=check, chunk=3)


def setup():
    npm = shutil.which("npm.cmd") or shutil.which("npm")
    if not npm:
        raise ValueError("Install Node.js 20 or newer first")
    subprocess.run([npm, "ci", "--ignore-scripts", "--no-fund", "--no-audit"], cwd=HERE, check=True, timeout=300)


def command(a):
    import papercraft
    if a.action == "styles":
        return STYLES
    if a.action == "setup":
        setup()
        return papercraft.setup()
    if a.action != "fonts" and json.loads(a.brief.read_text(encoding="utf-8")).get("look") != "map":
        raise ValueError('Set "look": "map" in this brief')
    if a.action in ("still", "render") and not (HERE/"node_modules/topojson-client").is_dir():
        raise ValueError("Run python aura.py mapfilm setup first")
    return papercraft.command(a)
