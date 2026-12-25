"""Pack locally rendered assembly frames in an offline inspection page."""
import base64
from io import BytesIO
import json
from pathlib import Path
from PIL import Image


def build(folder,target):
    frames=[]
    for n in range(39,83):
        with Image.open(folder/f"frame-{n:04}.png") as frame:
            buf=BytesIO()
            frame.convert("RGB").resize((540,960),Image.Resampling.LANCZOS).save(buf,"JPEG",quality=88)
            frames.append(base64.b64encode(buf.getvalue()).decode("ascii"))
    html=Path(__file__).with_name("pulse_view.html").read_text(encoding="utf8")
    with target.open("x",encoding="utf8") as page:
        page.write(html.replace("__FRAMES__",json.dumps(frames)))
