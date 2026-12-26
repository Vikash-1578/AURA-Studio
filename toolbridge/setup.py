"""Opt-in project-local installs. Never register skills, run upstream setup or fetch weights."""
from pathlib import Path
import argparse
import json
import shutil
import subprocess

HERE = Path(__file__).resolve().parent
CACHE = HERE.parent/".aura-local"/"tools"


def git(path,*args):
    return subprocess.check_output(["git","-C",str(path),*args],text=True,timeout=150).strip()


def prepare(row):
    name = row["id"]
    path = CACHE/name
    rev = row["revision"]
    if path.resolve()!=path:
        raise ValueError("Redirected cache")
    if path.exists():
        if git(path,"rev-parse","HEAD")!=rev or git(path,"status","--porcelain","-uno"):
            raise ValueError("Preserve and inspect locally changed source: "+name)
        return
    path.mkdir(parents=True)
    git(path,"init","-q")
    git(path,"remote","add","origin",row["url"]+".git")
    git(path,"fetch","--quiet","--no-tags","--depth=1","--filter=blob:none","origin",rev)
    paths = {"rigby2d":["bin","src","docs"],"ghost-editor":["scripts","docs"],
             "earshot":["earshot"],"real-sfx":["skills/real-sfx"]}.get(name)
    # Only source and documentation. Do not check out binaries or model files.
    if paths:
        git(path,"sparse-checkout","set",*paths)
    else:
        git(path,"sparse-checkout","set","--no-cone","*.py","*.toml","*.md","*LICENSE*",
            "*.txt","*.rs","*.js","*.ts","*.jsx","*.tsx","*.html","*.css","*.json","*.yaml","*.yml")
    git(path,"-c","advice.detachedHead=false","checkout","-q","--detach",rev)
    if git(path,"rev-parse","HEAD")!=rev:
        raise ValueError("Wrong source revision")


if __name__=="__main__":
    rows = [r for r in json.loads((HERE/"registry.json").read_text()) if r.get("revision")]
    p=argparse.ArgumentParser()
    p.add_argument("--runtime",action="store_true",help="Install isolated optional Python and Rigby PSD dependencies")
    p.add_argument("tools",nargs="+",choices=["all","motion"]+[r["id"] for r in rows])
    options=p.parse_args()
    selected=options.tools
    args_runtime=options.runtime
    if "motion" in selected or "all" in selected:
        subprocess.run([shutil.which("npm.cmd") or "npm","ci","--ignore-scripts","--no-fund","--no-audit"],
                       cwd=HERE,check=True,timeout=150)
    errors=[]
    for row in rows:
        if row["id"] in selected or "all" in selected or ("motion" in selected and row["id"]=="rigby2d"):
            try:
                prepare(row)
                print(row["id"],"source ready",flush=True)
            except (ValueError,OSError,subprocess.SubprocessError) as exc:
                errors.append(row["id"])
                print(str(exc),flush=True)
    if errors:
        raise SystemExit("Incomplete: "+", ".join(errors))
    if args_runtime:
        import sys
        import venv
        env=CACHE.parent/"physics"
        if not env.exists():
            venv.create(env,with_pip=True)
        exe=env/("Scripts/python.exe" if sys.platform=="win32" else "bin/python")
        subprocess.run([exe,"-m","pip","install","--only-binary=:all:","physika==0.3.0","mcp==1.30.0",
                        "numpy>=1.26","scipy>=1.11","soundfile>=0.12","soxr>=0.3","numba>=0.58"],
                       check=True,timeout=600)
        if (CACHE/"rigby2d/package-lock.json").is_file():
            subprocess.run([shutil.which("npm.cmd") or "npm","ci","--omit=dev","--ignore-scripts",
                            "--no-fund","--no-audit"],cwd=CACHE/"rigby2d",check=True,timeout=300)
