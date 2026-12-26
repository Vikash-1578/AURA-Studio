"""Veriova field notes. Source-locked Apollo 11 plates."""
from pathlib import Path
from hashlib import sha256
import shutil
import subprocess

SHOTS = {
    "print-detail": ("The imprint","Move over the tread in NASA frame AS11-40-5878."),
    "landing-map": ("Sea of Tranquility","Locate the lunar module on the NASA LROC map."),
    "archive-desk": ("The experiment","Dolly across an illustrative archive desk."),
    "lunar-soil": ("Under pressure","Track a reconstructed depression in granular terrain."),
    "print-full": ("The evidence","Pull back to the full NASA photograph."),
}
ASSETS = {
    "apollo-print.jpg": ("27dd6fbda54fedf594c179852cc56f6bae454e34abeaf6b3cdb0ce9aeacb1d3b",
        "https://images-assets.nasa.gov/image/as11-40-5878/as11-40-5878~orig.jpg","NASA / JSC, AS11-40-5878"),
    "luna-map.jpg": ("f7130a1822681fa7512d7dcfd40db8c10b9ba4f06777910348698260ed7a2170",
        "https://assets.science.nasa.gov/content/dam/science/cds/svs/a000000/a004700/a004720/lroc_color_2k.jpg",
        "NASA GSFC / Arizona State University / LROC"),
}


def checked(folder,name):
    path = folder/name
    if path.resolve()!=path or not path.is_file():
        raise ValueError(f"Missing or redirected {name}. See skills/documentary/references/sources.md")
    return path


def prepare(inbox,out,layers):
    """Snapshot the verified plates before rendering any dependent shots."""
    for name,(digest,url,credit) in ASSETS.items():
        path = checked(inbox,name)
        if path.stat().st_size>8_000_000 or sha256(path.read_bytes()).hexdigest()!=digest:
            raise ValueError("Archive asset changed: "+name)
        shutil.copyfile(path,out/name)
    keys = {row["preset"] for row in layers if row["kind"]=="documentary"}
    for key in ("archive-desk","lunar-soil"):
        if key not in keys:
            continue
        folder = out/key
        folder.mkdir()
        script = Path(__file__).resolve().with_name("apollo_scene.py")
        job = subprocess.run(["blender","-b","--factory-startup","--disable-autoexec",
                              "--python-exit-code","1","--python",script,"--",folder],
                             stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        if job.returncode:
            raise ValueError(job.stdout[-950:].decode(errors="replace"))
        checked(folder,"set.blend")
        for n in range(1,73):
            checked(folder,f"shot-{n:03}.png")
    return dict(archive=ASSETS,illustrations=sorted(keys & {"archive-desk","lunar-soil"}),
                audio="Original editorial effects, not recordings of the Moon")


def stage(src,dest):
    for name in ASSETS:
        shutil.copyfile(checked(src,name),dest/name)
    for key in ("archive-desk","lunar-soil"):
        if (src/key).exists():
            (dest/key).mkdir()
            for i in range(1,73):
                name = f"shot-{i:03}.png"
                shutil.copyfile(checked(src/key,name),dest/key/name)


def score_shots(board,layers,score):
    cues = {"print-detail":("impact",.65,-21),"landing-map":("sweep",.95,-21),
            "archive-desk":("paper",.73,-18),"lunar-soil":("impact",.9,-24),
            "print-full":("paper",.46,-22)}
    for i,(shot,layer) in enumerate(zip(board["shots"],layers,strict=True)):
        if layer["kind"]!="documentary":
            continue
        kind,duration,db = cues[layer["preset"]]
        start = shot["start_frame"]/board["fps"]
        score["effects"][i] = [kind,round(start,5),duration,db,-.22,.22]
        if layer["preset"]=="archive-desk":
            score["effects"].append(["impact",round(start+.16,5),.12,-25,0,0])
