"""Toon: cartoon stories with characters that walk, feel and speak, for children's channels.

Nothing is a picture file. A scene names a place, a paint, and a cast; each member of the cast has a list of actions,
faces and lines. Any part goes with any other. The renderer is papercraft's.

    python aura.py toon parts
    python aura.py toon still toon/examples/story.json renders/story.jpg
    python aura.py toon speak toon/examples/story.json renders/story
    python aura.py toon render renders/story/brief.json renders/story.mp4 --voice renders/story/voice.wav
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PARTS = json.loads((HERE/"parts.json").read_text(encoding="utf-8"))
RATE = 24000
# What an action sounds like: (sound, gain, seconds between)
HEARD = {"walk": ("step", .22, .48), "tired walk": ("step", .2, .83), "run": ("step", .3, .24), "skip": ("step", .25, .38), "hop": ("slap", .2, .67),
         "jump": ("whoosh", .3, 1.9), "kick a ball": ("slap", .4, 1.6), "throw": ("whoosh", .35, 1.7), "dig": ("rustle", .35, 1.25),
         "sweep": ("rustle", .3, 1.1), "clap": ("slap", .35, .33), "water plants": ("rain", .2, 2), "swim": ("whoosh", .2, 1.1), "fall and get up": ("slap", .5, 3.4)}


def zoom(a, b, p):
    import mapfilm
    return mapfilm.zoom(a, b, p)


def fade(a, b, p):
    import cv2
    return cv2.addWeighted(a, 1-p, b, p, 0)


def iris(a, b, p):
    """A black circle closes on the old scene and opens on the new one."""
    import cv2
    import numpy as np
    h, w = a.shape[:2]
    mask = np.zeros((h, w), np.uint8)
    cv2.circle(mask, (w//2, int(h*.62)), int(1300*abs(1-2*p)), 255, -1, cv2.LINE_AA)
    return cv2.bitwise_and(a if p < .5 else b, a if p < .5 else b, mask=mask)


def cues(brief):
    out = []
    for s in brief["scenes"]:
        if (s.get("cut") or {}).get("type", "cut") in ("zoom", "sweep"):
            out.append(("whoosh", float(s["start"])-.2, .35, .5))
        for m in s.get("cast") or []:
            steps = m.get("do") or []
            for i, d in enumerate(steps):
                if d["act"] in HEARD:
                    name, gain, gap = HEARD[d["act"]]
                    t, end = float(d["t"]), float(d.get("end") or (steps[i+1]["t"] if i+1 < len(steps) else s["end"]))
                    while t < end-.1:
                        out.append((name, t, gain, gap if name == "rain" else None))
                        t += gap
    return out+[(m["kind"], float(m["t"]), .6*m.get("gain", 1), m.get("over")) for m in brief.get("sounds") or []]


def check(brief):
    """Every part must exist, and everything a character does must fall inside its scene."""
    wrong = []
    known = lambda kind, name, where: None if name in PARTS[kind] else wrong.append(f"{where}: no {kind} called {name!r}. Use {', '.join(PARTS[kind])}")
    for i, s in enumerate(brief["scenes"]):
        where, start, end = f"scene {i+1}", float(s["start"]), float(s["end"])
        known("place", s.get("place"), where)
        if s.get("skin", brief.get("skin", "soft")) != "soft":
            known("skin", s.get("skin", brief.get("skin")), where)
        for m in s.get("cast") or []:
            who = f"{where}, {m.get('who')}"
            known("cast", m.get("who"), where)
            for key, kind, name in (("do", "act", "act"), ("feel", "face", "face"), ("say", None, None)):
                before = start-.31
                for d in m.get(key) or []:
                    t = d.get("t")
                    if not isinstance(t, (int, float)) or not start-.3 <= t <= end:
                        wrong.append(f"{who}: every {key} entry needs a time t inside the scene")
                    elif t < before:
                        wrong.append(f"{who}: put {key} in order of time")
                    else:
                        before = t
                    if kind and d.get(name) != "stand":
                        known(kind, d.get(name), who)
                    if key == "say" and (not str(d.get("text") or "").strip() or not isinstance(d.get("end"), (int, float)) or d["end"] <= (t or 0)):
                        wrong.append(f"{who}: a line needs text, t and a later end. Run toon speak to time it")
    return wrong


LOOK = dict(styles={"play": "Characters acting in a place"}, needs={"play": ("place",)}, untimed={"play"}, page=HERE/"page.html", cues=cues, grain=0, shade=0,
            flicker=0, cuts={"zoom": zoom, "fade": fade, "iris": iris}, check=check, chunk=3)


def loudness(samples, rate, start, end):
    """How open a mouth is, thirty times a second, from the voice itself."""
    import numpy as np
    out = []
    for f in range(max(1, round((end-start)*30))):
        a = int((start+f/30)*rate)
        part = samples[a:a+rate//24]
        out.append(float(np.sqrt(np.mean(part**2))) if len(part) else 0.)
    top = float(np.percentile(out, 92)) or 1.
    return [round(min(1., v/top), 2) for v in out]


def lips(brief, wav):
    """Give each line the loudness of a finished recording that runs along the film."""
    import wave
    import numpy as np
    with wave.open(str(wav)) as f:
        rate, many = f.getframerate(), f.getnchannels()
        if f.getsampwidth() != 2:
            raise ValueError("Give the voice as a 16-bit WAV")
        samples = np.frombuffer(f.readframes(f.getnframes()), "<i2").astype(np.float32).reshape(-1, many).mean(1)/32768
    for s in brief["scenes"]:
        for m in s.get("cast") or []:
            for d in m.get("say") or []:
                d["loud"] = loudness(samples, rate, d["t"], d["end"])
    return brief


def speak(brief, folder):
    """Say every line with the local voice, stretch the scenes to fit, and write brief.json and voice.wav."""
    import numpy as np
    import voice
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=False)
    model, shift, laid = voice.load_model("kokoro"), 0., []
    for s in brief["scenes"]:
        first, last = float(s["start"]), float(s["end"])
        lines = sorted((d for m in s.get("cast") or [] for d in m.get("say") or []), key=lambda d: d["t"])
        free, late = first, 0.
        moved = []
        for d in lines:
            who = next(m for m in s["cast"] if d in (m.get("say") or []))
            sound, rate = voice.synth("kokoro", d["text"], d.get("language", "hi"), who.get("voice"), model=model)
            pitch = float(who.get("pitch", 1))
            if not .7 <= pitch <= 1.6:
                raise ValueError("pitch must be from .7 to 1.6")
            # A smaller character speaks higher and quicker, like a tape played fast.
            sound = np.interp(np.arange(0, len(sound)-1, pitch), np.arange(len(sound)), np.asarray(sound, np.float32).squeeze())
            t = max(d["t"], free)
            moved.append((d["t"], t-d["t"]))
            d["t"], d["end"] = round(t, 3), round(t+len(sound)/rate, 3)
            free = d["end"]+.25
            d["loud"] = loudness(np.asarray(sound, np.float32), rate, 0, len(sound)/rate)
            laid.append((d, np.asarray(sound, np.float32), rate))
        late = max(0., free+.15-last) if lines else 0.
        # What was planned for after a line still comes after it.
        for m in s.get("cast") or []:
            for d in (m.get("do") or [])+(m.get("feel") or []):
                push = max([b for a, b in moved if a <= d["t"]] or [0.])
                for k in ("t", "end"):
                    if d.get(k) is not None:
                        d[k] = round(d[k]+push+shift, 3)
            for d in m.get("say") or []:
                d["t"], d["end"] = round(d["t"]+shift, 3), round(d["end"]+shift, 3)
        for c in s.get("camera") or []:
            c["t"] = round(c["t"]+shift, 3)
        s["start"], s["end"] = round(first+shift, 3), round(last+shift+late, 3)
        shift += late
    whole = np.zeros(int((brief["scenes"][-1]["end"]+.1)*RATE), np.float32)
    for d, sound, rate in laid:
        if rate != RATE:
            raise ValueError("The voice changed its sample rate")
        a = int(d["t"]*RATE)
        whole[a:a+len(sound)] += sound[:len(whole)-a]
    voice.export(whole, RATE, folder/"voice.wav")
    (folder/"brief.json").write_text(json.dumps(brief, ensure_ascii=False, indent=1), encoding="utf-8")
    return dict(brief=str(folder/"brief.json"), voice=str(folder/"voice.wav"), seconds=brief["scenes"][-1]["end"], lines=len(laid))


def register(parser):
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("parts", help="every paint, character, face, action and place")
    for name in ("check", "still", "speak", "lips", "render"):
        p = sub.add_parser(name)
        p.add_argument("brief", type=Path)
        if name == "lips":
            p.add_argument("wav", type=Path)
        if name != "check":
            p.add_argument("output", type=Path)
        if name in ("still", "render"):
            p.add_argument("--workers", type=int, default=2)
        if name == "render":
            p.add_argument("--voice", type=Path)
            p.add_argument("--audio", type=Path, help="a finished mix, used as it is")


def command(a):
    import papercraft
    if a.action == "parts":
        return PARTS
    brief = json.loads(a.brief.read_text(encoding="utf-8"))
    if brief.get("look") != "toon":
        raise ValueError('Set "look" to toon')
    if a.action == "check":
        papercraft.validate(brief)
        return dict(scenes=len(brief["scenes"]), seconds=brief["scenes"][-1]["end"])
    if a.action == "still":
        return papercraft.sheet(brief, a.output, None, a.workers)
    if a.action == "speak":
        return speak(brief, a.output)
    if a.action == "lips":
        if a.output.exists():
            raise ValueError("Choose a new output filename")
        a.output.write_text(json.dumps(lips(brief, a.wav), ensure_ascii=False, indent=1), encoding="utf-8")
        return dict(brief=str(a.output))
    return papercraft.render(brief, a.output, None, a.audio, a.workers, a.voice)
