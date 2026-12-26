"""Tide. Original layered animation plates in 720 x 1280 portrait space."""
from functools import lru_cache
from math import pi, sin, cos, sqrt
import numpy as np
from PIL import Image, ImageDraw
from night_art import font
from motion import edge, grain

INK,FOAM,SEA,MINT,FIRE = "#081d29","#ffe9bd","#10656e","#85d5c0","#ff663b"
PLATES = {"coast":"Paper coast","type":"Cut type","water":"Refraction","swing":"Pendulum wave","knot":"Tidal knot"}
SIZE = (720,1280)


def smooth(t):
    t = min(1,max(0,t))
    return t*t*(3-2*t)


def text(im,x,y,s,size,color,face="mono",width=590):
    f = font(face,size)
    if f.getlength(s)>width:
        f = font(face,int(size*width/f.getlength(s)))
    ImageDraw.Draw(im).text((x,y),s,font=f,fill=color,anchor="mm")


def disc(d,x,y,r,fill):
    d.ellipse((x-r,y-r,x+r,y+r),fill)


def header(im,key,color):
    i = list(PLATES).index(key)+1
    d = ImageDraw.Draw(im)
    text(im,161,89,"A U R A   /   T I D E",20,color)
    text(im,606,89,f"0{i}   /   05",20,color)
    d.line((56,126,664,126),color,2)
    text(im,360,1154,PLATES[key].upper(),22,color)
    for x in (77,643):
        d.line((x-12,1154,x+12,1154),color,2)
        d.line((x,1142,x,1166),color,2)


def offset(i,t):
    return (smooth(t)-.5)*(21+39*i)


@lru_cache(1)
def sky():
    a = np.array([18,65,80])
    b = np.array([255,177,107])
    u = np.linspace(0,1,1280)[:,None]**1.4
    return Image.fromarray((a+(b-a)*np.minimum(1,u*2.5)).astype("uint8")[:,None,:]).resize(SIZE)


def coast(t):
    im = sky().copy()
    d = ImageDraw.Draw(im)
    text(im,360,274,"Tide",154,FOAM,"serif")
    x,y = 416-offset(0,t),621-98*smooth(t)
    disc(d,x,y,176,FIRE)
    for i in range(4):
        xx,yy = 154+i*49+92*t,431-23*sin(i+2*t)
        d.line((xx-17,yy-5,xx,yy+3,xx+16,yy-9),INK,3)
    for i,c in enumerate(("#629e96","#367983","#175266","#103745",INK)):
        shift = round(offset(i,t))
        path = []
        rough = edge(1100,71+i)
        for x in range(0,722,2):
            j = x+shift+170
            y = 647+i*94+57*sin(j/126+i*3)+37*cos(j/72+i)+rough[j]*.69
            path.append((x,round(y)))
        d.polygon(path+[(722,1280),(0,1280)],c)
        d.line(path,FOAM if i==2 else MINT,2)
        if i==2:
            x = 239-shift
            y = path[round(x/2)][1]+10
            d.polygon([(x-27,y),(x-14,y-136),(x+14,y-136),(x+27,y)],FOAM)
            d.rectangle((x-17,y-99,x+17,y-71),FIRE)
            d.rectangle((x-21,y-173,x+21,y-136),INK)
            d.rectangle((x-13,y-165,x+13,y-144),FOAM)
            d.polygon([(x-29,y-173),(x,y-199),(x+29,y-173)],FIRE)
            d.line((x-30,y-135,x+30,y-135),INK,6)
    return im


def ribbon(t):
    u = smooth(t)
    mask = Image.new("L",SIZE)
    d = ImageDraw.Draw(mask)
    path = [(x,round(1560*u-150+90*sin(x/132+6*t))) for x in range(0,723,3)]
    d.polygon([(0,-300),(722,-300)]+path[::-1],255)
    return mask


def typography(t):
    glyphs = Image.new("L",SIZE)
    for i,(word,y) in enumerate([("EBB",392),("&",627),("FLOW",861)]):
        u = smooth((t-i*.09)/.37)
        x = 360+(-1 if i%2 else 1)*365*(1-u)
        text(glyphs,x,y,word,235 if i!=1 else 192,255,"serif" if i==1 else "bold")
    m = ribbon(t)
    base = Image.composite(Image.new("RGB",SIZE,FIRE),Image.new("RGB",SIZE,FOAM),m)
    dark = Image.new("RGB",SIZE,INK)
    d = ImageDraw.Draw(dark)
    for j in range(34):
        y = 160+j*28
        d.line([(x,y+16*sin(x/50+t*7+j*.12)) for x in range(0,724,4)],SEA,3)
    return Image.composite(dark,base,glyphs)


@lru_cache(1)
def grid():
    im = Image.new("RGB",SIZE,INK)
    d = ImageDraw.Draw(im)
    for r in range(30,630,16):
        d.ellipse((360-r,638-r,360+r,638+r),outline=MINT if r%48!=30 else FOAM,width=4)
    d.rectangle((0,0,720,163),INK)
    d.rectangle((0,1087,720,1280),INK)
    disc(d,360,638,207,FIRE)
    text(im,360,633,"DRIFT",144,INK,"bold",380)
    return np.array(im)


@lru_cache(1)
def coords():
    y,x = np.mgrid[:1280,:720].astype(np.float32)
    return x,y,np.hypot(x-360,y-640)


def water(t):
    import cv2
    x,y,r = coords()
    wave = np.sin(r*.033-t*12)*np.exp(-r/560)*44*np.clip((r-110)/130,0,1)
    a = np.sin(y*.021+6*t)
    dx = wave*(x-360)/(r+1)+a*7
    dy = wave*(y-640)/(r+1)+np.cos(x*.024+t*7)*7
    pixels = cv2.remap(grid(),x+dx,y+dy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    return Image.fromarray(pixels)


def pendulum(i,seconds):
    # Independent small-angle oscillators. World units are metres and seconds.
    length = .43+.077*i
    angle = .21*cos(sqrt(9.81/length)*seconds)
    return length*sin(angle),length*cos(angle)


def swing(t):
    im = Image.new("RGB",SIZE,INK)
    d = ImageDraw.Draw(im)
    text(im,360,244,"Phase",104,FOAM,"serif")
    d.line((103,401,620,340),MINT,5)
    for i in range(11):
        x,y = 120+48*i,399-5.7*i
        dx,dy = pendulum(i,3*t)
        a,b = x+dx*408,y+dy*515
        d.line((x,y,a,b),FOAM,2)
        disc(d,x,y,6,MINT)
        r = 15+1.21*i
        disc(d,a+2,b+4,r+1,"#05121c")
        disc(d,a,b,r,(FIRE,FOAM,MINT)[i%3])
        disc(d,a-r*.31,b-r*.32,r*.19,"#fff4da")
    return im


def knot(t,folder):
    im = Image.new("RGB",SIZE,INK)
    text(im,360,239,"Continuum",85,FOAM,"serif")
    p = folder/"forms"/f"form-{1+round(t*71):04}.png"
    if p.resolve()!=p or not p.is_file():
        raise ValueError("Missing or redirected Cycles frame. Run animation-lab first.")
    with Image.open(p) as art:
        if art.size!=(720,720) or art.mode!="RGBA":
            raise ValueError("Expected transparent 720px Cycles frame")
        im.paste(art,(0,315),art)
    return im


def frame(key,t,folder):
    im = knot(t,folder) if key=="knot" else dict(coast=coast,type=typography,water=water,swing=swing)[key](t)
    header(im,key,INK if key=="type" else FOAM)
    return grain(im,10 if key=="coast" else 4).convert("RGBA")
