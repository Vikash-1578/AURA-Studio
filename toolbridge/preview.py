"""Original robot drawn around Rigby world-space joints. Render to a silent MP4."""
from math import cos, sin, pi
import json
import subprocess
import tempfile
from pathlib import Path


def draw(frame):
    from PIL import Image, ImageDraw
    im=Image.new("RGB",(1080,1080),"#ffe7b0")
    d=ImageDraw.Draw(im)
    def oval(x,y,w,h,fill,edge=None,width=3):
        d.ellipse(tuple(round(3*k) for k in (x-w,y-h,x+w,y+h)),fill,edge,width*3)
    def box(x,y,w,h,r,col,edge=None):
        d.rounded_rectangle(tuple(round(3*k) for k in (x-w,y-h,x+w,y+h)),r*3,col,edge,9)
    def link(a,b,w,col):
        d.line([tuple(round(k*3) for k in pt) for pt in (a,b)],col,w*3)
        for x,y in [a,b]:
            oval(x,y,w/2,w/2,col)
    ink,teal,light,red,white="#182d40","#25adab","#86e0ca","#ff6948","#fffbdf"
    t=frame["t"]
    y=194+3*sin(t*2*pi)
    x=187
    oval(192,132,138,138,"#fff2ce")
    box(180,329,185,50,0,"#f8bd76")
    oval(x,295,87,8,"#db905b")
    for u in (-1,1):
        link((x+u*22,240),(x+u*27,280),19,ink)
        box(x+u*30,281,20,12,9,teal,ink)
        box(x+u*30,290,21,4,3,ink)
    link((141,y-7),(122,y+36),18,ink)
    oval(121,y+39,12,14,red,ink)
    def point(key):
        a,b=frame[key]
        return x+a,y-b+10
    a,b,c=map(point,("arm","elbow","tip"))
    for start,end in [(a,b),(b,c)]:
        link(start,end,17,ink)
        link(start,end,10,light)
    oval(*b,10,10,teal,ink)
    for dx,dy in [(-13,-9),(-5,-18),(5,-19),(14,-13)]:
        tip=(c[0]+dx,c[1]+dy)
        link(c,tip,10,ink)
        link(c,tip,5,red)
    oval(*c,12,12,red,ink)
    box(x,y+13,51,48,24,teal,ink)
    box(x,y+12,34,29,15,light)
    box(x,y+16,18,9,8,ink)
    for j,col in enumerate([red,"#ffcc55",white]):
        oval(x-10+10*j,y+16,3,3,col)
    link((x,y-100),(x+5*cos(6*t),y-132),6,ink)
    oval(x+5*cos(6*t),y-132,9,9,red,ink)
    box(x,y-58,81,18,9,red,ink)
    box(x,y-58,70,48,30,teal,ink)
    box(x,y-63,67,41,28,light)
    box(x,y-57,58,32,23,ink)
    for u in (-1,1):
        oval(x+u*23-3,y-61,5,1 if .43<t<.54 or 2.4<t<2.53 else 9,white)
        oval(x+u*36,y-47,5,2,red)
    d.arc(tuple(round(k*3) for k in (x-9,y-54,x+9,y-41)),0,180,white,8)
    bx,by=frame["ball"]
    bx,by=180+180*bx,180-180*by
    oval(bx,295,18,3,"#db905b")
    oval(bx,by,14,14,red,ink)
    oval(bx-4,by-5,4,3,white)
    return im.resize((720,720),Image.Resampling.LANCZOS)


def render(frames,dest):
    if len(frames)!=90 or frames[0]["tip"]==frames[15]["tip"]:
        raise ValueError("Missing rig motion")
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        for i,f in enumerate(frames):
            draw(f).save(Path(tmp)/f"{i:03}.png")
        cmd=["ffmpeg","-v","error","-nostdin","-n","-framerate","30","-i",str(Path(tmp)/"%03d.png"),
             "-pix_fmt","yuv420p","-c:v","libx264","-crf","16","-movflags","+faststart",str(dest)]
        if subprocess.run(cmd,timeout=90).returncode:
            raise ValueError("MP4 encode failed")
    return dict(output=str(dest),frames=len(frames),fps=30)
