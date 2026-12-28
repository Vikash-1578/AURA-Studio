"""Which typeface each kind of writing uses.

A set asks for a role, never for a typeface, so a brief can change the type without touching a set:

    "fonts": "comic"                                     one ready-made pairing
    "fonts": {"headline": "bebas", "hand": "patrick"}    role by role
    "fonts": {"headline": "MyFont.ttf"}                  a file kept beside the photographs
"""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
# Role: (name the page's CSS knows it by, default, typeface that supplies Hindi letters)
ROLES = {
    "headline": ("Anton", "anton", "khand"), "tag": ("Oswald", "oswald", "khand"),
    "typed": ("Elite", "elite", "mukta"), "hand": ("Hand", "caveat", "kalam"),
    "title": ("Playfair", "playfair", "rozha"), "display": ("Abril", "abril", "rozha"),
    "poster": ("Bowlby", "bowlby", "baloo"), "news": ("Old", "oldstandard", "mukta"),
}
# Name: (package, weight, has Hindi letters, what it looks like)
CATALOGUE = {
    "anton": ("anton", 400, False, "tall heavy headline"),
    "bebas": ("bebas-neue", 400, False, "tall clean capitals"),
    "league": ("league-gothic", 400, False, "very narrow headline"),
    "archivo": ("archivo-black", 400, False, "wide heavy sans"),
    "montserrat": ("montserrat", 800, False, "modern geometric sans"),
    "poppins": ("poppins", 700, True, "round modern sans"),
    "oswald": ("oswald", 700, False, "narrow label"),
    "teko": ("teko", 700, True, "square sporty headline"),
    "khand": ("khand", 700, True, "narrow headline"),
    "mukta": ("mukta", 800, True, "plain reading sans"),
    "baloo": ("baloo-2", 800, True, "soft and friendly"),
    "fredoka": ("fredoka", 700, False, "round, for children"),
    "luckiest": ("luckiest-guy", 400, False, "cartoon capitals"),
    "bangers": ("bangers", 400, False, "comic book shout"),
    "bowlby": ("bowlby-one", 400, False, "fat poster"),
    "playfair": ("playfair-display", 900, False, "magazine serif"),
    "abril": ("abril-fatface", 400, False, "high-contrast display"),
    "dmserif": ("dm-serif-display", 400, False, "calm serif"),
    "cinzel": ("cinzel", 700, False, "Roman capitals"),
    "rozha": ("rozha-one", 400, True, "bold ornate serif"),
    "oldstandard": ("old-standard-tt", 400, False, "old book"),
    "elite": ("special-elite", 400, False, "worn typewriter"),
    "courier": ("courier-prime", 700, False, "clean typewriter"),
    "jetbrains": ("jetbrains-mono", 700, False, "computer code"),
    "caveat": ("caveat", 700, False, "quick handwriting"),
    "kalam": ("kalam", 700, True, "pen handwriting"),
    "patrick": ("patrick-hand", 400, False, "neat handwriting"),
    "marker": ("permanent-marker", 400, False, "thick marker"),
    "pacifico": ("pacifico", 400, False, "brush script"),
}
PRESETS = {
    "modern": dict(headline="montserrat", tag="poppins", typed="courier", hand="patrick", title="montserrat",
                   display="archivo", poster="archivo", news="poppins"),
    "comic": dict(headline="bangers", tag="fredoka", typed="patrick", hand="patrick", title="luckiest",
                  display="luckiest", poster="luckiest", news="fredoka"),
    "classic": dict(headline="dmserif", tag="cinzel", typed="oldstandard", hand="caveat", title="playfair",
                    display="abril", poster="abril", news="oldstandard"),
    "sport": dict(headline="teko", tag="teko", typed="courier", hand="marker", title="league", display="league",
                  poster="bebas", news="oswald"),
    "hindi": dict(headline="khand", tag="khand", typed="mukta", hand="kalam", title="rozha", display="rozha",
                  poster="baloo", news="mukta"),
}
HINDI = "U+0900-097F,U+1CD0-1CFF,U+200C-200D,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF"
OWN = re.compile(r"[\w.-]+\.(ttf|otf|woff2?)", re.I)


def chosen(brief):
    """The brief's choice as {role: name}, without the roles it leaves alone."""
    fonts = brief.get("fonts") or {}
    return dict(PRESETS.get(fonts, {})) if isinstance(fonts, str) else dict(fonts)


def problems(brief):
    fonts = brief.get("fonts")
    if fonts is None:
        return []
    if isinstance(fonts, str):
        return [] if fonts in PRESETS else [f"fonts: no pairing called {fonts!r}. Choose from {', '.join(PRESETS)}"]
    if not isinstance(fonts, dict):
        return ["fonts must be a pairing's name or a list of roles"]
    wrong = [f"fonts: unknown role {r!r}. Roles are {', '.join(ROLES)}" for r in fonts if r not in ROLES]
    for role, name in fonts.items():
        if not isinstance(name, str) or name not in CATALOGUE and not OWN.fullmatch(name):
            wrong.append(f"fonts: {role} asks for {name!r}. Use a name from `papercraft fonts` or a .ttf, .otf or .woff2 filename")
    return wrong


def written_in_hindi(value):
    if isinstance(value, str):
        return bool(re.search(r"[\u0900-\u097f]", value))
    if isinstance(value, dict):
        value = list(value.values())
    return any(map(written_in_hindi, value)) if isinstance(value, list) else False


def _file(name, subset):
    package, weight, *_ = CATALOGUE[name]
    path = HERE/"node_modules/@fontsource"/package/"files"/f"{package}-{subset}-{weight}-normal.woff2"
    if not path.is_file():
        raise ValueError(f"The font {name} is not installed. Run python aura.py papercraft setup")
    return path.as_uri()


def faces(brief, media=None):
    """What the page must load: {css name: [{url, range}]}. The last face that has a letter draws it."""
    picked, hindi, out = chosen(brief), written_in_hindi(brief["scenes"]), {}
    for role, (css, default, fallback) in ROLES.items():
        name = picked.get(role, default)
        if name == default and not hindi:
            continue
        rows = []
        if hindi:
            rows.append(dict(url=_file(name if name in CATALOGUE and CATALOGUE[name][2] else fallback, "devanagari"), range=HINDI))
        if name in CATALOGUE:
            rows.insert(0, dict(url=_file(name, "latin")))
        else:
            path = Path(media or ".")/name
            if not path.is_file():
                raise ValueError(f"Missing font: {name}. Put it beside the photographs")
            rows.append(dict(url=path.resolve().as_uri()))
        out[css] = rows
    return out
