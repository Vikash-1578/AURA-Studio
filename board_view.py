"""Self-contained, printable board. No network or active content."""
from html import escape as e
import re


def drawing(s):
    key = s["subject"]
    amount = re.search(r"₹\s*\d[\d,.]*",s["text"])
    label = e(amount[0].rstrip(".,")) if amount else ""
    shapes = {
        "moon": '<circle r="86" cx="190" cy="108" fill="#ffe7ae"/><circle r="81" cx="222" cy="90" fill="#11263a"/><path d="M25 173Q180 220 355 57" stroke="#ef7950" stroke-dasharray="4 6"/><circle cx="308" cy="93" r="6" fill="#ef7950"/>',
        "light": '<circle cx="-12" cy="110" r="72" fill="#ef7950"/><circle cx="267" cy="110" r="70" fill="#243e52"/><path d="M267 40A70 70 0 0 0 267 180Z" fill="#ffe7ae"/>'+''.join(f'<path d="M75 {y}h106l-10 -5m10 5l-10 5" stroke="#ef7950" stroke-width="3"/>' for y in [74,110,146]),
        "orbit": '<ellipse cx="190" cy="108" rx="137" ry="70" stroke="#ef7950" stroke-dasharray="5 4"/><circle cx="190" cy="108" r="34" fill="#70bac1"/><path d="M161 99l18 -18 24 22 -12 10 -4 21Z" fill="#f7e5b3"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="15" fill="#ffe7ae"/>' for x,y in [(53,108),(190,38),(327,108),(190,178)]),
        "sale": '<path d="M109 35H271V190L250 180 230 190 210 180 190 190 170 180 150 190 130 180 109 190Z" fill="#fff8e6"/><path d="M130 59H250M130 74H214M130 151H250" stroke="#13234a" stroke-width="5"/>',
        "cost": '<path d="M75 74L154 33 234 74 154 116Z" fill="#ffc460"/><path d="M75 74L154 116V196L75 152Z" fill="#ff7648"/><path d="M154 116L234 74V152L154 196Z" fill="#fa5838"/><path d="M114 54L194 95V130" stroke="white" stroke-width="10"/><rect x="217" y="86" width="117" height="54" rx="4" fill="#fff8e6"/>',
        "shipping": '<path d="M46 142Q65 3 174 102T333 64" stroke="#ff774b" stroke-width="6" stroke-dasharray="8 7"/><circle cx="46" cy="142" r="12" fill="#ffc460"/><circle cx="332" cy="64" r="12" fill="#fff"/><rect x="132" y="78" width="116" height="60" rx="7" fill="#fff8e6"/>',
        "balance": '<circle cx="190" cy="108" r="85" fill="#ff7648"/><circle cx="190" cy="108" r="66" fill="#ffc460"/><circle cx="190" cy="108" r="58" stroke="#212445" stroke-dasharray="3 4"/>'
    }
    default = '<rect x="84" y="32" width="212" height="152" stroke="#ffd99c" stroke-dasharray="8 6"/><path d="M190 8V208M10 108H370" stroke="#84acba" opacity=".6"/><circle cx="190" cy="108" r="46" fill="#ffc460"/>'
    bg = "".join(f'<circle cx="{i*73%380}" cy="{i**3%214}" r="{.6+i%3*.4}" fill="#f5d6a5" opacity=".58"/>' for i in range(40)) if key in ("light","moon","orbit") else ""
    x = 276 if key=="cost" else 190
    return f'<svg aria-label="{e(s["title"])}" viewBox="0 0 380 216" fill="none">{bg}{shapes.get(key,default)}<text x="{x}" y="124" fill="#142044" font-size="{42 if len(label)<6 else 22}" text-anchor="middle" font-weight="800">{label}</text></svg>'


def page(b):
    profile = b["profile"]
    doc = b["channel"]=="veriova"
    cards = []
    for s in b["shots"]:
        details = "".join(f"<dt>{k}</dt><dd>{e(v)}</dd>" for k,v in [
            ("Frame",s["view"]+" · "+s["camera"]),("Build",s["medium"]+" · "+s["asset"]),
            ("Light",s["lighting"]),("Cut / FX",s["transition"]+" · "+s["sound"])])
        cards.append(f"""<article><header><b>{s['id']} / {s['role'].upper()}</b><span>{s['start_frame']/30:.2f} – {s['end_frame']/30:.2f} s</span></header>
        {drawing(s)}<section><h2>{e(s['title'])}</h2><p class="line" dir="auto">{e(s['text'])}</p>
        <p>{e(s['action'])}</p><dl>{details}</dl></section></article>""")
    flags = "".join("<li>"+e(v)+"</li>" for v in dict.fromkeys(f for s in b["shots"] for f in s["review"]))
    tasks = "".join(f"<li><b>{e(t['owner'])}</b> · {e(t['action'])}</li>" for t in b["production"])
    return f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
    <title>{e(profile['name'])} / Shot plan</title><style>
    *{{box-sizing:border-box}}body{{margin:0 auto;padding:4vw;max-width:1500px;background:#f5f2e9;color:#15263a;font:15px/1.45 'Segoe UI',sans-serif;overflow-wrap:anywhere}}
    header{{display:flex;justify-content:space-between;gap:8px;align-items:center;font:600 12px/1.4 Consolas,monospace;letter-spacing:.5px}}
    h1{{font-size:clamp(34px,5vw,74px);letter-spacing:-.05em;margin:18px 0 0;line-height:1.1}}h2{{font-size:23px;letter-spacing:-.04em;margin:0}}
    main{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,270px),1fr));gap:16px;margin:28px 0}}
    article{{background:white;border-top:4px solid {'#d95734' if doc else '#233fe8'};break-inside:avoid}}
    article header{{padding:14px}}svg{{display:block;background:{'#11263a' if doc else '#172252'};width:100%}}
    section{{padding:18px}}.line{{font:600 18px/1.6 'Nirmala UI',sans-serif}}dl{{border-top:1px solid #ccc;display:grid;grid-template-columns:64px 1fr;font-size:13px;gap:9px;margin:0;padding-top:14px}}dd{{margin:0}}dt{{color:#586476}}
    footer{{border-top:1px solid #536477;padding-top:20px}}li{{margin-bottom:5px}}@media print{{body{{padding:0;print-color-adjust:exact}}main{{grid-template-columns:repeat(2,1fr)}}}}
    </style><header><b>AURA / DIRECTOR</b><span>SHOT PLAN · {len(cards):02} SHOTS · {b['frames']/30:.2f} s · {b['timing'].upper()}</span></header>
    <h1>{e(profile['name'])}</h1><p>{e(profile['direction'])}</p>
    <main>{''.join(cards)}</main><footer><h2>Review before production</h2><ul>{flags}</ul>
    <h2>Production order</h2><ol>{tasks}</ol></footer></html>"""
