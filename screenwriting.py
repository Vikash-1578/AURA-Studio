"""Turn checked claims into line cards and sync their sound to recorded dialogue."""
from hashlib import sha256
import json
import re

import aura
import evidence_review
from direction import MODES
from sound_design import KINDS

# Delivery, pause in ms, movement, framing, effect, editorial purpose
ROLES = {
    "hook": ("curious", 550, "push", "Detail", "sweep", "Pose the central question"),
    "setup": ("neutral", 260, "pull", "Wide", "none", "Establish the baseline"),
    "explain": ("neutral", 300, "drift", "Medium", "paper", "Make one relationship visible"),
    "turn": ("suspense", 560, "hold", "Close", "riser", "Challenge the first impression"),
    "reveal": ("reveal", 420, "push", "Detail", "impact", "Show the evidence that resolves the question"),
    "payoff": ("neutral", 700, "hold", "Wide", "none", "Return to the opening image"),
}


def digest(data):
    content = [data["screenplay"],data.get("pronunciations",{})]
    return sha256(json.dumps(content,sort_keys=True,ensure_ascii=False,allow_nan=False).encode()).hexdigest()


def role_for(i, count, turn=False):
    if i == 0:
        return "hook"
    if i == count-1:
        return "reveal"
    return "turn" if turn else "setup" if i == 1 else "explain"


def hooks(fact):
    """Give the editor alternatives without adding new numbers or causes."""
    fact = fact.strip().rstrip("।.?!")
    if re.search(r"क्यों|कैसे|कितन|कहाँ|कब|कौन|क्या", fact):
        return [fact+"?", "ज़रा सोचिए, "+fact+"?"]
    value = re.search(r"(?:लगभग\s+)?\d+(?:[.,]\d+)?\s+(दिन|साल|घंटे|किलोमीटर|प्रतिशत)(?![\w\u0900-\u097f])", fact)
    question = "क्या ये सच है कि "+fact+"?"
    if value:
        return [fact[:value.start()]+"कितने "+value[1]+fact[value.end():]+"?", question]
    return [question, "आपको क्या लगता है, क्या "+fact+"?"]


def draft(data):
    """Write a Hindi first cut from reviewed statements. Keep each answer in the cut."""
    claims = data["claims"]
    first = claims[0]["fact"].strip().rstrip("।.?!")
    alternatives = hooks(first)
    result = []
    if len(claims) == 2:
        a,b = claims
        facts = [c["fact"] for c in claims]
        tags = [evidence_review.subject(t) for t in facts]
        amounts = [list(evidence_review.quantities(t)) for t in facts]
        name = first.split()[0]
        if (tags == [{"orbit"},{"solar day"}] and facts[1].startswith(name+" ")
                and re.fullmatch(r"[\u0900-\u097f]+",name)
                and all(len(q)==1 and q[0][1]=="day" and q[0][0].isdigit() for q in amounts)):
            year,day = (int(q[0][0]) for q in amounts)
            if 0 < year < day:
                both = [a["id"],b["id"]]
                alternatives = [f"{name} पर पहले क्या बीतेगा, एक दिन या एक साल?",
                                f"क्या {name} पर एक दिन, पूरे साल से भी लंबा है?"]
                rows = [
                    ("hook",both,alternatives[0],"क्षितिज में सूरज की जगह और कक्षा में ग्रह की जगह एक साथ चिन्हित करें।"),
                    ("setup",both[:1],first+"।","सूर्य के चारों ओर एक पूरा चक्कर दिखाएँ। शुरुआती बिंदु को स्थिर रखें।"),
                    ("turn",both,"साल तो बीत गया। लेकिन दिन का क्या हुआ?","कक्षा से सतह पर लौटें। पहले फ्रेम वाला क्षितिज फिर दिखाएँ।"),
                    ("reveal",both[1:],facts[1].strip().rstrip("।.")+"।","सूरज को आकाश में पहली स्थिति पर वापस आते दिखाएँ।"),
                    ("payoff",both,"यानी यहाँ एक सौर दिन, एक साल से भी लंबा है।","एक ही समय पैमाने पर दोनों अवधियाँ दिखाकर छोटे अंतराल पर पहले रुकें।")]
                result = [dict(role=r,claims=ids,text=t,action=art) for r,ids,t,art in rows]
    if not result:
        if len(claims)<30 and not claims[0]["fact"].strip().endswith("?") and alternatives[0]!=first+"?":
            result.append(dict(role="hook",claims=[claims[0]["id"]],text=alternatives[0],
                               action="मुख्य विषय के एक छोटे हिस्से से शुरुआत करें। जवाब अभी छिपा रखें।"))
        for i,c in enumerate(claims):
            role = role_for(len(result),len(result)+len(claims)-i,c.get("turn"))
            fact = c["fact"].strip().rstrip("।.?!")
            text = fact+("?" if role=="hook" and (i<len(claims)-1 or alternatives[0]==fact+"?") else "।")
            if c.get("turn"):
                action = "Contrast the prior shot with the evidence for this change — "
            elif evidence_review.subject(fact) & {"revenue","profit"}:
                action = "Isolate the corresponding line in the source statement. Keep the period and currency visible — "
            elif list(evidence_review.quantities(fact)):
                action = "Reveal the measured quantity against a fixed scale, keeping its unit visible — "
            else:
                action = "Match a verified source image to this claim — "
            action = c.get("action") or action+fact
            result.append(dict(role=role,claims=[c["id"]],text=text,action=action,
                               **{k:c[k] for k in ("camera","framing","delivery","pause_ms","sound") if k in c}))
    if len(result)==1:
        result[0]["role"]="reveal"
    beats = author(dict(data,screenplay=result))
    beats[0]["hook_options"] = alternatives
    return beats


def author(data):
    """An optional reviewed cut can split, combine and reorder facts."""
    claims = {c["id"]:c for c in data["claims"]}
    lines = data["screenplay"]
    if not isinstance(lines,list) or not 1 <= len(lines) <= 30:
        raise ValueError("Use 1–30 directed lines")
    if (len(lines)>1 and lines[0]["role"] != "hook") or lines[-1]["role"] not in ("reveal","payoff"):
        raise ValueError("Open with a hook and end with a reveal or payoff")
    covered, result, seen = set(), [], set()
    for line in lines:
        ids = line["claims"]
        if not isinstance(ids,list) or not ids or not set(ids) <= claims.keys() or len(set(ids))!=len(ids):
            raise ValueError("Each line needs distinct checked claim IDs")
        covered.update(ids)
        group = [claims[k] for k in ids]
        role = line["role"]
        if role not in ROLES:
            raise ValueError("Unknown narrative role")
        mode, pause, move, framing, effect, purpose = ROLES[role]
        text = line["text"].strip()
        key = re.sub(r"[\s।.!?]+","",text.casefold())
        if not key or key in seen or "\n" in text or len(text)>300:
            raise ValueError("Empty, repeated or oversized narration")
        seen.add(key)
        allowed = {n for c in group for n in evidence_review.quantities(c["fact"])}
        if any(n not in allowed for n in evidence_review.quantities(text)):
            raise ValueError("New number or changed unit in narration. Review the claim first.")
        refs = [r for c in group for r in c["citations"]]
        beat = dict(text=text, claim_id=ids[0], claim_ids=ids, source=refs[0]["source"],
                    citations=list(dict.fromkeys(data["sources"][r["source"]] for r in refs)), role=role,
                    purpose=line.get("purpose",purpose), delivery=line.get("delivery",mode),
                    pause_ms=line.get("pause_ms",pause), camera=line.get("camera",move),
                    framing=line.get("framing",framing), sound=line.get("sound",{"kind":effect}),
                    action=line["action"].strip())
        if not beat["framing"].strip() or len(beat["action"])<8 or beat["camera"] not in ("push","pull","hold","drift"):
            raise ValueError("Provide a concrete visual action and a supported camera move")
        if "visual" in line:
            beat["visual"] = line["visual"]
        elif "media" in group[0]:
            beat["media"] = group[0]["media"]
        elif "visual" in group[0]:
            beat["visual"] = group[0]["visual"]
        else:
            beat["shot_request"] = True
        result.append(beat)
    if covered != claims.keys():
        raise ValueError("The cut omits a reviewed claim")
    return result


def cue(raw):
    if not isinstance(raw,dict) or set(raw)-{"kind","anchor","duration","db","pan"}:
        raise ValueError("Invalid sound fields")
    kind = raw["kind"]
    if kind == "none":
        return dict(kind="none",anchor="scene")
    anchor = raw.get("anchor","scene")
    duration, db, pan = raw.get("duration",.36),raw.get("db",-24),raw.get("pan",0)
    if (kind not in KINDS or anchor not in ("scene","speech","tail")
            or any(type(v) not in (int,float) for v in (duration,db,pan))
            or not .05<=duration<=6 or not -60<=db<=0 or not -1<=pan<=1):
        raise ValueError("Invalid sound effect, anchor, duration, gain or pan")
    return dict(kind=kind,anchor=anchor,duration=duration,db=db,pan=pan)


def direct(beats, board, voice):
    notes = []
    for i,(beat,shot,v) in enumerate(zip(beats,board["shots"],voice,strict=True)):
        role = beat.setdefault("role",role_for(i,len(beats),v["delivery"]=="suspense"))
        beat.setdefault("purpose",ROLES[role][-1])
        beat.setdefault("claim_ids",[beat["claim_id"]] if "claim_id" in beat else [])
        if beat.get("shot_request"):
            notes.append(shot["id"]+" needs a visual asset before rendering.")
        if "hook_options" in beat:
            notes.append("Review generated narration against the approved claims before recording.")
        for src,dest in (("camera","camera"),("action","action"),("framing","view")):
            if src in beat:
                shot[dest] = beat[src]
        default = ROLES[role][4]
        if role=="explain" and board["channel"]=="biz-blitz":
            default = "sweep"
        fx = cue(beat.get("sound",{"kind":default}))
        shot.update(role=role,emotion=v["delivery"],sound=fx["kind"],sound_cue=fx)
        beat.update(sound=fx, line_id=shot["id"])
        if len(beat["text"].split())>18:
            notes.append(shot["id"]+" has a long phrase. Check breath and pacing.")
        if i and shot["action"]==board["shots"][i-1]["action"]:
            notes.append(shot["id"]+" repeats the previous visual action.")
    board["script_review"] = notes


def score(ideas,timed,config):
    """Use actual line starts. Preserve older storyboards with no cue data."""
    if not any("sound_cue" in s for s in ideas["shots"]):
        return
    effects = []
    for idea,shot in zip(ideas["shots"],timed["shots"],strict=True):
        fx = cue(idea["sound_cue"])
        if fx["kind"]=="none":
            continue
        begin = shot["start_frame"]/timed["fps"]
        end = min(config["seconds"],shot["end_frame"]/timed["fps"])
        start = {"scene":begin,"speech":shot["voice_start"],"tail":max(begin,end-fx["duration"])}[fx["anchor"]]
        length = min(fx["duration"],end-start)
        if length < .05:
            raise ValueError("Sound cue cannot fit "+idea["id"])
        effects.append([fx["kind"],start,length,fx["db"],fx["pan"],fx["pan"]])
    config.update(effects=effects,quiet=[])


def summary(out, beats, board):
    seconds = sum(max(1.5,len(b["text"].split())/2.75)/MODES[b["delivery"]][1]
                  + b["pause_ms"]/1000 for b in beats)
    aura.save(out/"writing-review.json",dict(estimated_seconds=round(seconds,2),
              hook_options=beats[0].get("hook_options",[]),
              roles=[b["role"] for b in beats],notes=board["script_review"],
              asset_requests=[b["line_id"] for b in beats if b.get("shot_request")],
              publish=False))
