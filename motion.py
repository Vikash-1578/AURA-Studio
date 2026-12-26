"""Reusable cut-paper effects and deterministic layer masks."""
from functools import lru_cache
from PIL import Image, ImageChops, ImageDraw, ImageFilter
import math
import random


@lru_cache(24)
def edge(width, seed=32):
    rng = random.Random(seed)
    base = [rng.randint(-18, 18) for _ in range(width//28+2)]
    return [round(base[i//28]*(1-i%28/28)+base[i//28+1]*(i%28/28)
                  +rng.uniform(-4,4)+5*math.sin(i/6)) for i in range(width)]


def matte(size, kind, amount):
    if kind=="blinds":
        from animation import blinds
        return blinds(size,amount)
    if kind not in ("circle", "tear", "wipe") or not 0 <= amount <= 1:
        raise ValueError("Invalid mask or amount")
    w,h = size
    im = Image.new("L", size, 255 if amount == 1 else 0)
    if amount in (0,1):
        return im
    d = ImageDraw.Draw(im)
    if kind == "circle":
        r = math.hypot(w,h)*amount/2
        d.ellipse((w/2-r,h/2-r,w/2+r,h/2+r),fill=255)
    elif kind == "wipe":
        d.rectangle((0,0,round(w*amount)-1,h),fill=255) if round(w*amount) else None
    else:
        y = (h+64)*amount-32
        d.polygon([(0,0),(w,0)]+[(x,y+v) for x,v in reversed(list(enumerate(edge(w))))],fill=255)
    return im


@lru_cache(4)
def paper(size, strength):
    if not 0 <= strength <= 48:
        raise ValueError("Paper strength must be between 0 and 48")
    rng = random.Random(85)
    texture = Image.frombytes("L",size,rng.randbytes(size[0]*size[1]))
    texture = texture.point(lambda n: round(128+(n-128)*strength/128))
    d = ImageDraw.Draw(texture)
    for _ in range(size[0]*size[1]//250):
        x,y = rng.randrange(size[0]),rng.randrange(size[1])
        d.line((x,y,x+rng.randrange(-3,4),y+rng.randrange(1,6)),fill=128+rng.choice([-1,1])*strength)
    return texture.convert("RGB")


def grain(image, strength):
    return ImageChops.add(image, paper(image.size, strength), offset=-128)


def transition(old, new, amount):
    if amount in (0,1):
        return new if amount else old
    mask = matte(new.size, "tear", amount)
    lip = matte(new.size, "tear", min(1,amount+.012))
    base = Image.composite(Image.new("RGB",new.size,"#fff1d0"),old,lip)
    return Image.composite(new, base, mask)


def decorate(image, layer, frame, value):
    if "mask" in layer:
        alpha = matte(image.size,layer["mask"],value(layer.get("reveal",1),frame,True))
        image = image.copy()
        image.putalpha(ImageChops.multiply(image.getchannel("A"),alpha))
    if layer.get("shadow"):
        image = shadow(image)
    angle = value(layer.get("rotate",0),frame,True)
    return image.rotate(angle,resample=Image.Resampling.BICUBIC,expand=True) if angle else image


def shadow(image):
    buf = Image.new("RGBA",(image.width+40,image.height+40))
    mask = image.getchannel("A").filter(ImageFilter.GaussianBlur(5)).point(lambda x: x*.55)
    buf.paste((10,12,23,255),(24,30,24+image.width,30+image.height),mask)
    buf.alpha_composite(image,(20,20))
    return buf


def scrim(width, height, color=(6,10,20), strength=.72, feather=.45):
    """A soft dark band so type stays readable over bright picture."""
    from PIL import Image
    if not 8<=width<=2048 or not 8<=height<=2048 or not 0<strength<=1 or not 0<=feather<=1:
        raise ValueError("Scrim outside supported size or strength")
    edge = max(1,round(height*feather/2))
    rows = [bytes([min(255,round(255*strength*min(1,min(y,height-1-y)/edge)))])*width
            for y in range(height)]
    band = Image.new("RGBA",(width,height),(*color,255))
    band.putalpha(Image.frombytes("L",(width,height),b"".join(rows)))
    return band
