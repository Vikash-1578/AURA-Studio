"""Draw one frame of a reel: photographs and clips, big words, word-by-word captions and the end card."""
import math
import os
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
FONTS = Path(__file__).resolve().parent/"fonts"
ANTON, INTER = str(FONTS/"Anton-Regular.ttf"), str(FONTS/"Inter-Black.otf")
COLOURS = dict(white=(255, 255, 255), gold=(255, 205, 40), red=(232, 48, 42), amber=(255, 176, 32), black=(14, 14, 16))
GRADES = ("colour", "mono", "cold")
cv2.setNumThreads(1)


def clamp(x):
    return max(0., min(1., x))


def ease(x):
    return 1-(1-clamp(x))**3


def back(p):
    p = clamp(p)
    return 1+2.2*(p-1)**3+1.2*(p-1)**2


def grade(image, name):
    if name == "mono":
        grey = cv2.convertScaleAbs(cv2.cvtColor(image, cv2.COLOR_BGR2GRAY), alpha=1.12, beta=-10)
        return cv2.cvtColor(grey, cv2.COLOR_GRAY2BGR)
    if name == "cold":
        grey = cv2.cvtColor(cv2.cvtColor(image, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
        return cv2.addWeighted(image, .25, grey, .75, 0)
    return image


def window(image, w, h, zoom, x, y):
    """Fill w by h from the picture, looking at the point (x, y)."""
    ih, iw = image.shape[:2]
    k = max(w/iw, h/ih)*zoom
    m = np.float32([[k, 0, -(iw-w/k)*x*k], [0, k, -(ih-h/k)*y*k]])
    return cv2.warpAffine(image, m, (w, h), flags=cv2.INTER_CUBIC if k > 1 else cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)


def phrases(words):
    """Three or four words at a time, and never across the end of a sentence."""
    out, now = [], []
    for w in words:
        now.append(w)
        if w[0][-1] in ".?,!:;—" or len(now) >= 4:
            out.append(now)
            now = []
    return out+([now] if now else [])


class Painter:
    def __init__(self, spec):
        self.spec, self.fonts, self.sprites, self.photos, self.counts = spec, {}, {}, {}, {}
        self.phrases = phrases([w for w in spec["words"] if w[1] < spec["end"]["t"]-.05])
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = ((xx-W/2)/(W/2))**2*.5+((yy-H/2)/(H/2))**2*.75
        v = 1-.3*np.clip(r, 0, 1.3)
        self.shade = cv2.merge([(np.clip(v, 0, 1)*255).astype(np.uint8)]*3)
        # A soft dark band under the captions, so white words read on a bright photograph.
        self.bands = {}

    def font(self, path, size):
        if (path, size) not in self.fonts:
            self.fonts[path, size] = ImageFont.truetype(path, size)
        return self.fonts[path, size]

    def photo(self, shot):
        key = shot["photo"], shot.get("grade"), str(shot.get("crop"))
        if key not in self.photos:
            image = cv2.imread(shot["photo"])
            if image is None:
                raise ValueError("Not a readable image: "+shot["photo"])
            if shot.get("crop"):
                h, w = image.shape[:2]
                x0, y0, x1, y1 = shot["crop"]
                image = image[int(y0*h):int(y1*h), int(x0*w):int(x1*w)]
            if len(self.photos) > 5:
                self.photos.clear()
            self.photos[key] = grade(image, shot.get("grade"))
        return self.photos[key]

    def film(self, shot, i):
        folder = shot["film"]
        if folder not in self.counts:
            self.counts[folder] = len(os.listdir(folder))
        n = min(self.counts[folder], i+1)
        return cv2.imread(f"{folder}/{n:05d}.jpg")

    def shot(self, s, t):
        i, p = int(round((t-s["a"])*FPS)), clamp((t-s["a"])/(s["b"]-s["a"]))
        if s.get("ready"):
            return self.film(s, i)
        image = grade(self.film(s, i), s.get("grade")) if "film" in s else self.photo(s)
        z0, z1 = s.get("zoom", [1.0, 1.1])
        x, y = s.get("focus", [.5, .5])
        if "to" in s:
            x, y = x+(s["to"][0]-x)*ease(p), y+(s["to"][1]-y)*ease(p)
        zoom = z0+(z1-z0)*p
        if s.get("full", True):
            frame = window(image, W, H, zoom, x, y)
        else:
            # A wide picture keeps its width: sharp in the middle, a blurred copy behind.
            small = cv2.resize(image, (max(1, image.shape[1]*180//image.shape[0]), 180), interpolation=cv2.INTER_AREA)
            frame = cv2.resize(cv2.GaussianBlur(window(small, 135, 240, 1.1, x, y), (0, 0), 7), (W, H))
            frame = cv2.convertScaleAbs(frame, alpha=.55)
            h, top = s.get("height", 1100), s.get("top", 300)
            edge = np.minimum(np.arange(h), np.arange(h)[::-1])/70.
            edge = cv2.merge([(np.clip(edge, 0, 1)*255).astype(np.uint8)[:, None].repeat(W, 1)]*3)
            middle = cv2.multiply(window(image, W, h, zoom, x, y), edge, scale=1/255)
            frame[top:top+h] = cv2.add(middle, cv2.multiply(frame[top:top+h], 255-edge, scale=1/255))
        if "firefly" in s:
            from reel.firefly import draw
            frame = draw(frame, s["firefly"], t-s["a"])
        if s.get("layout") == "print":
            canvas = np.full_like(frame, (211, 229, 238))
            # A mounted vertical plate with a narrow double rule.
            canvas[138:1710, 96:984] = cv2.resize(frame, (888, 1572), interpolation=cv2.INTER_AREA)
            for margin in (12, 20):
                cv2.rectangle(canvas, (96-margin, 138-margin), (984+margin, 1710+margin), (40, 58, 62), 2)
            frame = canvas
        elif s.get("layout") == "panorama":
            backdrop = cv2.resize(frame, (72, 128))
            backdrop = cv2.resize(cv2.GaussianBlur(backdrop, (0, 0), 5), (W, H))
            frame = cv2.convertScaleAbs(backdrop, alpha=.32)
            frame[356:1286] = window(image, W, 930, 1.12, .2+.6*ease(p), y)
            for edge in (350, 1290):
                cv2.line(frame, (0, edge), (W, edge), (161, 200, 215), 2)
        elif s.get("layout") == "loupe":
            radius = 388
            cx, cy = W//2, 826
            lens = window(image, W, H, zoom*(1.26+.14*ease(p)), x, y)
            frame = cv2.convertScaleAbs(frame, alpha=.45)
            mask = np.zeros((H, W), np.uint8)
            cv2.circle(mask, (cx, cy), radius, 255, -1)
            cv2.copyTo(lens, mask, frame)
            for r, colour in [(radius, (185, 224, 255)), (radius+14, (70, 109, 146))]:
                cv2.circle(frame, (cx, cy), r, colour, 2, cv2.LINE_AA)
            cv2.ellipse(frame, (cx, cy), (410, 410), 0, -90, -90+360*p, (52, 185, 255), 5, cv2.LINE_AA)
        elif s.get("layout") == "scope":
            grid = frame.copy()
            for x0 in range(60, W, 60):
                cv2.line(grid, (x0, 240), (x0, 1380), (208, 192, 130), 1)
            for y0 in range(240, 1381, 60):
                cv2.line(grid, (60, y0), (1020, y0), (208, 192, 130), 1)
            cv2.addWeighted(frame, .85, grid, .15, 0, frame)
            for x0 in (60, 1020):
                for y0 in (240, 1380):
                    cv2.line(frame, (x0, y0), (x0+(48 if x0==60 else -48), y0), (214, 236, 251), 3)
                    cv2.line(frame, (x0, y0), (x0, y0+(48 if y0==240 else -48)), (214, 236, 251), 3)
            cv2.line(frame, (60, 1410), (60+int(960*p), 1410), (62, 188, 255), 3)
        frame = cv2.convertScaleAbs(frame, alpha=s.get("dim", .95))
        return cv2.multiply(frame, self.shade, scale=1/255)

    def sprite(self, text, size, colour, box=None, font=ANTON, wide=960, turn=0):
        key = text, size, colour, box, font, wide, turn
        if key in self.sprites:
            return self.sprites[key]
        lines = text.split("\n")
        while size > 24 and max(self.font(font, size).getlength(l) for l in lines) > wide:
            size -= 2
        f, step = self.font(font, size), int(size*1.16)
        pad = int(size*.24) if box else 40
        w = int(max(f.getlength(l) for l in lines))+2*pad
        h = step*len(lines)+(int(size*.3) if box else 80)
        image = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        place = lambda j: (w/2, h/2+(j-(len(lines)-1)/2)*step)
        if box:
            ImageDraw.Draw(image).rectangle([0, 0, w, h], fill=COLOURS[box]+(255,))
        else:
            soft = ImageDraw.Draw(image)
            for j, l in enumerate(lines):
                x, y = place(j)
                soft.text((x, y+6), l, font=f, fill=(0, 0, 0, 235), anchor="mm", stroke_width=8, stroke_fill=(0, 0, 0, 235))
            image = image.filter(ImageFilter.GaussianBlur(9))
        draw = ImageDraw.Draw(image)
        for j, l in enumerate(lines):
            draw.text(place(j), l, font=f, fill=COLOURS[colour]+(255,), anchor="mm", stroke_width=0 if box else 4, stroke_fill=(0, 0, 0, 255))
        if turn:
            image = image.rotate(turn, expand=True, resample=Image.BICUBIC)
        self.sprites[key] = np.asarray(image)[:, :, [2, 1, 0, 3]].copy()
        return self.sprites[key]

    @staticmethod
    def put(frame, art, x, y, k=1., alpha=1., wipe=1.):
        if alpha <= 0 or k <= .01:
            return
        if abs(k-1) > .004:
            art = cv2.resize(art, None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_LINEAR)
        h, w = art.shape[:2]
        x0, y0 = int(x-w/2), int(y-h/2)
        if wipe < 1:
            art = art[:, :max(1, int(w*wipe))]
        h, w = art.shape[:2]
        sx, sy, ex, ey = max(0, -x0), max(0, -y0), min(w, W-x0), min(h, H-y0)
        if ex <= sx or ey <= sy:
            return
        part, under = art[sy:ey, sx:ex], frame[y0+sy:y0+ey, x0+sx:x0+ex]
        a = cv2.merge([cv2.convertScaleAbs(part[:, :, 3], alpha=alpha)]*3)
        under[:] = cv2.add(cv2.multiply(part[:, :, :3], a, scale=1/255), cv2.multiply(under, 255-a, scale=1/255))

    def word(self, frame, o, t):
        if not o["t"] <= t < o["out"]:
            return
        p, text = t-o["t"], o["text"]
        if "count" in o:
            a, b = o["count"]
            text = text.replace("#", f"{a+(b-a)*ease(p/o.get('over', .8)):,.0f}")
        art = self.sprite(text, o.get("size", 150), o.get("colour", "white"), o.get("box"), turn=o.get("turn", 0))
        x, y, alpha, kind = o.get("x", 540), o.get("y", 380), clamp((o["out"]-t)/.12), o.get("kind", "wipe")
        if kind == "stamp":
            self.put(frame, art, x, y, 1+1.1*(1-ease(p/.16)), min(alpha, clamp(p/.08)))
        elif kind == "pop":
            self.put(frame, art, x, y, max(.05, back(p/.24)), alpha)
        else:
            self.put(frame, art, x, y+24*(1-ease(p/.25)), 1, alpha, ease(p/.28))

    def band(self, y):
        if y not in self.bands:
            d = np.abs(np.arange(H)-y).astype(np.float32)
            self.bands[y] = cv2.merge([((1-.45*np.exp(-(d/120)**2))*255).astype(np.uint8)[:, None].repeat(W, 1)]*3)
        return self.bands[y]

    def captions(self, frame, t, y):
        for j, p in enumerate(self.phrases):
            until = min(p[-1][2]+.35, self.phrases[j+1][0][1] if j+1 < len(self.phrases) else 1e9)
            if not p[0][1]-.04 <= t < until:
                continue
            frame[:] = cv2.multiply(frame, self.band(y), scale=1/255)
            said, size, gap = [w[0].strip("—").upper() for w in p], 78, 32
            measure = lambda: [self.font(INTER, size).getlength(x) for x in said]
            while sum(measure())+gap*(len(said)-1) > 960:
                size -= 2
            wide = measure()
            x = (W-sum(wide)-gap*(len(said)-1))/2
            for w, text, l in zip(p, said, wide):
                on = w[1]-.03 <= t
                now = on and t < w[2]+.05
                self.put(frame, self.sprite(text, size, "gold" if now else "white", None, INTER, 2000), x+l/2, y, 1.06 if now else 1, 1 if on else .55)
                x += l+gap
            return

    def button(self, name, box, white):
        key = "button", name, box
        if key not in self.sprites:
            image = Image.new("RGBA", (640, 150), (0, 0, 0, 0))
            draw = ImageDraw.Draw(image)
            draw.rounded_rectangle([0, 0, 639, 149], 75, fill=COLOURS[box]+(255,))
            draw.text((320, 72), name, font=self.font(ANTON, 92), fill=((255, 255, 255) if white else (18, 18, 20))+(255,), anchor="mm")
            self.sprites[key] = np.asarray(image)[:, :, [2, 1, 0, 3]].copy()
        return self.sprites[key]

    def ending(self, frame, t):
        """The channel's own picture and three buttons that light up as they are said."""
        e = self.spec["end"]
        p = t-e["t"]
        frame = cv2.convertScaleAbs(frame, alpha=1-.55*ease(p/.3))
        if "logo" not in self.sprites:
            image = cv2.resize(cv2.imread(e["logo"]), (420, 420), interpolation=cv2.INTER_AREA)
            mask = np.zeros((840, 840), np.uint8)
            cv2.circle(mask, (420, 420), 412, 255, -1, cv2.LINE_AA)
            self.sprites["logo"] = cv2.merge([*cv2.split(image), cv2.resize(mask, (420, 420), interpolation=cv2.INTER_AREA)])
        self.put(frame, self.sprites["logo"], 540, 560, max(.05, back(p/.35)))
        for j, (said, name, tone) in enumerate(e["buttons"]):
            k = ease((p-.12-.08*j)/.25)
            on = t >= said
            hit = max(0, 1-abs(t-said-.05)/.14)
            self.put(frame, self.button(name, tone if on else "white", on and tone == "red"), 540, 960+j*180, k*(1-.09*hit))
        return frame

    def frame(self, n):
        t = n/FPS+1e-6
        shots = self.spec["shots"]
        s = next((x for x in shots if x["a"] <= t < x["b"]), shots[-1])
        frame = self.shot(s, min(t, s["b"]-1e-3))
        if t >= self.spec["end"]["t"]:
            return self.ending(frame, t)
        for o in self.spec["titles"]:
            self.word(frame, o, t)
        self.captions(frame, t, s.get("capY", 1480))
        return frame


_painter = None


def begin(spec):
    """Each worker keeps its own painter, so a photograph is read once per process."""
    global _painter
    _painter = Painter(spec)


def raw(n):
    return cv2.cvtColor(_painter.frame(n), cv2.COLOR_BGR2RGB).tobytes()
