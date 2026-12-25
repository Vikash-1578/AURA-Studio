"""Render editorial overlays separately so the .blend remains editable."""
import json
import subprocess
import tempfile
from pathlib import Path
from PIL import Image, ImageDraw
from night_art import font

LABELS = [
    ("TRIM",161,229,55,136),
    ("CONE",468,350,548,289),
    ("VOICE COIL",302,596,45,520),
    ("BASKET",553,753,517,849),
    ("MAGNET",264,1000,52,1073)
]


def source_frame(frame):
    if not 1<=frame<=240:
        raise ValueError("Invalid edit frame")
    return frame if frame<=90 else 90 if frame<=138 else frame-48


def annotate(image,frame):
    im=image.convert("RGB")
    w,h=im.size
    scale=w/720
    d=ImageDraw.Draw(im)
    white="#fff7e7"
    orange="#ff702d"
    navy="#091524"
    def point(x,y):
        return round(x*scale),round(y*scale)
    def word(x,y,text,size,fill=white,style="mono",anchor="mm"):
        d.text(point(x,y),text,font=font(style,max(8,round(size*scale))),fill=fill,anchor=anchor,
               stroke_width=max(1,round(scale)),stroke_fill=navy)
    def panel(x,y,r,b):
        d.rounded_rectangle([point(x,y),point(r,b)],radius=round(7*scale),fill=navy)
    if 75<=frame<=153:
        word(360,68,"P U L S E   /   EXPLODED VIEW",24)
        for j,(name,px,py,x,y) in enumerate(LABELS):
            if frame<76+3*j or frame>152-2*j:
                continue
            length=round(font("mono",round(25*scale)).getlength(name)/scale)+32
            edge=x+length/2
            d.line([point(px,py),point(edge,py),point(edge,y)],fill=white,width=max(1,round(2*scale)))
            d.ellipse([point(px-6,py-6),point(px+6,py+6)],fill=orange,outline=white,width=2)
            panel(x,y-22,x+length,y+22)
            word(edge,y,name,25)
        word(360,1198,"05 PARTS    /    SCHEMATIC",22)
    elif frame<=36:
        panel(48,76,407,125)
        word(228,100,"AURA   /   SOUND LAB   01",22)
        word(360,1090,"PULSE",109,white,"bold")
        word(360,1179,"INSIDE A LOUDSPEAKER",27)
    elif frame>=193:
        word(360,113,"CONE IN MOTION",60,white,"bold")
        word(360,183,"SLOW MOTION   /   ILLUSTRATION",22)
        panel(74,1097,646,1196)
        word(360,1130,"The coil moves the cone.",28)
        word(360,1166,"The cone moves air.",28,orange)
    return im


def finish(folder):
    from sound_design import mix
    dest=folder/"reel.mp4"
    if dest.exists():
        raise ValueError("Preserve the existing reel")
    with tempfile.TemporaryDirectory(dir=folder) as temp:
        tmp=Path(temp)
        mix(Path(__file__).parent/"examples/pulse-sound.json",folder,tmp/"audio")
        output=tmp/"reel.mp4"
        cmd=["ffmpeg","-v","error","-nostdin","-f","rawvideo","-pix_fmt","rgb24",
             "-s","720x1280","-r","24","-i","pipe:0","-i",str(tmp/"audio/master.wav"),
             "-c:v","libx264","-crf","15","-preset","veryfast","-pix_fmt","yuv420p",
             "-c:a","aac","-b:a","224k","-movflags","+faststart",str(output)]
        with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
            try:
                for n in range(1,241):
                    with Image.open(folder/f"frame-{source_frame(n):04}.png") as frame:
                        im=annotate(frame,n)
                        if n==96:
                            im.save(tmp/"parts.png")
                        proc.stdin.write(im.tobytes())
                proc.stdin.close()
                if proc.wait(timeout=90):
                    raise ValueError("Video encoding failed")
            finally:
                if proc.poll() is None:
                    proc.kill()
        streams=json.loads(subprocess.check_output(["ffprobe","-v","error","-count_frames",
            "-show_streams","-of","json",str(output)],timeout=90))["streams"]
        if len(streams)!=2 or int(streams[0]["nb_read_frames"])!=240 or any(
                abs(float(st["duration"])-10)>.01 for st in streams):
            raise ValueError("Stream validation failed")
        if not (folder/"parts.png").exists():
            (tmp/"parts.png").rename(folder/"parts.png")
        output.rename(dest)
