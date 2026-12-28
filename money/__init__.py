"""Money, brands and power: seven separate families of business shots.

Each family has its own folder, page, sets and example. They share kit.js, which puts a real photograph behind every
scene and prints the source of the figures. The brief format, picture making and renderer are papercraft's.

    python aura.py money styles
    python aura.py money still money/charts/examples/demo.json renders/charts.jpg --media inbox/money
    python aura.py money render money/charts/examples/demo.json renders/charts.mp4 --media inbox/money
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
FAMILIES = {p.parent.name: json.loads(p.read_text(encoding="utf-8")) for p in sorted(HERE.glob("*/family.json"))}
# What each entrance sounds like: list in the brief -> (sound, gain, length)
HEARD = {"items": ("slap", .4, None), "lines": ("tick", .5, None), "words": ("whoosh", .3, .3), "marks": ("pen", .4, .4), "path": ("whoosh", .25, .4)}
LONG = {"cinema": ("whoosh", .4), "charts": ("whoosh", .32), "flow": ("whoosh", .3), "sketch": ("pen", .3)}


def zoom(a, b, p):
    """The camera rushes in and comes out over the next scene."""
    import mapfilm
    return mapfilm.zoom(a, b, p)


def whip(a, b, p):
    import mapfilm
    return mapfilm.whip(a, b, p)


def fade(a, b, p):
    import cv2
    return cv2.addWeighted(a, 1-p, b, p, 0)


def flash(a, b, p):
    """White for a moment, as when a photograph is taken."""
    import cv2
    k = 1-abs(p-.5)*2
    return cv2.convertScaleAbs(a if p < .5 else b, alpha=1+k*1.5, beta=k*k*210)


def cues(brief, families=FAMILIES, long=LONG):
    out, family = [], brief["look"].split("-", 1)[1]
    add = lambda kind, t, gain=.4, over=None: out.append((kind, float(t), gain, over))
    for s in brief["scenes"]:
        kind = (s.get("cut") or {}).get("type", "cut")
        if kind in ("zoom", "whip", "flash"):
            add("whoosh", s["start"]-.25, .42, .5)
        if family in long:
            name, gain = long[family]
            add(name, s["start"]+.2, gain, max(.6, (s["end"]-s["start"])*.7))
        for key, (name, gain, over) in HEARD.items():
            for m in s.get(key) or []:
                if isinstance(m, dict) and m.get("t") is not None:
                    add(name, m["t"], gain, over)
        for kind in families[family]["styles"][s["style"]][2:]:
            # A set can ask for its own sound: "tick*8" is eight ticks spread over the scene
            name, _, many = kind.partition("*")
            for j in range(int(many or 1)):
                add(name, s["start"]+.3+j*(s["end"]-s["start"]-.8)/max(1, int(many or 1)), .42)
    for m in brief.get("sounds") or []:
        add(m["kind"], m["t"], .6*m.get("gain", 1), m.get("over"))
    return out


def check(brief, families=FAMILIES):
    """Figures need a source, and every scene needs a real photograph."""
    wrong, pictures = [], brief.get("pictures") or {}
    import papercraft
    for i, s in enumerate(brief["scenes"]):
        family = families[brief["look"].split("-", 1)[1]]
        if s["style"] in family.get("sourced", []) and not s.get("source"):
            wrong.append(f"scene {i+1}: say where this comes from in source")
        if not any(pictures[n].get("file") for n in papercraft.names(s)):
            wrong.append(f"scene {i+1}: put a real photograph in the scene")
    return wrong


def look(name):
    """The look called money-charts, money-papers and so on."""
    family = FAMILIES.get(name.split("-", 1)[-1])
    if not family:
        raise ValueError("Unknown money family. Use money-"+", money-".join(FAMILIES))
    styles = {k: v[0] for k, v in family["styles"].items()}
    return dict(styles=styles, needs={k: tuple(v[1].split()) for k, v in family["styles"].items()}, untimed=set(styles), page=HERE/name.split("-", 1)[1]/"page.html",
                cues=cues, grain=3, shade=.3, flicker=0, cuts={"zoom": zoom, "whip": whip, "fade": fade, "flash": flash}, check=check, chunk=4)


def command(a):
    import papercraft
    if a.action == "styles":
        return {name: {k: v[0] for k, v in family["styles"].items()} for name, family in FAMILIES.items()}
    if a.action not in ("setup", "fonts") and not str(json.loads(a.brief.read_text(encoding="utf-8")).get("look")).startswith("money-"):
        raise ValueError('Set "look" to one of money-'+", money-".join(FAMILIES))
    return papercraft.command(a)
