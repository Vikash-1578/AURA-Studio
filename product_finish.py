"""Apply restrained editorial type, synthetic fizz and cuts to local CGI frames."""
from array import array
from functools import lru_cache
import json
import math
import os
import random
import subprocess
import tempfile
import wave
from PIL import Image, ImageDraw
from night_art import font


@lru_cache(12)
def title(text, style, height, width):
    face = font(style, 160)
    layer = Image.new("L", (int(face.getlength(text))+120,360))
    ImageDraw.Draw(layer).text((50,0),text,fill=255,font=face)
    mask = layer.crop(layer.getbbox())
    return mask.resize((width,height),Image.Resampling.LANCZOS)


def composite(im, cfg, frame):
    im = im.convert("RGB")
    w = im.width
    ratio = w/720
    def line(text, y, h, width, age, style="bold"):
        t = min(1, max(0, age/10))
        if not t:
            return
        p = 1-(1-t)**3
        mask = title(text, style, max(1,round(h*ratio)), max(1,round(width*ratio)))
        left, top = (w-mask.width)//2, round((y+20*(1-p))*ratio)
        im.paste(cfg["ink"],(left,top,left+mask.width,top+mask.height),
                 mask.point(lambda a: a*p))
    if frame <= cfg["shots"][0][1]:
        age = min(frame, cfg["shots"][0][1]-frame)
        line("B I Z   B L I T Z     /     P R O D U C T   0 1", 132, 15, 449, age, "mono")
    elif frame >= cfg["shots"][-1][0]:
        age = frame-cfg["shots"][-1][0]
        line("B I Z   B L I T Z     /     P R O D U C T   0 1", 133, 15, 449, age, "mono")
        line(cfg.get("headline","CITRUS, UNBOTTLED."),186,74,562,age-5)
    return im


def sound(path,cfg):
    # Non-musical effects only. Metallic contact, fizz and two camera passes.
    rate = 32000
    secs = cfg["frames"]/cfg["fps"]
    cuts = [(s[0]-1)/cfg["fps"] for s in cfg["shots"][1:]]
    rng = random.Random(952)
    audio = array("h")
    bass = soft = prev = 0.
    events = []
    for i in range(round(secs*rate)):
        t=i/rate
        noise=rng.uniform(-1,1)
        bass += .016*(noise-bass)
        soft += .16*(noise-soft)
        high=noise-prev
        prev=noise
        v=.045*bass
        dt=t-.34
        if dt>0:
            v += .12*high*math.exp(-dt*1.76)*min(1,dt*32)
            if dt<.45:
                v += .18*math.exp(-dt*21)*sum(math.sin(2*math.pi*k*dt) for k in (863,1610,2489))
        if rng.random()<.0009:
            events.append((t,rng.uniform(900,5200)))
        events = [(start,hz) for start,hz in events if t-start<.035]
        for start,hz in events:
            a=t-start
            v+=.045*math.sin(2*math.pi*hz*a*(1+a*6))*math.exp(-a*140)
        for cut in cuts:
            delta=t-cut
            if abs(delta)<.55:
                v += (.44*soft+1.3*bass)*math.exp(-65*(delta+.03)**2)
                if delta>=0:
                    v += .37*math.exp(-delta*16)*math.sin(2*math.pi*(96*delta-56*delta**2))
        audio.append(round(28000*min(1,t*7,(secs-t)*3)*max(-1,min(1,v))))
    with wave.open(str(path),"wb") as out:
        out.setparams((1,2,rate,0,"NONE","NONE"))
        out.writeframes(audio.tobytes())


def finish(cfg, folder):
    target = folder/"reel.mp4"
    if target.exists():
        raise ValueError("Preserve the existing reel or move it before exporting again")
    with tempfile.TemporaryDirectory(dir=folder) as tmp:
        from pathlib import Path
        wav = Path(tmp)/"effects.wav"
        output = Path(tmp)/"render.mp4"
        sound(wav,cfg)
        width = cfg["width"]
        cmd = ["ffmpeg","-v","error","-nostdin","-f","rawvideo","-pix_fmt","rgb24",
               "-s",f"{width}x{width*16//9}","-r",str(cfg["fps"]),"-i","pipe:0","-i",str(wav),
               "-c:v","libx264","-crf","15","-preset","veryfast","-pix_fmt","yuv420p",
               "-c:a","aac","-b:a","128k","-movflags","+faststart",str(output)]
        with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
            try:
                for n in range(1,cfg["frames"]+1):
                    with Image.open(folder/f"frame-{n:04}.png") as im:
                        proc.stdin.write(composite(im,cfg,n).tobytes())
                proc.stdin.close()
                if proc.wait(timeout=120):
                    raise ValueError("Encoding failed")
            finally:
                if proc.poll() is None:
                    proc.kill()
        streams = json.loads(subprocess.check_output(["ffprobe","-v","error","-count_frames",
            "-show_entries","stream=codec_name,nb_read_frames,duration,width,height","-of","json",
            str(output)],timeout=120))["streams"]
        video, audio = streams
        if (video["codec_name"] != "h264" or int(video["nb_read_frames"]) != cfg["frames"]
                or video["width"] != width or video["height"] != width*16//9
                or audio["codec_name"] != "aac" or abs(float(audio["duration"])-float(video["duration"]))>.05):
            raise ValueError("Export failed stream validation")
        if os.name == "nt":
            os.rename(output,target)
        else:
            os.link(output,target)
