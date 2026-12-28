"""Explainable local shot direction. The same decisions drive previews and production."""
import json
from pathlib import Path
import re
import tempfile

import director

# The third field describes the visual operation, not a claim about the subject.
MOTIFS = {
    "tag": ("The price", "Uncover the sale tag before asking what remains."),
    "receipt": ("The costs", "Feed a receipt through the frame, exposing deductions."),
    "parcel": ("In transit", "Carry the box along a dotted path without implying geography."),
    "coin": ("What's left?", "Isolate one coin as a question, not a profit estimate."),
    "fork": ("The choice", "Follow a single point until its path splits."),
    "clock": ("Time passes", "Let a clock hand compress elapsed time."),
    "echo": ("The effect", "Expand one impulse into a chain of rings."),
    "lens": ("A closer look", "Move a lens across a field to isolate a detail."),
}
RULES = [
    ("fork", r"choice|decision|choose|फैसल|निर्णय|चुनाव|विकल्प"),
    ("clock", r"deadline|time|hours?|minutes?|समय|वक्त|घंट|मिनट"),
    ("echo", r"impact|consequence|effect|असर|प्रभाव|नतीज"),
]
SUBJECTS = {"sale":"tag","cost":"receipt","shipping":"parcel","balance":"coin","time":"clock"}
ECLIPSE = [
    ("miss",r"miss|above|below|ऊपर|नीचे|चूक"),
    ("tilt",r"tilt|inclined|झुक"),
    ("aligned",r"shadow.*(?:falls|hits|lands)|परछा.*पड़|छाया.*पड़"),
    ("new-moon",r"new moon|अमाव|बीच"),
    ("eclipse",r"eclipse|ग्रहण"),
]


def choose(shot, astronomy):
    text = shot["text"]
    if astronomy:
        if shot["role"] == "hook" and re.search("eclipse|ग्रहण", text, re.I):
            return "eclipse"
        for key, pattern in ECLIPSE:
            if re.search(pattern, text, re.I):
                return key
    for key, pattern in RULES:
        if re.search(pattern, text, re.I):
            return key
    return SUBJECTS.get(shot["subject"], "lens")


BENCH = {
    "gpu-open": ("Graphics card", "Orbit the spinning cooler, release screws and lift the housing."),
    "gpu-die": ("Contact plate", "Approach the exposed die and seat the copper base."),
    "gpu-pipes": ("Heat pipes", "Follow a heat pulse along pipes into the fins."),
    "gpu-flow": ("Airflow", "Lower the shroud, spin up both fans and trace the airflow."),
}


def layer(key, channel):
    if key in BENCH:
        return dict(kind="bench", preset=key, channel=channel)
    import documentary
    if key in documentary.SHOTS:
        return dict(kind="documentary",preset=key)
    import studies
    import eclipse
    if key in MOTIFS:
        return dict(kind="motif", preset=key, channel=channel)
    if key in eclipse.TITLES:
        return dict(kind="eclipse", preset=key)
    if key in studies.NAMES:
        return dict(kind="study", preset=key)
    raise ValueError("Unknown visual: " + str(key))


def direct(board, beats):
    import studies
    import eclipse
    shots = board["shots"]
    astronomy = any(re.search(r"solar eclipse|सूर्य\s*ग्रहण", s["text"], re.I) for s in shots)
    import asset_factory
    previous = None
    changes, flags = [], []
    for i, (shot, beat) in enumerate(zip(shots, beats, strict=True)):
        sid = shot["id"]
        if beat.get("shot_request"):
            shot.update(visual="pending",medium="asset request",asset=None,title=sid,
                        action=beat["action"],camera=beat["camera"],selection="awaiting asset")
            previous = None
            continue
        locked = "visual" in beat
        automatic = not locked and "media" not in beat and asset_factory.recognizes(shot["text"])
        if "scene" in beat or automatic:
            if locked or "media" in beat:
                raise ValueError("Choose one of scene, visual or media")
            previous = asset_factory.plan(shot["text"], beat.get("scene"), previous)
            asset_factory.direct(shot,previous)
            shot.update(source=beat.get("source"), transition="Cut" if i else "Open",
                        view="Portrait", emotion=beat.get("delivery","neutral"))
            continue
        previous = None
        key = beat["visual"] if locked else choose(shot, astronomy)
        if key == "lens" and not locked and "media" not in beat:
            flags.append([sid, "Generic insert. Review subject fit."])
        if i and key == shots[i-1]["visual"] and "media" not in beat:
            if not locked and key in MOTIFS:
                replacement = "echo" if key == "lens" else "lens"
                changes.append([sid, f"Repeated {key}. Cut to {replacement} insert."])
                key = replacement
            else:
                flags.append([sid, "Repeated illustration retained. Review continuity."])
        kind = layer(key, board["channel"])["kind"]
        if kind == "bench":
            title, action = BENCH[key]
        elif kind == "documentary":
            import documentary
            title, action = documentary.SHOTS[key]
        elif kind == "motif":
            title, action = MOTIFS[key]
        elif kind == "eclipse":
            title, action = eclipse.TITLES[key], "Show relative positions. Diagram is not to scale."
        else:
            title, action = studies.NAMES[key]
        turn = re.search(r"\b(?:but|however|yet)\b|लेकिन|मगर|फिर भी", shot["text"], re.I)
        mood = ("curiosity" if not i else "resolution" if i==len(shots)-1 else
                "tension" if turn else "discovery")
        move = {"curiosity":"push","tension":"pull","discovery":"drift","resolution":"push"}[mood]
        if key in ("receipt","tilt","miss","aligned") or kind in ("study","documentary","bench"):
            move = "hold"
        elif i>=2 and all(s["camera"]!="hold" for s in shots[i-2:i]):
            changes.append([sid, "Two moving shots. Lock camera for a reading beat."])
            move = "hold"
        if len(shot["text"].split())>16:
            flags.append([sid, "Long beat. Consider splitting at a clause."])
        shot.update(visual=key, source=beat.get("source"), selection="manual" if locked else "automatic",
                    emotion=mood, camera=move, title=title, action=action, medium=kind,
                    asset=key, transition="Cut" if i else "Open", view="Portrait",
                    lighting="Illustrated", rationale=f"{shot['subject']} / {mood} / {action}")
    board["critique"] = dict(adjustments=changes, review=flags)
    return board


def camera(move, frames, channel):
    end = max(1, int((frames-1)*.8))
    zoom = 1.045 if channel=="veriova" else 1.065
    if move == "hold":
        return {}
    if move == "drift":
        return dict(zoom=1.04, x=[[0,-11],[end,11]])
    a,b = (zoom,1) if move=="pull" else (1,zoom)
    return dict(zoom=[[0,a],[end,b]])


def timeline(board, timed, layers):
    scenes = []
    for idea, shot, art in zip(board["shots"], timed["shots"], layers, strict=True):
        frames = shot["end_frame"] - shot["start_frame"]
        if art["kind"] == "bench":
            pause = round(idea.get("pause_ms",0)*timed["fps"]/1000)
            next_lead = (8 if board["channel"]=="veriova" else 5) if len(scenes)+1<len(layers) else 0
            art = dict(art, text=idea["text"], captions=idea.get("captions",[]),
                       finish=idea.get("finish","toon"),
                       tail=max(0,pause-next_lead),
                       lead=round(shot["voice_start"]*timed["fps"])-shot["start_frame"])
        scenes.append(dict(id=shot["id"], frames=frames, layers=[art], treatment=idea.get("look","original"),
                           camera=camera(idea.get("camera","hold"), frames, board["channel"])))
    return dict(schema=1, fps=timed["fps"], scenes=scenes)


def inspect(spec, folder):
    from PIL import Image, ImageChops, ImageStat
    import production
    samples, offset = [], 0
    sheet = Image.new("RGB",(540, 320*len(spec["scenes"])), "#101321")
    for row, scene in enumerate(spec["scenes"]):
        frames = []
        for col, p in enumerate((.1,.5,.9)):
            frame = production.compose(spec, offset+round((scene["frames"]-1)*p), folder)
            thumb = frame.resize((180,320), Image.Resampling.LANCZOS)
            sheet.paste(thumb,(col*180,row*320))
            frames.append(thumb.convert("L"))
        offset += scene["frames"]
        contrast = min(ImageStat.Stat(im).stddev[0] for im in frames)
        delta = max(ImageStat.Stat(ImageChops.difference(a,b)).mean[0]
                    for a,b in zip(frames,frames[1:]))
        samples.append(dict(id=scene["id"], contrast=round(contrast,2), change=round(delta,2),
                            review=[msg for issue,msg in ((contrast<12,"Low contrast"),
                                                         (delta<.4,"Little change")) if issue]))
    sheet.save(folder/"frames.jpg",quality=92)
    return samples


def create(channel, script, folder, takes=None):
    import aura
    dest = Path(folder).absolute()
    if dest.exists() or dest.is_symlink():
        raise ValueError("Choose a new direction folder")
    if Path(script).suffix.lower()==".json":
        beats = json.loads(Path(script).read_text(encoding="utf-8-sig"))
        if isinstance(beats,dict):
            if beats.get("channel") != channel:
                raise ValueError("Channel mismatch")
            beats = beats["beats"]
        if not isinstance(beats,list) or not all(isinstance(b,dict) for b in beats):
            raise ValueError("Expected script beats")
        lines = director.validate_lines([b.get("text") for b in beats])
    else:
        lines = director.parse(script)
        beats = [{} for _ in lines]
    board, voice, score = director.plan(channel,lines,takes)
    direct(board,beats)
    import field_media
    field_media.plan(board,beats)
    spec = timeline(board, board, [s.get("plate") or layer(s["visual"],channel) for s in board["shots"]])
    dest.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as temp:
        out = Path(temp).resolve()/"direction"
        out.mkdir()
        field_media.snapshot(beats,Path(script).resolve().parent,out)
        import asset_factory
        asset_factory.materialize(spec,out)
        board["critique"]["frames"] = inspect(spec,out)
        aura.save(out/"direction.json",board)
        aura.save(out/"voice.json",voice)
        aura.save(out/"sound.json",score)
        aura.save(out/"timeline.json",spec)
        out.rename(dest)
    return dict(folder=str(dest), shots=len(lines), critique=board["critique"])
