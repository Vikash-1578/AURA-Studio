"""AURA desktop controls and department evidence."""
import csv
import json
import math
from pathlib import Path
import queue
import subprocess
import sys
import threading

import capabilities

ROOT = Path(__file__).resolve().parent
DEPARTMENTS = {
    "AI Brain":"orchestrator production-planner coordination", "Memory and continuity":"memory project-handoff",
    "Research":"research topic-research independent-review", "Scriptwriting":"script-desk creative-director screenwriting",
    "Voice Studio":"voice-quality voice-direction", "Audio engineering":"sound-design voice-signal",
    "3D Asset Factory":"asset-designer asset-factory", "Material Library":"asset-designer",
    "Environment Composer":"scene-geometry", "Physics Engine":"physics-lighting",
    "Cinematic lighting":"physics-lighting", "Animation":"animation animation-lab",
    "Video editing":"production cinema", "Quality inspection":"cinema video-analysis",
    "AI University":"skill-factory experiment-lab", "Autonomous learning":"learning experiment-lab",
    "Growth intelligence":"channel-economics", "Business intelligence":"channel-economics",
    "Desktop application":"studio-console"
}


def evidence():
    return {name:{key:capabilities.inspect(ROOT,key)["status"] for key in keys.split()}
            for name,keys in DEPARTMENTS.items()}


def business(path):
    """One row per video, amounts in INR and watch time in minutes."""
    fields="video views impressions clicks watch_minutes length_seconds revenue_inr cost_inr".split()
    rows=[]
    seen=set()
    with Path(path).open(encoding="utf-8-sig",newline="") as stream:
        reader=csv.DictReader(stream)
        if not set(fields)<=set(reader.fieldnames or []):
            raise ValueError("Missing columns. Expected "+", ".join(fields))
        for line,row in enumerate(reader,2):
            name=row["video"].strip()
            if not name or name in seen:raise ValueError(f"Duplicate or empty video at row {line}")
            seen.add(name)
            values=[float(row[k]) for k in fields[1:]]
            if not all(math.isfinite(v) and v>=0 for v in values):raise ValueError(f"Invalid number at row {line}")
            views,impressions,clicks,minutes,length,revenue,cost=values
            if clicks>impressions or not length or any(not v.is_integer() for v in values[:3]):
                raise ValueError(f"Invalid counts or duration at row {line}")
            rows.append(dict(video=name,views=int(views),ctr_pct=100*clicks/impressions if impressions else None,
                             average_view_pct=6000*minutes/(views*length) if views else None,
                             revenue_inr=revenue,cost_inr=cost,profit_inr=round(revenue-cost,2),
                             rpm_inr=1000*revenue/views if views else None))
    if not rows:raise ValueError("Supply at least one video")
    return dict(videos=rows,total_profit_inr=round(sum(r["revenue_inr"]-r["cost_inr"] for r in rows),2))


def launch():
    import tkinter as tk
    from tkinter import ttk,filedialog
    root=tk.Tk()
    root.title("AURA Studio")
    root.geometry("940x650")
    bar=ttk.Frame(root,padding=10)
    bar.pack(fill="x")
    log=tk.Text(root,wrap="word",padx=14,pady=14)
    log.pack(fill="both",expand=True)
    messages=queue.Queue()
    active=False
    def show(value):
        log.delete("1.0","end")
        log.insert("end",value)
    def refresh():
        nonlocal active
        try:
            show(messages.get_nowait())
            active=False
        except queue.Empty:pass
        root.after(150,refresh)
    def execute(args):
        nonlocal active
        if active:return
        active=True
        show("Running "+" ".join(args))
        def work():
            try:
                result=subprocess.run([sys.executable,str(ROOT/"aura.py"),*args],cwd=ROOT,
                                      stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,errors="replace")
                messages.put(result.stdout or f"Exit {result.returncode}")
            except OSError as exc:messages.put(str(exc))
        threading.Thread(target=work,daemon=True).start()
    def render():
        if active:return
        source=filedialog.askopenfilename(title="Choose script",filetypes=[("AURA script","*.json *.txt")])
        if source:
            import uuid
            execute(["factory",source,str(ROOT/".aura-local"/("desktop-"+uuid.uuid4().hex[:10])),"--mode","movie"])
    def economics():
        if active:return
        path=filedialog.askopenfilename(filetypes=[("Channel results","*.csv")])
        if path:execute(["economics",path])
    for label,action in [("Departments",lambda:execute(["readiness"])),("Projects",lambda:execute(["list"])),
                         ("Render script",render),("Channel results",economics),("System check",lambda:execute(["doctor"]))]:
        ttk.Button(bar,text=label,command=action).pack(side="left",padx=4)
    refresh()
    execute(["readiness"])
    root.mainloop()


if __name__=="__main__":launch()
