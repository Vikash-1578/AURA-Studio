"""Reusable motion functions. Time is normalized except for shutter samples."""
from math import cos, exp, sin, pi
from random import Random

CURVES = ("linear","smooth","quint","expo-out","spring")


def curve(name,t):
    if name not in CURVES or not 0<=t<=1:
        raise ValueError("Unknown curve or progress outside 0..1")
    if t in (0,1) or name=="linear":
        return t
    if name=="smooth":
        return t*t*(3-2*t)
    if name=="quint":
        return t**3*(10-15*t+6*t*t)
    if name=="expo-out":
        return (1-2**(-9*t))/(1-2**-9)
    # Underdamped unit step, normalized at the last keyframe.
    def step(x):
        return 1-exp(-6*x)*(cos(17*x)+6/17*sin(17*x))
    return step(t)/step(1)


def shutter(draw, time, span, samples=12):
    from PIL import Image
    if not 2<=samples<=32 or span<0:
        raise ValueError("Invalid shutter")
    result = None
    for i in range(samples):
        frame = draw(time+span*((i+.5)/samples-.5))
        result = frame if i==0 else Image.blend(result,frame,1/(i+1))
    return result


def particles(t,seed=12,count=450):
    if not 0<=t<=1 or not 1<=count<=2000:
        raise ValueError("Invalid particle parameters")
    rng = Random(seed)
    for _ in range(count):
        angle = rng.uniform(-pi,pi)
        speed = rng.uniform(70,520)
        delay = rng.uniform(0,.22)
        size = rng.uniform(.5,3.5)
        age = t-delay
        if age>=0:
            distance = speed*(1-exp(-3*age))
            yield cos(angle)*distance,sin(angle)*distance+230*age**2,size*(1-age)


def blinds(size,amount):
    from PIL import Image, ImageDraw
    if not 0<=amount<=1:
        raise ValueError("Invalid progress")
    w,h = size
    img = Image.new("L",size,255 if amount==1 else 0)
    if amount in (0,1):
        return img
    d = ImageDraw.Draw(img)
    for i in range(12):
        y = round(h*i/12)
        end = round(h*(i+1)/12)
        p = curve("quint",max(0,min(1,amount*1.65-.65*i/11)))
        if round(w*p):
            d.rectangle((0,y,round(w*p)-1,end-1),fill=255)
    return img


def overlay(layer,t):
    from PIL import Image, ImageDraw
    from night_art import font
    im = Image.new("RGBA",(720,1280))
    draw = ImageDraw.Draw(im)
    color = layer.get("color","#ffecca")
    if layer["kind"]=="particles":
        for x,y,r in particles(t,layer.get("seed",12),layer.get("count",450)):
            draw.ellipse((360+x-r,640+y-r,360+x+r,640+y+r),fill=color)
    else:
        label = layer["text"]
        size = layer.get("size",120)
        if not isinstance(label,str) or not 1<=len(label)<=60 or not 8<=size<=400:
            raise ValueError("Use 1–60 characters at 8–400 px")
        face = font(layer.get("font","bold"),size)
        widths = [face.getlength(c) for c in label]
        if sum(widths)>710:
            raise ValueError("Reduce kinetic type size to fit")
        x = 360-sum(widths)/2
        for i,ch in enumerate(label):
            delay = .42*i/max(1,len(label)-1)
            u = max(0,min(1,(t-delay)/.58))
            if u:
                y = 640+260*(1-curve("spring",u))
                draw.text((x,y),ch,font=face,anchor="lm",fill=color)
            x += widths[i]
    return im
