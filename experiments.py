"""Bounded local experiments. Tune on one clip, check a frozen choice on others."""
from hashlib import sha256
from pathlib import Path
import json
import re
import tempfile
import research
import video_analysis as va

GRID=[dict(floor=x,ratio=y) for x in (.12,.09,.075,.06,.045,.03) for y in (4,3,2)]


def digest(path):
    h=sha256()
    with path.open("rb") as stream:
        for block in iter(lambda:stream.read(1048576),b""):
            h.update(block)
    return h.hexdigest()


def code(root):
    return {p:digest(root/p) for p in ("experiments.py","video_analysis.py","research.py")}


def expected(path,seconds):
    spec=json.loads(path.read_text(encoding="utf-8-sig"))
    if "scenes" in spec:
        return research.boundaries(path,seconds)
    fps=spec["fps"]
    shots=spec["shots"]
    if (fps not in (24,25,30,60) or len(shots)<2 or
            any(type(a) is not int or type(b) is not int or a>b or a!=(shots[i-1][1]+1 if i else 1)
                for i,(a,b,*_) in enumerate(shots)) or abs(shots[-1][1]/fps-seconds)>.05):
        raise ValueError("Invalid shot boundaries or mismatched duration")
    return [b/fps for _,b,*_ in shots[:-1]]


def sample(root,folder,row,seen):
    path=va.source(root,row["video"])
    timeline=folder/row["timeline"]
    if timeline.parent!=folder or timeline.resolve()!=timeline or timeline.suffix!=".json":
        raise ValueError("Use adjacent JSON timelines")
    identity=digest(path)
    if identity in seen:
        raise ValueError("Training and validation clips must be distinct")
    seen.add(identity)
    scores=[]
    meta=va.analyze(root,path.name,120,scores=scores)
    expected_cuts=expected(timeline,meta["analyzed_s"])
    return dict(video=path.name,video_sha256=identity,timeline_sha256=digest(timeline),
                expected=expected_cuts,scores=scores)


def assess(item,params=None):
    scores=item["scores"]
    peaks=va.adaptive(scores,**params) if params else va.peaks(scores,.18,True)
    return research.evaluate([i/va.FPS for i in peaks],item["expected"],.18,True)


def select(training):
    base=assess(training)
    trials=[dict(params=p,score=assess(training,p)) for p in GRID]
    # Descending grid order favours the most conservative tie.
    winner=max(trials,key=lambda x:(x["score"]["f1"],-len(x["score"]["extra"])))
    return base,trials,winner["params"]


def compare(item,params):
    before,after=assess(item),assess(item,params)
    safe=(set(after["missed"])<=set(before["missed"]) and
          set(after["extra"])<=set(before["extra"]))
    return dict(video=item["video"],video_sha256=item["video_sha256"],
                timeline_sha256=item["timeline_sha256"],expected=item["expected"],
                before=before,after=after,safe=safe)


def profile_path(root,identifier):
    if not re.fullmatch(r"cut-[a-f0-9]{16}",identifier):
        raise ValueError("Invalid experiment ID")
    path=root/".aura-local"/"experiments"/(identifier+".json")
    if path.resolve()!=path:
        raise ValueError("Redirected experiment file")
    return path


def fingerprint(result):
    raw=json.dumps(result,sort_keys=True,allow_nan=False).encode()
    return "cut-"+sha256(raw).hexdigest()[:16]


def load_profile(root,identifier):
    result=json.loads(profile_path(root,identifier).read_text(encoding="utf8"))
    if (fingerprint(result)!=identifier or result.get("params") not in GRID or
            result.get("code")!=code(root) or result.get("approved") is not True):
        raise ValueError("Invalid or outdated experiment. Rerun validation.")
    return result["params"]


def run(root,manifest,folder,register=False):
    from experiment_view import page
    path=Path(manifest).resolve()
    cfg=json.loads(path.read_text(encoding="utf-8-sig"))
    dest=Path(folder).absolute()
    if dest.exists() or dest.is_symlink() or not 2<=len(cfg["validation"])<=10:
        raise ValueError("Choose a new output folder and 2–10 validation clips")
    version=code(root)
    seen=set()
    train=sample(root,path.parent,cfg["training"],seen)
    baseline,trials,params=select(train)
    rows=[compare(train,params)]
    for row in cfg["validation"]:
        rows.append(compare(sample(root,path.parent,row,seen),params))
    passed=(all(row["safe"] for row in rows) and rows[0]["after"]["f1"]>baseline["f1"]
            and code(root)==version)
    result=dict(params=params,code=version,approved=passed,trials=trials,clips=rows,
                tolerance_s=.375,baseline="0.18 merged",sample_fps=va.FPS)
    ident=fingerprint(result)
    dest.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        out=Path(tmp)/"export"
        out.mkdir()
        (out/"results.json").write_text(json.dumps(result,indent=2),encoding="utf8")
        (out/"report.html").write_text(page(result,ident,root),encoding="utf8")
        out.rename(dest)
    if passed and register:
        target=profile_path(root,ident)
        target.parent.mkdir(exist_ok=True,parents=True)
        if not target.exists():
            import aura
            aura.save(target,result)
        load_profile(root,ident)
    return dict(profile=ident if passed and register else None,approved=passed,params=params,
                trials=len(trials),clips=[(r["video"],r["before"]["matches"],r["after"]["matches"],
                                          len(r["after"]["extra"])) for r in rows],
                report=str(dest/"report.html"))
