"""Ideal no-slip comparison. Angles use radians and distances use metres."""
from math import sin, cos, radians, pi, sqrt
from PIL import Image, ImageDraw
from night_art import font

TRACK = 2.4
RADIUS = .235
FPS = 30
SCALE = 211
SLOW = 2.5
G = 9.81
CREAM, INK, LIME, FIRE = "#fff1d2","#0b2030","#dafa6a","#ff8250"


def state(frame,angle,inertia):
    if type(angle) not in (float,int) or not 8<=angle<=24 or inertia not in (.5,1):
        raise ValueError("Use an 8–24 degree slope and a disc or hoop")
    theta = radians(angle)
    a = G*sin(theta)/(1+inertia)
    finish = sqrt(2*TRACK/a)
    seconds = min(finish,max(0,(frame-18)/(FPS*SLOW)))
    distance = .5*a*seconds**2
    x = 95+SCALE*(distance*cos(theta)+RADIUS*sin(theta))
    y = SCALE*(distance*sin(theta)-RADIUS*cos(theta))
    return x,y,distance/RADIUS,seconds,finish


def label(d,x,y,text,size,col=CREAM,style="mono",anchor="lm"):
    face=font(style,size)
    if face.getlength(text)>610:
        face=font(style,int(size*610/face.getlength(text)))
    d.text((x,y),text,font=face,fill=col,anchor=anchor)


def frame(n,angle):
    im=Image.new("RGBA",(720,1280),INK)
    d=ImageDraw.Draw(im)
    label(d,50,83,"AURA    /    PHYSICS LAB     01",24,LIME)
    d.line((50,126,670,126),fill="#456174",width=2)
    label(d,50,201,"WHICH IS FASTER?",86,CREAM,"bold")
    label(d,52,289,f"{angle}° slope   /   2.4 m   /   No slip",25)
    theta=radians(angle)
    for i,(body,k,col) in enumerate([("SOLID DISC",.5,LIME),("THIN HOOP",1,FIRE)]):
        base=510+i*365
        x,y,rot,t,end=state(n,angle,k)
        y+=base
        label(d,50,base-136,body,40,col,"bold")
        label(d,670,base-136,f"{t:.2f} s",34,col,"mono","rm")
        def xy(s):
            return 95+SCALE*s*cos(theta),base+SCALE*s*sin(theta)
        d.line([xy(-.16),xy(TRACK+.25)],fill=CREAM,width=4)
        for j in range(13):
            a,b=xy(j*.2)
            d.line((a,b+3,a-7,b+16),fill="#82a1af",width=2)
        a,b=xy(TRACK)
        d.line((a,b,a+9,b-24),fill=col,width=4)
        r=RADIUS*SCALE
        d.ellipse((x-r,y-r,x+r,y+r),fill=col)
        if i:
            d.ellipse((x-r+10,y-r+10,x+r-10,y+r-10),fill=INK)
        for j in range(3):
            u=rot+2*pi*j/3
            d.line((x,y,x+.8*r*cos(u),y+.8*r*sin(u)),fill=col if i else INK,width=4)
        d.ellipse((x-8,y-8,x+8,y+8),fill=CREAM,outline=INK,width=2)
        xx,yy=x+.84*r*cos(rot),y+.84*r*sin(rot)
        d.ellipse((xx-7,yy-7,xx+7,yy+7),fill=CREAM,outline=INK,width=2)
    done=state(n,angle,1)[3]>=state(n,angle,1)[4]
    d.rounded_rectangle((47,1098,673,1224),radius=20,fill="#18384d")
    label(d,360,1140,"SOLID DISC WINS" if done else "SAME MASS AND RADIUS",33,LIME,"bold","mm")
    label(d,360,1187,"Less rotational inertia" if done else "2.5x slow motion  /  model time",23,CREAM,"mono","mm")
    return im
