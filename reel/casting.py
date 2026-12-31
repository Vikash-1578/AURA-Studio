"""Choose a sequence from reviewed local media. No remote inference or stock fallback."""
from pathlib import Path
import unicodedata
import fieldwork
from reel import CLIPS, LOOKS, PLATE_LOOKS, plan


def words(text):
    text = unicodedata.normalize("NFC", text.casefold())
    return " ".join("".join(c if unicodedata.category(c)[0] in "LMN" else " " for c in text).split())


def hits(text, terms):
    if not isinstance(terms, list) or not all(isinstance(t, str) and words(t) for t in terms):
        raise ValueError("Expected a list of nonempty phrases")
    return sorted({words(t) for t in terms if " "+words(t)+" " in " "+words(text)+" "})


def inspect(root, item):
    import cv2
    fieldwork.require_rights(item)
    path = fieldwork.local(root, item["file"])
    if fieldwork.digest(path) != item.get("sha256"):
        raise ValueError("Unverified media hash")
    clip = path.suffix.lower() in CLIPS
    duration = None
    if clip:
        cap = cv2.VideoCapture(str(path))
        try:
            fps = cap.get(cv2.CAP_PROP_FPS)
            if not fps > 0:
                raise ValueError("Missing frame rate")
            duration = cap.get(cv2.CAP_PROP_FRAME_COUNT)/fps
            cap.set(cv2.CAP_PROP_POS_FRAMES, int(duration*fps/2))
            image = cap.read()[1]
        finally:
            cap.release()
    else:
        image = cv2.imread(str(path))
    if image is None:
        raise ValueError("Unreadable media")
    h, w = image.shape[:2]
    crop = min(w, h*9/16)
    centre = image[:, int((w-crop)/2):int((w+crop)/2)]
    contrast = cv2.cvtColor(cv2.resize(centre, (90, 160)), cv2.COLOR_BGR2GRAY).std()
    if crop < 540 or contrast < 6:
        raise ValueError("Small or nearly blank vertical crop")
    if item.get("look", "photo") not in PLATE_LOOKS:
        raise ValueError("Unknown treatment")
    return dict(item, duration=duration, quality=round(min(crop/1080, 1)+min(contrast/55, 1), 2))


def candidates(line, pool):
    text = line["text"]
    roles = set()
    if line["line"] == 1:
        roles.add("hook")
    if "?" in text:
        roles.add("question")
    for role, keys in {"cause": ["because", "causes", "इसलिए", "वजह"],
                       "measure": ["seconds", "km", "percent", "सेकंड", "किलोमीटर", "प्रतिशत"],
                       "contrast": ["than", "versus", "से कहीं", "मुकाबले"]}.items():
        if hits(text, keys):
            roles.add(role)
    options = []
    for item in pool:
        if item.get("cue") is not None and (item["cue"] != line["line"] or item["tags"] != [text]):
            continue
        if item.get("movie") and item.get("reviewed_seconds") and abs(item["reviewed_seconds"]-line["seconds"]) > .034:
            continue
        matches = hits(text, item["tags"])
        if not matches or hits(text, item.get("avoid", [])):
            continue
        if item.get("subjects") and not hits(text, item["subjects"]):
            continue
        if item["duration"] is not None and item["duration"] < line["seconds"]-.001:
            continue
        fit = sorted(roles.intersection(item.get("roles", [])))
        score = 4*min(4, max(len(t.split()) for t in matches))+min(3, len(matches))+3*len(fit)+item["quality"]
        if "look" not in item:
            detail = hits(text, ["inside", "tiny", "detail", "अंदर", "कण", "बारीक", "सूक्ष्म"])
            look = "scope" if roles & {"measure", "contrast"} else "loupe" if detail else "photo"
            item = dict(item, look=look)
        options.append(dict(asset=item, score=score, matched=matches, roles=fit))
    return sorted(options, key=lambda o: (-o["score"], o["asset"]["file"]))


def choose(lines, pool):
    rows = [candidates(line, pool) for line in lines]
    missing = [f"{line['line']} ({line['text']})" for line, row in zip(lines, rows) if not row]
    if missing:
        raise ValueError("Need relevant cleared media for lines "+", ".join(missing))
    # Keep distinct futures; reserve a sole remaining candidate for a later line.
    states = [(0, [], frozenset(), ())]
    for i, row in enumerate(rows):
        reserved = {r[0]["asset"]["sha256"] for r in rows[i+1:] if len(r) == 1}
        best = {}
        for total, path, used, looks in states:
            for opt in row:
                a = opt["asset"]
                key, look = a["sha256"], a["look"]
                if key in used or key in reserved or looks[-2:] == (look, look):
                    continue
                seq = looks+(look,)
                if len(set(seq))+len(rows)-i-1 < LOOKS:
                    continue
                score = total+opt["score"]-(1 if looks[-1:] == (look,) else 0)
                state = (used | {key}, seq[-2:], frozenset(seq))
                if state not in best or score > best[state][0]:
                    best[state] = (score, path+[opt], state[0], seq)
        states = sorted(best.values(), key=lambda x: -x[0])[:128]
        if not states:
            raise ValueError(f"No diverse sequence at line {i+1}. Add distinct files or alternative treatments.")
    return states[0][1], rows


def direct(library, spoken, media):
    from reel.firefly import VIEWS
    figures = library.get("firefly_views", {})
    if not isinstance(figures, dict) or any(k not in {str(i) for i in range(1, len(spoken))} or v not in VIEWS
                                            for k, v in figures.items()):
        raise ValueError("Invalid firefly cue or view")
    pool, rejected = [], []
    for item in library["assets"]:
        if not isinstance(item, dict) or not item.get("file") or not item.get("tags"):
            raise ValueError("Each asset needs file and tags")
        try:
            pool.append(inspect(Path(media or ".").resolve(), item))
        except (ValueError, OSError) as exc:
            rejected.append(f"{item.get('file')}: {exc}")
    try:
        picks, rows = choose(plan(spoken), pool)
    except ValueError as exc:
        raise ValueError(str(exc)+" "+" | ".join(rejected)) from exc
    out = {k: library[k] for k in ("channel", "for", "mood") if k in library}
    out.update(parts=[], credits={}, decisions=[], rejected=rejected)
    for i, (pick, row) in enumerate(zip(picks, rows), 1):
        a = pick["asset"]
        name = a["file"]
        shot = {"clip" if a["duration"] is not None else "photo": name, "sha256": a["sha256"]}
        if str(i) in figures:
            if a.get("kind") != "illustration":
                raise ValueError("Never overlay a reconstruction on documentary evidence")
            shot["firefly"] = figures[str(i)]
        if "focus" in a:
            focus = a["focus"]
            if not isinstance(focus, list) or len(focus) != 2 or not all(isinstance(f, (int, float)) and 0 <= f <= 1 for f in focus):
                raise ValueError("Expected normalized x/y focus")
            shot["focus"] = focus
        out["parts"].append(dict(line=i, look=a["look"], shots=[shot]))
        out["credits"][name] = dict(title=a["heading"], author=a["credit"], licence=a["license"], source=a["origin"])
        if a.get("license_url"):
            out["credits"][name]["license_url"] = a["license_url"]
        out["decisions"].append(dict(line=i, selected=name, matched=pick["matched"], roles=pick["roles"],
                                     score=pick["score"], alternatives=[x["asset"]["file"] for x in row if x is not pick][:3],
                                     review=any(abs(x["score"]-pick["score"]) < .5 for x in row if x is not pick)))
    return out
