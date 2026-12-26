"""Portable offline results, with stills on either side of newly found cuts."""
from html import escape as esc
from base64 import b64encode
import video_analysis as va


def preview(root,name,t):
    path=va.source(root,name)
    raw=va.run(["ffmpeg","-v","error","-nostdin","-protocol_whitelist","file","-ss",str(max(0,t)),
                "-i",str(path),"-frames:v","1","-vf","scale=240:320:force_original_aspect_ratio=decrease",
                "-f","image2pipe","-vcodec","mjpeg","-"])
    if not raw:
        return ""
    return '<img alt="Frame at %.3f seconds" src="data:image/jpeg;base64,%s">'%(t,b64encode(raw).decode())


def page(result,ident,root=None):
    clips=result["clips"]
    total=sum(len(c["expected"]) for c in clips)
    before=sum(c["before"]["matches"] for c in clips)
    after=sum(c["after"]["matches"] for c in clips)
    extra=sum(len(c["after"]["extra"]) for c in clips)
    rows=[]
    gallery=[]
    for i,c in enumerate(clips):
        name=esc(c["video"])
        n=len(c["expected"])
        old=c["before"]
        new=c["after"]
        group="Training" if i==0 else "Validation"
        rows.append(f'<tr><td>{name}<small>{group}</small></td><td>{old["matches"]}/{n}</td>'
                    f'<td>{new["matches"]}/{n}</td><td>{len(new["extra"])}</td></tr>')
        if root:
            for target,hit in new["pairs"]:
                if target in old["missed"] and len(gallery)<4:
                    pics=preview(root,c["video"],hit-.125)+preview(root,c["video"],hit+.125)
                    gallery.append(f'<article><b>{name}</b><p>Expected {target:.3f}s · Found {hit:.3f}s</p><div>{pics}</div></article>')
    params=result["params"]
    tests="".join(f'<tr><td>{t["params"]["floor"]}</td><td>{t["params"]["ratio"]}×</td>'
                  f'<td>{t["score"]["matches"]}</td><td>{len(t["score"]["extra"])}</td></tr>' for t in result["trials"])
    verdict="Validation passed" if result["approved"] else "Hold for review"
    return f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
    <title>AURA · Scene detection</title><style>
    *{{box-sizing:border-box}}body{{font:16px/1.5 'Segoe UI',sans-serif;color:#122a37;background:#f4f2ea;margin:4vw auto;padding:0 4vw;max-width:1040px}}
    header{{background:#102834;color:#fff9e8;padding:30px;border-radius:14px}}h1{{font-size:clamp(30px,6vw,58px);line-height:1.1;margin:24px 0 12px;letter-spacing:-.04em}}
    strong{{color:#c8ee92}}h2{{margin-top:32px}}table{{border-collapse:collapse;width:100%;table-layout:fixed}}td,th{{text-align:left;padding:12px 5px;border-bottom:1px solid #c4cbca;overflow-wrap:anywhere}}td:first-child,th:first-child{{width:40%}}
    small{{display:block;color:#47636d}}section{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:16px}}
    article{{background:white;border-radius:12px;padding:16px;overflow-wrap:anywhere}}article div{{display:flex;gap:6px}}img{{width:49%;object-fit:contain}}summary{{cursor:pointer;font-weight:bold}}details,footer{{margin-top:24px}}
    </style><header>AURA &nbsp; / &nbsp; EXPERIMENT LAB &nbsp; · &nbsp; {verdict}
    <h1>{before} → <strong>{after} of {total}</strong> cuts found</h1>{extra} extra detections · {len(clips)-1} validation clips · ±375 ms tolerance</header>
    <h2>Scene detection</h2><p>Baseline uses a merged threshold of 0.18. The candidate also checks peaks above {params['floor']} at least {params['ratio']}× the surrounding motion level. Only the first clip determined these settings.</p>
    <table><tr><th>Clip</th><th>Before</th><th>After</th><th>Extra</th></tr>{''.join(rows)}</table>
    <h2>Recovered boundaries</h2><section>{''.join(gallery) or "No new boundaries."}</section>
    <details><summary>Inspect all {len(result["trials"])} training runs</summary><table><tr><th>Minimum change</th><th>Ratio</th><th>Found</th><th>Extra</th></tr>{tests}</table></details>
    <footer>Results apply to these clips only. Sampling at 8 fps cannot give frame-accurate edit points. Existing defaults remain unchanged.<small>{ident}</small></footer></html>"""
