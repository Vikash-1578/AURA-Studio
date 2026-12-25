"""Original orbital field studies for the portrait compositor."""
from functools import lru_cache
from math import pi, cos, sin, exp
from random import Random
from PIL import Image, ImageDraw
from night_art import font
from animation import blinds,curve,particles,shutter

INK = "#0b1722"
PAPER = "#ffecca"
FIRE = "#ff562e"
GOLD = "#ffba53"
MINT = "#8accc3"
SLATE = "#385361"
NAMES = {
    "camera": ("DOLLY IN","Camera travel through a field of stars"),
    "curves": ("EASING","One distance, three velocity profiles"),
    "spring": ("SPRING","Overshoot, rebound and settle"),
    "blur": ("MOTION BLUR","Sharp exposure vs. a 270° shutter"),
    "depth": ("PARALLAX","Five planes, one tracking move"),
    "type": ("KINETIC TYPE","Staggered letters with spring motion"),
    "mask": ("LUNAR MASK","A moving aperture reveals the surface"),
    "transition": ("SLAT WIPE","Twelve strips with delayed starts"),
    "particles": ("PARTICLES","Radial impulse, drag and gravity"),
}


def dot(d,x,y,r,col):
    if r>0:
        d.ellipse((x-r,y-r,x+r,y+r),fill=col)


def text(d,pos,line,size,col=PAPER,style="mono",anchor="mm"):
    f = font(style,size)
    while f.getlength(line)>606 and size>10:
        size -= 1
        f = font(style,size)
    d.text(pos,line,font=f,fill=col,anchor=anchor)


@lru_cache(3)
def sky(day=False):
    im = Image.new("RGB",(720,760), "#f9d598" if day else INK)
    d = ImageDraw.Draw(im)
    rng = Random(443)
    for _ in range(410):
        x,y = rng.randrange(720),rng.randrange(760)
        dot(d,x,y,rng.choice([.5,.6,1,1.4]),rng.choice([SLATE,MINT,PAPER]) if not day else "#f6b778")
    return im


def landscape(p,day):
    im = sky(day).copy()
    d = ImageDraw.Draw(im)
    x = 425-65*p
    dot(d,x,296,175,FIRE if day else GOLD)
    for y in range(295,470,12):
        w = (175**2-(y-296)**2)**.5
        d.line((x-w,y,x+w,y),fill="#f9d598" if day else INK,width=1+(y-295)//44)
    colors = ["#ee9660","#dc5637","#91373b","#4a2733",INK] if day else ["#567d83","#345469","#20384b","#112838","#07111b"]
    for i,col in enumerate(colors):
        shift = (p-.5)*(100+105*i)
        def height(u):
            return 418+67*i+57*sin(u/121+i*4)+35*cos(u/57+i)+9*sin(u/14)+4*cos(u/4)
        pts = [(u-shift,height(u)) for u in range(-340,1064,4)]
        d.polygon([(-30,800),*pts,(760,800)],fill=col)
        if i in (2,4):
            rng = Random(i)
            for u in range(-300,1040,9):
                xx,y = u-shift,height(u)
                h = rng.uniform(10,65)*(i/3)
                d.polygon([(xx-h*.18,y+9),(xx,y-h),(xx+h*.18,y+9)],fill=col)
    return im


def artwork(key,t,n):
    im = sky().copy()
    d = ImageDraw.Draw(im)
    p = curve("quint",t)
    if key=="camera":
        rng = Random(151)
        z = 1.8-.99*p
        cx,cy = 360+94*(1-p),380-55*(1-p)
        for r in (278,310,440):
            d.ellipse((cx-r/z,cy-r/z,cx+r/z,cy+r/z),outline=SLATE,width=2)
        dot(d,cx,cy,190/z,FIRE)
        dot(d,cx+47/z,cy-26/z,155/z,INK)
        for _ in range(410):
            x,y,depth = rng.uniform(-630,630),rng.uniform(-690,690),rng.uniform(.3,3.2)-p
            if depth>.12:
                dot(d,360+(x+94*(1-p))/depth,380+y/depth,1.65/depth,PAPER)
    elif key=="curves":
        for i,(name,col) in enumerate(zip(("linear","quint","expo-out"),(PAPER,FIRE,MINT))):
            y = 170+206*i
            text(d,(70,y-50),name.upper(),21,col,anchor="lm")
            d.line((70,y,650,y),fill=SLATE,width=2)
            for x in range(70,651,58):
                d.line((x,y-6,x,y+6),fill=SLATE,width=2)
            a = curve(name,min(1,t*1.14))
            d.line((70,y,70+580*a,y),fill=col,width=5)
            dot(d,70+580*a,y,25,col)
    elif key=="spring":
        y = 130+365*curve("spring",t)
        d.line((50,495,670,495),fill=SLATE,width=2)
        for i in range(11):
            d.line((360+i*26,697,360+i*26,705),fill=SLATE)
        pts = [(360+48*sin(u*pi*16),45+(y-115)*u) for u in (j/320 for j in range(321))]
        d.line(pts,fill=MINT,width=4)
        dot(d,360,y,78,FIRE)
        dot(d,339,y-22,19,GOLD)
        d.line([(95+530*j/180,649+37*curve("spring",j/180)) for j in range(181)],fill=SLATE,width=3)
        dot(d,95+530*t,649+37*curve("spring",t),7,PAPER)
    elif key=="blur":
        for i,label in enumerate(("SHARP","270°  /  16 SAMPLES")):
            y = 245+i*300
            text(d,(60,y-99),label,22,PAPER,anchor="lm")
            def streak(u):
                tile = Image.new("RGB",(720,144),INK)
                pen = ImageDraw.Draw(tile)
                x = 360+278*sin(6*pi*u-pi/2)
                for k in range(-2,3):
                    pen.rectangle((x+18*k-5,20,x+18*k+5,124),fill=FIRE if k else PAPER)
                return tile
            im.paste(shutter(streak,t,.75/(n-1),16) if i else streak(t),(0,y-72))
    elif key=="depth":
        return landscape(p,True)
    elif key=="type":
        for i,word in enumerate(("LIFT","OFF")):
            size = 284
            f = font("bold",size)
            while f.getlength(word)>610:
                size -= 3
                f = font("bold",size)
            x = (720-f.getlength(word))/2
            for j,ch in enumerate(word):
                u = max(0,min(1,(t-.05*j-.19*i)/.61))
                y = 226+i*268+690*(1-curve("spring",u))
                d.text((x,y),ch,font=f,fill=PAPER if not i else FIRE,anchor="lm")
                x += f.getlength(ch)
    elif key=="mask":
        from lunar_art import moon
        x = 350+224*sin(2*pi*(t-.25))
        mask = Image.new("L",im.size)
        r = 74+200*sin(pi*t)
        ImageDraw.Draw(mask).ellipse((x-r,380-r,x+r,380+r),fill=255)
        image = sky().copy()
        disc = moon(.82)
        image.paste(disc,(110,130),disc)
        im.paste(image,mask=mask)
        d.ellipse((x-r,380-r,x+r,380+r),outline=FIRE,width=4)
        d.ellipse((110,130,610,630),outline=PAPER,width=1)
    elif key=="transition":
        return Image.composite(landscape(t,False),landscape(t,True),blinds(im.size,min(1,max(0,(t-.08)/.84))))
    else:
        for j,(x,y,r) in enumerate(particles(t,count=960)):
            dot(d,360+x,289+y,r,(GOLD,FIRE,PAPER,MINT)[j%4])
        dot(d,360,289,66*exp(-9*t),PAPER)
    return im


def illustration(key,t,frames):
    title,caption = NAMES[key]
    num = list(NAMES).index(key)+1
    im = Image.new("RGBA",(720,1280),INK)
    im.paste(artwork(key,t,max(2,frames)),(0,160))
    d = ImageDraw.Draw(im)
    text(d,(52,95),"AURA   /   MOTION ATLAS",24,PAPER,anchor="lm")
    text(d,(668,95),f"{num:02}   /   09",23,GOLD,anchor="rm")
    for y in (141,941):
        d.line((52,y,668,y),fill=SLATE,width=2)
    text(d,(50,1023),title,104,PAPER,"bold","lm")
    text(d,(54,1116),caption,25,MINT,anchor="lm")
    for i in range(9):
        x = 53+i*69
        d.line((x,1192,x+57,1192),fill=FIRE if i<num-1 else SLATE,width=6)
        if i==num-1:
            d.line((x,1192,x+57*t,1192),fill=FIRE,width=6)
    return im
