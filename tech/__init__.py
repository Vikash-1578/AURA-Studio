"""Tech, coding and AI: fourteen separate families of shots for tutorials and explainers.

Each family has its own folder, page, sets and example. They stand on the money kit, which puts a real photograph behind
every scene, and add editors, windows and wires in kit.js. The renderer is papercraft's.

    python aura.py tech styles
    python aura.py tech still tech/code/examples/demo.json renders/code.jpg --media inbox/tech
    python aura.py tech render tech/code/examples/demo.json renders/code.mp4 --media inbox/tech
"""
import json
from pathlib import Path

import money

HERE = Path(__file__).resolve().parent
FAMILIES = {p.parent.name: json.loads(p.read_text(encoding="utf-8")) for p in sorted(HERE.glob("*/family.json"))}
LONG = {"system": ("whoosh", .25), "screen": ("whoosh", .25)}


def cues(brief):
    return money.cues(brief, FAMILIES, LONG)


def check(brief):
    """What money checks, and one thing more: output on screen must come from a real run."""
    wrong, family = money.check(brief, FAMILIES), FAMILIES[brief["look"].split("-", 1)[1]]
    for i, s in enumerate(brief["scenes"]):
        if s["style"] in family.get("tested", []) and not s.get("tested"):
            wrong.append(f"scene {i+1}: run the code first and say what ran it in tested, for example Python 3.13")
    return wrong


def look(name):
    """The look called tech-code, tech-terminal and so on."""
    key = name.split("-", 1)[-1]
    family = FAMILIES.get(key)
    if not family:
        raise ValueError("Unknown tech family. Use tech-"+", tech-".join(FAMILIES))
    styles = {k: v[0] for k, v in family["styles"].items()}
    return dict(styles=styles, needs={k: tuple(v[1].split()) for k, v in family["styles"].items()}, untimed=set(styles), page=HERE/key/"page.html",
                cues=cues, grain=2, shade=.2, flicker=0, cuts={"zoom": money.zoom, "whip": money.whip, "fade": money.fade, "flash": money.flash}, check=check, chunk=4)


def command(a):
    import papercraft
    if a.action == "styles":
        return {name: {k: v[0] for k, v in family["styles"].items()} for name, family in FAMILIES.items()}
    if a.action not in ("setup", "fonts") and not str(json.loads(a.brief.read_text(encoding="utf-8")).get("look")).startswith("tech-"):
        raise ValueError('Set "look" to one of tech-'+", tech-".join(FAMILIES))
    return papercraft.command(a)
