"""Use a checked AURA GPU timeline and its local audio for a Cycles product cut."""
import argparse
import json
from pathlib import Path
import subprocess
import tempfile

from PIL import Image, ImageDraw, ImageFilter
import production
from creative import BENCH
from workbench import captions


def describe(spec,samples,setting="slate"):
    if setting not in ("slate","workshop"):
        raise ValueError("Choose slate or workshop")
    if spec["fps"]!=30 or not 1<=samples<=256:
        raise ValueError("Expected 30 fps and 1–256 samples")
    shots=[]
    for scene in spec["scenes"]:
        art, = scene["layers"]
        if (art["kind"]!="bench" or art["preset"] not in BENCH
                or scene.get("camera") or scene.get("treatment","original")!="original"):
            raise ValueError("Use a single ungraded workbench layer with its internal camera")
        shots.append(dict(name=art["preset"],frames=scene["frames"]))
    return dict(shots=shots,samples=samples,preview=[],set=setting)


def product_captions(frame,layer,f,count):
    """Darken only the area beneath visible words on reflective surfaces."""
    overlay=Image.new("RGBA",(frame.width,280))
    captions(overlay,layer,f,count)
    box=overlay.getbbox()
    if not box:
        return
    x,y,r,b=box
    mask=Image.new("L",overlay.size)
    ImageDraw.Draw(mask).rounded_rectangle((x-18,y-7,r+18,b+8),14,198)
    mask=mask.filter(ImageFilter.GaussianBlur(7))
    frame.paste((5,10,16),(0,0,*overlay.size),mask)
    frame.paste(overlay,(0,0),overlay)


def encode(spec,folder,source,output,clean=False):
    total=sum(s["frames"] for s in spec["scenes"])
    if output.exists() or output.suffix.lower()!=".mp4":
        raise ValueError("Use a new MP4 destination")
    if not all((folder/f"image-{i:04}.png").is_file() for i in range(1,total+1)):
        raise ValueError("Incomplete Cycles frames")
    args=["ffmpeg","-nostdin","-v","error","-n","-f","rawvideo","-pix_fmt","rgb24",
          "-s","720x1280","-r","30","-i","pipe:0","-i",source,"-map","0:v","-map","1:a:0",
          "-vf","hqdn3d=1.1:0.9:1.8:1.3","-c:v","libx264","-preset","fast","-crf","15",
          "-pix_fmt","yuv420p","-c:a","copy","-movflags","+faststart"]
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        staged=Path(tmp)/"preview.mp4"
        with subprocess.Popen([*args,staged],stdin=subprocess.PIPE) as proc:
            index=0
            for scene in spec["scenes"]:
                for f in range(scene["frames"]):
                    index+=1
                    with Image.open(folder/f"image-{index:04}.png") as src:
                        if src.size!=(720,1280):
                            raise ValueError("Wrong image size")
                        frame=src.convert("RGB")
                    if not clean:
                        product_captions(frame,scene["layers"][0],f,scene["frames"])
                    proc.stdin.write(frame.tobytes())
            proc.stdin.close()
            if proc.wait():
                raise ValueError("Encoding failed")
        streams=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams",
                                                   "-of","json",staged]))["streams"]
        if int(streams[0]["nb_frames"])!=total or any(abs(float(s["duration"])-total/30)>.04 for s in streams):
            raise ValueError("Wrong frame count or audio duration")
        import os
        if os.name=="nt":
            os.rename(staged,output)
        else:
            os.link(staged,output)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ("timeline","source","output"):
        parser.add_argument(key,type=Path)
    parser.add_argument("--samples",type=int,default=10)
    parser.add_argument("--set",choices=("slate","workshop"),default="slate")
    parser.add_argument("--clean",action="store_true",help="Omit caption overlays")
    args=parser.parse_args()
    spec=production.load(args.timeline)
    job=describe(spec,args.samples,args.set)
    if args.output.exists() or not args.source.is_file():
        raise ValueError("Supply the matching local MP4 and a new output path")
    with tempfile.TemporaryDirectory(dir=args.output.parent) as tmp:
        folder=Path(tmp).resolve()
        (folder/"job.json").write_text(json.dumps(job))
        subprocess.run(["blender","-b","--factory-startup","--python-exit-code","1","-P",
                        Path(__file__).with_name("bench_cycles.py"),"--",folder],check=True)
        encode(spec,folder,args.source.resolve(),args.output,args.clean)


if __name__=="__main__":
    main()
