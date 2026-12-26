"""Portrait documentary plates with explicit image provenance."""
from functools import lru_cache
from math import pi, radians, cos, sin
from PIL import Image, ImageDraw, ImageOps
import numpy as np
from night_art import font
from documentary import checked
from motion import grain

W,H = 720,1280
GOLD = "#ffbd66"
PAPER = "#fff4dc"


def text(im,x,y,s,size,face="mono",color=PAPER,anchor="lm",limit=606):
    f = font(face,size)
    if f.getlength(s)>limit:
        f = font(face,int(size*limit/f.getlength(s)))
    ImageDraw.Draw(im).text((x,y),s,fill=color,font=f,anchor=anchor)


@lru_cache(4)
def photo(path):
    with Image.open(path) as im:
        return im.convert("RGB")


@lru_cache(1)
def shade():
    y,x = np.mgrid[:H,:W]
    d = ((x-W/2)/410)**2+((y-H/2)/840)**2
    strength = .1*d+np.clip((np.abs(y-635)-300)/310,0,1)**1.6*.86
    return Image.fromarray((255*np.minimum(.95,strength)).astype("uint8"))


def finish(im,caption,index):
    im = Image.composite(Image.new("RGB",im.size,"#040d16"),im,shade())
    text(im,58,99,"V E R I O V A",24)
    text(im,658,99,"FIELD NOTES   /   01",20,color=GOLD,anchor="rm")
    d = ImageDraw.Draw(im)
    d.line((58,143,662,143),"#948d7f",1)
    d.line((58,1124,662,1124),"#948d7f",1)
    text(im,58,1168,caption,21,color=GOLD,limit=538)
    text(im,663,1168,index,22,anchor="rm")
    return grain(im,4).convert("RGBA")


@lru_cache(2)
def falloff(top):
    y = np.arange(H)
    mask = (np.clip((495-y)/205,0,1) if top else np.clip((y-751)/194,0,1))
    return Image.fromarray((mask[:,None]*171).astype("uint8")).resize((W,H))


def grade(im,top=False):
    cold = im.point([min(255,round(v*g+b)) for g,b in ((1.04,0),(1.01,3),(.97,9)) for v in range(256)])
    return Image.composite(Image.new("RGB",im.size,"#06101b"),cold,falloff(top))


def pin(radius,cx,cy,lat=.674,lon=23.473):
    return cx+radius*cos(radians(lat))*sin(radians(lon)),cy-radius*sin(radians(lat))


@lru_cache(1)
def coordinates():
    y,x = np.mgrid[:H,:W].astype(np.float32)
    return x,y


def globe(folder,t):
    import cv2
    src = np.asarray(photo(checked(folder,"luna-map.jpg")))
    r = 306+454*t
    cx,cy = 360-225*t,632+16*t
    x,y = coordinates()
    u,v = (x-cx)/r,(cy-y)/r
    inside = u*u+v*v<=1
    z = np.sqrt(np.maximum(0,1-u*u-v*v))
    lon = np.arctan2(u,z)
    lat = np.arcsin(np.clip(v,-1,1))
    mapx = (lon/(2*pi)+.5)*src.shape[1]-.5
    mapy = (.5-lat/pi)*src.shape[0]-.5
    tex = cv2.remap(src,mapx,mapy,cv2.INTER_LINEAR)
    illum = np.clip(.72*z-.54*u+.19*v,0,1)
    rgb = tex*(.22+.94*illum[...,None])
    rgb[~inside] = (6,14,23)
    grid = (np.abs(np.sin(lon*12))<5/r)|(np.abs(np.sin(lat*12))<5/r)
    rgb[grid&inside] = rgb[grid&inside]*.79+np.array([47,48,47])
    im = Image.fromarray(np.clip(rgb,0,255).astype("uint8"))
    d = ImageDraw.Draw(im)
    a,b = pin(r,cx,cy)
    d.ellipse((a-7,b-7,a+7,b+7),GOLD)
    for radius in (17,27+14*sin(pi*t)):
        d.ellipse((a-radius,b-radius,a+radius,b+radius),outline=GOLD,width=2)
    d.line([(a-21,b+21),(a-91,b+111),(71,b+111)],GOLD,3)
    d.rectangle((57,b+115,395,b+192),"#081522")
    text(im,73,b+140,"TRANQUILITY BASE",26,color=GOLD)
    text(im,73,b+174,"0.674 N   23.473 E",21)
    d.rectangle((50,185,502,287),"#081522")
    text(im,65,217,"20 JUL 1969",32,color=GOLD)
    text(im,65,263,"SEA OF TRANQUILITY",27)
    return finish(im,"MAP   /   NASA GSFC · ASU · LROC","02")


def frame(key,t,folder):
    u = t*t*(3-2*t)
    if key=="landing-map":
        return globe(folder,u)
    if key in ("archive-desk","lunar-soil"):
        a = 71*t
        n = min(70,int(a))
        def load(i):
            return photo(checked(folder/key,f"shot-{i+1:03}.png"))
        im = Image.blend(load(n),load(n+1),a-n).resize((W,H),Image.Resampling.LANCZOS)
        im = grade(im)
        if key=="archive-desk":
            text(im,59,946,"Buzz Aldrin",68,"serif")
            text(im,63,1023,"PHOTOGRAPHER   /   APOLLO 11",23,color=GOLD)
            return finish(im,"CGI   /   ILLUSTRATIVE ARCHIVE DESK","03")
        text(im,61,950,"Pressure",73,"serif")
        text(im,63,1026,"LUNAR REGOLITH",24,color=GOLD)
        return finish(im,"CGI   /   SCHEMATIC RECONSTRUCTION","04")
    src = photo(checked(folder,"apollo-print.jpg"))
    if key=="print-detail":
        w = 1790-485*u
        x,y = src.width*(.635+.012*u),src.height*(.64+.025*u)
        im = src.transform((W,H),Image.Transform.EXTENT,
            (x-w/2,y-w*8/9,x+w/2,y+w*8/9),Image.Resampling.BICUBIC)
        im = grade(im,True)
        text(im,56,245,"A footprint",85,"serif")
        text(im,60,327,"APOLLO 11   /   LUNAR SURFACE",23,color=GOLD)
        return finish(im,"NASA   /   AS11-40-5878 · GRADED CROP","01")
    if key!="print-full":
        raise ValueError("Unknown documentary shot")
    im = Image.new("RGB",(W,H),"#101821")
    size = round(692-100*u)
    inset = src.resize((size,round(size*src.height/src.width)),Image.Resampling.LANCZOS,
                       reducing_gap=2)
    inset = ImageOps.expand(inset,border=6,fill=PAPER)
    im.paste(inset,((W-inset.width)//2,635-inset.height//2))
    text(im,360,230,"The evidence",61,"serif",anchor="mm")
    text(im,360,1048,"AS11-40-5878",28,anchor="mm")
    return finish(im,"NASA / JSC   ·   ARCHIVAL PHOTOGRAPH","05")
