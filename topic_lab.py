"""Public research leads and conservative, review-only event-year checks."""
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import re
import tempfile
from urllib.parse import urlencode

import research


def discover(topic):
    sources, warnings = [], []
    urls = {
        "NASA":"https://images-api.nasa.gov/search?"+urlencode(dict(q=topic,media_type="image",page_size=3)),
        "Wikipedia":"https://en.wikipedia.org/w/api.php?"+urlencode(dict(action="opensearch",search=topic,limit=3,format="json")),
        "OpenAlex":"https://api.openalex.org/works?"+urlencode(dict(search=topic,per_page=3)),
        "Crossref":"https://api.crossref.org/works?"+urlencode(dict(query=topic,rows=3)),
    }
    for provider,url in urls.items():
        try:
            payload = json.loads(research.fetch(url))
            if provider=="NASA":
                for row in payload["collection"]["items"][:3]:
                    obj = row["data"][0]
                    ident = obj["nasa_id"]
                    if re.fullmatch(r"[\w.-]+",ident):
                        sources.append(dict(provider=provider,kind="visual",title=obj["title"][:180],
                            url="https://images.nasa.gov/details/"+ident,date=obj.get("date_created")))
            elif provider=="Wikipedia":
                for title,link in zip(payload[1][:3],payload[3][:3]):
                    if link.startswith("https://en.wikipedia.org/wiki/"):
                        sources.append(dict(provider=provider,kind="background",title=title[:180],url=link))
            else:
                rows = payload["results"] if provider=="OpenAlex" else payload["message"]["items"]
                for row in rows[:3]:
                    doi = (row.get("doi") or row.get("DOI") or "").removeprefix("https://doi.org/").lower()
                    if not re.fullmatch(r"10\.\d{4,9}/[a-z0-9._()/;:+-]+",doi):
                        continue
                    title = row.get("title") or ""
                    if isinstance(title,list):
                        title = title[0]
                    sources.append(dict(provider=provider,kind="paper",title=title[:180],url="https://doi.org/"+doi))
        except (OSError,ValueError,KeyError,IndexError,TypeError,AttributeError) as exc:
            warnings.append(dict(provider=provider,error=type(exc).__name__))
    return list({s["url"].casefold():s for s in sources}.values()),warnings


def compare(claim,records):
    terms = claim["terms"]
    year = claim["year"]
    if (type(year)!=int or not 1000<=year<=2099 or not isinstance(terms,list) or
            not 1<=len(terms)<=8 or any(not isinstance(t,str) or not t.strip() for t in terms)):
        raise ValueError("Provide a year and one to eight event phrases")
    evidence, publishers, seen = [],set(),set()
    conflict = False
    for item in records:
        excerpt = " ".join(item["excerpt"].split())
        url,publisher = item["url"],item["publisher"].strip().casefold()
        if not publisher or not url.startswith("https://") or not item["locator"].strip():
            raise ValueError("Supply publisher, HTTPS URL and locator")
        if not all(re.search(r"(?<!\w)"+re.escape(t.strip())+r"(?!\w)",excerpt,re.I) for t in terms):
            continue
        years = sorted(set(map(int,re.findall(r"\b(?:1\d{3}|20\d{2})\b",excerpt))))
        if not years:
            continue
        digest = sha256(excerpt.casefold().encode()).hexdigest()
        if years!=[year]:
            conflict = True
        elif digest not in seen and url.split("#")[0] not in seen:
            publishers.add(publisher)
        seen.update([digest,url.split("#")[0]])
        evidence.append(dict(url=url,publisher=publisher,locator=item["locator"],years=years,
                             excerpt=excerpt,sha256=digest))
    status = "conflict" if conflict else "candidate" if len(publishers)>=2 else "insufficient"
    return dict(claim=claim,status=status,publishers=len(publishers),evidence=evidence)


def run(topic,folder,online=False,notes=None,channel="veriova"):
    topic = " ".join(topic.split())
    dest = Path(folder).absolute()
    if not 1<=len(topic)<=160 or dest.exists() or dest.is_symlink():
        raise ValueError("Use a short topic and a fresh folder")
    if not online and not notes:
        raise ValueError("Supply --notes or opt into --online")
    checks, beats, links = [],[],{}
    if notes:
        path = Path(notes)
        if path.stat().st_size>1000000:
            raise ValueError("Supply a notes file under 1 MB")
        data = json.loads(path.read_text(encoding="utf-8-sig"))
        if data["topic"]!=topic or not data["claims"]:
            raise ValueError("Notes must match this topic and contain claims")
        for claim in data["claims"]:
            result = compare(claim,data["records"])
            checks.append(result)
            if result["status"]=="candidate":
                key = "claim-"+str(len(checks))
                links[key] = result["evidence"][0]["url"]
                beats.append(dict(text=claim["narration"],source=key))
    leads,warnings = discover(topic) if online else ([],[])
    report = dict(topic=topic,checked_at=datetime.now(timezone.utc).isoformat(),leads=leads,
                  warnings=warnings,checks=checks,review_required=True,publish=False)
    dest.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        out = Path(tmp)/"result"
        out.mkdir()
        def save(name,obj):
            (out/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding="utf8")
        save("ledger.json",report)
        if beats and len(beats)==len(checks):
            save("review-draft.json",dict(channel=channel,brief=topic,engine="kokoro",
                                        sources=links,beats=beats,review_required=True))
        out.rename(dest)
    return dict(folder=str(dest),leads=len(leads),warnings=warnings,
                checks=[c["status"] for c in checks],draft=(dest/"review-draft.json").is_file())
