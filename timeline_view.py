"""Static offline inspection view. No scripts or external resources."""
from html import escape


def render(report):
    title = escape(report["file"])
    page = ["""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src 'self'; style-src 'unsafe-inline'">
<title>AURA · Scene review</title>
<style>
body{margin:auto;max-width:920px;padding:4vw;background:#11151d;color:#edf1f7;font:16px/1.5 system-ui}
small,b{color:#83dfcb;letter-spacing:.07em}h1{overflow-wrap:anywhere;font-size:clamp(22px,4vw,38px)}
article{border-top:1px solid #435065;display:grid;grid-template-columns:28% 1fr;gap:5%;padding:24px 0}
img{width:100%;max-height:240px;object-fit:contain;background:#080c12}
i{display:inline-block;width:20px;height:20px;vertical-align:middle;margin-right:6px;border-radius:4px}
span{display:inline-block;margin:4px 12px 4px 0;font-family:monospace}p{color:#bcc8d9}h2{font-size:20px;margin:.4em 0}
</style><body><small>AURA STUDIO &nbsp; / &nbsp; SCENE REVIEW</small>""",
            f"<h1>{title}</h1><p>{report['width']} × {report['height']} · "
            f"{report['analyzed_s']:.2f} seconds · {report['cuts']} candidate cuts · 8 samples/s</p>",
            "<p>Review cuts manually. Pixel change includes light and camera changes. "
            "Audio levels use a mono mix. Thumbnails cover the first 12 scenes.</p>"]
    for number, scene in enumerate(report["scenes"], 1):
        thumb = (f'<img alt="Scene {number}" src="{escape(scene["image"])}">'
                 if "image" in scene else "<div>Preview omitted</div>")
        colors = "".join(f'<span><i style="background:{c["rgb"]}"></i>{c["rgb"]} '
                         f'{c["fraction"]:.0%}</span>' for c in scene["colors"])
        sound = scene["audio"]
        audio = "No audio samples"
        if sound:
            audio = ("Digital silence" if sound["digital_silence"] else
                     f'RMS {sound["rms_dbfs"]} dBFS · Peak {sound["peak_dbfs"]} dBFS')
        change = scene["motion_proxy"]
        change = "Single sample" if change is None else f"Mean pixel change {change:.1%}"
        page.append(f'<article>{thumb}<div><b>SHOT {number:02}</b>'
                    f'<h2>{scene["start_s"]:.3f} – {scene["end_s"]:.3f} s</h2>'
                    f'{colors}<p>{change}<br>{audio}</p></div></article>')
    return "".join(page) + "</body></html>"
