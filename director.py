"""Offline beat planning for short Hindi or English narration."""
from pathlib import Path
import json
import math
import re
import tempfile
import wave

from planner import STEPS

ROOT = Path(__file__).resolve().parent
FPS = 30
# Specific subjects take precedence over broad editorial categories.
RULES = [
    ("orbit", r"orbit|घूम|परिक्रमा|चक्कर"),
    ("light", r"sunlight|सूरज|धूप|sunlit"),
    ("moon", r"moon|चाँद|चांद|चंद्र"),
    ("shipping", r"deliver|shipping|पैकिंग|डिलीवरी|भेज"),
    ("cost", r"cost|लागत|खर्चा"),
    ("balance", r"profit|margin|बचे|मुनाफ"),
    ("sale", r"revenue|sales?|बिक्री|₹"),
    ("route", r"route|map|रास्ता|नक्शा"),
    ("time", r"\b(?:18|19|20)\d\d\b|साल|वर्ष"),
    ("figure", r"\d"),
]
# Subject, staging, framing, motion, medium, required asset
SHOTS = {
 "moon": ("Changing shape","Hold the lunar rim still as the shadow boundary moves across it.",
          "Close-up","Push in 8%","2D mask","Textured lunar disc"),
 "light": ("One lit half","Move light from left to right. Keep the shadow on the far side.",
           "Side view","Lock the camera","2D diagram","Parallel rays and a half-lit sphere"),
 "orbit": ("Our viewpoint","Keep Earth centred. Trace the orbit, then compare the visible phases.",
           "Wide overhead","Follow the arc","2D diagram","Earth, orbit and phase strip"),
 "sale": ("The receipt","Slide a receipt out of black. Isolate the sale figure before revealing costs.",
          "Top shot","Push towards the total","2D motion","Illustrative receipt"),
 "cost": ("Cost of goods","Open the package. Pin the cost tag to the goods, separate from delivery.",
          "Three-quarter view","Tilt down","3D blockout","Unbranded package and price tag"),
 "shipping": ("Getting it there","Move a parcel along one route. Leave the delivery charge at the endpoint.",
              "Wide overhead","Track left to right","2D motion","Parcel and schematic route"),
 "balance": ("What remains","Set the remainder apart. Keep the qualifier visible until the cut.",
             "Close-up","Settle to a hold","2D type","Remainder and expense qualifier"),
 "route": ("Trace the journey","Anchor the endpoints before drawing a route. Verify geography.",
           "Overhead","Track the route","2D map","Verified map and endpoint labels"),
 "time": ("Place the moment","Match the date to a sourced image. Label any reconstruction.",
          "Wide shot","Slow push","2.5D layers","Dated source and rights record"),
 "figure": ("Read the figure","Keep units beside the value. Introduce the comparison only after the baseline.",
            "Detail","Hold","2D type","Verified figure, period and units"),
 "hook": ("Open question","Reveal one telling detail. Hold the wider setting back.",
          "Macro","Pull back","2.5D layers","Subject detail and background"),
 "explain": ("Show the link","Place the cause on the left. Reveal the result on the right.",
             "Medium","Slide right","2D diagram","Cause and effect pair"),
 "finish": ("Resolve","Return to the opening subject and hold the changed detail.",
            "Wide shot","Ease to still","2D layers","Opening subject with updated detail"),
}


def parse(path):
    raw = Path(path).read_text(encoding="utf-8-sig")
    if Path(path).suffix.lower()==".json":
        rows = json.loads(raw)
        if not isinstance(rows,list) or any(not isinstance(r,dict) for r in rows):
            raise ValueError("Expected a voice cue array")
        lines = [r.get("text") for r in rows]
    else:
        lines = [s.strip() for s in raw.splitlines() if s.strip()]
        if len(lines)==1:
            lines = re.split(r"(?<=[।!?])\s+|(?<=\.)\s+(?=[^0-9])",lines[0])
    return validate_lines(lines)


def validate_lines(lines):
    if not 1<=len(lines)<=30 or any(not isinstance(s,str) or not 1<=len(s.strip())<=300 for s in lines):
        raise ValueError("Supply 1–30 narration beats of 1–300 characters")
    return [s.strip() for s in lines]


def timings(takes, lines):
    if takes is None:
        return [max(1.5,len(s.split())/2.75+.12*s.count(",")) for s in lines]
    root = Path(takes)
    info = json.loads((root/"timeline.json").read_text(encoding="utf8"))
    if [c["text"].strip() for c in info["cues"]] != lines:
        raise ValueError("Takes do not match script order and text")
    lengths = []
    for i in range(len(lines)):
        path = root/f"line-{i+1:02}.wav"
        if path.is_symlink():
            raise ValueError("Redirected take")
        try:
            with wave.open(str(path),"rb") as w:
                if w.getnchannels()!=1 or w.getsampwidth()!=2 or not 16000<=w.getframerate()<=48000:
                    raise ValueError("Expected mono PCM16 narration")
                duration = w.getnframes()/w.getframerate()
                if not .1<=duration<=60 or len(w.readframes(w.getnframes()))!=2*w.getnframes():
                    raise ValueError("Invalid or truncated take")
                lengths.append(duration)
        except (wave.Error,EOFError) as exc:
            raise ValueError("Invalid WAV") from exc
    return lengths


def directed_track(takes, lines):
    if takes is None:
        return None
    root = Path(takes)
    info = json.loads((root/"timeline.json").read_text(encoding="utf8"))
    path = root/"directed.wav"
    if not path.exists() and not any("end_frame" in c for c in info["cues"]):
        return None  # Legacy line-only session
    if path.is_symlink() or not path.is_file():
        raise ValueError("Missing or redirected directed.wav")
    with wave.open(str(path),"rb") as w:
        rate = w.getframerate()
        if (rate!=info["rate"] or not 16000<=rate<=48000 or w.getnchannels()!=1
                or w.getsampwidth()!=2 or w.getnframes()>60*rate):
            raise ValueError("Invalid directed audio format or length")
        cursor = 0
        for c,line in zip(info["cues"],lines,strict=True):
            if (c["text"].strip()!=line or c["start_frame"]!=cursor or
                    not cursor<c["end_frame"]<=w.getnframes() or not 0<=c["pause_ms"]<=5000):
                raise ValueError("Inconsistent directed cue timing")
            cursor = c["end_frame"]+round(rate*c["pause_ms"]/1000)
        if cursor!=w.getnframes() or len(w.readframes(cursor))!=2*cursor:
            raise ValueError("Directed track length mismatch")
    processed = info.get("processed") or {}
    if processed:
        if processed.get("file")!="directed-processed.wav":
            raise ValueError("Unexpected processed narration name")
        copy = root/"directed-processed.wav"
        if copy.is_symlink() or not copy.is_file():
            raise ValueError("Missing or redirected processed narration")
        with wave.open(str(copy),"rb") as w:
            if (w.getframerate()!=rate or w.getnchannels()!=1 or w.getsampwidth()!=2
                    or w.getnframes()!=cursor):
                raise ValueError("Processed narration does not match the directed take")
    return info


def plan(channel, lines, takes=None):
    if channel not in ("biz-blitz","veriova"):
        raise ValueError("Unknown channel")
    profile = json.loads((ROOT/"channels"/(channel+".json")).read_text(encoding="utf8"))
    doc = channel=="veriova"
    cursor, shots, voice, effects, quiet, starts = 0, [], [], [], [], []
    lengths = timings(takes,lines)
    track = directed_track(takes,lines)
    for i,(line,length) in enumerate(zip(lines,lengths)):
        ask = "?" in line or bool(re.search(r"क्यों|कैसे|\bwhy\b",line,re.I))
        last = i==len(lines)-1
        role = "hook" if i==0 else "finish" if last else "explain"
        key = next((k for k,p in RULES if re.search(p,line,re.I)),role)
        title,action,view,move,medium,asset = SHOTS[key]
        if shots and shots[-1]["subject"]==key:
            view,move = ("Insert","Hold the key detail") if shots[-1]["view"]!="Insert" else ("Wide","Pull back")
        lead = 8 if doc else 5
        tail = 18 if last else 15 if ask else 8 if doc else 6
        frames = lead+math.ceil(length*FPS)+tail
        begin, end = cursor/FPS, (cursor+frames)/FPS
        delivery = "curious" if ask else "reveal" if last else "neutral"
        voice.append(dict(text=line,delivery=delivery,pause_ms=round(1000*(tail+(0 if last else lead))/FPS)))
        starts.append([round((cursor+lead)/FPS,5),1])
        if track:
            cue = track["cues"][i]
            rate = track["rate"]
            starts[-1][0] = lead/FPS + cue["start_frame"]/rate
            voice[-1] = {k:cue[k] for k in ("text","delivery","pause_ms")}
            stop = cue["end_frame"] + round(rate*cue["pause_ms"]/1000)
            boundary = lead+math.ceil(stop*FPS/rate)
            if not last:
                boundary -= min(lead, (stop-cue["end_frame"])*FPS//rate)
            frames = boundary-cursor
            end = boundary/FPS
            if frames<1:
                raise ValueError("Directed shot shorter than one frame")
        effect = ("paper" if doc else "sweep") if i==0 else "impact" if last else "sweep" if doc else "paper"
        fx_time = round(begin,5)
        effects.append([effect,fx_time,.38 if effect!="impact" else .6,-18 if doc else -15,
                        0 if effect=="impact" else -.5,0 if effect=="impact" else .5])
        if ask and not last:
            if not track or cue["pause_ms"]>=650:
                quiet.append([round(end-.38,5),.34])
        flags = [profile["review"]]
        if re.search(r"[0-9₹%]",line):
            flags.append("Verify value, unit, scope and arithmetic or label as illustrative.")
        if key in ("orbit","light","moon"):
            flags.append("Schematic only. Check lighting and observer viewpoint.")
        shots.append(dict(id=f"S{i+1:02}",role=role,subject=key,title=title,text=line,
                      start_frame=cursor,end_frame=cursor+frames,voice_start=starts[-1][0],
                      action=action,view=view,camera=move,medium=medium,asset=asset,
                      lighting=("Cool shadows, warm paper highlights" if doc else "Hard side key, cobalt shadows"),
                      transition="Open" if not i else "Paper wipe" if doc else "Match cut",
                      sound=effect,review=flags))
        cursor += frames
    if cursor>60*FPS:
        raise ValueError("Split into sections of at most 60 seconds for the sound engine")
    score = dict(seconds=round(cursor/FPS,6),lines=starts,effects=effects,quiet=quiet)
    if track:
        score["directed"] = dict(offset=starts[0][0],ends=[
            starts[0][0]+c["end_frame"]/track["rate"] for c in track["cues"]],
            file=(track.get("processed") or {}).get("file","directed.wav"))
        score["seconds"] = max(score["seconds"],math.ceil(max(
            start+duration for _,start,duration,*_ in effects)*FPS)/FPS)
        cursor = round(score["seconds"]*FPS)
        if cursor>60*FPS:
            raise ValueError("Split the directed section at 60 seconds")
        shots[-1]["end_frame"] = cursor
    board = dict(channel=channel,profile=profile,fps=FPS,frames=cursor,
                 timing="recorded" if takes else "estimated",shots=shots,
                 production=[dict(task=k,requires=d,owner=o,action=a) for k,(d,o,a) in STEPS.items()])
    return board,voice,score


def create(channel, script, folder, takes=None):
    from board_view import page
    dest = Path(folder).absolute()
    if dest.exists() or dest.is_symlink():
        raise ValueError("Choose a new storyboard folder")
    board,voice,score = plan(channel,parse(script),takes)
    dest.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        out = Path(tmp)/"board"
        out.mkdir()
        for name,obj in [("plan",board),("voice",voice),("sound",score)]:
            (out/(name+".json")).write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding="utf8")
        (out/"storyboard.html").write_text(page(board),encoding="utf8")
        out.rename(dest)
    return dict(shots=len(voice),seconds=score["seconds"],timing=board["timing"],folder=str(dest))
