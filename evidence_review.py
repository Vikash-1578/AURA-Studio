"""Bounded source reading, passage discovery and independent review. No model or API key."""
from collections import Counter
from datetime import datetime, timezone
from hashlib import sha256
import re
import unicodedata

import aura
import fieldwork as fw


def domain(url):
    labels = fw.validate_url(url).split(".")
    # Conservative grouping, not a full public suffix database.
    multi = len(labels[-1]) == 2 and labels[-2] in {"co","gov","org","edu","ac","com","net","nic"}
    return ".".join(labels[-3 if multi else -2:])


def identity(value):
    return fw.normalized(unicodedata.normalize("NFKC", value))


def validate(data):
    if not identity(data["researcher"]) or not 2 <= len(data["sources"]) <= 12:
        raise ValueError("Identify the researcher and supply 2–12 sources")
    for key, url in data["sources"].items():
        fw.validate_url(url)
        if not identity(data.get("publishers", {}).get(key, "")):
            raise ValueError("Identify the original publisher for " + key)


def passages(body, query):
    """Rank small text windows by distinct search terms. Hits never imply agreement."""
    terms = sorted(set(fw.normalized(query).split()), key=len, reverse=True)
    if not terms or len(terms) > 20 or len(query) > 200:
        raise ValueError("Use 1–20 search terms, at most 200 characters")
    hits = []
    for term in terms:
        if len(term) == 1:
            continue
        for i, match in enumerate(re.finditer(re.escape(term), body)):
            if i >= 50:
                break
            start = max(0, match.start()-90)
            part = body[start:start+220]
            hits.append((sum(t in part for t in terms), start, part))
    result = []
    for score, start, part in sorted(hits, key=lambda x: (-x[0], x[1])):
        if all(abs(start-r["offset"]) >= 180 for r in result):
            result.append(dict(offset=start, excerpt=part, terms_matched=score))
        if len(result) == 3:
            break
    return result


def investigate(spec, folder, online=False):
    data = aura.read(spec.resolve())
    validate(data)
    queries = data["questions"]
    if not 1 <= len(queries) <= 12:
        raise ValueError("Supply 1–12 questions")
    rows, errors = {}, {}
    for key, url in data["sources"].items():
        try:
            body, digest, mode = fw.document(data, key, spec.resolve().parent, online)
        except (ValueError, OSError) as exc:
            errors[key] = str(exc)
            continue
        rows[key] = dict(url=url, publisher=data["publishers"][key], document=digest, mode=mode,
                         questions=[dict(query=q["query"], challenge=q["challenge"],
                                         candidates=passages(body,q["query"]),
                                         alternatives=passages(body,q["challenge"])) for q in queries])
    folder.mkdir(parents=True, exist_ok=False)
    report = dict(brief=data["brief"], researcher=data["researcher"], sources=rows, errors=errors,
                  retrieved=datetime.now(timezone.utc).isoformat(), review_required=True, publish=False)
    aura.save(folder/"candidates.json", report)
    return dict(sources_read=len(rows), errors=errors, review_required=True, publish=False,
                report=str(folder/"candidates.json"))


UNITS = {
    "day": "days?|earth days?|दिन|दिनों|पृथ्वी के दिन",
    "year": "years?|वर्ष|साल", "hour": "hours?|hrs?|घंटे|घंटों",
    "km": "km|kilomet(?:er|re)s?|किलोमीटर|किमी", "m": "m|met(?:er|re)s?|मीटर",
    "percent": "%|percent|per cent|प्रतिशत|फ़ीसदी", "kg": "kg|kilograms?|किलोग्राम",
    "million": "million|मिलियन", "billion": "billion|बिलियन", "crore": "करोड़|crore",
    "lakh": "लाख|lakh", "celsius": "°c|degrees celsius|डिग्री सेल्सियस",
}


def quantities(text):
    text = identity(text).replace("−", "-")
    text = "".join(str(unicodedata.decimal(c)) if c.isdecimal() else c for c in text)
    for m in re.finditer(r"[-+]?\d+(?:[.,]\d+)*", text):
        tail = text[m.end():].lstrip()
        # Hindi danda and double danda terminate a unit just like a full stop.
        unit = next((u for u,p in UNITS.items() if re.match("(?:"+p+r")(?![\w\u0900-\u0963\u0966-\u097f])",tail)), "")
        yield m.group(), unit


def subject(text):
    """Conservative labels for commonly confused quantities. Unknowns need review."""
    patterns = {
        "orbit": r"orbit(?:al)?\b|around the sun|परिक्रमा|सूर्य का .*चक्कर",
        "spin": r"rotation|on its axis|अपनी धुरी|घूर्णन",
        "solar day": r"solar day|day-night cycle|sun to return|सौर दिन",
        "revenue": r"\brevenue\b|राजस्व",
        "profit": r"\bprofit\b|मुनाफ़?ा|लाभ",
    }
    return {k for k,p in patterns.items() if re.search(p, identity(text))}


def problems(data, claim, decision):
    refs = claim["citations"]
    reasons = []
    keys = [r["source"] for r in refs]
    if len(set(keys)) != len(keys):
        reasons.append("duplicate source ID")
    if len({domain(r["url"]) for r in refs}) < 2:
        reasons.append("need two distinct sites")
    if len({r["evidence"]["document"] for r in refs}) < 2:
        reasons.append("duplicate documents")
    if len({fw.normalized(r["support"]) for r in refs}) < 2:
        reasons.append("identical passages")
    strict = "researcher" in data
    if strict:
        expected = [data["researcher"], [[k, data["publishers"][k]] for k in keys]]
        if claim.get("provenance") != expected:
            reasons.append("changed researcher or publisher")
        if len({identity(data["publishers"][k]) for k in keys}) < 2:
            reasons.append("shared original publisher")
        if len({r["evidence"]["text_hash"] for r in refs}) != len(refs):
            reasons.append("duplicate normalized text")
        if len(decision.get("countercheck","").strip()) < 16:
            reasons.append("missing counterevidence review")
        assessments = decision.get("sources", {})
        if set(assessments) != set(keys):
            reasons.append("missing or extra source assessments")
    for r in refs:
        key = r["source"]
        if r["url"] != data["sources"][key] or r["evidence"]["binding"] != fw.binding(r["url"],r):
            reasons.append(key+": changed citation")
        if strict:
            item = assessments.get(key,{})
            if item.get("stance") != "supports" or len(item.get("reason","").strip()) < 12:
                reasons.append(key+": unresolved source assessment")
            wanted, stated = subject(claim["fact"]), subject(r["support"])
            if wanted and stated and not wanted.intersection(stated):
                reasons.append(key+": different quantity or subject")
            if re.search(r"\b(?:not|never|no longer)\b|नहीं", identity(r["support"])) and not re.search(
                    r"\b(?:not|never|no longer)\b|नहीं", identity(claim["fact"])):
                reasons.append(key+": check negated passage")
        found = Counter(quantities(r["support"]))
        for number,unit in quantities(claim["fact"]):
            match = next((pair for pair in found if found[pair] and pair[0]==number
                          and (not unit or unit==pair[1])), None)
            if match is None:
                reasons.append(key+": check number or unit "+number+" "+unit)
            else:
                found[match] -= 1
    return reasons


def recheck(ledger, base, online, folder):
    """Reopen independent inputs. Dynamic page markup is not part of the quotation."""
    seen, checks = {}, []
    for claim in ledger["claims"]:
        for ref in claim["citations"]:
            key = ref["source"]
            if key not in seen:
                seen[key] = fw.document(ledger,key,base,online)
            body,digest,mode = seen[key]
            proof = ref["evidence"]
            if mode != proof["mode"] or proof["context"] not in body or (
                    mode == "local snapshot" and sha256(body.encode()).hexdigest()!=proof["text_hash"]):
                raise ValueError("Source changed. Reopen research: "+key)
            checks.append(dict(source=key,claim=claim["id"],mode=mode,document=digest,
                               changed_bytes=digest!=proof["document"]))
    aura.save(folder/"rechecked.json", dict(at=datetime.now(timezone.utc).isoformat(), checks=checks))
