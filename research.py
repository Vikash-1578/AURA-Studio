"""Read-only research, source notes and controlled local experiments."""
from datetime import datetime, timezone
from hashlib import sha256
from html.parser import HTMLParser
import json
import math
from pathlib import Path
import re
from urllib.parse import urlencode, urlsplit
from urllib.request import Request, HTTPRedirectHandler, build_opener

import academy
import video_analysis as va

DOCS={
    "cuts":("https://www.scenedetect.com/docs/latest/api/detectors.html","ContentDetector"),
    "ffmpeg":("https://ffmpeg.org/ffmpeg-filters.html","scdet"),
    "blender":("https://docs.blender.org/api/current/bpy.types.Camera.html","lens"),
    "animation":("https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-timing-function","easing"),
}


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,*args):
        return None


def fetch(url):
    if not isinstance(url,str) or not url.startswith("https://"):
        raise ValueError("Read public HTTPS sources only")
    req=Request(url,headers={"User-Agent":"AURAStudioResearch/1.0","Accept-Encoding":"identity"})
    with build_opener(NoRedirect).open(req,timeout=12) as stream:
        data=stream.read(3000001)
        if len(data)>3000000:
            raise ValueError("Response above 3 MB")
    return data


class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts=[]
        self.skip=0

    def handle_starttag(self,tag,attrs):
        if tag in ("script","style","nav","noscript"):
            self.skip+=1

    def handle_endtag(self,tag):
        if tag in ("script","style","nav","noscript"):
            self.skip=max(0,self.skip-1)

    def handle_data(self,data):
        if not self.skip and data.strip():
            self.parts.append(data.strip())


def discover(query,docs):
    items,failures=[],[]
    github="https://api.github.com/search/repositories?"+urlencode({"q":query,"per_page":5})
    wiki="https://en.wikipedia.org/w/api.php?"+urlencode(dict(action="opensearch",search=query,limit=3,format="json"))
    for kind,url in [("github",github),("encyclopedia",wiki)]+[(d,DOCS[d][0]) for d in dict.fromkeys(docs)]:
        try:
            raw=fetch(url)
            if kind=="github":
                for repo in json.loads(raw)["items"][:5]:
                    slug=repo["full_name"]
                    if not re.fullmatch(r"[\w.-]+/[\w.-]+",slug):
                        continue
                    items.append(dict(kind="repository",title=slug,url="https://github.com/"+slug,
                                      status="archived" if repo.get("archived") else "candidate",
                                      license=(repo.get("license") or {}).get("spdx_id") or "unknown",
                                      pushed=repo.get("pushed_at"),note="Check licence and local compatibility before use."))
            elif kind=="encyclopedia":
                result=json.loads(raw)
                for title,link in zip(result[1][:3],result[3][:3]):
                    if link.startswith("https://en.wikipedia.org/wiki/"):
                        items.append(dict(kind="background",title=title,url=link,status="lead",note="Check primary sources."))
            else:
                page=Text()
                page.feed(raw.decode("utf8","replace"))
                term=DOCS[kind][1]
                hits=[i for i,s in enumerate(page.parts) if term.lower() in s.lower()]
                if not hits:
                    raise ValueError("Expected documentation term absent")
                i=hits[-1] if kind=="ffmpeg" else max(hits,key=lambda j:len(page.parts[j]))
                context=" ".join(page.parts[i:i+8])
                excerpt=" ".join(context.split()[:18])
                items.append(dict(kind="documentation",title=urlsplit(url).hostname+" / "+term,url=url,
                                  status="primary documentation",note=excerpt,digest=sha256(raw).hexdigest()))
        except (OSError,ValueError,KeyError,IndexError,TypeError,AttributeError) as exc:
            failures.append(dict(source=kind,error=type(exc).__name__))
    return items,failures


def captions(path,query):
    text,kind,digest=academy.extract(path)
    if kind not in ("srt","vtt"):
        raise ValueError("Use a local SRT or VTT transcript")
    terms=set(re.findall(r"\w+",query.casefold()))
    cues=[]
    for chunk in re.split(r"\n\s*\n",text.replace("\r","")):
        match=re.search(r"(?m)^((?:\d+:)?\d\d:\d\d[.,]\d{3})\s+-->\s+((?:\d+:)?\d\d:\d\d[.,]\d{3}).*\n",chunk)
        if match:
            body=" ".join(re.sub("<[^>]*>","",chunk[match.end():]).split())
            if body:
                cues.append(dict(start=match[1],end=match[2],text=body[:350],
                                 relevance=len(terms.intersection(re.findall(r"\w+",body.casefold())))))
    if not cues:
        raise ValueError("No timed cues detected")
    return dict(count=len(cues),digest=digest,selected=sorted(cues,key=lambda x:-x["relevance"])[:8])


def boundaries(path,duration):
    spec=json.loads(Path(path).read_text(encoding="utf-8-sig"))
    fps=spec["fps"]
    frames=[s["frames"] for s in spec["scenes"]]
    if (type(fps) is not int or fps not in (24,25,30,60) or len(frames)<2 or
        any(type(n) is not int or n<=0 for n in frames) or abs(sum(frames)/fps-duration)>.05):
        raise ValueError("Use a matching multi-scene timeline covering the analyzed duration")
    cursor=0
    result=[]
    for n in frames[:-1]:
        cursor+=n
        result.append(round(cursor/fps,4))
    return result


def trial(scores,expected,threshold,merge=False):
    detected=[i/va.FPS for i in va.peaks(scores,threshold,merge)]
    return evaluate(detected,expected,threshold,merge)


def evaluate(detected,expected,threshold,merge):
    remaining=detected.copy()
    matched=[]
    missed=[]
    for target in expected:
        hit=next((x for x in remaining if abs(x-target)<=.375),None)
        if hit is not None:
            matched.append([target,hit])
            remaining.remove(hit)
        else:
            missed.append(target)
    return dict(threshold=threshold,merge=merge,matches=len(matched),pairs=matched,missed=missed,extra=remaining,
                f1=round(2*len(matched)/(len(expected)+len(detected)),4))


def benchmark(scores,expected):
    trials=[trial(scores,expected,k) for k in (va.THRESHOLD,.12,.18,.28,.35)]
    trials.append(trial(scores,expected,.18,True))
    best=max(trials,key=lambda t:t["f1"])
    return dict(expected=expected,tolerance_s=.375,trials=trials,best=best,
                next="Validate on a different clip before changing defaults." if best!=trials[0] else
                     "Retain the baseline and test a different transition.")


def research(root,query,folder,online=False,docs=(),sources=(),video=None,timeline=None,channel="veriova",experiment=False):
    if not query.strip() or len(query)>160 or len(sources)>8 or (timeline and not video):
        raise ValueError("Check query, source count or missing reference video")
    dest=Path(folder).resolve()
    if dest.exists():
        raise ValueError("Use a new research folder")
    if docs and not online:
        raise ValueError("Documentation requests need --online")
    info=dict(query=query,at=datetime.now(timezone.utc).isoformat(),online=online,
              sources=[],warnings=[],local=[],channel=channel,plans=[])
    choices={}
    for source in sources:
        row=academy.study(root,source)
        if row["kind"] in ("vtt","srt"):
            row["transcript"]=captions(source,query)
        info["local"].append(row)
        for m in row["matches"]:
            choices.setdefault(m["recipe"],source)
    if video:
        scores=[]
        info["video"]=va.analyze(root,video,120,scores=scores)
        if timeline:
            expected=boundaries(timeline,info["video"]["analyzed_s"])
            info["benchmark"]=benchmark(scores,expected)
    if online:
        info["sources"],info["warnings"]=discover(query,docs)
        if not info["sources"]:
            info["warnings"].append(dict(source="search",error="No results"))
    dest.mkdir(parents=True)
    for key,source in choices.items():
        plan=dict(recipe=key,exercise=academy.RECIPES[key][3],scope=academy.RECIPES[key][4])
        if experiment:
            result=academy.train(root,source,key,dest/key)
            plan["passed"]=result["passed"]
            plan["metrics"]=result["metrics"]
        info["plans"].append(plan)
    if not choices and not timeline:
        info["plans"].append(dict(recipe="manual",exercise="Choose one claim and define measurable acceptance criteria."))
    info["training"]=academy.curriculum(root,[],channel)
    academy.dump(dest/"evidence.json",info)
    from research_view import page
    (dest/"report.html").write_text(page(info),encoding="utf8")
    return dict(folder=str(dest),sources=len(info["sources"]),warnings=info["warnings"],
                experiments=info["plans"],best=info.get("benchmark",{}).get("best"))
