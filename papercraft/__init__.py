"""Paper collage films from a brief: forty-two paper sets, real photographs, no Blender.

    python aura.py papercraft setup
    python aura.py papercraft styles
    python aura.py papercraft check papercraft/examples/cooper.json --media inbox/cooper
    python aura.py papercraft render papercraft/examples/cooper.json renders/paper.mp4 \
        --media inbox/cooper --voice inbox/cooper/voice.wav
    python aura.py papercraft still papercraft/examples/cooper.json renders/sheet.jpg --media inbox/cooper

Pictures become paper in stock.py, sets move in styles.js on one paused GSAP timeline, and
transitions.py joins them. Nothing is generated: a missing photograph stops the render.
"""
from hashlib import sha256
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

from papercraft import fonts, transitions

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CACHE = ROOT/".aura-local/papercraft"
SIZE, FPS = (1080, 1920), 30
STYLES = {
    "torn": "Torn prints piled on coloured card",
    "newsprint": "A printed clipping marked with a red pen",
    "magazine": "A magazine whose cover turns to the story",
    "scrapbook": "Photo corners, tape, handwriting and a rubber stamp",
    "popup": "A pop-up book that folds open and shut",
    "ransom": "Letters cut from print and glued down one by one",
    "polaroid": "Instant photos thrown on a table and developing",
    "mapjoin": "A torn map put back together with a route",
    "shadow": "Shadow puppets behind a lit paper screen",
    "tracing": "Tracing paper that draws what is missing, then lifts",
    "evidence": "Pinned prints and red thread with a walking camera",
    "calendar": "A tear-off pad counting through years or days",
    "crumple": "A crushed print opening on the desk",
    "tunnel": "A flight through layers of cut card",
    "riso": "A two-ink poster sliding into register",
    "stage": "A toy theatre of coloured paper with cut-outs on sticks",
    "wall": "Street posters, the top one torn off in strips",
    "flipbook": "A flip book that moves the subject page by page",
    "bars": "A bar chart of cut paper with counting figures",
    "wheel": "A paper wheel turning pictures past a window",
    "diorama": "A cardboard box theatre with depth",
    "fold": "A sheet folded in three that opens to the picture",
    "comic": "A comic page built panel by panel",
    "mosaic": "Sticky notes that make one picture",
    "recipe": "An index card with numbered steps",
    "journal": "A travel journal with ticket, stamp and postmark",
    "envelope": "An envelope that opens and lets pictures out",
    "postcard": "A postcard that turns to its written side",
    "scroll": "A scroll rolling open down the frame",
    "stickers": "Stickers leaving their sheet and landing",
    "quill": "Paper strips rolling into coils around the subject",
    "kirigami": "One cut sheet whose blocks stand up as it opens",
    "marble": "Colours swirling on water behind a lifted print",
    "weave": "Two photographs woven from strips",
    "bunting": "Cut-paper banners swinging on a string",
    "cutaway": "Coloured sheets cut away until the photo shows",
    "star": "A folded paper star that opens around a picture",
    "emboss": "A picture pressed into blank paper by a plate",
    "origami": "A photograph folded into a paper plane that flies off",
    "dolls": "A chain of paper people, some cut away",
    "lantern": "Photographs turning on a lit paper lantern",
    "punch": "Hole-punch dots that settle into the picture",
}
# Which picture names a style reads, so a brief is checked before anything is drawn.
NEEDS = {"torn": ("back",), "newsprint": ("photo", "print"), "magazine": ("photo", "cover", "inside"),
         "scrapbook": ("items",), "popup": ("page", "items"), "ransom": ("photo", "notes"),
         "polaroid": ("photo", "items"), "mapjoin": ("map",), "shadow": ("items",),
         "tracing": ("photo", "items"), "evidence": ("photo", "items"), "calendar": ("photo", "from", "to"),
         "crumple": ("photo", "print"), "tunnel": ("photo", "sheets"), "riso": ("plates",),
         "stage": ("card", "items"), "wall": ("photo", "cover", "print"), "flipbook": ("photo", "print", "thing"),
         "bars": ("card", "bars"), "wheel": ("card", "items"), "diorama": ("photo", "items"), "fold": ("photo", "print"),
         "comic": ("items",), "mosaic": ("card", "print"), "recipe": ("photo", "title", "steps"), "journal": ("items",),
         "envelope": ("photo", "items"), "postcard": ("photo", "print"), "scroll": ("photo", "print"),
         "stickers": ("photo", "items"), "quill": ("card", "print"), "kirigami": ("print",), "marble": ("print",),
         "weave": ("print", "second"), "bunting": ("card", "items"), "cutaway": ("print",), "star": ("photo", "print"),
         "emboss": ("print",), "origami": ("photo", "print"), "dolls": ("photo",), "lantern": ("photo", "items"), "punch": ("card", "print")}
SINGLE = ("card", "photo", "print", "cover", "inside", "ground", "page", "floor", "binding", "map", "sheet", "mask", "second", "thing", "base", "height", "night", "old", "inside", "note", "face", "person", "under")
LISTS = ("back", "sheets", "plates", "levels")
MAKES = ("photo", "torn", "cutout", "halftone", "trace", "silhouette", "ridge", "pieces",
         "crumple", "window", "card", "strip", "emboss", "height", "subject")
LABELS = {"_paper": (240, 232, 214), "_red": (190, 44, 38), "_amber": (232, 163, 61), "_black": (34, 31, 29)}


def look(brief):
    """What a brief is drawn with. Another look brings its own sets, page, cuts and finish."""
    name = brief.get("look", "paper")
    if name == "paper":
        return dict(styles=STYLES, needs=NEEDS, page=HERE/"page.html", cuts={}, grain=3, shade=.26, flicker=0, cues=None)
    if name == "casefile":
        import casefile
        return casefile.LOOK
    if name == "map":
        import mapfilm
        return mapfilm.LOOK
    if name == "toon":
        import toon
        return toon.LOOK
    if str(name).startswith("money-"):
        import money
        return money.look(name)
    if str(name).startswith("tech-"):
        import tech
        return tech.look(name)
    raise ValueError("Unknown look: "+str(name))


def names(scene):
    """Every picture a scene refers to."""
    found = [scene[k] for k in SINGLE if scene.get(k)]
    for key in LISTS:
        found += [n for n in scene.get(key) or [] if isinstance(n, str)]
    found += [m[k] for m in scene.get("items") or [] if isinstance(m, dict) for k in ("photo", "back") if m.get(k)]
    # A chart row may carry a picture after its name and value.
    found += [m[2] for m in scene.get("data") or [] if len(m) > 2 and isinstance(m[2], str) and not isinstance(m[1], str)]
    found += [m["photo"] for m in scene.get("bars") or [] if m.get("photo")]
    found += [scene["stamp"]["photo"]] if (scene.get("stamp") or {}).get("photo") else []
    sweep = (scene.get("cut") or {}).get("thing")
    return found+([sweep] if sweep else [])


def validate(brief):
    """Return the brief or raise with every problem listed."""
    wrong = []
    if not isinstance(brief, dict) or not isinstance(brief.get("scenes"), list) or not brief["scenes"]:
        raise ValueError("A paper brief needs a list of scenes")
    using = look(brief)
    wrong += fonts.problems(brief)
    cuts = tuple(transitions.NAMES)+tuple(using["cuts"])
    pictures = brief.get("pictures") or {}
    for name, spec in pictures.items():
        if not re.fullmatch(r"[a-z][a-z0-9_]{0,40}", name):
            wrong.append(f"picture name {name!r}: use lower-case letters, digits and underscores")
        if spec.get("make") not in MAKES:
            wrong.append(f"picture {name}: make must be one of {', '.join(MAKES)}")
        for key in ("file", "cut"):
            if spec.get(key) and not re.fullmatch(r"[\w.-]+", spec[key]):
                wrong.append(f"picture {name}: {key} must be a plain filename")
        if spec.get("make") not in ("card", "strip", "window") and not (spec.get("file") or spec.get("colour")):
            wrong.append(f"picture {name}: name a photograph in file")
        # A cut-out, print or trace of a photograph cannot ship without saying whose it is.
        if spec.get("file") and spec["file"] not in (brief.get("credits") or {}):
            wrong.append(f"picture {name}: add {spec['file']} to credits with its source and licence")
    before = 0
    for i, scene in enumerate(brief["scenes"]):
        where = f"scene {i+1}"
        style = scene.get("style")
        if style not in using["styles"]:
            wrong.append(f"{where}: unknown style {style!r}")
            continue
        try:
            start, end = float(scene["start"]), float(scene["end"])
        except (KeyError, TypeError, ValueError):
            wrong.append(f"{where}: give start and end in seconds")
            continue
        if not math.isfinite(start+end) or abs(start-before) > .001 or end-start < .8:
            wrong.append(f"{where}: must start at {before:g} and last at least 0.8 s")
        before = end
        wrong += [f"{where}: {style} needs {k}" for k in using["needs"][style] if scene.get(k) in (None, [], "")]
        wrong += [f"{where}: no picture called {n}" for n in names(scene) if n not in pictures]
        for key in ("items", "words", "notes", "marks", "pins", "routes", "strings", "type", "steps", "bars")+using.get("timed", ()):
            # Layers of a pop-up and frames of a contact strip carry no time of their own.
            if key == "items" and (style in ("popup", "contact", "lantern") or style in using.get("untimed", ())):
                continue
            for entry in scene.get(key) or []:
                t = entry.get("t")
                if not isinstance(t, (int, float)) or not start-.3 <= t <= end:
                    wrong.append(f"{where}: every {key} entry needs a time t inside the scene")
        if style == "magazine" and scene.get("turn") is not None and not start <= scene["turn"] <= end:
            wrong.append(f"{where}: turn the cover inside the scene")
        kind = (scene.get("cut") or {}).get("type", "cut")
        if kind not in cuts:
            wrong.append(f"{where}: cut type must be one of {', '.join(cuts)}")
        if kind == "sweep" and not scene["cut"].get("thing"):
            wrong.append(f"{where}: a sweep needs the cut-out that crosses the lens")
    if not wrong and using.get("check"):
        wrong += using["check"](brief)
    if wrong:
        raise ValueError("\n".join(dict.fromkeys(wrong)))
    return brief


def _load(folder, name):
    import cv2
    path = (Path(folder)/name)
    if path.resolve().parent != Path(folder).resolve() or not path.is_file():
        raise ValueError("Missing photograph: "+name)
    data = cv2.imread(str(path), cv2.IMREAD_UNCHANGED)
    if data is None:
        raise ValueError("Not a readable image: "+name)
    if data.ndim == 2:
        data = cv2.cvtColor(data, cv2.COLOR_GRAY2BGR)
    return cv2.cvtColor(data, cv2.COLOR_BGRA2RGBA if data.shape[2] == 4 else cv2.COLOR_BGR2RGB)


def _subject(folder, spec):
    """RGBA of the subject: a ready mask, or one cut by rembg when it is installed."""
    import numpy as np
    if spec.get("cut"):
        data = _load(folder, spec["cut"])
        if data.shape[2] != 4:
            raise ValueError(spec["cut"]+" has no transparency")
        return data
    data = _load(folder, spec["file"])
    if data.shape[2] == 4:
        return data
    try:
        from rembg import new_session, remove
    except ImportError:
        raise ValueError("Give "+spec["file"]+" a transparent PNG in cut, or install rembg") from None
    from PIL import Image
    return np.array(remove(Image.fromarray(data), session=new_session("isnet-general-use")))


def _crop(data, box):
    if not box:
        return data
    h, w = data.shape[:2]
    x0, y0, x1, y1 = box
    return data[int(y0*h):int(y1*h), int(x0*w):int(x1*w)]


def _make(folder, spec):
    """One picture spec to a list of (image, meta)."""
    import cv2
    import numpy as np
    from papercraft import stock
    make, seed = spec["make"], int(spec.get("seed", 1))
    size = spec.get("size") or [1000, 1300]
    if make == "card":
        return [(stock.card(spec["colour"], *(spec.get("size") or SIZE), seed), {})]
    if make == "strip":
        return [(stock.strip(spec["colour"], *(spec.get("size") or (980, 250)), seed), {})]
    if make == "window":
        return [(stock.window(spec["colour"], spec.get("hole", .36), seed), {})]
    if make == "subject":
        # The subject alone, without the paper margin a collage leaves.
        rgba = _crop(_subject(folder, spec), spec.get("crop"))
        ys, xs = np.where(rgba[..., 3] > 60)
        rgba = rgba[ys.min():ys.max()+1, xs.min():xs.max()+1]
        w = int(spec.get("width", 900))
        rgba = cv2.resize(rgba, (w, max(1, round(rgba.shape[0]*w/rgba.shape[1]))), interpolation=cv2.INTER_AREA if w < rgba.shape[1] else cv2.INTER_CUBIC)
        rgb = stock.tone(np.ascontiguousarray(rgba[..., :3]), spec.get("tone", "colour"), spec.get("contrast", 1.1), spec.get("gain", 1))
        return [(np.dstack([rgb, np.clip((rgba[..., 3].astype(np.float32)-20)*1.25, 0, 255).astype(np.uint8)]), {})]
    if make in ("cutout", "silhouette") or (make in ("halftone", "trace", "emboss") and spec.get("subject")):
        rgba = _crop(_subject(folder, spec), spec.get("crop"))
        if make == "cutout":
            return [(stock.cutout(rgba, int(spec.get("width", 900)), int(spec.get("border", 22)),
                                  spec.get("tone", "mono"), spec.get("contrast", 1.18), spec.get("whole", False), seed), {})]
        ys, xs = np.where(rgba[..., 3] > 140)
        rgba = rgba[ys.min():ys.max()+1, xs.min():xs.max()+1]
        w = int(spec.get("width", 900))
        rgba = cv2.resize(rgba, (w, max(1, round(rgba.shape[0]*w/rgba.shape[1]))), interpolation=cv2.INTER_CUBIC)
        if make == "silhouette":
            return [(stock.silhouette(np.clip((rgba[..., 3].astype(np.float32)-70)*1.8, 0, 255)), {})]
        if make == "halftone":
            out = stock.screen(rgba[..., :3], spec.get("cell", 9), spec.get("angle", 45), spec.get("ink", (24, 22, 20)))
            out[..., 3] = (out[..., 3].astype(np.float32)*(rgba[..., 3]/255)).astype(np.uint8)
            return [(out, {})]
        if make == "emboss":
            rgba = cv2.copyMakeBorder(rgba, 40, 40, 40, 40, cv2.BORDER_CONSTANT)
            return [(stock.emboss(rgba[..., :3], rgba[..., 3], spec.get("depth", 1)), {})]
        return [(stock.trace(rgba[..., :3], rgba[..., 3], spec.get("ink", (38, 44, 58))), {})]
    if spec.get("file"):
        rgb = _crop(_load(folder, spec["file"])[..., :3], spec.get("crop"))
        if spec.get("size"):
            rgb = stock.cover(rgb, *size, spec.get("cx", .5), spec.get("cy", .5), spec.get("zoom", 1))
        elif spec.get("stretch"):
            # A map drawn in degrees has to be squeezed to its true shape at this latitude.
            rgb = cv2.resize(rgb, tuple(spec["stretch"]), interpolation=cv2.INTER_AREA)
        elif spec.get("width"):
            w = int(spec["width"])
            rgb = cv2.resize(rgb, (w, round(rgb.shape[0]*w/rgb.shape[1])), interpolation=cv2.INTER_AREA if w < rgb.shape[1] else cv2.INTER_CUBIC)
        rgb = np.ascontiguousarray(rgb)
    else:
        rgb = np.full((size[1], size[0], 3), spec["colour"], np.uint8)
    if make == "halftone":
        return [(stock.screen(rgb, spec.get("cell", 9), spec.get("angle", 45), spec.get("ink", (24, 22, 20))), {})]
    if make == "trace":
        return [(stock.trace(rgb, None, spec.get("ink", (38, 44, 58))), {})]
    if make == "emboss":
        return [(stock.emboss(rgb, None, spec.get("depth", 1)), {})]
    if make == "height":
        # Eight bits would leave steps in the ground, so the smoothed height goes into two channels.
        h = cv2.GaussianBlur(rgb[..., 0].astype(np.float32), (0, 0), spec.get("smooth", 1.2))/255*65535
        h = h.astype(np.uint16)
        return [(np.dstack([h >> 8, h & 255, h*0, h*0+255]).astype(np.uint8), {})]
    if make == "ridge":
        return [(stock.ridge(rgb, spec.get("level", 95)), {})]
    art = stock.tone(rgb, spec.get("tone", "mono"), spec.get("contrast", 1.2), spec.get("gain", 1)) if spec.get("file") else rgb
    if make == "torn":
        return [(stock.torn(art, int(spec.get("border", 22)), seed, not spec.get("file")), {})]
    if make == "pieces":
        return [(tile, dict(x=x, y=y, whole=list(art.shape[1::-1]))) for tile, x, y in
                stock.pieces(art, int(spec.get("count", 6)), int(spec.get("border", 12)), seed)]
    if make == "crumple":
        return [(f, {}) for f in stock.crumple(art, int(spec.get("stages", 8)), seed)]
    return [(art, {})]


def _builtin():
    specs = {k: dict(make="strip", colour=list(v), seed=i+3) for i, (k, v) in enumerate(LABELS.items())}
    specs["_grain"] = dict(make="card", colour=[250, 248, 243], size=[1080, 1920], seed=21)
    specs["_news"] = dict(make="torn", colour=[232, 222, 198], size=[980, 1480], border=14, seed=11)
    specs["_vellum"] = dict(make="torn", colour=[240, 236, 220], size=[990, 1500], border=8, seed=12)
    specs["_screen"] = dict(make="card", colour=[238, 230, 212], seed=13)
    return specs


def prepare(brief, media, cache=CACHE):
    """Draw every picture once. Cached by the photograph's bytes, the spec and this code."""
    import cv2
    code = sha256((HERE/"stock.py").read_bytes()+(HERE/"__init__.py").read_bytes()).hexdigest()
    cache.mkdir(parents=True, exist_ok=True)
    used = {n for s in brief["scenes"] for n in names(s)}
    specs = {k: v for k, v in (brief.get("pictures") or {}).items() if k in used} | _builtin()
    result = {}
    for name, spec in specs.items():
        digest = sha256((code+json.dumps(spec, sort_keys=True)).encode())
        for key in ("file", "cut"):
            if spec.get(key):
                path = Path(media or ".")/spec[key]
                if not path.is_file():
                    raise ValueError("Missing photograph: "+spec[key])
                digest.update(path.read_bytes())
        folder = cache/digest.hexdigest()[:24]
        index = folder/"index.json"
        if not index.is_file():
            made = _make(media, spec)
            with tempfile.TemporaryDirectory(dir=cache) as tmp:
                rows = []
                for i, (image, meta) in enumerate(made):
                    solid = image.shape[2] == 3
                    file = f"{i}.jpg" if solid else f"{i}.png"
                    bgr = cv2.cvtColor(image, cv2.COLOR_RGB2BGR if solid else cv2.COLOR_RGBA2BGRA)
                    cv2.imwrite(str(Path(tmp)/file), bgr, [cv2.IMWRITE_JPEG_QUALITY, 93] if solid else [cv2.IMWRITE_PNG_COMPRESSION, 2])
                    rows.append(dict(file=file, w=image.shape[1], h=image.shape[0], **meta))
                (Path(tmp)/"index.json").write_text(json.dumps(rows))
                shutil.copytree(tmp, folder, dirs_exist_ok=True)
        rows = json.loads(index.read_text())
        url = lambda row: (folder/row["file"]).resolve().as_uri()
        whole = rows[0].get("whole") or [rows[0]["w"], rows[0]["h"]]
        result[name] = dict(url=url(rows[0]), w=whole[0], h=whole[1], **{k: spec[k] for k in ("bounds", "low", "high") if k in spec})
        if spec["make"] == "pieces":
            result[name].update(pieces=[dict(url=url(r), x=r["x"], y=r["y"], w=r["w"], h=r["h"]) for r in rows])
        if spec["make"] == "crumple":
            result[name]["urls"] = [url(r) for r in rows]
        result[name]["path"] = str(folder/rows[0]["file"])
    return result


def setup():
    npm = shutil.which("npm.cmd") or shutil.which("npm")
    if not npm:
        raise ValueError("Install Node.js 20 or newer first")
    subprocess.run([npm, "ci", "--ignore-scripts", "--no-fund", "--no-audit"], cwd=HERE, check=True, timeout=300)
    return "Fonts and GSAP are ready"


def _shoot(job):
    """Film a list of (scene, step) pairs in one headless page."""
    from playwright.sync_api import sync_playwright
    pairs, folder, brief, art, step = job
    with sync_playwright() as play:
        options = dict(args=["--allow-file-access-from-files"])
        if os.environ.get("AURA_CHROME"):
            options["executable_path"] = os.environ["AURA_CHROME"]
        browser = play.chromium.launch(**options)
        page = browser.new_page(viewport=dict(width=SIZE[0], height=SIZE[1]))
        faults = []
        page.on("pageerror", lambda e: faults.append(str(e)))
        page.goto(look(brief)["page"].as_uri())
        page.evaluate("([b, a]) => boot(b, a)", [brief, art])
        for n, f in pairs:
            page.evaluate(f"seek({n}, {(f+.01)/step})")
            page.screenshot(path=f"{folder}/{n:02d}_{f:05d}.jpg", type="jpeg", quality=94)
        browser.close()
    if faults:
        raise ValueError("The page failed: "+faults[0][:300])


def _film(pairs, folder, brief, art, step, workers):
    if not (HERE/"node_modules/gsap").is_dir():
        raise ValueError("Run python aura.py papercraft setup first")
    art = {k: {a: b for a, b in v.items() if a != "path"} for k, v in art.items()}
    few = look(brief).get("chunk")
    if few:
        # Big pictures: a page holds only a few scenes, so a long film never fills the memory.
        jobs = []
        for group in sorted({n//few for n, _ in pairs}):
            part = [p for p in pairs if p[0]//few == group]
            here = sorted({n for n, _ in part})
            wanted = {n for i in here for n in names(brief["scenes"][i])}
            jobs.append((part, folder, brief | dict(only=here), {k: v for k, v in art.items() if k in wanted or k[0] == "_"}, step))
    else:
        jobs = [(pairs[i::workers], folder, brief, art, step) for i in range(workers) if pairs[i::workers]]
    if len(jobs) == 1 or workers == 1:
        for job in jobs:
            _shoot(job)
        return
    from concurrent.futures import ProcessPoolExecutor
    from multiprocessing import get_context
    with ProcessPoolExecutor(min(workers, len(jobs)), get_context("spawn")) as pool:
        list(pool.map(_shoot, jobs))


def timeline(brief):
    scenes = brief["scenes"]
    cuts = [0]+[float(s.get("cut", {}).get("over", .4)) if s.get("cut", {}).get("type", "cut") != "cut" else 0 for s in scenes[1:]]
    return scenes, cuts


def at(brief, t):
    """Which scene shows at t, and the cut in progress: (scene, incoming or None, progress)."""
    scenes, cuts = timeline(brief)
    for i in range(1, len(scenes)):
        half = cuts[i]/2
        if half and scenes[i]["start"]-half <= t < scenes[i]["start"]+half:
            return i-1, i, (t-scenes[i]["start"]+half)/cuts[i]
    now = max(i for i, s in enumerate(scenes) if t >= s["start"]-1e-6)
    return now, None, 0


def render(brief, output, media=None, audio=None, workers=2, voice=None):
    import cv2
    import numpy as np
    brief = validate(json.loads(json.dumps(brief)))
    output = Path(output)
    if output.exists():
        raise ValueError("Choose a new output filename")
    step = int(brief.get("step", 15))
    if FPS % step:
        raise ValueError("step must divide 30")
    scenes, cuts = timeline(brief)
    using = look(brief)
    brief["duration"] = total = float(scenes[-1]["end"])
    brief["faces"] = fonts.faces(brief, media)
    art = prepare(brief, media)
    count = round(total*FPS)
    plan = [at(brief, f/FPS) for f in range(count)]
    held = lambda f: int(f/FPS*step+1e-6)
    pairs = sorted({(n, held(f)) for f, (a, b, _) in enumerate(plan) for n in (a, b) if n is not None})
    cutter = transitions.Cutter(*SIZE)
    rng = np.random.default_rng(5)
    grain = [cv2.resize(rng.normal(0, using["grain"], (SIZE[1]//2, SIZE[0]//2)).astype(np.float32), SIZE)[..., None] for _ in range(6)]
    x, y = np.meshgrid(np.linspace(-1, 1, SIZE[0], dtype=np.float32), np.linspace(-1, 1, SIZE[1], dtype=np.float32))
    shade = (1-using["shade"]*np.clip((x*.72)**2+(y*.76)**2-.42, 0, 1))[..., None]
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as folder:
        if not audio:
            from papercraft import sound
            audio = sound.mix(brief, Path(folder)/"mix.wav", voice, using["cues"])
        _film(pairs, folder, brief, art, step, workers)
        command = ["ffmpeg", "-n", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS), "-i", "-"]
        command += ["-i", str(audio), "-c:a", "aac", "-b:a", "256k", "-shortest"] if audio else []
        command += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(output)]
        encoder = subprocess.Popen(command, stdin=subprocess.PIPE)
        things, last = {}, {}
        def shot(n, f):
            key = (n, held(f))
            if key not in last:
                if len(last) > 6:
                    last.clear()
                last[key] = cv2.imread(f"{folder}/{key[0]:02d}_{key[1]:05d}.jpg")
            return last[key]
        for f, (now, coming, p) in enumerate(plan):
            frame = shot(now, f)
            if coming is not None:
                cut, after = scenes[coming]["cut"], shot(coming, f)
                kind = cut["type"]
                if kind in using["cuts"]:
                    frame = using["cuts"][kind](frame, after, p)
                elif kind == "rip":
                    frame = cutter.rip(frame, after, p, cut.get("angle", -34), coming)
                elif kind == "peel":
                    frame = cutter.peel(frame, after, p, cut.get("angle", 58), tuple(reversed(cut.get("back", (74, 99, 124)))))
                elif kind == "drop":
                    frame = cutter.drop(frame, after, p, coming)
                else:
                    name = cut["thing"]
                    things.setdefault(name, cv2.imread(art[name]["path"], cv2.IMREAD_UNCHANGED))
                    frame = cutter.sweep(frame, after, p, things[name])
            lamp = 1+using["flicker"]*math.sin(f*2.3)*math.sin(f*.71)
            frame = (frame*shade*lamp+grain[(f//2) % 6]).clip(0, 255).astype(np.uint8)
            encoder.stdin.write(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB).tobytes())
        encoder.stdin.close()
        if encoder.wait():
            raise ValueError("FFmpeg could not write the film")
    return dict(file=str(output), seconds=total, frames=count, styles=[s["style"] for s in scenes],
                credits=credits(brief))


def sheet(brief, output, media=None, workers=2, times=None):
    """A contact sheet, so a set is judged before the whole film is rendered."""
    import cv2
    import numpy as np
    brief = validate(json.loads(json.dumps(brief)))
    scenes, _ = timeline(brief)
    brief["duration"] = float(scenes[-1]["end"])
    brief["faces"] = fonts.faces(brief, media)
    art = prepare(brief, media)
    step = 30
    pairs = times or [(i, round((s["start"]+(s["end"]-s["start"])*k)*step)) for i, s in enumerate(scenes) for k in (.42, .9)]
    with tempfile.TemporaryDirectory() as folder:
        _film(pairs, folder, brief | dict(step=step), art, step, workers)
        small = [cv2.resize(cv2.imread(f"{folder}/{n:02d}_{f:05d}.jpg"), (270, 480), interpolation=cv2.INTER_AREA) for n, f in pairs]
    wide = min(10, len(small))
    small += [np.zeros_like(small[0])]*(-len(small) % wide)
    Path(output).parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(output), np.vstack([np.hstack(small[i:i+wide]) for i in range(0, len(small), wide)]))
    return dict(file=str(output), frames=len(pairs))


def credits(brief):
    """Attribution lines for the photographs a film actually shows."""
    used = {n for s in brief["scenes"] for n in names(s)}
    files = {brief["pictures"][n].get("file") for n in used}-{None}
    rows = brief.get("credits") or {}
    return [f"{rows[f]['title']} by {rows[f]['author']}, {rows[f]['licence']}, {rows[f]['source']}" for f in sorted(files)]


def register(parser):
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("setup", help="install the pinned fonts and GSAP")
    sub.add_parser("styles")
    sub.add_parser("fonts", help="the typefaces, roles and ready-made pairings")
    for name in ("check", "still", "render"):
        p = sub.add_parser(name)
        p.add_argument("brief", type=Path)
        if name != "check":
            p.add_argument("output", type=Path)
            p.add_argument("--workers", type=int, default=2)
        p.add_argument("--media", type=Path)
        if name == "render":
            p.add_argument("--voice", type=Path, help="narration; paper sounds are mixed under it")
            p.add_argument("--audio", type=Path, help="a finished mix, used as it is")


def command(a):
    if a.action == "setup":
        return setup()
    if a.action == "styles":
        return STYLES
    if a.action == "fonts":
        return dict(roles={r: v[1] for r, v in fonts.ROLES.items()}, pairings=list(fonts.PRESETS),
                    fonts={n: v[3]+(", Hindi too" if v[2] else "") for n, v in fonts.CATALOGUE.items()})
    brief = json.loads(a.brief.read_text(encoding="utf-8"))
    if a.action == "check":
        validate(brief)
        missing = sorted({s[k] for s in brief["pictures"].values() for k in ("file", "cut")
                          if s.get(k) and a.media and not (a.media/s[k]).is_file()})
        return dict(scenes=len(brief["scenes"]), styles=[s["style"] for s in brief["scenes"]], missing=missing, credits=credits(brief))
    if a.action == "still":
        return sheet(brief, a.output, a.media, a.workers)
    return render(brief, a.output, a.media, a.audio, a.workers, a.voice)
