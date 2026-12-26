"""Optional local tool adapters. No installers or plugin execution at import time."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
from urllib.parse import urlencode
from urllib.request import Request, build_opener

ROOT=Path(__file__).resolve().parent
HERE=ROOT/"toolbridge"
CACHE=ROOT/".aura-local"/"tools"


def register(parser):
    cmd=parser.add_subparsers(dest="action",required=True)
    cmd.add_parser("list")
    cmd.add_parser("mcp-check")
    cmd.add_parser("projection")
    for name in ("rig","cuts","motion","sfx","click","search","autorig","physics","door","model"):
        p=cmd.add_parser(name)
        if name in ("rig","cuts","autorig","model"):
            p.add_argument("source",type=Path)
        if name=="search":
            p.add_argument("provider",choices=("polyhaven","openverse"))
            p.add_argument("--online",action="store_true",required=True)
        if name in ("search","sfx"):
            p.add_argument("query")
        if name in ("motion","sfx","click","autorig","physics","door"):
            p.add_argument("output",type=Path)


def catalog():
    return json.loads((HERE/"registry.json").read_text(encoding="utf8"))


def call(args,cwd=ROOT):
    try:
        proc=subprocess.run(args,cwd=cwd,timeout=120,capture_output=True,text=True,encoding="utf8",errors="replace")
    except subprocess.TimeoutExpired:
        raise ValueError("Tool exceeded two minutes") from None
    if proc.returncode:
        raise ValueError((proc.stderr or proc.stdout)[-500:] or "Tool failed")
    return proc.stdout.strip()


def source(name):
    row=next(r for r in catalog() if r["id"]==name)
    folder=CACHE/name
    if (folder.resolve()!=folder or not (folder/".git").is_dir() or
            call(["git","rev-parse","HEAD"],folder)!=row["revision"] or
            call(["git","status","--porcelain","-uno"],folder)):
        raise ValueError("Missing or changed source. Inspect or run python toolbridge/setup.py "+name)
    return folder


def search(provider,query):
    from research import NoRedirect
    if not query.strip() or len(query)>90:
        raise ValueError("Use a short public query")
    if provider=="openverse":
        url="https://api.openverse.org/v1/audio/?"+urlencode(dict(q=query,license="cc0",page_size=8))
    elif provider=="polyhaven":
        url="https://api.polyhaven.com/assets"
    else:
        raise ValueError("Unknown provider")
    req=Request(url,headers={"User-Agent":"AURAStudio/1.0 (local documentary asset finder)"})
    with build_opener(NoRedirect).open(req,timeout=20) as res:
        raw=res.read(12000001)
    if len(raw)>12000000:
        raise ValueError("Asset response too large")
    data=json.loads(raw)
    if provider=="openverse":
        items=[{k:r.get(k) for k in ("title","creator","license","foreign_landing_url","license_url")}
               for r in data["results"] if r.get("license")=="cc0"]
    else:
        items=[dict(title=r["name"],license="CC0",url="https://polyhaven.com/a/"+key,
                    creator=list(r.get("authors",{})))
               for key,r in data.items() if query.casefold() in
               " ".join([r["name"],*r.get("tags",[]),*r.get("categories",[])]).casefold()][:8]
    return dict(provider=provider,review_required=True,results=items)


def run(a):
    op=a.action
    if op=="list":
        rows=catalog()
        for r in rows:
            if r.get("revision"):
                r["source_present"]=(CACHE/r["id"]/".git").is_dir()
            elif r["id"] in ("blender","hyperframes","ffmpeg"):
                r["on_path"]=bool(shutil.which(r["id"]))
            elif r["id"] in ("three","rapier","theatre"):
                pkg={"three":"three","rapier":"@dimforge/rapier3d-compat","theatre":"@theatre/core"}[r["id"]]
                r["package_present"]=(HERE/"node_modules"/pkg/"package.json").is_file()
        return rows
    if op=="search":
        if not a.online:
            raise ValueError("Public metadata requires --online")
        return search(a.provider,a.query)
    if hasattr(a,"source"):
        path=a.source.resolve(strict=True)
        if not path.is_file() or path.stat().st_size>500_000_000:
            raise ValueError("Use a local file under 500 MB")
    if hasattr(a,"output"):
        dest=a.output.absolute()
        ext={"motion":".mp4","sfx":".wav","click":".wav","autorig":".rigby","physics":".vsim","door":".glb"}[op]
        if dest.exists() or dest.is_symlink() or dest.suffix.lower()!=ext:
            raise ValueError("Choose a fresh "+ext+" output")
        dest.parent.mkdir(parents=True,exist_ok=True)
    if op in ("physics","mcp-check"):
        exe=CACHE.parent/"physics"/("Scripts/python.exe" if sys.platform=="win32" else "bin/python")
        if op=="mcp-check":
            source("blender-mcp")
        return dict(result=call([exe,HERE/"physics.py","mcp" if op=="mcp-check" else dest]))
    if op=="projection":
        import numpy as np
        import importlib.util
        code=source("blender-anything")/"skills/blender-anything/scripts/solve_scene.py"
        spec=importlib.util.spec_from_file_location("solve_scene",code)
        solver=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(solver)
        points=solver.project(500,0,(720,1280),np.zeros(3),np.eye(3),[[0,0,2],[1,0,2]])
        return dict(pixels=points.tolist())
    if op in ("model","door"):
        args=["blender","-b","--factory-startup","--disable-autoexec","--python-exit-code","1",
              "-P",HERE/"geometry.py","--"]
        if op=="door":
            source("blueprint")
            args+=["door",dest]
        else:
            import struct
            with path.open("rb") as f:
                header=f.read(20)
                if len(header)!=20 or path.suffix.lower()!=".glb":
                    raise ValueError("Expected GLB")
                magic,v,size,n,kind=struct.unpack("<4sIII4s",header)
                if (magic!=b"glTF" or v!=2 or kind!=b"JSON" or n>16000000 or size!=path.stat().st_size):
                    raise ValueError("Invalid GLB header")
                doc=json.loads(f.read(n))
                if any("uri" in item for k in ("images","buffers") for item in doc.get(k,[])):
                    raise ValueError("Export embedded textures and buffers only")
            args+=[path]
        report=next((line[12:] for line in call(args).splitlines() if line.startswith("AURA_RESULT ")),None)
        if not report:
            raise ValueError("Blender returned no report")
        return json.loads(report)
    if op=="cuts":
        import wave
        if path.suffix.lower()!=".wav":
            raise ValueError("Provide a dialogue WAV")
        with wave.open(str(path),"rb") as wav:
            if wav.getnframes()>3600*wav.getframerate():
                raise ValueError("Split WAV at one hour")
        script=source("ghost-editor")/"scripts/autocut.py"
        cuts=json.loads(call([sys.executable,"-I",script,path]).splitlines()[0])
        return dict(takes=cuts,review_required=True,source_unchanged=True)
    if op in ("rig","autorig"):
        cli=source("rigby2d")/"bin/rigby.js"
        if op=="rig":
            if path.suffix.lower() not in (".rigby",".json",".skel"):
                raise ValueError("Expected skeleton JSON, SKEL or Rigby2D")
            return dict(validation=call(["node",cli,"validate",path]),
                        project=json.loads(call(["node",cli,"inspect",path,"--json"])))
        if path.suffix.lower()!=".psd":
            raise ValueError("Supply a layered PSD")
        call(["node",cli,"autorig",path,"--out",dest])
        return dict(output=str(dest),validation=call(["node",cli,"validate",dest]))
    if op=="motion":
        source("rigby2d")
        from toolbridge.preview import render
        frames=json.loads(call(["node",HERE/"motion.mjs"]))
        return render(frames,dest)
    if op=="sfx":
        if not a.query.strip() or len(a.query)>180 or a.query.startswith("-"):
            raise ValueError("Provide a short sound effect description")
        exe=CACHE.parent/"physics"/("Scripts/python.exe" if sys.platform=="win32" else "bin/python")
        call([exe if exe.is_file() else sys.executable,"-m","earshot","make",a.query,"-o",dest],source("earshot"))
    elif op=="click":
        clip=source("real-sfx")/"skills/real-sfx/vendor/node_modules/uisfx/sounds/cinematic/double-click.mp3"
        call(["ffmpeg","-v","error","-n","-i",clip,"-ar","48000",dest])
    else:
        raise ValueError("Unknown tool")
    from voice_edit import measure
    return dict(output=str(dest),audio=measure(dest))
