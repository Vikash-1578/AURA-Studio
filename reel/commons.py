"""Bounded Wikimedia media discovery. Never treat a search hit as clearance."""
import json
import re
from urllib.parse import quote, urlencode
from urllib.request import Request, build_opener

import fieldwork
import research


def api(host="commons.wikimedia.org", **params):
    url = "https://"+host+"/w/api.php?"+urlencode(dict(action="query", format="json", formatversion=2, **params))
    result = json.loads(fieldwork.fetch(url))
    if "error" in result:
        raise ValueError(result["error"]["code"])
    return result.get("query", {}).get("pages", [])


def article(query, lang="en"):
    pages = api(lang+".wikipedia.org", titles=query, redirects=1, prop="images|langlinks|pageimages",
                lllang="en", imlimit=100, pilicense="any")
    page = next(iter(pages), {})
    title = next((x["title"] for x in page.get("langlinks", []) if x["lang"] == "en"), query)
    files = [x["title"] for x in page.get("images", [])]
    if page.get("pageimage"):
        files.insert(0, "File:"+page["pageimage"])
    return title, files


def clean(value):
    parser = research.Text()
    parser.feed(value)
    return " ".join(" ".join(parser.parts).split())[:300]


def rights(page):
    info = page["imageinfo"][0]
    meta = info.get("extmetadata", {})
    def get(key):
        return clean(meta.get(key, {}).get("value", ""))
    licence = get("LicenseShortName")
    links = {"CC0": "publicdomain/zero/1.0", "CC BY 4.0": "licenses/by/4.0",
             "CC BY 3.0": "licenses/by/3.0", "CC BY 2.0": "licenses/by/2.0"}
    if licence not in links or get("Restrictions") or not get("Artist"):
        raise ValueError("Unsupported terms, restrictions or missing creator")
    canonical = "https://creativecommons.org/"+links[licence]+"/"
    link = re.sub(r"/deed[.][a-zA-Z_-]+$", "", get("LicenseUrl").rstrip("/"))
    if link.replace("http://", "https://").rstrip("/") != canonical.rstrip("/"):
        raise ValueError("Missing or inconsistent licence URL")
    if min(info["width"], info["height"]*9/16) < 540:
        raise ValueError("Insufficient portrait resolution")
    movie = info["mime"] == "video/webm"
    if not movie and info["mime"] != "image/jpeg":
        raise ValueError("Unsupported media")
    url = info["url"]
    if info["size"] > 16_000_000 and not movie:
        url = info.get("thumburl", "")
    if not url.startswith(("https://upload.wikimedia.org/wikipedia/commons/",
                           "https://thumb.wikimedia.org/wikipedia/commons/")):
        raise ValueError("Unexpected media host")
    if movie and info["size"] > 90_000_000:
        raise ValueError("Clip exceeds download budget")
    return dict(heading=page["title"], kind="context", origin="https://commons.wikimedia.org/wiki/"+
                quote(page["title"].replace(" ", "_")), credit=get("Artist"), license=licence,
                license_url=canonical, download=url, movie=movie)


def discover(term, log):
    titles = []
    try:
        _, titles = article(term)
    except ValueError as exc:
        log.append(str(exc))
    try:
        pages = api(generator="search", gsrsearch=term+" filetype:video", gsrnamespace=6, gsrlimit=6)
        titles = [p["title"] for p in pages]+titles
    except ValueError as exc:
        log.append("Video search: "+str(exc))
    if not titles:
        titles = [p["title"] for p in api(generator="search", gsrsearch=term, gsrnamespace=6, gsrlimit=12)]
    files = list(dict.fromkeys(t for t in titles if t.lower().endswith((".jpg", ".jpeg", ".webm"))))
    files.sort(key=lambda f: (not f.lower().endswith(".webm"), term.lower() not in f.lower().replace("_", " ")))
    if not files:
        return []
    pages = []
    for start in range(0, min(len(files), 24), 8):
        try:
            pages.extend(api(titles="|".join(files[start:start+8]), prop="imageinfo",
                             iiprop="url|mime|extmetadata|size", iiurlwidth=1920))
        except ValueError as exc:
            log.append(str(exc))
    found = []
    for page in sorted(pages, key=lambda p: files.index(p["title"]) if p["title"] in files else 999):
        if not page.get("imageinfo"):
            continue
        try:
            found.append(rights(page))
        except ValueError as exc:
            log.append(page["title"]+": "+str(exc))
    return found


def download(asset, root):
    from hashlib import sha256
    url = asset["download"]
    request = Request(url, headers={"User-Agent": "AURAStudioResearch/1.0"})
    with build_opener(research.NoRedirect).open(request, timeout=20) as response:
        data = response.read(90_000_001)
    if len(data) > 90_000_000:
        raise ValueError("Media too large")
    checksum = sha256(data).hexdigest()
    path = root/(checksum+(".webm" if asset["movie"] else ".jpg"))
    if not path.exists():
        path.write_bytes(data)
    fieldwork.readable(path)
    return dict(asset, file=path.name, sha256=checksum)

def subject(text):
    """Keep the first noun phrase. Resolve Hindi names using the article's language link."""
    text = text.strip(" ?!।.,\n")
    text = re.sub(r"^(?:look at |meet |this is |here is |can you spot |the |a |an |ये |यह |वो |देखो |अब )+", "", text, flags=re.I)
    text = re.split(r"\s+(?:is|are|has|have|can|lives?|eats?|in|on|with|and|moves?|walks?|का|की|के|को|में|और|है|से|ने|पर|भी|एक|क्या|क्यों|कहाँ|कैसा|कैसी|कैसे|दिखता|दिखती|कितना|कितनी)(?:\s|$)|[,;:।?!]", text, maxsplit=1, flags=re.I)[0]
    term = " ".join(re.findall(r"[\w\u0900-\u097f-]+", text)[:5])
    if not term or len(term) > 95:
        raise ValueError("Missing subject")
    if re.search("[\u0900-\u097f]", term):
        term, _ = article(term, "hi")
        if re.search("[\u0900-\u097f]", term):
            raise ValueError("No English subject link for "+term)
    return term


def collect(term, root, log, limit=3):
    assets = []
    for asset in discover(term, log)[:limit+2]:
        try:
            if asset["movie"] and any(a["movie"] for a in assets):
                continue
            assets.append(download(asset, root))
        except (OSError, ValueError, RuntimeError) as exc:
            log.append(f"{asset['heading']}: {exc}")
        if len(assets) >= limit:
            break
    return assets
