"""Veriova's look: torn paper, newsprint and cut-out subjects, built as timeline layers.

The channel's reference style is a paper collage moving in 2.5D, not photoreal 3D. These
layers give the timeline that vocabulary. Nothing here knows any subject: a layer is told
which picture to hold, what to say and how torn to be.

    paper     a print or clipping on torn stock, grain, deckled edge, optional caption
    cutout    a subject lifted out, desaturated, with an accent outline
    newsprint a column of newspaper texture with a headline

Pictures come from the same plate folders the 3D and HyperFrames engines write, so a
Blender reconstruction or a motion graphic can sit inside a torn print.
"""
from functools import lru_cache
import random
import re

SIZE = (720, 1280)
PAPER = (228, 221, 203)
INK = (26, 24, 22)
ACCENT = "#c0462c"


def _rng(seed):
    return random.Random(seed)


@lru_cache(maxsize=32)
def deckle(width, height, bite=9, seed=0):
    """A torn edge: a mask whose boundary was ripped, not cut."""
    from PIL import Image, ImageDraw, ImageFilter
    rng = _rng(seed)
    mask = Image.new("L", (width, height), 0)
    draw = ImageDraw.Draw(mask)
    draw.rectangle((bite, bite, width-bite, height-bite), fill=255)
    for side in range(4):
        steps = max(8, (width if side % 2 == 0 else height)//5)
        for i in range(steps):
            t = i/steps
            jitter = rng.randint(0, bite*2)
            if side == 0:
                box = (t*width, 0, t*width+6, jitter)
            elif side == 1:
                box = (width-jitter, t*height, width, t*height+6)
            elif side == 2:
                box = (t*width, height-jitter, t*width+6, height)
            else:
                box = (0, t*height, jitter, t*height+6)
            draw.rectangle(box, fill=0)
    return mask.filter(ImageFilter.GaussianBlur(1.1))


def grain(image, strength=10, seed=7):
    import numpy as np
    from PIL import Image
    data = np.asarray(image.convert("RGB"), dtype=float)
    speckle = np.random.default_rng(seed).normal(0, strength, data.shape[:2])[..., None]
    return Image.fromarray(np.clip(data+speckle, 0, 255).astype("uint8"))


def aged(image, warmth=1.0):
    """Silver gelatin: lifted blacks, warm paper highlights."""
    from PIL import Image
    r, g, b = image.convert("RGB").split()
    lift = lambda channel, base, gain: channel.point(
        lambda v: min(255, int(base*warmth + v*gain)))
    return Image.merge("RGB", (lift(r, 26, .90), lift(g, 24, .86), lift(b, 20, .78)))


def picture(layer, progress, folder, box):
    """The image a paper layer holds: a plate sequence frame, a local file, or nothing."""
    from PIL import Image
    if layer.get("sequence"):
        import plates
        source = plates.frame(folder, layer["sequence"], progress).convert("RGB")
    elif layer.get("file"):
        import night_art
        name = layer["file"]
        if not re.fullmatch(r"[\w.-]+", name):
            raise ValueError("Use a simple filename for collage media")
        path = folder/name
        if path.resolve() != path.resolve().parent/path.name or not path.is_file():
            raise ValueError("Missing collage image: "+name)
        source = night_art.picture(str(path)).convert("RGB")
    else:
        return Image.new("RGB", box, (54, 58, 66))
    cover = max(box[0]/source.width, box[1]/source.height)
    source = source.resize((max(1, round(source.width*cover)),
                            max(1, round(source.height*cover))), Image.Resampling.LANCZOS)
    left = (source.width-box[0])//2
    top = (source.height-box[1])//2
    return source.crop((left, top, left+box[0], top+box[1]))


def paper(layer, progress, folder):
    """A print or clipping on torn stock."""
    from PIL import Image, ImageDraw, ImageFilter
    from night_art import font
    width = int(layer.get("width", 470))
    height = int(layer.get("height", round(width*1.32)))
    if not 80 <= width <= 1400 or not 80 <= height <= 2000:
        raise ValueError("Paper layer between 80 and 1400 wide")
    seed = int(layer.get("seed", 1))
    inset = int(layer.get("inset", 27))
    caption = layer.get("caption", "")
    stamp = layer.get("stamp", "")
    foot = (54 if caption else 0) + (30 if stamp else 0)
    card = grain(Image.new("RGB", (width+inset*2, height+inset*2+foot),
                           tuple(layer.get("paper", PAPER))), 7, seed)
    shot = picture(layer, progress, folder, (width, height))
    if layer.get("age", True):
        shot = aged(shot, layer.get("warmth", 1.0))
    card.paste(grain(shot, 11, seed+1), (inset, inset))
    draw = ImageDraw.Draw(card)
    draw.rectangle((inset, inset, inset+width, inset+height), outline=(120, 112, 96), width=1)
    small = font("mono", int(layer.get("caption_size", 21)))
    if caption:
        draw.text((inset+2, inset+height+20), caption[:70], font=small, fill=(84, 78, 66))
    if stamp:
        draw.text((inset+2, inset+height+20+(32 if caption else 0)), stamp[:70],
                  font=small, fill=tuple(layer.get("stamp_ink", (150, 72, 48))))
    tilt = float(layer.get("tilt", -2.4))
    if abs(tilt) > 20:
        raise ValueError("Keep a paper tilt within 20 degrees")
    torn = deckle(card.width, card.height, int(layer.get("bite", 9)), seed)
    card = card.rotate(tilt, expand=True, resample=Image.Resampling.BICUBIC)
    mask = torn.rotate(tilt, expand=True, resample=Image.Resampling.BICUBIC)
    out = Image.new("RGBA", (card.width+60, card.height+60), (0, 0, 0, 0))
    shadow = Image.new("L", out.size, 0)
    shadow.paste(mask, (34, 38))
    shadow = shadow.filter(ImageFilter.GaussianBlur(float(layer.get("lift", 18))))
    out.paste(Image.new("RGBA", out.size, (6, 6, 9, 255)), (0, 0),
              shadow.point(lambda v: int(v*.62)))
    out.paste(card.convert("RGBA"), (30, 30), mask)
    return out


def cutout(layer, progress, folder):
    """A subject lifted off its background, desaturated, with an accent outline."""
    from PIL import Image, ImageDraw, ImageFilter, ImageOps
    width = int(layer.get("width", 420))
    height = int(layer.get("height", round(width*1.25)))
    shot = picture(layer, progress, folder, (width, height))
    grey = ImageOps.grayscale(shot)
    if layer.get("mono", True):
        shot = ImageOps.colorize(ImageOps.autocontrast(grey, cutoff=2),
                                 black=tuple(layer.get("shadow", (18, 20, 26))),
                                 white=tuple(layer.get("highlight", (238, 234, 226))))
    shape = layer.get("shape", "arch")
    mask = Image.new("L", (width, height), 0)
    draw = ImageDraw.Draw(mask)
    if shape == "arch":
        draw.rounded_rectangle((0, width//2, width, height), radius=12, fill=255)
        draw.ellipse((0, 0, width, width), fill=255)
    elif shape == "circle":
        draw.ellipse((0, 0, width, height), fill=255)
    elif shape == "torn":
        mask = deckle(width, height, int(layer.get("bite", 14)), int(layer.get("seed", 3)))
    else:
        draw.rectangle((0, 0, width, height), fill=255)
    stroke = int(layer.get("outline_width", 6))
    pad = stroke+16
    out = Image.new("RGBA", (width+pad*2, height+pad*2), (0, 0, 0, 0))
    if stroke:
        # Grow the mask smoothly: a max filter on a torn edge gives a jagged ring.
        ring = mask.filter(ImageFilter.GaussianBlur(stroke)).point(
            lambda v: 255 if v > 40 else 0).filter(ImageFilter.GaussianBlur(1.2))
        out.paste(Image.new("RGBA", mask.size, _rgba(layer.get("outline", ACCENT))),
                  (pad, pad), ring)
    out.paste(shot.convert("RGBA"), (pad, pad), mask)
    return out


def newsprint(layer, progress, folder):
    """A column of newspaper: halftone ground, a headline, set body rules."""
    from PIL import Image, ImageDraw
    from night_art import font
    width = int(layer.get("width", 430))
    height = int(layer.get("height", 560))
    seed = int(layer.get("seed", 5))
    rng = _rng(seed)
    sheet = grain(Image.new("RGB", (width, height), tuple(layer.get("paper", (222, 215, 198)))),
                  6, seed)
    draw = ImageDraw.Draw(sheet)
    y = 34
    if layer.get("kicker"):
        draw.text((26, y), str(layer["kicker"])[:40], font=font("mono", 19), fill=(140, 60, 40))
        y += 30
    headline = str(layer.get("headline", ""))[:60]
    if headline:
        face = font("bold", int(layer.get("headline_size", 46)))
        for line in _wrap(headline, 15):
            draw.text((24, y), line, font=face, fill=INK)
            y += int(face.size*1.02)
        y += 14
    columns = int(layer.get("columns", 2))
    gutter = 18
    column_width = (width-48-gutter*(columns-1))//max(1, columns)
    for column in range(columns):
        left = 24+column*(column_width+gutter)
        row = y
        while row < height-30:
            run = rng.randint(int(column_width*.55), column_width)
            draw.line((left, row, left+run, row), fill=(92, 88, 80), width=2)
            row += 11
    if layer.get("rule", True):
        draw.line((24, y-9, width-24, y-9), fill=INK, width=2)
    return sheet.convert("RGBA")


def _wrap(text, limit):
    words, line, out = text.split(), "", []
    for word in words:
        if len(line)+len(word)+1 > limit and line:
            out.append(line)
            line = word
        else:
            line = f"{line} {word}".strip()
    if line:
        out.append(line)
    return out[:3]


def _rgba(value):
    value = str(value).lstrip("#")
    if len(value) == 3:
        value = "".join(c*2 for c in value)
    return (*(int(value[i:i+2], 16) for i in (0, 2, 4)), 255)


KINDS = {"paper": paper, "cutout": cutout, "newsprint": newsprint}


def frame(kind, layer, progress, folder):
    if kind not in KINDS:
        raise ValueError("Unknown collage layer: "+str(kind))
    return KINDS[kind](layer, progress, folder)
