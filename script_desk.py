"""Evidence first. An operator or host AI reviews meaning, Python enforces provenance."""
from hashlib import sha256
import json
import re

import aura
import fieldwork
import evidence_review as audit
import screenwriting


def fingerprint(claim):
    content = [claim["id"], claim["fact"], [
        [c["url"], c["support"], c["evidence"]["document"]] for c in claim["citations"]]]
    if "provenance" in claim:
        content.append(claim["provenance"])
    if "cut_digest" in claim:
        content.append(claim["cut_digest"])
    return sha256(json.dumps(content, ensure_ascii=False).encode()).hexdigest()


def collect(data, base, online, folder):
    claims = data["claims"]
    strict = "researcher" in data
    if "screenplay" in data and not strict:
        raise ValueError("A custom screenplay needs independent review")
    if strict:
        audit.validate(data)
    if not isinstance(claims, list) or not 1 <= len(claims) <= 30:
        raise ValueError("Expected 1–30 claims per chapter")
    rows, template = [], {}
    used = {c["media"]["file"] for c in claims if "media" in c}
    for c in claims:
        key = c.get("id", "")
        if not re.fullmatch(r"[a-z0-9-]{1,48}", key) or key in template:
            raise ValueError("Use distinct claim IDs")
        if not c.get("fact", "").strip() or "text" in c or not c.get("citations"):
            raise ValueError("Supply facts and citations before writing narration")
        if not ("media" in c or "visual" in c or "scene" in c) and data.get("library"):
            match = fieldwork.match(c["fact"], data["library"], used)
            if not match:
                raise ValueError("No unique relevant asset for " + key)
            fieldwork.require_rights(match)
            used.add(match["file"])
            c["media"] = match
        template[key] = dict(verdict="pending", reason="")
        c.pop("provenance", None)
        c.pop("cut_digest", None)
        if strict:
            keys = [r["source"] for r in c["citations"]]
            c["provenance"] = [data["researcher"], [[k, data["publishers"][k]] for k in keys]]
            template[key].update(countercheck="", sources={
                k:dict(stance="pending", reason="") for k in keys})
        for ref in c["citations"]:
            ref.update(text=c["fact"], url=data["sources"].get(ref["source"]))
            rows.append(ref)
    fieldwork.evidence(dict(data, beats=rows), base, online)
    if "screenplay" in data:
        screenwriting.author(data)
        for c in claims:
            c["cut_digest"] = screenwriting.digest(data)
    for c in claims:
        template[c["id"]]["binding"] = fingerprint(c)
        if "screenplay" in data:
            template[c["id"]]["lines"] = [line["text"] for line in data["screenplay"] if c["id"] in line["claims"]]
    aura.save(folder/"review-template.json", dict(reviewer="", claims=template))


def check(data, review, out):
    if "claims" not in data:
        fieldwork.validate(data)
        if review is not None:
            raise ValueError("Use a claims brief for semantic review")
        aura.save(out/"factcheck.json", dict(mode="legacy evidence only", semantic_review=False))
        return
    if not review or not review.get("reviewer", "").strip():
        raise ValueError("Review the research ledger using review-template.json and pass --review FILE")
    decisions = review["claims"]
    if set(decisions) != {c["id"] for c in data["claims"]}:
        raise ValueError("Review every claim exactly once")
    blocked = {}
    strict = "researcher" in data
    if strict:
        audit.validate(data)
        if audit.identity(review["reviewer"]) == audit.identity(data["researcher"]):
            raise ValueError("Independent review requires a different reviewer")
    for c in data["claims"]:
        row = decisions[c["id"]]
        reasons = audit.problems(data, c, row)
        if "screenplay" in data and (c.get("cut_digest") != screenwriting.digest(data)
                or row.get("lines") != [line["text"] for line in data["screenplay"] if c["id"] in line["claims"]]):
            reasons.append("reviewed narration changed")
        if row.get("binding") != fingerprint(c):
            reasons.append("stale review")
        if row.get("verdict") != "supported":
            reasons.append("verdict is not supported")
        if len(row.get("reason", "").strip()) < 12:
            reasons.append("missing rationale")
        if row.get("conflicts") or c.get("conflicts"):
            reasons.append("unresolved conflict")
        if reasons:
            blocked[c["id"]] = reasons
    if blocked:
        if out is not None:
            aura.save(out/"blocked.json", dict(blocked=list(blocked), reasons=blocked, review=review))
        raise ValueError("Unresolved or insufficient evidence: " + ", ".join(blocked))
    if out is not None:
        aura.save(out/"factcheck.json", review)


def write(data, review):
    if "claims" not in data:
        return data["beats"]
    if "researcher" in data:
        check(data, review, None)
        if "screenplay" in data:
            return screenwriting.author(data)
        if not any("scene" in c for c in data["claims"]):
            draft = screenwriting.draft(data)
            if draft:
                return draft
    result = []
    for i, c in enumerate(data["claims"]):
        decision = review["claims"][c["id"]]
        if decision["verdict"] != "supported" or decision["binding"] != fingerprint(c):
            raise ValueError("Unchecked claim")
        fact = c["fact"].strip().rstrip("।.")
        if not i and len(data["claims"])>1:
            text = fact.rstrip("?")+"?" if c.get("direct_question") else screenwriting.hooks(fact)[0]
            mode, gap = "curious", 520
        elif i == len(data["claims"])-1:
            text, mode, gap = fact + "।", "reveal", 420
        elif c.get("turn"):
            text, mode, gap = "लेकिन " + fact + "।", "suspense", 450
        else:
            text, mode, gap = fact + "।", "neutral", 250
        result.append(dict(text=text, claim_id=c["id"], source=c["citations"][0]["source"],
                           citations=[r["url"] for r in c["citations"]],
                           delivery=c.get("delivery", mode), pause_ms=c.get("pause_ms", gap),
                           **{k:c[k] for k in ("scene", "visual", "media", "look", "captions", "finish") if k in c}))
    return result


def save_script(out, beats, board, voice, profile, engine):
    from direction import MODES
    screenwriting.direct(beats, board, voice)
    lines = ["# "+board["channel"]+" / "+engine, ""]
    for beat, shot, cue in zip(beats, board["shots"], voice, strict=True):
        style, tempo, gain = MODES[cue["delivery"]]
        from art_direction import LOOKS
        if beat.get("look", "original") not in LOOKS:
            raise ValueError("Unknown look")
        shot["look"] = beat.get("look", "original")
        if "finish" in beat:
            if shot["medium"] != "bench" or beat["finish"] not in ("toon","studio"):
                raise ValueError("Use toon or studio finish on a workbench shot")
            shot["finish"] = beat["finish"]
        if "captions" in beat:
            groups = beat["captions"]
            if (shot["medium"] != "bench" or not isinstance(groups,list) or not 1 <= len(groups) <= 24
                    or not all(isinstance(p,str) and p.strip() and len(p)<=24 for p in groups)):
                raise ValueError("Provide short caption groups for a workbench shot")
            shot["captions"] = groups
            shot["pause_ms"] = cue["pause_ms"]
        beat.update(delivery=cue["delivery"], pause_ms=cue["pause_ms"],
                    picture={k:shot[k] for k in ("visual","medium","title","action","camera","asset","look","view")},
                    performance=dict(engine=engine, style=style, tempo=tempo, gain_db=gain, pause_ms=cue["pause_ms"],
                                     profile=profile, spoken=cue["text"]))
        fx = beat["sound"]
        sound = ("Dialogue only" if fx["kind"]=="none" else
                 f'{fx["kind"]} · {fx["anchor"]} · {fx["duration"]} s · {fx["db"]} dB · pan {fx["pan"]}')
        lines.extend([f'## {shot["id"]} · {beat["role"]} · {beat["text"]}',
                      f'- **Purpose** · {beat["purpose"]}',
                      f'- **Visual** · {shot["medium"]} · {shot["action"]}',
                      f'- **Camera** · {shot["view"]} · {shot["camera"]}',
                      f'- **Voice** · {style} · {tempo}× · {gain:+} dB · {cue["pause_ms"]} ms',
                      f'- **Sound** · {sound}',
                      "- " + " · ".join(beat.get("citations", [beat["source"]])), ""])
    screenwriting.summary(out, beats, board)
    lines.extend(["## Editorial checks", *board["script_review"]])
    aura.save(out/"script.json", beats)
    aura.save(out/"board.json", board)
    aura.save(out/"voice.json", voice)
    (out/"script.md").write_text("\n".join(lines), encoding="utf-8")
