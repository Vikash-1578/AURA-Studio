"""Original, deliberately exaggerated eclipse diagrams. No external media."""
from functools import lru_cache
from math import cos, pi
from PIL import Image, ImageDraw
import numpy as np
from night_art import font

GOLD = "#ffbb61"
WHITE = "#fff4dd"
TITLES = {"eclipse":"Solar eclipse", "new-moon":"New moon", "tilt":"A tilted orbit",
          "miss":"The shadow misses", "aligned":"The shadow lands"}


@lru_cache(1)
def backdrop():
    y, x = np.mgrid[:1280,:720]
    rng = np.random.default_rng(18)
    cloud = np.exp(-((x+0.64*y-760)/230)**2)
    sky = np.array([6,10,22])+cloud[...,None]*[6,15,24]+rng.normal(0,1,(1280,720,1))
    im = Image.fromarray(sky.clip(0,255).astype("uint8")).convert("RGBA")
    d = ImageDraw.Draw(im)
    for x,y,b in rng.integers([0,0,50],[720,1280,213],(980,3)):
        d.point((x,y),(b,b,b+30))
        if b>207:
            d.line((x-2,y,x+2,y),WHITE)
            d.line((x,y-2,x,y+2),WHITE)
    return im


@lru_cache(6)
def body(kind, radius):
    n = radius*2 if kind=="sun" else radius+12
    y,x = np.mgrid[-n:n,-n:n]/radius
    r = np.hypot(x,y)
    theta = np.arctan2(y,x)
    noise = np.random.default_rng(21).normal(0,1,r.shape)
    if kind=="sun":
        rays = .65+.15*np.sin(19*theta)+.11*np.cos(31*theta)+.08*np.sin(117*theta)
        alpha = np.where(r<=1,1,np.exp(-np.maximum(0,r-1)*5/rays))
        heat = np.clip(.46+.13*noise+.41*r**4,0,1)
        rgb = np.stack([255+0*r,92+157*heat,23+178*heat**3],axis=-1)
    else:
        z = np.sqrt(np.maximum(0,1-r*r))
        light = np.clip(.33*z-.85*y-.19*x,0,1)
        if kind=="earth":
            land = np.sin(8*x+np.sin(13*y))+np.cos(10*y+3*x)+noise*.12
            base = np.where((land>.42)[...,None],[87,179,164],[30,104,182])
            rgb = [5,18,37]+base*light[...,None]+(r**12*light)[...,None]*[75,105,90]
        else:
            rgb = [9,12,23]+(light*(134+noise*13))[...,None]*[1,.93,.82]
        alpha = np.clip((1-r)*radius,0,1)
    return Image.fromarray(np.dstack((rgb,255*alpha)).clip(0,255).astype("uint8"))


def frame(key, t):
    im = backdrop().copy()
    d = ImageDraw.Draw(im)
    u = .5-.5*cos(pi*t)
    def label(x,y,s,size=23,color=WHITE,style="mono"):
        face = font(style,size)
        if face.getlength(s)>620:
            face = font(style,int(size*620/face.getlength(s)))
        d.text((x,y),s,font=face,fill=color,anchor="mm")
    def place(name,r,x,y):
        img = body(name,r)
        im.alpha_composite(img,(round(x)-img.width//2,round(y)-img.height//2))
    label(360,106,"V E R I O V A    /    ASTRONOMY",22,GOLD)
    d.line((75,151,645,151),"#58606a")
    label(360,241,TITLES[key],64,WHITE,"serif")
    if key=="eclipse":
        place("sun",222,360,644)
        x = round(145+215*u)
        d.ellipse((x-220,425,x+220,865),"#060916")
        label(360,1035,"WHY NOT EVERY NEW MOON?",29,GOLD)
    elif key=="tilt":
        d.line((44,670,676,670),"#748392",2)
        orbit = Image.new("RGBA",(720,520))
        ImageDraw.Draw(orbit).ellipse((50,189,670,331),outline=GOLD,width=3)
        im.alpha_composite(orbit.rotate(16,resample=Image.Resampling.BICUBIC),(0,410))
        place("earth",106,360,670)
        a = pi*(1+.94*t)
        from math import sin
        place("moon",30,360+298*cos(a)+20*sin(a),670-85*cos(a)+68*sin(a))
        label(360,972,"MOON'S ORBIT",25,GOLD)
    else:
        x = round({"new-moon":310+50*u,"miss":440+40*u,"aligned":479-119*u}[key])
        d.line((360,397,360,926),"#788898",1)
        end = round(360+(x-360)*2.25)
        shade = Image.new("RGBA",im.size)
        sd = ImageDraw.Draw(shade)
        sd.polygon([(x-32,635),(x+32,635),(end+85,974),(end-85,974)],(0,0,6,155))
        sd.line((x,635,end,974),GOLD,2)
        place("sun",93,360,365+42)
        place("earth",91,360,920)
        im.alpha_composite(shade)
        place("moon",32,x,635)
        label(152,407,"SUN",22,GOLD)
        label(158,635,"MOON")
        label(155,920,"EARTH")
    label(360,1122,"SCHEMATIC   /   NOT TO SCALE" if key!="eclipse" else "THE SKY FILES",19,"#a1bccb")
    d.line((76,1178,644,1178),"#47576b",2)
    d.line((76,1178,76+568*t,1178),GOLD,3)
    return im
