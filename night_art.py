"""Original Alpine poster illustration and a synthetic railway sound effect."""
from functools import lru_cache
import math
import random
import wave
from array import array
from PIL import Image, ImageDraw, ImageFont


@lru_cache(8)
def picture(path):
    with Image.open(path) as im:
        return im.convert("RGBA")


def font(style, size):
    candidates = {"bold": ["impact.ttf", "DejaVuSans-Bold.ttf"],
                  "serif": ["georgiai.ttf", "DejaVuSerif-Italic.ttf"],
                  "mono": ["consolab.ttf", "DejaVuSansMono.ttf"]}
    for name in candidates[style]:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default(size)


def pine(d, x, y, h, ink, rng):
    d.line((x,y,x,y-h), fill=ink, width=max(1,int(h/42)))
    for k in range(13):
        a = y-h+h*k/17
        w = (k+3)*h/92
        for sign in (-1, 1):
            d.polygon([(x,a),(x+sign*w*rng.uniform(.72,1.12),a+h*.15),
                       (x,a+h*.105)], fill=ink)


@lru_cache(32)
def art(kind, look, text, size, color, style, tracking):
    rng = random.Random(97)
    dawn = look == "dawn"
    sizes = {"sky":(980,1520), "ridge":(1500,980), "forest":(1500,610),
             "bridge":(1620,620), "train":(1700,165)}
    if kind == "text":
        ft = font(style, size)
        widths = [ft.getlength(c) for c in text]
        im = Image.new("RGBA", (int(sum(widths)+tracking*len(text)+size),size*2))
        d = ImageDraw.Draw(im)
        x = size/3
        for c, width in zip(text, widths):
            d.text((x,0),c,font=ft,fill=color)
            x += width+tracking
        return im.crop(im.getbbox())
    w,h = sizes[kind]
    im = Image.new("RGBA",(w,h))
    d = ImageDraw.Draw(im)
    if kind == "sky":
        a,b = ((33,51,77),(245,148,103)) if dawn else ((5,14,32),(48,108,139))
        x,y,r = (430,845,189) if dawn else (604,742,137)
        from PIL import ImageFilter
        bg = Image.new("RGBA",(w,h))
        for sy in range(h):
            t = min(1,(sy/1030)**1.5)
            ImageDraw.Draw(bg).line((0,sy,w,sy),fill=tuple(round(u+(v-u)*t) for u,v in zip(a,b)))
        halo = Image.new("RGBA",im.size)
        ImageDraw.Draw(halo).ellipse((x-r,y-r,x+r,y+r),fill=(255,205,117,115))
        im = Image.alpha_composite(bg, halo.filter(ImageFilter.GaussianBlur(68)))
        d = ImageDraw.Draw(im)
        for _ in range(540):
            sx,sy = rng.randrange(w),rng.randrange(890)
            d.point((sx,sy),fill=rng.choice(["#92abba","#fff0c4","#607892"]))
        d.ellipse((x-r,y-r,x+r,y+r),fill="#ffde92" if dawn else "#fff0c8")
        for _ in range(60):
            dx,dy = rng.randint(-r,r),rng.randint(-r,r)
            if dx*dx+dy*dy < (r-16)**2:
                d.line((x+dx,y+dy,x+dx+12,y+dy),fill="#f6d898" if dawn else "#f7e4b8")
        for _ in range(26):
            sx,sy = rng.randrange(950),rng.randrange(645,900)
            d.polygon([(sx,sy),(sx+rng.randrange(70,230),sy+3),(sx+54,sy+5)],
                      fill="#eca082" if dawn else "#7194a6")
    elif kind == "ridge":
        rock = "#563f54" if dawn else "#173451"
        shadow = "#856077" if dawn else "#335e79"
        snow = "#ffd2a1" if dawn else "#b6d5de"
        for px,py,span in [(440,204,380),(825,252,345),(1080,168,350),(675,285,305),
                           (280,120,410),(1185,115,415),(505,235,440)]:
            left, right = px-span,px+span

            for sign in (-1,1):
                edge = [(px,py)]
                for i in range(1,62):
                    dx = i*span/61
                    edge.append((px+dx*sign,py+dx*.96+rng.randint(-10,11)))
                d.polygon(edge+[(edge[-1][0],h),(px,h)],fill=shadow if sign<0 else rock)
                for j in range(0,47):
                    ex,ey=edge[j]
                    depth = rng.randrange(18,118) * (1-j/55)
                    d.polygon([(ex,ey),edge[j+1],(ex+depth*.68,ey+depth),
                               (ex+depth*.22,ey+depth*.48)],fill=snow if sign<0 or j<11 else shadow)
            for _ in range(32):
                a=rng.randrange(0,210)
                d.line((px-a,py+a+30,px-a+48,py+a+101),fill=rock,width=rng.randrange(1,5))
        for _ in range(480):
            x=rng.randrange(w)
            pine(d,x,585+int(math.sin(x*.008)*45),rng.randrange(17,92),"#12273a",rng)
    elif kind == "bridge":
        d.rectangle((0,21,w,h),fill="#0c1929")
        for x in range(-90,w,180):
            d.ellipse((x+13,68,x+167,260),fill="#2a4153")
            d.ellipse((x+19,76,x+161,264),fill=(0,0,0,0))
            d.rectangle((x+19,169,x+161,h),fill=(0,0,0,0))
            for y in range(32,600,22):
                d.line((x+2,y,x+12,y),fill="#344454",width=2)
        for x in range(0,w,12):
            d.line((x,3,x,21),fill="#0e1827",width=2)
        for y,c in [(2,"#101b29"),(19,"#90adba"),(25,"#52687b")]:
            d.line((0,y,w,y),fill=c,width=3)
    elif kind == "forest":
        for i in range(2):
            ink = ["#10273a","#071522"][i]
            for _ in range(135):
                x = rng.randrange(w)
                y = int(430+math.cos((x-750)/140)*92+i*55)
                pine(d,x,y,rng.randrange(90,315),ink,rng)
                d.rectangle((x-25,y-15,x+25,h),fill=ink)
    elif kind == "train":
        for x in range(0,1490,249):
            d.rounded_rectangle((x,49,x+245,140),12,fill="#101a28")
            d.rounded_rectangle((x+3,57,x+242,127),5,fill="#b72828")
            d.rectangle((x+4,64,x+241,100),fill="#741e28")
            for j in range(8):
                u=x+14+j*28
                d.rounded_rectangle((u,69,u+19,94),3,fill=rng.choice(["#ffd87c","#ffedb7","#e39954"]))
                d.line((u+3,72,u+16,72),fill="#fff6ce",width=2)
            d.line((x+5,106,x+240,106),fill="#ffc36b",width=3)
            for u in (x+16,x+218):
                d.rectangle((u,112,u+13,121),fill="#ffdc9b")
                d.line((u,112,u+6,118,u+13,112),fill="#922832")
            d.text((x+85,110),"N I G H T   M A I L",font=font("mono",8),fill="#ffe2ac")
            d.rectangle((x+78,136,x+164,143),fill="#17232e")
            for u in (x+32,x+55,x+190,x+213):
                d.ellipse((u-12,130,u+12,154),fill="#09121c",outline="#566475",width=2)
                d.ellipse((u-4,138,u+4,146),fill="#465262")
            d.line((x+10,50,x+230,50),fill="#c2dce1",width=4)
        x=1494
        d.polygon([(x,136),(x,52),(x+125,52),(x+175,92),(x+193,135)],fill="#df392d")
        d.rectangle((x,122,x+191,140),fill="#711b26")
        d.polygon([(x+88,60),(x+123,60),(x+152,87),(x+88,87)],fill="#ffe6a0")
        d.rectangle((x+12,62,x+73,88),fill="#12202b")
        d.line((x,52,x+126,52),fill="#e1e6d9",width=5)
        d.line((x,105,x+178,105),fill="#ffbd53",width=4)
        for u in (x+28,x+53,x+125,x+150):
            d.ellipse((u-13,130,u+13,156),fill="#09121c",outline="#566475",width=2)
        d.ellipse((x+165,98,x+182,115),fill="#fff9d7")
        d.text((x+12,108),"N  0 7",font=font("mono",12),fill="#fff2c2")
    return im


def snow(im, frame, count):
    rng = random.Random(74)
    d = ImageDraw.Draw(im,"RGBA")
    for _ in range(count):
        x,y,r = rng.random()*750,rng.random()*1290,rng.choice([1,1,2,3])
        x = (x-frame*(.35+r*.4))%750
        y = (y+frame*(.9+r*.68))%1290
        d.line((x,y,x-r,y+r*1.6),fill=(246,249,246,85+r*27),width=r)


def rail(path, seconds):
    # Aperiodic wind and paired wheel impacts. No score or recorded samples.
    rng = random.Random(27)
    data = array("h")
    lo = mid = 0.
    for n in range(round(seconds*24000)):
        t=n/24000
        noise=rng.uniform(-1,1)
        lo=.977*lo+.023*noise
        mid=.8*mid+.2*noise
        strength=.18+.72*math.exp(-((t/seconds-.5)*5)**2)
        phase=t%.49
        hit=math.exp(-phase*48)+.72*math.exp(-((phase-.102)%.49)*53)
        sample=(lo*2.4+hit*mid*.88)*strength
        data.append(int(max(-1,min(1,sample))*22000*min(1,t*3,(seconds-t)*2)))
    with wave.open(str(path),"wb") as out:
        out.setparams((1,2,24000,0,"NONE","NONE"))
        out.writeframes(data.tobytes())
