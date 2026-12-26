"""Original orbit poster. Only scalar style measurements enter the drawing."""
from math import cos, sin, pi
import re
from PIL import Image, ImageDraw, ImageColor
from night_art import font


def validate(layer):
    if (layer["pace"] not in ("glide","sweep") or type(layer["top"]) is not int or
            not 115<=layer["top"]<=225 or not re.fullmatch("#[0-9a-fA-F]{6}",layer["base"])):
        raise ValueError("Invalid orbit study controls")


def draw(layer,t):
    base = ImageColor.getrgb(layer["base"])
    light = sum(a*b for a,b in zip(base,(.299,.587,.114)))>137
    ink,spot = ("#111a32","#a3291b") if light else ("#fff6de","#ff8747")
    im = Image.new("RGBA",(720,1280),base)
    d = ImageDraw.Draw(im)
    def label(y,s,size,style="mono"):
        face = font(style,size)
        if face.getlength(s)>610:
            face = font(style,int(size*610/face.getlength(s)))
        d.text((360,y),s,font=face,anchor="mm",fill=ink)
    sweep = layer["pace"]=="sweep"
    u = (1-cos(pi*t))/2
    phase = u*(1.15 if sweep else .32)
    label(layer["top"],"ORBIT",118,"bold")
    label(layer["top"]+94,"01    /    MOTION STUDIES",22)
    for i in range(4):
        theta = .31*i-.77+phase*.36
        def point(a):
            x,y = 271*cos(a), (82+29*i)*sin(a)
            return (360+x*cos(theta)-y*sin(theta),683+x*sin(theta)+y*cos(theta))
        d.line([point(j*pi/128) for j in range(257)],fill=ink,width=3)
        x,y = point(i*1.72+phase*pi*(1+i*.14))
        r = 13+4*i
        d.ellipse((x-r,y-r,x+r,y+r),fill=spot,outline=ink,width=3)
    r = 45+u*(65 if sweep else 14)
    d.ellipse((360-r,683-r,360+r,683+r),fill=spot)
    d.line((83,1081,637,1081),ink,2)
    d.line((83,1081,83+554*u,1081),spot,7)
    label(1146,"A U R A    /    F I E L D   N O T E S",19)
    return im
