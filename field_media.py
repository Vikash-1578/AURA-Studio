"""Generic source-backed photo and silent footage plates."""
from functools import lru_cache
import shutil
from fieldwork import local,digest,require_rights,readable,TYPES

CLIPS = (".mp4",".mov",".webm",".mkv")


def snapshot(beats,src,out):
    for b in beats:
        if "media" not in b:
            continue
        m = b["media"]
        require_rights(m)
        p = local(src,m["file"])
        if p.suffix.lower() not in TYPES or p.stat().st_size>250_000_000 or digest(p)!=m.get("sha256"):
            raise ValueError("Media changed. Rebuild and review the bundle.")
        readable(p)
        dest = out/p.name
        if dest.exists() and dest.suffix.lower() not in TYPES:
            raise ValueError("Reserved asset name")
        if not dest.exists():
            shutil.copyfile(p,dest)
        if digest(dest)!=m["sha256"]:
            raise ValueError("Inconsistent media snapshot")


def plan(board,beats):
    missing = []
    for shot,b in zip(board["shots"],beats,strict=True):
        if "media" in b:
            m = b["media"]
            shot.update(visual="field",selection="licensed media",title=m["heading"],medium=m["kind"],
                        action="Show the credited source",asset=m["file"],camera="hold",
                        rationale="Shot-specific media selected in the reviewed brief",
                        plate=dict(kind="field",media=m))
        elif "visual" not in b and shot["visual"] in ("clock","lens","echo","fork"):
            missing.append(shot["id"]+" "+shot["text"][:55])
    if missing:
        raise ValueError("Missing relevant visual. Add media or choose an explicit visual for "+", ".join(missing))


@lru_cache(4)
def still(path):
    from PIL import Image,ImageOps
    with Image.open(path) as im:
        img = ImageOps.exif_transpose(im).convert("RGBA")
        bg = Image.new("RGB",img.size,"white")
        bg.paste(img,mask=img.getchannel("A"))
        bg.thumbnail((1600,1800))
        return bg


@lru_cache(2)
def clip(path):
    import cv2
    # Only open local containers via FFmpeg with no remote protocols or playlists.
    from video_analysis import run
    import numpy as np
    raw = run(["ffmpeg","-nostdin","-v","error","-protocol_whitelist","file",
               "-format_whitelist","mov,mp4,m4a,3gp,3g2,mj2,matroska,webm","-i",str(path),
               "-map","0:V:0","-t","12","-vf",
               "fps=15,scale=720:720:force_original_aspect_ratio=decrease",
               "-frames:v","180","-c:v","mjpeg","-q:v","3","-f","image2pipe","pipe:1"])
    parts = [p+b"\xff\xd9" for p in raw.split(b"\xff\xd9")[:-1]]
    if not parts or cv2.imdecode(np.frombuffer(parts[0],np.uint8),cv2.IMREAD_COLOR) is None:
        raise ValueError("No usable video frames")
    return parts


def frame(m,t,folder):
    from PIL import Image,ImageDraw,ImageOps,ImageFilter
    from io import BytesIO
    from night_art import font
    path = local(folder,m["file"])
    u = t*t*(3-2*t)
    if path.suffix.lower() in CLIPS:
        frames = clip(path)
        src = Image.open(BytesIO(frames[round(t*(len(frames)-1))])).convert("RGB")
    else:
        src = still(path)
    dark,cream,gold = "#07131d","#fff7e6","#ffbd65"
    bg = ImageOps.fit(src,(72,128)).filter(ImageFilter.GaussianBlur(6)).resize((720,1280))
    im = Image.blend(Image.new("RGB",bg.size,dark),bg,.26)
    if m["kind"] in ("archive","context","illustration","reconstruction"):
        # Keep a full view for maps. Other shots can opt out of this camera crop.
        if m.get("framing","fill")=="fill":
            width = round(744+86*u)
            plate = ImageOps.fit(src,(width,round(width*1.04)),method=Image.Resampling.LANCZOS,
                                 centering=(.45+.10*u,.5))
            left = (width-720)//2
            top = (plate.height-694)//2
            plate = plate.crop((left,top,left+720,top+694))
            band = Image.new("L",(1,694))
            band.putdata([min(255,round(255*min(y,693-y)/74)) for y in range(694)])
            im.paste(plate,(0,341),band.resize(plate.size))
    draw = ImageDraw.Draw(im)
    def label(x,y,s,size,style="mono",color=cream,width=610):
        f = font(style,size)
        if f.getlength(s)>width:
            f = font(style,max(9,int(size*width/f.getlength(s))))
        draw.text((x,y),s,fill=color,font=f,anchor="lm")
    label(56,104,m["kind"].upper()+"   /   FIELD NOTES",22,color=gold)
    draw.line((56,148,664,148),gold,2)
    label(54,249,m["heading"],68,"serif")
    label(57,330,m.get("caption",""),23,color=gold)
    if m["kind"]=="map" or m.get("framing")=="fit":
        w = round(632+62*u)
        picture = ImageOps.contain(src,(w,625),method=Image.Resampling.LANCZOS)
        picture = ImageOps.expand(picture,3,cream)
        im.paste(picture,((720-picture.width)//2,688-picture.height//2))
    draw.line((56,1040,664,1040),"#728086",1)
    draw.line((56,1040,56+608*t,1040),gold,3)
    label(56,1096,m["credit"][:66],21)
    label(56,1142,m["license"][:60],19,color=gold)
    return im.convert("RGBA")
