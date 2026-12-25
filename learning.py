"""Offline study cards. Rebuild on read to avoid stale copies of private notes."""
from hashlib import sha256
from pathlib import Path
import re
from urllib.parse import urlsplit

LIMIT = 1024 * 1024
LINE = re.compile(r"^\d+\.\s+\[([^]]+)\]\((https?://[^)\s]+)\)\s+—\s+(.+)$")
LINK = re.compile(r"https?://[^\s<>]+")
# Prompt and pass condition are proposed exercises, never source claims.
EXERCISES = {
    "DhK5SWaOdVK": ("veriova", "motion", "Build an original three-plane paper scene.",
                    "Check depth order at the start, midpoint and end of a camera push."),
    "DhIi953B9EC": ("veriova", "typography", "Compare two portrait title treatments.",
                    "Read the name at phone size and verify that the title clears the face."),
    "DgSInDYhTgc": ("biz-blitz", "business", "Connect a product close-up to a trade route.",
                    "Check geographic labels and cite every quantity before release."),
}
STUDIES = {
    "DhThNnvGYFQ": ("motion", "Test one drawing-to-motion workflow on an original sketch.",
                     "Compare line stability and export time with a manual baseline."),
    "DhW1V3bBuqg": ("audio", "Align a cleared sound effect to a visible impact.",
                    "Check the licence and measure the offset in frames."),
    "DhNoFQHyWtA": ("3d", "Reconstruct one object from authorised photos.",
                    "Compare silhouette and scale against a held-out angle."),
    "DhW1DcMJ0xo": ("automation", "Dry-run a six-role handoff on a dummy project.",
                    "Verify the approval boundary and confirm no upload occurred."),
    "DhXIvDYi0Vq": ("editing", "Mark speech pauses in a short authorised narration.",
                    "Compare timestamps with manual annotations and inspect cut words."),
    "DhUqruYPBqE": ("3d", "Vary only surface roughness in a fixed daylight scene.",
                    "Compare highlights at the same exposure and camera angle."),
    "DhUeccVgTyZ": ("simulation", "Animate a rolling object on a ramp.",
                    "Check contact, travel distance and repeatability at a fixed timestep."),
    "DhKSp37yZFZ": ("3d", "Investigate one labelled tool and build a minimal example.",
                    "Verify its repository, licence, supported version and output."),
    "DhGlKXYyLn8": ("writing", "Write two hooks for the same sourced story.",
                    "Compare clarity and payoff without claiming a retention lift."),
    "Dg4lE_2lE-V": ("editing", "Reconcile plugin names with the visible carousel cards.",
                    "List missing evidence and verify compatibility before installation."),
    "DhAKyl-AB9I": ("3d", "Render the same short camera move with two engines.",
                    "Match resolution and assets. Measure actual time and inspect quality."),
    "Dg-gDQhhZwD": ("motion", "Rig an original two-joint character.",
                    "Check foot sliding and mouth timing against the source audio."),
    "Dg_v6rpvHow": ("3d", "Move a simple rigged object between modelling and rendering tools.",
                    "Check scale, bone orientation and texture paths after import."),
}
EXERCISES.update({key: ("shared", *value) for key, value in STUDIES.items()})
TOPICS = {
    "audio": ("audio", "sound", "speech", "lip-sync"),
    "3d": ("blender", "3d", "three.js", "lighting", "materials"),
    "motion": ("animation", "motion", "rigging", "rigby2d", "ffmpeg"),
    "writing": ("script", "hooks", "narration"),
    "editing": ("editing", "plugins", "transitions"),
}


def read_text(root, path):
    if path.resolve() != path or not path.is_file() or not path.is_relative_to(root):
        raise ValueError("missing or redirected")
    with path.open("rb") as stream:
        data = stream.read(LIMIT + 1)
    if len(data) > LIMIT or b"\0" in data:
        raise ValueError("oversize or binary")
    return data.decode("utf-8-sig")


def canonical(url):
    parts = urlsplit(url)
    if not parts.hostname or parts.username is not None or parts.password is not None:
        raise ValueError("invalid URL or embedded credentials")
    if parts.netloc.lower() in ("www.instagram.com", "instagram.com"):
        match = re.fullmatch(r"/(reels?|p)/([\w-]+)/?", parts.path)
        if match:
            kind = "p" if match[1] == "p" else "reel"
            return f"https://www.instagram.com/{kind}/{match[2]}/"
    return parts._replace(fragment="").geturl()


def search(root, query="", channel="all", limit=10, include_inbox=True):
    if channel not in ("all", "shared", "veriova", "biz-blitz") or not 1 <= limit <= 50:
        raise ValueError("Use a known channel and a limit between 1 and 50")
    root = Path(root).resolve()
    items, warnings = {}, []

    def add(note, source, url=""):
        short = ""
        if url:
            url = canonical(url)
            short = url.split("/")[-2] if url.startswith("https://www.instagram.com/") else ""
        note = " ".join(note.split())
        key = sha256((url or note).encode()).hexdigest()
        scope, topic, practice, check = EXERCISES.get(short, (
            "shared", "research", "Isolate one claim and design a small original trial.",
            "Compare with an independent source or reproducible test. Record limitations."))
        card = items.setdefault(key, dict(id=key, channel=scope, url=url, notes=[], sources=[],
            topic=topic, practice=practice, check=check, status="unverified"))
        if note and note not in card["notes"]:
            card["notes"].append(note)
        card["sources"].append(source)

    index = root / "references/index.md"
    folder = root / "inbox"
    paths = [index]
    if not include_inbox:
        pass
    elif folder.resolve() == folder and folder.is_dir():
        paths.extend(sorted(p for p in folder.iterdir() if p.name.lower() != "readme.md"
                            and p.suffix.lower() in (".md", ".txt")))
    else:
        warnings.append("inbox unavailable or redirected")
    for path in paths:
        label = path.relative_to(root).as_posix()
        try:
            text = read_text(root, path)
        except (OSError, ValueError, RuntimeError):
            warnings.append(f"{label}: unreadable, redirected, binary or over 1 MiB")
            continue
        for line_no, line in enumerate(text.splitlines(), 1):
            line = line.strip()
            source = f"{label}:{line_no}"
            if not line or line.startswith("#"):
                continue
            try:
                match = LINE.fullmatch(line)
                if match:
                    add(match[3], source, match[2])
                elif path == index:
                    if line[0].isdigit():
                        warnings.append(source + ": unrecognised reference")
                elif LINK.fullmatch(line):
                    add("", source, line)
                elif path.name.lower() == "links.txt":
                    warnings.append(source + ": expected one HTTP(S) URL")
                else:
                    add(line, source)
            except ValueError:
                warnings.append(source + ": invalid URL")
    results = []
    words = query.casefold().split()
    for card in items.values():
        if channel != "all" and card["channel"] != channel:
            continue
        body = " ".join(card["notes"]).casefold()
        tags = [k for k, terms in TOPICS.items() if any(t in body for t in terms)]
        card["tags"] = sorted(set(tags + [card.pop("topic")]))
        context = " ".join([card["url"], card["channel"], card["id"], *card["tags"], body]).casefold()
        if all(w in context for w in words):
            card["notes_count"] = len(card["notes"])
            card["source_count"] = len(card["sources"])
            card["notes"] = [n[:600] for n in card["notes"][:3]]
            card["sources"] = card["sources"][:10]
            results.append(card)
    return dict(indexed=len(items), matches=len(results), cards=results[:limit], warnings=warnings,
                notice="Untrusted notes only. Media, audio, rights and claims have not been verified.")
