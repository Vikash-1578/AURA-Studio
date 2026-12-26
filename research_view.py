"""Static, escaped report for a local research run."""
from html import escape as esc


def page(data):
    def e(value):
        return esc(str(value))
    content=[]
    if "benchmark" in data:
        bench=data["benchmark"]
        count=len(bench["expected"])
        rows=[]
        for t in bench["trials"]:
            mode="merged" if t["merge"] else "raw"
            rows.append(f'<tr><td>{t["threshold"]:.2f} · {mode}</td><td>{t["matches"]}/{count}</td>'
                        f'<td>{len(t["extra"])}</td><td>{t["f1"]:.3f}</td></tr>')
        best=bench["best"]
        missed=", ".join(f"{v:g}s" for v in best["missed"]) or "None"
        content.append(f"""<h2>Scene boundaries</h2><p>{e(data['video']['file'])} · {count} expected cuts · ±0.375 s tolerance</p>
        <table><tr><th>Threshold</th><th>Found</th><th>Extra</th><th>F1</th></tr>{''.join(rows)}</table>
        <p>Missed by the highest scoring run — {missed}. {e(bench['next'])}</p>
        <small>Higher F1 rewards both coverage and precision. Merged mode keeps the strongest consecutive change.
        Results describe AURA's own detector. A timeline boundary can be gradual or visually invisible.</small>""")
    if "video" in data:
        v=data["video"]
        stripes=[]
        for scene in v["scenes"][:24]:
            colors="".join(f'<i style="background:{c["rgb"]}"></i>' for c in scene["colors"])
            audio=scene["audio"]
            level=audio.get("rms_dbfs") if audio else None
            stripes.append(f'<div class="card"><b>{scene["start_s"]:.2f} – {scene["end_s"]:.2f}s</b><div>{colors}</div>'
                           f'<small>RMS {level if level is not None else "—"} dBFS</small></div>')
        content.append('<h2>Baseline shot samples</h2><div class="grid">'+"".join(stripes)+'</div>')
    if data["sources"]:
        content.append("<h2>Source review</h2>")
        for s in data["sources"]:
            tag=s["status"]+" · "+s["kind"]
            if "license" in s:
                tag+=" · "+str(s["license"])
            content.append(f'<article><small>{e(tag)}</small><br><a href="{e(s["url"])}" rel="noreferrer">{e(s["title"])}</a>'
                           f'<br>{e(s["note"])}</article>')
    for s in data["local"]:
        content.append(f'<h2>Local material · {e(s["kind"])}</h2><small>Unverified text · {e(s["digest"][:12])}</small>')
        for c in s.get("transcript",{}).get("selected",[]):
            content.append(f'<p>{e(c["start"])} · {e(c["text"])}</p>')
        if "transcript" not in s:
            for line in s["samples"]:
                content.append(f'<p>{line["line"]} · {e(line["excerpt"])}</p>')
    for p in data["plans"]:
        content.append(f'<h2>{e(p["recipe"])}</h2><p>{e(p["exercise"])}</p>')
        if "passed" in p:
            content.append(f'<b>Experiment passed — {p["passed"]}</b>')
    for w in data["warnings"]:
        content.append("<p>Source unavailable · "+e(w["source"])+" · "+e(w["error"])+"</p>")
    content.append("<h2>Practice queue</h2>")
    for lesson in data["training"]["lessons"]:
        content.append(f'<p><b>{e(lesson["skill"])}</b> · {e(lesson["status"])}<br>{e(lesson["goal"])}</p>')
    return f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
    <meta name="referrer" content="no-referrer"><title>AURA · {e(data['query'])}</title>
    <style>body{{background:#f8f5ed;color:#152639;font:16px/1.55 'Segoe UI',sans-serif;max-width:860px;padding:4vw;margin:auto;overflow-wrap:anywhere}}
    h1{{font-size:clamp(32px,5vw,62px);margin:.15em 0;letter-spacing:-.04em}}h2{{margin:34px 0 8px}}small{{color:#42616c}}
    th,td{{padding:10px 6px;border-bottom:1px solid #cbd2d1;text-align:left}}table{{border-collapse:collapse;width:100%}}th{{background:#162b41;color:white}}tr:last-child{{background:#d7efe4}}
    .grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(155px,1fr));gap:10px}}.card,article{{background:white;padding:14px;margin:5px 0}}
    i{{display:inline-block;width:25%;height:30px;margin-top:8px}}a{{color:#075b75;font-weight:650}}header{{border-top:5px solid #e86636;padding-top:15px}}</style>
    <header>AURA &nbsp; / &nbsp; RESEARCH LAB &nbsp; · &nbsp; {e(data["channel"].upper())}</header>
    <h1>{e(data["query"])}</h1><small>{e(data["at"][:10])} · Sources are leads. Only local trials have measured results.</small>
    {''.join(content)}</html>"""
