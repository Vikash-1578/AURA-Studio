"""Original cut-paper illustrations for the Veriova lunar study."""
from functools import lru_cache
from PIL import Image, ImageDraw, ImageChops, ImageOps
from array import array
import math
import random
import wave
from motion import edge
from night_art import pine, font

INK = "#101d30"
RED = "#e24b31"
BONE = "#f6e8c7"
S = 500


@lru_cache(1)
def surface():
    rng = random.Random(64)
    area = (S,S)
    texture = Image.new("L",area,160)
    for n, blend in [(8,.68),(24,.29),(70,.20),(245,.20),(500,.13)]:
        grid = Image.frombytes("L",(n,n),rng.randbytes(n*n))
        texture = Image.blend(texture,grid.resize(area,Image.Resampling.BICUBIC),blend)
    texture = texture.point(lambda v: (v-118)*2.8+162)
    d = ImageDraw.Draw(texture)
    for _ in range(1900):
        x,y = rng.randrange(S),rng.randrange(S)
        r = max(1,int(rng.random()**9*13))
        v = texture.getpixel((x,y))
        d.ellipse((x-r,y-r,x+r,y+r),outline=min(255,v+42),width=2)
        d.ellipse((x-r,y-r-1,x+r,y+r-1),outline=max(0,v-38))
    day = ImageOps.colorize(texture,"#635346","#fff4d4",blackpoint=16,whitepoint=183)
    night = ImageOps.colorize(texture,"#122034","#334158")
    disk = Image.new("L",area)
    ImageDraw.Draw(disk).ellipse((0,0,S-1,S-1),fill=255)
    return day,night,disk


def moon(phase):
    # Fraction of the visible disk in sunlight. Waxing on the right.
    if not 0 <= phase <= 1:
        raise ValueError("Phase must be between 0 and 1")
    day,night,disk = surface()
    mask = Image.new("L",day.size)
    draw = ImageDraw.Draw(mask)
    for y in range(S):
        half = math.sqrt(250**2-(y-249.5)**2)
        x = round(250+half*(1-2*phase))
        if phase:
            draw.line((x,y,S,y),fill=255)
    im = Image.composite(day,night,mask)
    im.putalpha(disk)
    return im


@lru_cache(12)
def illustration(design):
    rng = random.Random(334)
    im = Image.new("RGBA",(900,1420))
    d = ImageDraw.Draw(im)
    if design == "stars":
        for _ in range(950):
            x,y = rng.randrange(900),rng.randrange(1420)
            r = rng.choice([0,0,0,1,1,2])
            d.ellipse((x-r,y-r,x+r+1,y+r+1),fill=rng.choice(["#495d74","#758498","#d7c7aa"]))
        for x,y in [(180,510),(762,648),(160,897),(686,865),(780,298),(246,1031)]:
            d.polygon([(x,y-14),(x+2,y-2),(x+10,y),(x+2,y+2),(x,y+14),(x-2,y+2),(x-10,y),(x-2,y-2)],fill=BONE)
    elif design == "orbit":
        for r in (274,314):
            d.ellipse((450-r,710-r,450+r,710+r),outline="#626879",width=1)
        for a in range(0,360,3):
            u,v = math.cos(math.radians(a)), math.sin(math.radians(a))
            r = 295 if a%30==0 else 303
            d.line((450+u*r,710+v*r,450+u*314,710+v*314),fill="#a7abaf",width=2)
        d.ellipse((705,529,725,549),fill=RED)
    elif design == "ground":
        for k,c in enumerate(["#768597","#344557","#081522"]):
            pts = [(x,1190+85*k+int(62*math.cos(x/81+k))+v) for x,v in enumerate(edge(900,k))]
            d.polygon([(0,1420)]+pts+[(900,1420)],fill=c)
            d.line(pts,fill=BONE,width=4)
        for _ in range(80):
            x=rng.randint(0,900)
            pine(d,x,1398,rng.randint(110,325) if x<290 or x>650 else rng.randint(60,160),"#07121d",rng)
        # A small hilltop observatory.
        d.rectangle((340,1185,493,1372),fill="#091422")
        d.pieslice((340,1112,493,1263),180,360,fill="#091422",outline=BONE,width=3)
        d.line((420,1156,489,1089),fill="#091422",width=21)
        d.line((476,1086,495,1104),fill=RED,width=8)
        for x in range(365,478,30):
            d.rectangle((x,1214,x+12,1244),fill="#ffc064")
    elif design == "ribbon":
        im = Image.new("RGBA",(620,140))
        top = [(x,15+v*.36) for x,v in enumerate(edge(620,1))]
        bottom = [(x,125+v*.32) for x,v in enumerate(edge(620,2))]
        d = ImageDraw.Draw(im)
        d.polygon(top+bottom[::-1],fill=RED)
        d.line(bottom,fill=BONE,width=3)
    elif design == "sun":
        d.ellipse((700,512,1096,908),fill=RED)
        for y in range(534,900,44):
            x = 691
            tip = 400 + round(math.sqrt(max(0,188**2-(y-710)**2)))
            d.line((x,y,tip,y),fill=RED,width=3)
            d.polygon([(tip,y),(tip+14,y-7),(tip+14,y+7)],fill=RED)
        for x in range(132,769,24):
            d.point((x,1010),fill=INK)
    elif design == "phases":
        for j,phase in enumerate([.04,.21,.5,.79,1]):
            x=210+j*120
            im.alpha_composite(moon(phase).resize((88,88),Image.Resampling.LANCZOS),(x-44,666))
            d.line((x,776,x,784),fill=RED,width=3)
    elif design == "grid":
        for y in range(0,1420,30):
            for x in range(0,900,30):
                d.point((x,y),fill="#bdaf95")
        for x in [148,752]:
            d.line((x,179,x,1235),fill="#c8bda1")
    else:
        raise ValueError("Unknown illustration")
    return im


def paper_sound(path, seconds):
    rng = random.Random(404)
    data = array("h")
    low = last = 0
    for n in range(round(seconds*24000)):
        t=n/24000
        v=rng.uniform(-1,1)
        low += .015*(v-low)
        noise = v-last
        last = v
        air = .16*low
        for start in (0.32,4.24,8.26,10.82):
            dt = t-start
            if abs(dt) < .32:
                air += (.105*noise+.69*low)*math.exp(-54*dt*dt)*(.68+.32*math.sin(260*t))
            if 0 < dt < .15:
                air += .32*math.exp(-dt*36)*math.sin(dt*480)
        data.append(round(26000*min(t*4,1,(seconds-t)*2)*air))
    with wave.open(str(path),"wb") as out:
        out.setparams((1,2,24000,0,"NONE","NONE"))
        out.writeframes(data.tobytes())
