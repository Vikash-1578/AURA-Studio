"""Explicit public intake, offline evidence and per-beat licensed media."""
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import re
import shutil
import tempfile
from urllib.parse import urlsplit, urlencode, quote
import research

HOSTS = ("en.wikipedia.org","hi.wikipedia.org","www.nature.com","www.nasa.gov","www.esa.int",
         "science.nasa.gov","nssdc.gsfc.nasa.gov","www.si.edu","www.epfl.ch")
LICENSES = {"Public domain","CC0","CC BY 4.0","CC BY-SA 4.0","CC BY 3.0","CC BY-SA 3.0"}
KINDS = {"archive","context","illustration","map","reconstruction"}
TYPES = {".jpg",".jpeg",".png",".webp",".mp4",".mov",".webm",".mkv"}


def validate_url(url):
    if not isinstance(url,str) or re.search(r"[\s\\]",url):
        raise ValueError("Invalid source URL")
    p = urlsplit(url)
    host = (p.hostname or "").lower().rstrip(".")
    labels = host.split(".")
    if (p.scheme!="https" or p.netloc.lower()!=host or len(labels)<2 or
            not re.fullmatch("[a-z]{2,63}",labels[-1]) or
            any(not re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?",s) for s in labels)
            or labels[-1] in ("invalid","localhost","local","test","example","internal")
            or ".".join(labels[-2:]) in ("example.com","example.org","example.net")):
        raise ValueError("Missing or placeholder source. Supply a real public HTTPS citation.")
    return host


def local(folder,name):
    if not isinstance(name,str) or not re.fullmatch(r"[\w.-]+",name) or name in (".",".."):
        raise ValueError("Use a simple filename beside the brief")
    path = folder/name
    if path.resolve()!=path or not path.is_file():
        raise ValueError("Missing or redirected file: "+name)
    return path


def digest(path):
    h = sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1048576),b""):
            h.update(chunk)
    return h.hexdigest()


def normalized(text):
    return " ".join(text.casefold().split())


def binding(url,beat):
    return sha256(json.dumps([url,beat["text"],beat.get("support")],ensure_ascii=False).encode()).hexdigest()


def builtin(data):
    # Match text and URLs, never trust an example filename or project ID.
    return source_fingerprint(data) in REVIEWED


def source_fingerprint(data):
    content = [data["sources"],[(b.get("text"),b["source"]) for b in data["beats"]]]
    return sha256(json.dumps(content,sort_keys=True).encode()).hexdigest()


REVIEWED = {
    "26920aa8ddda8f402c9e13c47e3a6ed81110daee9efa3402766397b69ba85b76",
    "563f6e191ea6b039b70fabfa7e98c03293ae265dd51a14c9fa31726a9e61b746",
}


def validate(data):
    if not isinstance(data["beats"],list) or not 1<=len(data["beats"])<=30:
        raise ValueError("Use 1–30 beats")
    for i,b in enumerate(data["beats"],1):
        url = data["sources"].get(b["source"])
        if not url:
            raise ValueError(f"Missing source for shot {i}")
        validate_url(url)
    if builtin(data):
        return
    for i,b in enumerate(data["beats"],1):
        proof = b.get("evidence",{})
        url = data["sources"][b["source"]]
        if (not proof.get("checked_at") or not re.fullmatch("[a-f0-9]{64}",proof.get("document",""))
                or proof.get("binding")!=binding(url,b) or len(b.get("support","").strip())<12):
            raise ValueError(f"Shot {i} lacks matching evidence. Run aura.py gather on the brief first.")


def fetch(url):
    try:
        return research.fetch(url)
    except (ValueError,OSError) as e:
        raise ValueError(f"Public source unavailable ({type(e).__name__}) at {url.split('?')[0]}. "
                         "Retry or use a local source snapshot.") from None


def document(data, key, base, online):
    url = data["sources"][key]
    host = validate_url(url)
    name = data.get("snapshots", {}).get(key)
    if name:
        path = local(base, name)
        if path.suffix.lower() != ".txt" or path.stat().st_size > 3_000_000:
            raise ValueError("Use a UTF-8 text snapshot under 3 MB")
        raw = path.read_bytes()
        body = raw.decode("utf-8-sig")
    else:
        if not online or host not in HOSTS:
            raise ValueError("Provide a local snapshots entry or use --online for supported public sites")
        raw = fetch(url)
        page = research.Text()
        page.feed(raw.decode("utf8","replace"))
        body = " ".join(page.parts)
    return normalized(body), sha256(raw).hexdigest(), "local snapshot" if name else "public page"


def evidence(data,base,online):
    cache = {}
    for i,b in enumerate(data["beats"],1):
        key = b["source"]
        url = data["sources"].get(key,"")
        validate_url(url)
        if key not in cache:
            cache[key] = document(data,key,base,online)
        body,doc,mode = cache[key]
        quote_text = normalized(b.get("support",""))
        if len(quote_text)<12 or quote_text not in body:
            raise ValueError(f"Shot {i} source passage not found. Check support and source.")
        b["evidence"] = dict(document=doc,mode=mode,binding=binding(url,b),
                             checked_at=datetime.now(timezone.utc).isoformat())
        if "researcher" in data:
            start = body.index(quote_text)
            end = start + len(quote_text)
            if ((start and body[start-1].isdigit() and quote_text[0].isdigit())
                    or (body[end:end+1].isdigit() and quote_text[-1].isdigit())):
                raise ValueError("Quotation splits a number. Include the full passage.")
            b["evidence"].update(offset=start, context=body[max(0,start-110):start+len(quote_text)+110],
                                 text_hash=sha256(body.encode()).hexdigest())


def commons(query,exact=False):
    params = dict(action="query",format="json",formatversion=2,prop="imageinfo",
                  iiprop="url|extmetadata|size",iiurlwidth=960)
    if exact:
        params["titles"] = "File:"+query.removeprefix("File:")
    else:
        params.update(generator="search",gsrsearch=query,gsrnamespace=6,gsrlimit=10)
    data = json.loads(fetch("https://commons.wikimedia.org/w/api.php?"+urlencode(params)))
    if "error" in data:
        raise ValueError("Commons search unavailable. Retry or use an exact Commons title or local file.")
    out = []
    for page in sorted(data.get("query",{}).get("pages",[]),key=lambda p:p.get("index",0)):
        if not page.get("imageinfo"):
            continue
        info = page["imageinfo"][0]
        meta = info.get("extmetadata",{})
        license = meta.get("LicenseShortName",{}).get("value")
        if license not in LICENSES:
            continue
        artist = research.Text()
        artist.feed(meta.get("Artist",{}).get("value",""))
        credit = " ".join(artist.parts).strip()
        if not credit or min(info.get("width",0),info.get("height",0))<240:
            continue
        url = info["url"] if info["size"]<=2_900_000 and info["url"].lower().endswith((".jpg",".jpeg",".png")) else info.get("thumburl","")
        url = url.split("?")[0]
        if not url.startswith(("https://upload.wikimedia.org/wikipedia/commons/",
                               "https://thumb.wikimedia.org/wikipedia/commons/")):
            continue
        out.append(dict(credit=credit,license=license,license_url=meta.get("LicenseUrl",{}).get("value",""),
                        origin="https://commons.wikimedia.org/wiki/"+quote(page["title"].replace(" ","_")),
                        download=url,title=page["title"]))
    return out


def readable(path):
    from PIL import Image
    if path.suffix.lower() in (".jpg",".jpeg",".png",".webp"):
        with Image.open(path) as im:
            if im.width*im.height>32_000_000 or min(im.size)<120 or im.format not in ("JPEG","PNG","WEBP"):
                raise ValueError("Use a 120px minimum, at most 32 MP still")
            im.verify()
    else:
        import video_analysis
        video_analysis.run(["ffmpeg","-nostdin","-v","error","-protocol_whitelist","file",
            "-format_whitelist","mov,mp4,m4a,3gp,3g2,mj2,matroska,webm","-i",str(path),"-map","0:V:0",
            "-frames:v","1","-f","null","-"])


def gather(spec,folder,online=False):
    src = Path(spec).resolve()
    dest = Path(folder).absolute()
    if dest.exists() or dest.is_symlink():
        raise ValueError("Choose a new bundle directory")
    data = json.loads(src.read_text(encoding="utf-8-sig"))
    if not 1<=len(data["beats"])<=30:
        raise ValueError("Use 1–30 beats")
    evidence(data,src.parent,online)
    data.pop("snapshots",None)
    dest.parent.mkdir(parents=True,exist_ok=True)
    used = set()
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        out = Path(tmp).resolve()/"bundle"
        out.mkdir()
        for i,b in enumerate(data["beats"],1):
            if "visual" in b and "media" not in b:
                continue
            item = b.get("media",{})
            if not item and "library" in data:
                item = match(b["text"],data["library"],used)
            if not item and not online:
                raise ValueError(f"Shot {i} has no matching media. Add tags, a local file or Commons title.")
            item = dict(item)
            if item.get("file"):
                path = local(src.parent,item["file"])
                suffix = path.suffix.lower()
                if suffix not in TYPES or path.stat().st_size>250_000_000:
                    raise ValueError("Expected a supported local still or clip under 250 MB")
                destfile = out/f"plate-{i:02}{suffix}"
                shutil.copyfile(path,destfile)
                used.add(item["file"])
            else:
                if not online:
                    raise ValueError("Commons downloads require --online")
                query = item.get("commons") or item.get("query")
                if not isinstance(query,str) or not query.strip():
                    raise ValueError(f"Shot {i} needs a public media.query, Commons title or local file")
                candidates = commons(query,bool(item.get("commons")))
                found = next((c for c in candidates if c["origin"] not in used),None)
                if not found:
                    raise ValueError(f"Shot {i} needs a distinct licensed image for {query!r}. Try another query or local file.")
                item.update(found)
                used.add(found["origin"])
                if not item.get("commons"):
                    data["review_required"] = True
                destfile = out/f"plate-{i:02}.jpg"
                raw = fetch(found["download"])
                if raw.startswith(b"\x89PNG"):
                    destfile = destfile.with_suffix(".png")
                destfile.write_bytes(raw)
            readable(destfile)
            item.update(file=destfile.name,sha256=digest(destfile))
            item.setdefault("kind","context")
            item.setdefault("heading",data["brief"])
            require_rights(item)
            b["media"] = item
        data.pop("library",None)
        (out/"brief.json").write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding="utf8")
        out.rename(dest)
    return dict(folder=str(dest),shots=len(data["beats"]),review_required=bool(data.get("review_required")))


def match(line,library,used):
    def rank(item):
        return sum(len(t) for t in set(item["tags"]) if t.strip() and normalized(t) in normalized(line))
    choices = [(rank(row),row) for row in library if row["file"] not in used]
    choices.sort(key=lambda pair:-pair[0])
    if not choices or not choices[0][0] or len(choices)>1 and choices[0][0]==choices[1][0]:
        return {}
    return choices[0][1]


def require_rights(item):
    if item.get("framing","fill") not in ("fill","fit"):
        raise ValueError("Use fill or fit framing")
    if item.get("kind") not in KINDS or not all(isinstance(item.get(k),str) and item[k].strip()
            for k in ("heading","credit","license","origin")):
        raise ValueError("Media needs heading, kind, credit, license and origin")
    if item["license"].strip().lower() in ("unknown","pending","unverified","none"):
        raise ValueError("Review media rights before use")
