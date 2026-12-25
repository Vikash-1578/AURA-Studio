"""Offline study intake and controlled practice with reviewed render recipes."""
from hashlib import sha256
from pathlib import Path
import json
import math
import re
import subprocess
import tempfile
import time

import capabilities
import learning

RECIPES = {
    "rolling-disc": ("Animation",("rolling","no slip","no-slip","incline","hoop","ramp","ढलान","लुढ़क"),
        "Animate a solid disc and thin hoop rolling down a ramp without slipping.",
        "Use the same radius, mass, slope and start time. Compare finish times in model seconds.",
        "The ideal model assumes no slip and ignores losses. Stop each timer at the finish line."),
    "easing-curves": ("Animation",("easing","quint","expo-out","velocity profiles","ईज़िंग"),
        "Compare linear, quintic and exponential easing curves over the same distance.",
        "Keep endpoints and duration fixed. Inspect position at quarter time and at rest.",
        "The fastest start is not always the most legible. Check the target display size.")
}


def dump(path,obj):
    path.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+"\n",encoding="utf8")


def extract(path):
    path=Path(path).absolute()
    if path.is_symlink():
        raise ValueError("Redirected input")
    repo=path.is_dir()
    if repo:
        path=path/"README.md"
    if not path.is_file() or path.is_symlink() or path.stat().st_size>8*1024*1024:
        raise ValueError("Use a local file up to 8 MiB or a checkout with README.md")
    raw=path.read_bytes()
    ext=path.suffix.lower()
    if ext==".pdf":
        try:
            from pypdf import PdfReader
            from io import BytesIO
            pdf=PdfReader(BytesIO(raw))
            if pdf.is_encrypted or len(pdf.pages)>80:
                raise ValueError("Use up to 80 unencrypted pages")
            text="\n".join(p.extract_text() or "" for p in pdf.pages)
        except ImportError as exc:
            raise ValueError("Install pypdf for PDF study") from exc
        except Exception as exc:
            raise ValueError("Unreadable, encrypted or oversized PDF") from exc
    elif ext in (".md",".txt",".vtt",".srt"):
        text=raw.decode("utf-8-sig")
    else:
        raise ValueError("Provide Markdown, text, PDF, subtitles or a local repository")
    if not text.strip() or "\x00" in text or len(text)>1000000:
        raise ValueError("No usable text or more than one million characters")
    return text, "repository-readme" if repo else ext[1:],sha256(raw).hexdigest()


def study(root,source):
    if source.startswith("card:"):
        token=source[5:]
        if not re.fullmatch("[0-9a-f]{8,64}",token):
            raise ValueError("Use at least eight characters of a card ID")
        cards=learning.search(root,token,limit=50)["cards"]
        rows=[c for c in cards if c["id"].startswith(token)]
        if len(rows)!=1:
            raise ValueError("Missing or ambiguous study card")
        card=rows[0]
        text="\n".join([card["practice"],card["check"],*card["notes"]])
        origin="exercise-card"
        digest=sha256(text.encode()).hexdigest()
    else:
        text,origin,digest=extract(source)
    lines=[(i," ".join(v.split())[:360]) for i,v in enumerate(text.splitlines(),1) if v.strip()]
    matches=[]
    for key,(_,terms,*_) in RECIPES.items():
        hits=[dict(line=i,excerpt=v) for i,v in lines if any(term in v.casefold() for term in terms)]
        if hits:
            matches.append(dict(recipe=key,hits=len(hits),evidence=hits[:3]))
    matches.sort(key=lambda row:-row["hits"])
    angle=re.search(r"(?<![\d.\-])(\d{1,2})\s*(?:°|degrees?\b|डिग्री)",text,re.I)
    return dict(kind=origin,digest=digest,status="unverified",matches=matches,
                angle=int(angle[1]) if angle and 8<=int(angle[1])<=24 else None,
                samples=[dict(line=i,excerpt=v) for i,v in lines[:3]],
                next="Choose a matching experiment" if matches else "Design a reviewed recipe for this topic")


def timeline(key,angle=14):
    if key=="rolling-disc":
        import rolling
        end=rolling.state(0,angle,1)[4]
        frames=math.ceil(end*30*rolling.SLOW)+49
        layer=dict(kind="rolling",angle=angle)
    elif key=="easing-curves":
        frames=90
        layer=dict(kind="study",preset="curves")
    else:
        raise ValueError("Unknown recipe")
    return dict(schema=1,fps=30,scenes=[dict(id=key,frames=frames,layers=[layer])])


def measure(key,spec,clip):
    expected=spec["scenes"][0]["frames"]
    checks={}
    metrics={}
    if key=="rolling-disc":
        import rolling as r
        angle=spec["scenes"][0]["layers"][0]["angle"]
        theta=math.radians(angle)
        error=slip=0
        for k in (.5,1):
            for f in range(expected):
                x,y,rotation,t,end=r.state(f,angle,k)
                u=(x-95)/r.SCALE
                v=y/r.SCALE
                error=max(error,abs(u*math.sin(theta)-v*math.cos(theta)-r.RADIUS))
                travel=u*math.cos(theta)+v*math.sin(theta)
                slip=max(slip,abs(travel-rotation*r.RADIUS))
            checks[str(k)+"_finished"]=abs(travel-r.TRACK)<1e-7
        disc,hoop=[r.state(expected-1,angle,k)[3] for k in (.5,1)]
        checks.update(contact=error<1e-7,rolling=slip<1e-7,
                      times=abs(hoop/disc-math.sqrt(4/3))<1e-6)
        metrics.update(disc_s=round(disc,4),hoop_s=round(hoop,4),
                       max_contact_error_m=error,max_slip_m=slip)
    else:
        from animation import curve
        for name in ("linear","quint","expo-out"):
            seq=[curve(name,i/100) for i in range(101)]
            checks[name]=seq==sorted(seq) and seq[0]==0 and seq[-1]==1
            metrics[name]=seq[25]
        checks["order"]=metrics["quint"]<metrics["linear"]<metrics["expo-out"]
    data=subprocess.check_output(["ffmpeg","-v","error","-i",str(clip),"-vf",
        "crop=680:720:20:340,scale=68:72","-pix_fmt","gray","-f","rawvideo","-"],timeout=60)
    size=68*72
    checks["frames"]=len(data)==size*expected
    first=data[:size]
    middle=data[(expected//2)*size:(expected//2+1)*size]
    metrics["changed_pixels"]=sum(abs(a-b)>15 for a,b in zip(first,middle))
    checks["motion"]=metrics["changed_pixels"]>=40
    import production
    frames=[production.frame_image(spec,expected//2,clip.parent).tobytes() for _ in range(2)]
    checks["repeatable"]=frames[0]==frames[1]
    return dict(passed=all(checks.values()),checks=checks,metrics=metrics,
                failed=[name for name,ok in checks.items() if not ok])


def package(folder,key,spec,report):
    school,_,desc,practice,limit=RECIPES[key]
    folder.mkdir()
    for name in ("scripts","references","templates","examples","tests","benchmarks","troubleshooting","memory"):
        (folder/name).mkdir()
    dump(folder/"skill.json",dict(id=key,description=desc))
    (folder/"SKILL.md").write_text(f"""---
name: {key}
description: {desc}
---

{practice}

From the AURA checkout, render the approved example with
`python aura.py render skills/{key}/examples/scene.json renders/{key}.mp4`.
Create the output directory first. Copy the scene before changing timing or inputs.
Compare the decoded result with benchmarks/checks.json. See references/model.md for scope.
Run `python aura.py verify {key}` after changes. Inspect the rendered shot before using it.
""",encoding="utf8")
    dump(folder/"examples/scene.json",spec)
    dump(folder/"benchmarks/checks.json",report)
    dump(folder/"templates/review.json",dict(shot="",observations=[],limitations=[],approved=False))
    (folder/"references/model.md").write_text(limit+"\n",encoding="utf8")
    (folder/"troubleshooting/checks.md").write_text(
        "If motion fails, inspect the first and middle frames. If timing fails, check frame rate and endpoints. "
        "Keep the failed run for comparison.\n",encoding="utf8")
    (folder/"memory/lessons.md").write_text(practice+"\n",encoding="utf8")
    (folder/"scripts/render.py").write_text(
        'from pathlib import Path\nimport subprocess, sys\nroot=Path(__file__).resolve().parents[3]\n'
        'if __name__=="__main__":\n    if len(sys.argv)!=2: raise SystemExit("Supply a new MP4 path")\n'
        '    subprocess.run([sys.executable,str(root/"aura.py"),"render",str(Path(__file__).resolve().parents[1]/"examples/scene.json"),sys.argv[1]],check=True)\n',
        encoding="utf8")
    (folder/"tests/verify.txt").write_text(f"python aura.py verify {key}\n",encoding="utf8")


def train(root,source,key,output,register=False):
    import production
    info=study(root,source)
    if key not in [m["recipe"] for m in info["matches"]]:
        raise ValueError("No matching source evidence for this recipe")
    out=Path(output).resolve()
    out.mkdir(parents=True,exist_ok=False)
    spec=timeline(key,info["angle"] or 14)
    dump(out/"scene.json",spec)
    dump(out/"origin.json",{k:info[k] for k in ("digest","kind","status")})
    start=time.monotonic()
    try:
        production.render(out/"scene.json",out/"practice.mp4")
        report=measure(key,spec,out/"practice.mp4")
    except (ValueError,OSError,subprocess.SubprocessError,ImportError) as exc:
        dump(out/"failure.json",dict(issue=str(exc),next="Check Pillow, FFmpeg and FFprobe, then rerun in a new folder"))
        raise ValueError("Experiment failed. See failure.json") from exc
    dump(out/"report.json",dict(report,elapsed_seconds=round(time.monotonic()-start,3)))
    result=dict(recipe=key,registered=False,**report)
    if not report["passed"]:
        return dict(result,next="Inspect failed checks and compare decoded frames")
    base=root/"skills" if register else out
    if base.resolve()!=base:
        raise ValueError("Redirected skill directory")
    dest=base/key
    if dest.exists() or dest.is_symlink():
        result["next"]="Existing skill preserved. Compare the separate draft."
        base,dest,register=out,out/key,False
    with tempfile.TemporaryDirectory(dir=base) as tmp:
        draft=Path(tmp)/key
        package(draft,key,spec,report)
        draft.rename(dest)
    return dict(result,registered=register,package=str(dest))


def curriculum(root,skills,channel):
    rows=capabilities.dashboard(root,skills)
    priority={"missing-input":0,"failed":1,"invalid-evidence":2,"stale":3,"unregistered":4,"untested":5,"tested":6}
    emphasis=["rolling-disc","motion-graphics","voice-quality"] if channel=="veriova" else [
        "editorial-graphics","easing-curves","product-3d"]
    rows.sort(key=lambda r:(priority[r["status"]],emphasis.index(r["id"]) if r["id"] in emphasis else 50,r["id"]))
    tasks=[]
    for row in rows[:3]:
        key=row["id"]
        if row["status"]!="tested":
            goal=row["next"]
        elif key in RECIPES:
            goal=RECIPES[key][3]
        else:
            goal=f"Check {key} on a new {channel} shot and record a failure or limitation."
        tasks.append(dict(skill=key,status=row["status"],goal=goal,
            evidence=row.get("evidence"),pass_check="Record a fresh passing test and inspect the production output."))
    return dict(channel=channel,gaps=sum(r["status"]!="tested" for r in rows),
                total=len(rows),lessons=tasks,scope="Local tests measure coverage. Creative quality needs review.")
