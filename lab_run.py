"""Produce two original studies, re-measure both encoded outputs and keep the closer recipe."""
from html import escape
import json
from pathlib import Path
import tempfile
import shutil
import production
from video_analysis import source


def recipe(scene,pace):
    frames = round(30*max(1.5,min(4,scene["end"]-scene["start"])))
    top = next((y+h/2 for x,y,w,h in scene["text_boxes"] if y<.3),.14)
    art = dict(kind="orbit-study",pace=pace,base=scene["palette"][0]["rgb"],
               top=max(115,min(225,round(1280*top))))
    return dict(schema=1,fps=30,scenes=[dict(id="orbit",frames=frames,layers=[art])])


def metrics(report):
    # Time-normalized RGB change, excluding detected cuts.
    cuts = {s["start"] for s in report["scenes"]}
    energy = sum(f["change"] for f in report["frames"] if f["seconds"] not in cuts)
    return round(energy/report["seconds"],5)


def page(result):
    ref = result["reference"]
    scenes = []
    for s in ref["scenes"]:
        swatches = "".join(f'<span style="background:{c["rgb"]}" title="{c["rgb"]}"></span>'
                           for c in s["palette"])
        accents = " · ".join(f"{t:.2f}" for t in s["accents"]) or "—"
        scenes.append(f'<tr><td><img height="114" alt="Candidate text in green" src="{s["preview"]}"></td>'
                      f'<td>{s["start"]:.2f} – {s["end"]:.2f}</td><td>{s["transition"]}</td>'
                      f'<td>{s["technique"]}</td><td>{swatches}</td><td>{len(s["text_boxes"])}</td>'
                      f'<td>{accents}</td></tr>')
    cards = "".join(f'<article><video controls muted playsinline src="{k}.mp4"></video><h2>{k.title()}</h2>'
                    f'Motion gap {v["gap"]:.4f}</article>' for k,v in result["trials"].items())
    return f"""<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Visual lab</title><style>body{{background:#101722;color:#eee8da;font:16px/1.5 system-ui;
max-width:1080px;margin:5% auto;padding:0 24px}}h1{{font:italic 46px Georgia}}b,h2{{color:#ffae73}}
section{{display:flex;gap:30px}}article{{width:42%}}video{{max-height:380px;width:100%;background:#080e16}}
td,th{{padding:10px;border-bottom:1px solid #395063;text-align:left}}table{{width:100%;border-collapse:collapse}}
span{{display:inline-block;width:24px;height:23px;border:1px solid #aaa5}}div{{overflow:auto}}</style>
<b>AURA &nbsp; / &nbsp; VISUAL LAB</b><h1>{escape(result['file'])}</h1>
<p>{ref['frame_count']} frames · {ref['seconds']:.2f} seconds · {len(ref['scenes'])} estimated shots ·
{len(ref['accents'])} audio onsets</p>
<div><table><tr><th>Sample</th><th>Time (s)</th><th>Entry</th><th>Motion hypothesis</th><th>Palette</th>
<th>Text candidates</th><th>Audio onsets (s)</th></tr>{''.join(scenes)}</table></div>
<p>Motion describes visible changes. Green text boxes can include graphics. Audio peaks can be speech.
No font, camera hardware or editing software is identified.</p>
<h2>Original practice &nbsp; / &nbsp; {result['winner']} selected</h2>
<p>Shot {result['shot']} · Target RGB change per second {result['target']:.4f}.
Smaller gaps mean closer motion intensity only. Both studies are silent.</p><section>{cards}</section>"""


def run(root,name,folder,seconds=30,shot=None):
    try:
        from visual_lab import analyze
    except ImportError as exc:
        raise ValueError("Install requirements-lab.txt") from exc
    path = source(root,name)
    dest = Path(folder).absolute()
    if dest.exists() or dest.is_symlink():
        raise ValueError("Choose a fresh output folder")
    dest.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        out = Path(tmp)/"lab"
        out.mkdir()
        ref = analyze(path,seconds,out)
        return practice(ref,name,shot,out,dest,analyze)


def practice(ref,name,shot,out,dest,analyze):
    scenes = ref["scenes"]
    if shot is None:
        shot = max(range(len(scenes)),key=lambda i:scenes[i]["change"]*
                   min(1,(scenes[i]["end"]-scenes[i]["start"])/1.5))+1
    if not 1<=shot<=len(scenes):
        raise ValueError("Shot outside measured range")
    selected = scenes[shot-1]
    region = [r for r in ref["frames"] if selected["start"]<r["seconds"]<selected["end"]]
    target = round(sum(r["change"] for r in region)/(selected["end"]-selected["start"]),5)
    result = dict(file=name,reference=ref,shot=shot,target=target,trials={})
    for pace in ("glide","sweep"):
        spec = recipe(selected,pace)
        scene = out/(pace+".json")
        movie = out/(pace+".mp4")
        scene.write_text(json.dumps(spec,indent=2),encoding="utf8")
        production.render(scene,movie)
        measured = analyze(movie,5)
        if measured["frame_count"]!=spec["scenes"][0]["frames"]:
            raise ValueError("Incomplete practice decode")
        rate = metrics(measured)
        result["trials"][pace] = dict(rate=rate,gap=round(abs(target-rate),5),
            seconds=measured["seconds"],color=measured["scenes"][0]["palette"][0]["rgb"])
    winner = min(result["trials"],key=lambda k:result["trials"][k]["gap"])
    result["winner"] = winner
    shutil.copyfile(out/(winner+".json"),out/"recipe.json")
    (out/"report.json").write_text(json.dumps(result,indent=2),encoding="utf8")
    (out/"index.html").write_text(page(result),encoding="utf8")
    out.rename(dest)
    return dict(folder=str(dest),frames=ref["frame_count"],shots=len(scenes),shot=shot,
                target=target,winner=winner,trials=result["trials"])
