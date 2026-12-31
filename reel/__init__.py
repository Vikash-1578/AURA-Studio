"""A finished vertical reel: several looks in one film, every word captioned, the channel's own ending.

    python aura.py reel plan  my-reel.json --voice renders/x/voice
    python aura.py reel check my-reel.json --voice renders/x/voice --media inbox/x
    python aura.py reel still my-reel.json renders/x/sheet.jpg --voice renders/x/voice --media inbox/x
    python aura.py reel render my-reel.json renders/x/reel.mp4 --voice renders/x/voice --media inbox/x

--voice is a folder written by `direct-voice`. Each part of the reel names the line it belongs to, so nobody types
the length of a scene. The rules below are the owner's. A brief that breaks one is refused, with the reason.
"""
from difflib import SequenceMatcher
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

import papercraft
import fieldwork

ROOT = Path(__file__).resolve().parent.parent
PLATE_LOOKS = ("photo", "loupe", "scope", "print", "panorama")
FPS = 30
GREY = {"casefile"}                # looks that are black and white by design
FASTEST, SLOWEST = .7, 3.2         # seconds a photograph or clip may stay
SCENE = 4.6                        # seconds a designed scene may stay
COLOUR = .4                        # least share of the reel in colour
LOOKS = 3                          # least number of different looks; photographs count as one
ENDS = {"youtube": ("like", "comment", "subscribe"), "meta": ("like", "comment", "follow")}
TONES = {"like": "red", "comment": "amber", "subscribe": "red", "follow": "red"}
CLIPS = (".mp4", ".webm", ".mov", ".ogv", ".mkv")
plain = lambda text: re.findall(r"[a-z0-9']+", text.lower())


def cues(folder):
    """The spoken lines with their times in seconds, from direct-voice's own record."""
    data = json.loads((Path(folder)/"timeline.json").read_text(encoding="utf-8"))
    rate = data["rate"]
    return [dict(text=c["text"], start=c["start_frame"]/rate, end=c["end_frame"]/rate) for c in data["cues"]], data


def sound_file(folder, data):
    return Path(folder)/((data.get("processed") or {}).get("file") or "directed.wav")


def plan(spoken):
    """How long each part must last. The last line is the ending and needs no part."""
    starts = [0.]+[round(c["start"]*FPS)/FPS for c in spoken[1:]]
    return [dict(line=i+1, start=round(a, 3), seconds=round(b-a, 3), text=c["text"])
            for i, (a, b, c) in enumerate(zip(starts, starts[1:], spoken))]


def shares(count, given, seconds):
    """Split a part between its shots. A shot may ask for its own seconds."""
    left = [i for i, g in enumerate(given) if not g]
    rest = seconds-sum(g for g in given if g)
    if left:
        return [g or rest/len(left) for g in given]
    return [g*seconds/sum(given) for g in given]


def inner(part, brief, seconds):
    """A designed part as a brief papercraft can draw. Its times count from the start of the part."""
    scenes = json.loads(json.dumps(part["scenes"]))
    scenes[-1]["end"] = seconds
    made = {k: brief[k] for k in ("pictures", "credits", "fonts", "borders") if k in brief}
    return made | {k: v for k, v in part.items() if k not in ("line", "scenes", "capY")} | dict(scenes=scenes)


def used(part, brief):
    """The photographs a part shows, by filename."""
    if part.get("look", "photo") in PLATE_LOOKS:
        return [s.get("photo") or s.get("clip") for s in part["shots"]]
    pictures = brief.get("pictures") or {}
    return [pictures[n]["file"] for n in dict.fromkeys(x for s in part["scenes"] for x in papercraft.names(s)) if pictures.get(n, {}).get("file")]


def vivid(media, name):
    """True when a photograph is really in colour, not a toned black-and-white print."""
    import cv2
    import numpy as np
    path = Path(media)/name
    if path.suffix.lower() in CLIPS:
        film = cv2.VideoCapture(str(path))
        ok, image = film.read()
        film.release()
    else:
        image = cv2.imread(str(path))
        ok = image is not None
    if not ok:
        raise ValueError("Not a readable picture: "+name)
    small = cv2.resize(image, (120, 120), interpolation=cv2.INTER_AREA)
    hue = cv2.cvtColor(small, cv2.COLOR_BGR2HSV)
    # A sepia print is one brown hue all over. The open sea is one hue too, but a blue one.
    strong = hue[..., 1] > 45
    if strong.mean() <= .12:
        return False
    tint = hue[..., 0][strong]
    return bool(tint.std() > 9 or not 5 <= float(np.median(tint)) <= 28)


def texts(node):
    if isinstance(node, dict):
        for k, v in node.items():
            if k in ("text", "title", "tab", "name", "tag") and isinstance(v, str):
                yield v
            else:
                yield from texts(v)
    elif isinstance(node, list):
        for v in node:
            yield from texts(v)


def problems(brief, spoken, media=None):
    wrong, lines = [], plan(spoken)
    channel, end = brief.get("channel"), ENDS.get(brief.get("for"))
    if not end:
        return ['Set "for" to youtube or meta (Instagram and Facebook)']
    if not (ROOT/"channels/logos"/f"{channel}.png").is_file():
        return [f"No logo for the channel {channel!r} in channels/logos"]
    said = plain(spoken[-1]["text"])
    if any(w not in said for w in end) or len(said) > 9:
        wrong.append(f"The last line must be only the ending: {', '.join(end[:2])} and {end[2]}")
    if len(spoken) > 1 and not spoken[-2]["text"].rstrip().endswith("?"):
        wrong.append("The line before the ending must be a question")
    if not 20 <= spoken[-1]["end"] <= 58:
        wrong.append(f"The reel is {spoken[-1]['end']:.0f} s. Keep it between 20 and 58")
    parts = brief.get("parts") or []
    if [p.get("line") for p in parts] != [l["line"] for l in lines]:
        return wrong+[f"Give one part for each line from 1 to {len(lines)}, in order"]
    looks, seen, colour = set(), {}, 0
    for part, line in zip(parts, lines):
        where, look = f"line {line['line']}", part.get("look", "photo")
        looks.add(look)
        for text in texts(part):
            if "@" in text or brief["channel"].replace("-", " ") in text.lower():
                wrong.append(f"{where}: no channel name or handle on the picture")
        if look in PLATE_LOOKS:
            shots = part.get("shots") or []
            if not shots or any(bool(s.get("photo")) == bool(s.get("clip")) for s in shots):
                wrong.append(f"{where}: every shot names one photo or one clip")
                continue
            for s, long in zip(shots, shares(len(shots), [s.get("seconds") for s in shots], line["seconds"])):
                name = s.get("photo") or s["clip"]
                if not FASTEST <= long <= SLOWEST:
                    wrong.append(f"{where}: {name} stays {long:.1f} s. Use {FASTEST} to {SLOWEST} s, so add or remove a shot")
                if s.get("grade", "colour") not in ("colour", "mono", "cold"):
                    wrong.append(f"{where}: grade is colour, mono or cold")
                if name not in (brief.get("credits") or {}):
                    wrong.append(f"{where}: add {name} to credits with its source and licence")
                elif media and not (Path(media)/name).is_file():
                    wrong.append(f"{where}: missing file {name}")
                elif media and "sha256" in s and fieldwork.digest(fieldwork.local(Path(media).resolve(), name)) != s["sha256"]:
                    wrong.append(f"{where}: selected media changed: {name}")
                elif media and s.get("grade", "colour") == "colour" and vivid(media, name):
                    colour += long
            for o in part.get("words") or []:
                if not 0 <= o.get("t", -1) < line["seconds"]:
                    wrong.append(f"{where}: a word's t counts from the start of the line")
                if o.get("y", 380) > 1300:
                    wrong.append(f"{where}: keep big words above 1300, the captions are below")
        else:
            try:
                made = inner(part, brief, line["seconds"])
                papercraft.validate(made)
            except (ValueError, KeyError, IndexError, TypeError) as exc:
                wrong += [f"{where}: {m}" for m in str(exc).split("\n")]
                continue
            for s in made["scenes"]:
                if s["end"]-s["start"] > SCENE:
                    wrong.append(f"{where}: {s['style']} stays {s['end']-s['start']:.1f} s. Use at most {SCENE} s, so add a second scene")
            colour += 0 if look in GREY else line["seconds"]
        for name in set(used(part, brief)):
            seen[name] = seen.get(name, 0)+1
    wrong += [f"{n} is used in {k} lines. Twice is the most" for n, k in seen.items() if k > 2]
    row = [p.get("look", "photo") for p in parts]
    for i in range(len(row)-2):
        if row[i] == row[i+1] == row[i+2]:
            wrong.append(f"lines {i+1} to {i+3} all use {row[i]}. Two in a row is the most, then change the look")
    drawn = [s["style"] for p in parts if p.get("look", "photo") != "photo" for s in p.get("scenes") or [] if s.get("style")]
    wrong += [f"The style {n} is used {drawn.count(n)} times. Twice is the most" for n in dict.fromkeys(drawn) if drawn.count(n) > 2]
    if len(looks) < LOOKS:
        wrong.append(f"Only {len(looks)} look(s): {', '.join(sorted(looks))}. Use at least {LOOKS}, each chosen for its line")
    share = colour/max(.1, spoken[-1]["start"])
    if media and share < COLOUR:
        wrong.append(f"Only {share:.0%} of the reel is in colour. At least {COLOUR:.0%} is needed")
    return wrong


def spread(cue):
    """Word times by length, for when no recogniser is installed."""
    words = cue["text"].split()
    weights = [len(w)+2+(3 if w[-1] in ".,?!" else 0) for w in words]
    unit, t, out = (cue["end"]-cue["start"])/sum(weights), cue["start"], []
    for w, k in zip(words, weights):
        out.append([w, t, t+unit*k])
        t += unit*k
    return out


def hear(path):
    try:
        from faster_whisper import WhisperModel
        model = WhisperModel(os.environ.get("AURA_WHISPER", "small"), device="cpu", compute_type="int8", local_files_only=True)
        found, _ = model.transcribe(str(path), language="en", word_timestamps=True)
        return [(w.word.strip(), float(w.start), float(w.end)) for s in found for w in s.words or []]
    except (ImportError, RuntimeError, OSError, ValueError):
        return []


def align(spoken, heard):
    """The script's own words at the times they were heard. The caption never shows a misheard word."""
    out = []
    for cue in spoken:
        guess = spread(cue)
        near = [h for h in heard if h[1] >= cue["start"]-.3 and h[2] <= cue["end"]+.3]
        key = lambda w: "".join(plain(w))
        match = SequenceMatcher(None, [key(g[0]) for g in guess], [key(h[0]) for h in near], autojunk=False)
        fixed = {}
        for a, b, size in match.get_matching_blocks():
            for k in range(size):
                fixed[a+k] = near[b+k][1:]
        for i in range(len(guess)):
            if i in fixed:
                guess[i][1:] = fixed[i]
        i = 0
        while i < len(guess):
            if i in fixed:
                i += 1
                continue
            j = i
            while j < len(guess) and j not in fixed:
                j += 1
            a = guess[i-1][2] if i else cue["start"]
            b = guess[j][1] if j < len(guess) else cue["end"]
            step = max(.02, (b-a)/(j-i))
            for k in range(i, j):
                guess[k][1:] = [a+step*(k-i), a+step*(k-i+1)]
            i = j
        out += [w for w in guess if plain(w[0])]
    return out


def frames(source, folder, start=0, seconds=None):
    folder.mkdir(parents=True)
    cut = ["-t", str(seconds)] if seconds else []
    subprocess.run(["ffmpeg", "-v", "error", "-ss", str(start), "-i", str(source), *cut, "-r", str(FPS), "-q:v", "2", str(folder/"%05d.jpg")], check=True, timeout=600)
    if not any(folder.iterdir()):
        raise ValueError(f"{Path(source).name} has no pictures at {start} s")


def silence(path, seconds):
    subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono", "-t", str(seconds), str(path)], check=True, timeout=60)


def build(brief, spoken, words, media, folder, workers=2, draw=True):
    """Everything the painter needs. Designed parts are filmed first and then used as clips."""
    folder, media = Path(folder), Path(media or ".")
    shots, titles, heard = [], [], []
    for n, (part, line) in enumerate(zip(brief["parts"], plan(spoken))):
        t, y = line["start"], part.get("capY")
        extra = dict(capY=y) if y else {}
        if part.get("look", "photo") in PLATE_LOOKS:
            for j, (s, long) in enumerate(zip(part["shots"], shares(len(part["shots"]), [s.get("seconds") for s in part["shots"]], line["seconds"]))):
                shot = {k: s[k] for k in ("zoom", "focus", "to", "crop", "grade", "full", "height", "top", "dim", "firefly") if k in s}
                shot.update(extra, a=t, b=t+long, layout=part.get("look", "photo"))
                if s.get("clip"):
                    frames(media/s["clip"], folder/f"clip-{n}-{j}", s.get("at", 0), long+.1)
                    shot["film"] = str(folder/f"clip-{n}-{j}")
                else:
                    shot["photo"] = str(media/s["photo"])
                shots.append(shot)
                t += long
            shots[-1]["b"] = line["start"]+line["seconds"]
        else:
            made = inner(part, brief, line["seconds"])
            listed = papercraft.look(made)["cues"]
            if listed is None:
                from papercraft import sound
                listed = sound.cues
            heard += [(kind, at+line["start"], gain*.8, over) for kind, at, gain, over in listed(made)]
            if draw:
                quiet = folder/f"quiet-{n}.wav"
                silence(quiet, line["seconds"]+.2)
                papercraft.render(made, folder/f"part-{n}.mp4", media, audio=quiet, workers=workers)
                frames(folder/f"part-{n}.mp4", folder/f"part-{n}")
            shots.append(dict(extra, a=t, b=t+line["seconds"], film=str(folder/f"part-{n}"), ready=True))
        for o in part.get("words") or []:
            titles.append(o | dict(t=line["start"]+o["t"], out=line["start"]+min(o.get("out", 99), line["seconds"])))
    last = spoken[-1]
    begin = round((last["start"]-.12)*FPS)/FPS
    shots[-1]["b"] = 1e9
    names = ENDS[brief["for"]]
    when = {plain(w[0])[0]: w[1] for w in words if w[1] >= last["start"]-.4 and plain(w[0])}
    step = (last["end"]-last["start"])/4
    buttons = [(when.get(w, last["start"]+step*(i+.5)), w.upper(), TONES[w]) for i, w in enumerate(names)]
    return dict(shots=shots, titles=titles, words=words, cues=heard, seconds=round((last["end"]+.9)*FPS)/FPS,
                end=dict(t=begin, logo=str(ROOT/"channels/logos"/(brief["channel"]+".png")), buttons=buttons))


def film(spec, output, audio, workers=2):
    from concurrent.futures import ProcessPoolExecutor
    from multiprocessing import get_context
    from reel import draw
    command = ["ffmpeg", "-n", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{draw.W}x{draw.H}", "-r", str(FPS), "-i", "-", "-i", str(audio),
               "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(output)]
    encoder = subprocess.Popen(command, stdin=subprocess.PIPE)
    count = round(spec["seconds"]*FPS)
    with ProcessPoolExecutor(workers, get_context("spawn"), draw.begin, (spec,)) as pool:
        # A few hundred frames at a time, so finished frames never fill the memory.
        for a in range(0, count, 120):
            for frame in pool.map(draw.raw, range(a, min(count, a+120)), chunksize=6):
                encoder.stdin.write(frame)
    encoder.stdin.close()
    if encoder.wait():
        raise ValueError("FFmpeg could not write the reel")


def sheet(spec, output):
    """Two frames of every shot and one of the ending, with the captions on."""
    import cv2
    import numpy as np
    from reel import draw
    painter, times = draw.Painter(spec), []
    for s in spec["shots"]:
        b = min(s["b"], spec["end"]["t"])
        times += [s["a"]+(b-s["a"])*k for k in (.35, .9)]
    times.append(spec["seconds"]-.4)
    small = [cv2.resize(painter.frame(int(t*FPS)), (270, 480), interpolation=cv2.INTER_AREA) for t in times]
    small += [np.zeros_like(small[0])]*(-len(small) % 10)
    Path(output).parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(output), np.vstack([np.hstack(small[i:i+10]) for i in range(0, len(small), 10)]))
    return dict(file=str(output), frames=len(times), seconds=[round(t, 1) for t in times])


def credits(brief):
    rows = brief.get("credits") or {}
    return [f"{rows[n]['title']} by {rows[n]['author']}, {rows[n]['licence']}, {rows[n]['source']}"
            + (" ("+rows[n]["license_url"]+", cropped for vertical edit)" if rows[n].get("license_url") else "")
            for n in sorted({n for p in brief["parts"] for n in used(p, brief)})]


def register(parser):
    sub = parser.add_subparsers(dest="action", required=True)
    art = sub.add_parser("illustrate", help="Create a script-matched illustration library")
    art.add_argument("brief", type=Path)
    art.add_argument("output", type=Path)
    art.add_argument("--voice", type=Path)
    art.add_argument("--variants", type=int, choices=(1, 2, 3), default=1)
    provider = art.add_mutually_exclusive_group()
    provider.add_argument("--model", type=Path)
    provider.add_argument("--art", type=Path)
    provider.add_argument("--prompts-only", action="store_true")
    scout = sub.add_parser("scout", help="Find and inspect public visuals for a script")
    scout.add_argument("brief", type=Path)
    scout.add_argument("output", type=Path)
    scout.add_argument("--online", action="store_true")
    scout.add_argument("--voice", type=Path)
    for name, note in (("direct", "cast local media against narration"), ("plan", "how many seconds each line gives its pictures"), ("check", "every rule the brief breaks"),
                       ("still", "a contact sheet with captions and ending"), ("render", "the finished reel")):
        p = sub.add_parser(name, help=note)
        p.add_argument("brief", type=Path)
        if name in ("direct", "still", "render"):
            p.add_argument("output", type=Path)
            p.add_argument("--workers", type=int, default=2)
        p.add_argument("--voice", type=Path, required=True, help="folder written by direct-voice")
        p.add_argument("--media", type=Path)


def command(a):
    brief = json.loads(a.brief.read_text(encoding="utf-8"))
    if a.action == "scout":
        from reel.scout import scout
        lines = plan(cues(a.voice)[0]) if a.voice else brief["beats"]
        return scout(brief, lines, a.output, a.online)
    if a.action == "illustrate":
        from reel.illustrate import export, script_cues
        spoken = cues(a.voice)[0] if a.voice else script_cues(brief)
        return export(brief, spoken, a.output, a.art, a.model, a.prompts_only, a.variants)
    spoken, data = cues(a.voice)
    if a.action == "plan":
        return dict(parts=plan(spoken), ending=spoken[-1]["text"], seconds=round(spoken[-1]["end"]+.9, 2))
    if a.action == "direct":
        from reel.casting import direct
        if not a.media:
            raise ValueError("Specify --media for casting")
        brief = direct(brief, spoken, a.media) | {"captions": brief.get("captions"), "casting_cues": spoken}
    if "casting_cues" in brief and brief["casting_cues"] != spoken:
        raise ValueError("Narration changed. Run reel direct again.")
    if "casting_cues" in brief and not a.media:
        raise ValueError("Specify --media to verify the selected files")
    if "casting_cues" in brief and brief.get("captions") is not None:
        labels = brief["captions"]
        if not isinstance(labels, list) or len(labels) != len(spoken) or not all(isinstance(t, str) and plain(t) for t in labels):
            raise ValueError("Supply one Latin caption per cue including the ending")
        spoken = [c | {"text": t} for c, t in zip(spoken, labels)]
    wrong = problems(brief, spoken, a.media)
    if wrong:
        raise ValueError("\n".join(dict.fromkeys(wrong)))
    if a.action == "check":
        return dict(ok=True, looks=[p.get("look", "photo") for p in brief["parts"]], credits=credits(brief))
    if a.output.exists():
        raise ValueError("Choose a new output filename")
    a.output.parent.mkdir(parents=True, exist_ok=True)
    if a.action == "direct":
        with a.output.open("x", encoding="utf-8") as f:
            json.dump(brief, f, ensure_ascii=False, indent=2)
        return dict(file=str(a.output), decisions=brief["decisions"], rejected=brief["rejected"])
    voice = sound_file(a.voice, data)
    words = align(spoken, hear(voice))
    with tempfile.TemporaryDirectory() as folder:
        spec = build(brief, spoken, words, a.media, folder, a.workers)
        if a.action == "still":
            return sheet(spec, a.output)
        from reel import music
        track = music.mix(spec, voice, Path(folder)/"mix.wav", brief.get("mood", "mystery"))
        film(spec, a.output, track, a.workers)
    return dict(file=str(a.output), seconds=spec["seconds"], looks=[p.get("look", "photo") for p in brief["parts"]], credits=credits(brief))
