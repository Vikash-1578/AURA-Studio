"""A ready prompt for every finished style, so any AI can pick one and write the brief for it.

    python aura.py prompts list
    python aura.py prompts find "price went up"
    python aura.py prompts show map/flight --topic "Amelia Earhart's last flight"
    python aura.py prompts write

The judgement (when to use a style, what to look for first, what to avoid) is written by hand in cards/. Everything else
comes from the code: the fields a style needs, the ones it reads, and a scene that is known to render.
"""
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
NAMES = {"paper": "Paper collage", "casefile": "Black-and-white case file", "map": "Moving maps"}
FOLDERS = {"paper": "papercraft", "casefile": "casefile", "map": "mapfilm"}
MOOD = {
    "paper": "warm, handmade, any subject", "casefile": "crime, mystery, investigation", "map": "where it happened, how far, which way",
    "money-charts": "figures over years", "money-papers": "what a paper or person said", "money-cinema": "owners, rivals, chapter openings",
    "money-cartoon": "a business scene nobody photographed", "money-brands": "products, prices, shops", "money-flow": "who gets paid, what leaks",
    "money-sketch": "one idea in a few pen strokes", "tech-code": "code on screen", "tech-terminal": "commands and errors",
    "tech-screen": "screen recordings and tutorials", "tech-ai": "how AI works", "tech-system": "servers, networks, APIs",
    "tech-tools": "choosing a tool", "tech-data": "data structures", "tech-security": "staying safe online", "tech-hardware": "inside the machine",
    "tech-git": "a project's history", "tech-quiz": "questions for the viewer", "tech-retro": "old computers", "tech-web": "building web pages",
    "tech-title": "openings and big words"}
RULES = {
    "paper": ["Every photograph is real and has a line in `credits`."],
    "casefile": ["Black and white with amber on what matters and red for danger.", "Never call a living person guilty, and never invent a quotation, seal or form number."],
    "map": ["Places are `[longitude, latitude]`.", "Keep `\"borders\": \"india\"` for videos published from India.", "Every figure needs a source."],
    "money": ["Put the origin of every figure in `source`. If it is made up to explain an idea, write \"Example figures, not a real company\".", "No logos, and no advice on what to buy or sell."],
    "tech": ["Run code before you show it, copy its real output and say what ran it in `tested`.", "Call a made-up chat, price or time an example in `source`.", "No logos."]}
# Fields that hold a moment on the film's clock. A copied scene is moved back so that it starts at zero.
MOMENTS = {"t", "out", "at", "open", "close", "press", "lift", "gone", "first", "rest", "flash", "rain", "stop", "turn", "tear", "kick", "hit", "split", "rise",
           "move", "dusk", "wipe", "found", "arrive", "from", "printAt", "inkAt", "bandAt", "matchAt", "markAt", "boxAt", "reveal", "cross"}
COMMON = {"start", "end", "a", "b", "words", "title", "sub", "source", "file", "tag", "style", "cut"}


def cards():
    """{look: {style: (when, find, avoid)}} from the hand-written cards."""
    out = {}
    for look in MOOD:
        rows = [line.split(" | ") for line in (HERE/"cards"/(look+".txt")).read_text(encoding="utf-8").splitlines() if line.strip()]
        out[look] = {r[0].strip(): tuple(x.strip() for x in r[1:]) for r in rows}
    return out


def folder(look):
    return ROOT/(FOLDERS.get(look) or look.replace("-", "/"))


def tool(look):
    return FOLDERS.get(look) or look.split("-")[0]


def examples(look):
    """{style: (brief, scene)} from the repository's own films. The first scene of a style wins."""
    out = {}
    for path in sorted((folder(look)/"examples").glob("*.json")):
        brief = json.loads(path.read_text(encoding="utf-8"))
        for scene in brief.get("scenes") or []:
            if brief.get("look", "paper") == look:
                out.setdefault(scene["style"], (brief, scene))
    return out


def from_zero(scene):
    """The same scene on a clock that starts at zero."""
    start, end = scene["start"], scene["end"]

    def shift(value, key=None):
        if isinstance(value, dict):
            return {k: shift(v, k) for k, v in value.items()}
        if isinstance(value, list):
            if key == "flash":
                return [shift(v, key) for v in value]
            return [shift(v) for v in value]
        moment = key in MOMENTS and isinstance(value, (int, float)) and not isinstance(value, bool) and start-.3 <= value <= end+.3
        return round(value-start, 3) if moment else value

    out = {k: shift(v, k) for k, v in scene.items() if k not in ("tag", "cut")}
    return {**out, "start": 0, "end": round(end-start, 3)}


READS = re.compile(r"\bs\.(\w+)(?:\s*(?:\?\?|\|\|)\s*(\"[^\"]*\"|-?[\d.]+\b(?!\s*[-+*/])))?")


def _pieces(look):
    """{name: code} of every top-level definition a look can call, its kit included."""
    kits = [ROOT/"money/kit.js"] if look.startswith(("money-", "tech-")) else [ROOT/"papercraft/engine.js"] if look != "map" else []
    kits += [ROOT/"tech/kit.js"] if look.startswith("tech-") else []
    out = {}
    for path in kits+sorted(folder(look).glob("*.js")):
        if path.name.startswith("borders"):
            continue
        code = path.read_text(encoding="utf-8")
        marks = list(re.finditer(r"^(?:STYLES\.(\w+) =|(?:const|function) (\w+)|//|window\.|for |Object)", code, re.M))
        for n, m in enumerate(marks):
            if m[1] or m[2]:
                out[("style " if m[1] else "")+(m[1] or m[2])] = code[m.start():marks[n+1].start() if n+1 < len(marks) else None]
    return out


def options(look):
    """{style: {field: default or None}}: every field the drawing code of a style reads, through its helpers too."""
    pieces, out = _pieces(look), {}
    helpers = {k: v for k, v in pieces.items() if not k.startswith("style ")}
    for name, body in pieces.items():
        if not name.startswith("style "):
            continue
        found, todo, seen = {}, [body], set()
        while todo:
            code = todo.pop(0)
            for f in READS.finditer(code):
                found[f[1]] = found.get(f[1]) or f[2]
            for h, text in helpers.items():
                if h not in seen and re.search(r"\b"+h+r"\((?:[^()]*,\s*)?s\b", code):
                    seen.add(h)
                    todo.append(text)
        out[name[6:]] = {k: v for k, v in found.items() if k not in COMMON}
    return out


def sizes(scene):
    """How many entries the tested scene holds, so a brief does not overfill the frame."""
    out = []
    for key, value in scene.items():
        if isinstance(value, list) and value and key not in ("words", "at", "colours", "range", "years", "ends", "size", "hours", "to", "nameAt", "beforeAt", "match", "clock", "area", "cells") and not (key == "box"):
            out.append(f"{len(value)} `{key}`")
    return out


def brief_of(look, brief, scene):
    """One scene as a brief of its own, with only its pictures and credits."""
    import papercraft
    scene = from_zero(scene)
    names = dict.fromkeys(papercraft.names(scene))
    pictures = {n: brief["pictures"][n] for n in names}
    files = dict.fromkeys(p["file"] for p in pictures.values() if p.get("file"))
    out = {} if look == "paper" else {"look": look}
    out["step"] = brief.get("step", 30)
    return {**out, "credits": {f: brief["credits"][f] for f in files}, "pictures": pictures, "scenes": [scene]}


def _dump(value, depth=0, room=112):
    """JSON that stays readable: short things on one line, long ones broken up."""
    flat = json.dumps(value, ensure_ascii=False)
    if len(flat)+depth <= room or not isinstance(value, (dict, list)) or not value:
        return flat
    pad = " "*(depth+1)
    if isinstance(value, dict):
        rows = [pad+json.dumps(k, ensure_ascii=False)+": "+_dump(v, depth+1, room) for k, v in value.items()]
        return "{\n"+",\n".join(rows)+"\n"+" "*depth+"}"
    if all(isinstance(v, (int, float)) for v in value):
        return flat
    return "[\n"+",\n".join(pad+_dump(v, depth+1, room) for v in value)+"\n"+" "*depth+"]"


def _using(look):
    import papercraft
    return papercraft.look({"look": look})


def prompt(look, style, topic=None, data=None):
    """What to paste into any AI for one scene."""
    using, (when, find, avoid) = data["using"], data["cards"][style]
    brief, scene = data["examples"][style]
    needs = ", ".join(f"`{n}`" for n in using["needs"][style]) or "nothing beyond the common fields"
    more = {k: v for k, v in data["options"].get(style, {}).items() if k not in using["needs"][style]}
    long = scene["end"]-scene["start"]
    held = sizes(scene)
    rules = RULES.get(look) or RULES[look.split("-")[0]]
    lines = [f"Write one AURA Studio scene about {topic or '[TOPIC]'}. The viewer must understand: [ONE SENTENCE].",
             f"Look `{look}`, style `{style}`: {using['styles'][style]}.",
             f"The moment for it: {when}. If that is not this moment, say so and name a better style from prompts/INDEX.md.",
             f"Find first: {find}. Open each source yourself. Do not fill a gap with a guess.",
             f"Avoid: {avoid}.",
             f"Must have: {needs}."+(f" It also reads: {', '.join(f'`{k}`'+(f' (normally {v})' if v else '') for k, v in more.items())}." if more else ""),
             f"Length: about {long:.1f} s."+(f" The tested scene holds {', '.join(held)}; stay near that." if held else ""),
             *rules,
             "The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.",
             "Return the brief as JSON, then the page and licence of every photograph, then what you could not verify."]
    return "\n".join("- "+x if i else x for i, x in enumerate(lines))


def load(look):
    return dict(using=_using(look), cards=cards()[look], examples=examples(look), options=options(look))


def page(look):
    """The Markdown page of one look."""
    data, title = load(look), NAMES.get(look)
    if not title:
        title = json.loads((folder(look)/"family.json").read_text(encoding="utf-8"))["title"]
    out = [f"# {title}: {len(data['cards'])} prompts", "",
           f"Look `{look}`. {MOOD[look][0].upper()+MOOD[look][1:]}. Rules and limits: [{tool(look)}/README.md](../{tool(look)}/README.md). How to use a prompt: [README.md](README.md).", "",
           "This page is written by `python aura.py prompts write`. Change the cards, not the page.", ""]
    for style in data["cards"]:
        brief, scene = data["examples"][style]
        out += [f"## `{style}`", "", data["using"]["styles"][style]+". **The moment for it:** "+data["cards"][style][0]+".", "",
                "```text", prompt(look, style, data=data), "```", "", "<details><summary>A scene that renders</summary>", "",
                "```json", _dump(brief_of(look, brief, scene)), "```", "", "</details>", ""]
    return "\n".join(out)


def index():
    every, total = cards(), 0
    out = []
    for look, styles in every.items():
        using = _using(look)
        out += ["", f"## `{look}`: {MOOD[look]}", "", "| Style | What it shows | The moment for it |", "|---|---|---|"]
        out += [f"| [`{s}`]({look}.md#{s}) | {using['styles'][s]} | {c[0]} |" for s, c in styles.items()]
        total += len(styles)
    head = [f"# Pick a style: all {total}", "", "Read the third column against the line you are about to say. Then open the style's prompt. One brief uses one look; to mix looks, render the parts and join them.", "",
            "This page is written by `python aura.py prompts write`."]
    return "\n".join(head+out)+"\n"


def pages():
    return {**{look+".md": page(look) for look in MOOD}, "INDEX.md": index()}


def find(query):
    """Styles whose card shares words with the query, best first."""
    plain = lambda s: {w[:-1] if w.endswith("s") and len(w) > 3 else w for w in re.findall(r"[a-z]+", s.lower())}
    want, hits = plain(query)-{"a", "an", "the", "of", "to", "in", "and", "is", "it", "for", "on", "with", "how"}, []
    for look, styles in cards().items():
        using = _using(look)
        for style, (when, first, avoid) in styles.items():
            strong, weak = plain(when+" "+using["styles"][style]+" "+style), plain(first+" "+MOOD[look])
            score = 2*len(want & strong)+len(want & weak)
            if score:
                hits.append((-score, look+"/"+style, when))
    return [dict(style=s, when=w) for _, s, w in sorted(hits)[:8]]


def register(p):
    p.add_argument("action", choices=("list", "find", "show", "write"))
    p.add_argument("what", nargs="?", help="words to look for, or a style such as map/flight")
    p.add_argument("--topic", help="put your subject into the prompt")


def command(a):
    if a.action == "list":
        return {look: list(styles) for look, styles in cards().items()}
    if a.action == "write":
        made = pages()
        for name, text in made.items():
            (HERE/name).write_text(text, encoding="utf-8")
        return {"written": sorted(made), "prompts": sum(len(s) for s in cards().values())}
    if not a.what:
        raise ValueError("Say what to look for" if a.action == "find" else "Name a style, for example map/flight")
    if a.action == "find":
        return find(a.what)
    look, _, style = a.what.partition("/")
    if style not in cards().get(look, {}):
        raise ValueError("Unknown style. Run python aura.py prompts list, then use look/style, for example map/flight")
    data = load(look)
    print(prompt(look, style, a.topic, data)+"\n\n"+_dump(brief_of(look, *data["examples"][style])))
