"""Offline script-to-set planner. Store recipes in Git, render plates locally."""
import json
import math
from pathlib import Path
import re
import subprocess
import unicodedata
import asset_design
import aura_physics
import scene_geometry

# The visual vocabulary is independent of the environment library.
OBJECTS = {
    "lighthouse": ("coast","lighthouse|light house|प्रकाश स्तंभ|प्रकाशस्तंभ|लाइटहाउस|लाइट हाउस"),
    "cabin": ("forest","cabin|cottage|hut|wooden house|झोपड़ी|झोपड़ी|लकड़ी का घर|केबिन"),
    "tent": ("snow","tent|camping|तंबू|तम्बू|टेंट|khema"),
    "rocket": ("desert","rocket|रॉकेट|राकेट"),
    "turbine": ("forest","windmill|wind turbine|पवन चक्की|पवनचक्की|विंड टरबाइन"),
    "warehouse": ("depot","warehouse|godown|fulfilment center|गोदाम|वेयरहाउस|godaam"),
    "truck": ("depot","lorry|truck|ट्रक"),
    "parcel": ("depot","parcel|cardboard box|package|पार्सल|डिब्बा|पैकेट"),
    "pine": ("forest","pine tree|pine trees|चीड़|देवदार"),
    "castle": ("forest","castle|fort|किला|क़िला|किले|क़िले"),
    "bottle": ("studio","bottle|बोतल|perfume|परफ्यूम"),
    "can": ("studio","soda can|beverage can|drink can|कोल्ड ड्रिंक|सोडा कैन"),
}
PLACES = {
    "snow":"snow|snowy|snowfall|बर्फ|बर्फ़|बर्फीले|बर्फ़ीले|barf|barfili|हिमालय|हिमालयी",
    "coast":"sea|ocean|island|coast|समुद्र|समंदर|तट|द्वीप|samundar|samandar",
    "desert":"desert|sand|रेगिस्तान|रेत|registan",
    "forest":"forest|woods|valley|जंगल|घाटी|jungle|van",
    "depot":"factory|industrial|loading dock|गोदाम|warehouse|फैक्ट्री|कारखाना",
    "studio":"product shot|studio|स्टूडियो",
}
LIGHTS = {"night":"night|midnight|moonlight|रात|रातों|raat|अंधेरा",
          "sunset":"dusk|sunset|evening|शाम|सूर्यास्त|shaam",
          "day":"daylight|morning|day|दिन|सुबह|subah"}
FORMS = ("box","cylinder","cone","sphere","ring","lathe","tube")


def matches(text,terms):
    s=unicodedata.normalize("NFC",text).casefold()
    s=s.replace("\u0964"," ").replace("\u0965"," ")
    result=[]
    for key,words in terms.items():
        for word in words.split("|"):
            token=unicodedata.normalize("NFC",word).casefold()
            hit=re.search(r"(?<![\w\u0900-\u097f])"+re.escape(token)+r"(?![\w\u0900-\u097f])",s)
            if hit:
                result.append((hit.start(),-len(token),key))
                break
    return [k for _,_,k in sorted(result)]


def validate_model(parts):
    if not isinstance(parts,list) or not 1<=len(parts)<=96:
        raise ValueError("Supply 1–96 primitives")
    parts=scene_geometry.expand(parts)
    for p in parts:
        if (not isinstance(p,dict) or set(p)-{"form","size","at","color","rotation","metal","material","profile","flutes","bevel","path","radius"}
                or p.get("form") not in FORMS or not ("material" in p or "color" in p) or not isinstance(p.get("color",""),str)
                or not re.fullmatch("[0-9a-fA-F]{6}",p.get("color","ffffff"))
                or type(p.get("metal",False)) is not bool):
            raise ValueError("Invalid primitive, material or colour")
        asset_design.validate(p)
        if p["form"]=="tube":
            scene_geometry.validate_path(p)
            if set(p)&{"size","at","rotation","bevel"}:raise ValueError("Use tube path and radius")
            continue
        if "path" in p or "radius" in p:raise ValueError("Only tubes accept paths")
        for key,limit in (("size",12),("at",12),("rotation",360)):
            v=p.get(key,[0,0,0] if key=="rotation" else None)
            if not isinstance(v,list) or len(v)!=3 or any(
                    type(n) not in (int,float) or not math.isfinite(n) or abs(n)>limit
                    or (key=="size" and n<.001) for n in v):
                raise ValueError("Invalid primitive "+key)
    if sum(max(128,p.get("flutes",0)*6)*len(p.get("profile",[])) for p in parts)>160000:
        raise ValueError("Reduce profile complexity")
    return parts


def library_entries(line,folder="factory-library"):
    candidates={}
    aliases={}
    for path in sorted(Path(__file__).with_name(folder).glob("*.json")):
        if path.is_symlink() or path.stat().st_size>65536:
            raise ValueError("Use small local JSON recipes")
        entry=json.loads(path.read_text(encoding="utf8"))
        aliases[path.name]=entry.pop("aliases")
        candidates[path.name]=entry
    for key in matches(line,aliases):
        yield candidates[key]


def library_match(line):
    return next(library_entries(line),{})


def recognizes(line):
    return bool(matches(line,{k:v[1] for k,v in OBJECTS.items()}) or library_match(line) or aura_physics.cues(line,matches))


def plan(line, options=None, previous=None):
    opts={} if options is None else options
    if not isinstance(line,str) or not 1<=len(line.strip())<=600:
        raise ValueError("Use one short nonempty script line")
    if not isinstance(opts,dict) or set(opts)-{"objects","place","light","camera","model","label","motion","dressing","environment","cast","effects","rig","wind","intensity","source_xyz"}:
        raise ValueError("Unknown scene option")
    env=opts.get("environment",next(iter(matches(line,scene_geometry.SETS)),None))
    backdrop=next(library_entries(line,"environment-library"),None) if "environment" not in opts else None
    if backdrop:
        opts={**backdrop,**opts}
        env="custom"
    if env is not None and (not isinstance(env,str) or env not in (*scene_geometry.SETS,"custom")):
        raise ValueError("Unknown composed environment")
    if not ("model" in opts or "objects" in opts):
        entries=list(library_entries(line))
        if entries:
            opts={**entries[0],**opts}
            if env:
                if "objects" not in (options or {}):
                    opts["objects"]=matches(line,{k:v[1] for k,v in OBJECTS.items()})
                opts.setdefault("cast",[e["model"] for e in entries[1:]])
    cast=opts.get("cast",[])
    if not isinstance(cast,list) or len(cast)>3 or (cast and not env):
        raise ValueError("Use up to three supporting models in a composed environment")
    cast=[validate_model(parts) for parts in cast]
    names=opts.get("objects",matches(line,{k:v[1] for k,v in OBJECTS.items()}))
    model=validate_model(opts["model"]) if "model" in opts else None
    if model and "objects" not in opts and "model" in (options or {}):
        names=[]
    if not isinstance(names,list) or any(not isinstance(n,str) or n not in OBJECTS for n in names):
        raise ValueError("Unknown object. Supply a model recipe.")
    if len(names)+bool(model)+len(cast)>4 or len(set(names))!=len(names):
        raise ValueError("Use one to four distinct objects per shot")
    if not names and not model and not opts.get("effects",aura_physics.cues(line,matches)):
        raise ValueError("Missing relevant visual. Provide a model or licensed media for "+line[:80])
    label=opts.get("label","custom")
    if not isinstance(label,str) or not 1<=len(label)<=60:
        raise ValueError("Use a short model label")
    same=previous and previous["objects"]==names and previous.get("model")==model
    default=previous["place"] if same else OBJECTS[names[0]][0] if names else "studio"
    place=opts.get("place",next(iter(matches(line,PLACES)),default))
    light=opts.get("light",next(iter(matches(line,LIGHTS)),previous["light"] if same else "sunset"))
    move={"snow":"push","depot":"crane","desert":"hold"}.get(place,"orbit")
    if same:move="push" if previous["camera"]!="push" else "orbit"
    camera=opts.get("camera",move if move!="hold" or "rocket" in names else "orbit")
    launch="rocket" in names and matches(line,{"launch":"launch|launches|takeoff|उड़ान|उड़ान"})
    motion=opts.get("motion","rise" if launch else "turn" if place=="studio" else "still")
    if not isinstance(place,str) or not isinstance(light,str) or place not in PLACES or light not in LIGHTS or camera not in ("orbit","push","crane","hold") or motion not in ("turn","still","rise"):
        raise ValueError("Choose a supported environment, light, camera and motion")
    if camera=="hold" and motion=="still" and "camera" not in opts:camera="orbit"
    fx=aura_physics.direction(line,opts,matches,light)
    if fx["effects"] and "motion" not in (options or {}):motion="still"
    if fx["effects"] and not (names or model):
        label=" + ".join(fx["effects"])
        motion="still"
        camera=opts.get("camera","hold")
    dressing=validate_model(opts["dressing"]) if "dressing" in opts else []
    if env=="custom" and not dressing:
        raise ValueError("Custom environments require dressing")
    if env:
        if (options or {}).get("motion","still")!="still":
            raise ValueError("Use camera motion for grounded composed scenes")
        motion="still"
        if not (options or {}).get("camera") and not same:camera="push"
    return dict(objects=names,model=model,dressing=dressing,label=label,place=place,light=light,
                camera=camera,motion=motion,environment=env,cast=cast,**fx)


def direct(shot,recipe):
    subject=", ".join(([recipe["label"]] if recipe["model"] else [])+recipe["objects"]+recipe.get("effects",[]))
    shot.update(visual="factory", medium="procedural 3D", asset=subject, title=subject,
                selection="script recipe",camera="hold",lighting=recipe["light"]+" / "+recipe.get("rig","original"),
                action=f'{recipe["camera"]} / {recipe.get("environment") or recipe["place"]} / {recipe["motion"]}',
                plate=dict(kind="factory",recipe=recipe), rationale="Illustrative reconstruction")


def materialize(spec,out,still=False,cache=None):
    from PIL import Image
    jobs=[]
    for i,shot in enumerate(spec["scenes"],1):
        for layer in shot["layers"]:
            if layer["kind"]!="factory":
                continue
            name=f"world-{i:02}"
            count=1 if still else shot["frames"]
            if not 1<=count<=1800:
                raise ValueError("Split into shots of at most 60 seconds")
            jobs.append(dict(recipe=layer["recipe"],frames=count,folder=name))
            layer.clear()
            layer.update(kind="plate",sequence=name)
    if not jobs:
        return
    import aura
    import scene_cache
    import shutil
    pending=[]
    for job in jobs:
        name=scene_cache.plate(job["recipe"],job["frames"]) if cache else None
        job["reused"]=bool(cache and cache.get(name,out/job["folder"]))
        if not job["reused"]:pending.append((name,job))
    aura.save(out/"plates.json",jobs)
    if not pending:
        return
    aura.save(out/"sets.json",[job for _,job in pending])
    if not shutil.which("blender"):
        raise ValueError("Blender missing from PATH. Use --mode plan or install Blender for rendering.")
    with (out/"blender.log").open("w",encoding="utf8") as log:
        r=subprocess.run(["blender","-b","--factory-startup","--python-exit-code","1",
                          "-P",Path(__file__).with_name("world_cycles.py"),"--",out.resolve()],
                         stdout=log,stderr=subprocess.STDOUT)
    if r.returncode:
        raise ValueError(f"Blender failed. See {out/'blender.log'}")
    for name,job in pending:
        for n in range(1,job["frames"]+1):
            with Image.open(out/job["folder"]/f"shot-{n:04}.png") as im:
                if im.size!=(720,1280):
                    raise ValueError("Unexpected plate size")
                im.verify()
        if cache:cache.put(name,out/job["folder"])


def run(script,out,mode,designer=None,compose=False):
    if compose and not designer:raise ValueError("Use --compose with --designer MODEL")
    import aura
    text=script.read_text(encoding="utf-8-sig")
    rows=json.loads(text) if script.suffix.lower()==".json" else [
        dict(text=s.strip()) for s in text.splitlines() if s.strip()]
    if not isinstance(rows,list) or not 1<=len(rows)<=30:
        raise ValueError("Use a list of 1–30 lines")
    scenes,missing,prev=[],[],None
    for i,b in enumerate(rows,1):
        if not isinstance(b,dict):
            raise ValueError("Each row needs a text field")
        try:
            line=b.get("text")
            if designer and isinstance(line,str) and 1<=len(line)<=600 and "scene" not in b and not recognizes(line):
                b["scene"]=asset_design.local(line,designer)
                asset_design.check_assembly(validate_model(b["scene"]["model"]))
            if compose and isinstance(line,str) and 1<=len(line)<=600 and "environment" not in b.get("scene",{}):
                b["scene"]={**scene_geometry.local_set(line,designer),**b.get("scene",{})}
            prev=plan(line,b.get("scene"),prev)
        except ValueError as e:
            missing.append(dict(line=i,reason=str(e)))
            continue
        duration=b.get("seconds",2.5)
        if type(duration) not in (int,float) or not .5<=duration<=60:
            raise ValueError("Invalid shot duration")
        scenes.append(dict(id=f"S{i:02}",frames=round(duration*30),
                           layers=[dict(kind="factory",recipe=prev)]))
    out=out.absolute()
    out.mkdir(parents=True,exist_ok=False)
    spec=dict(schema=1,fps=30,scenes=scenes)
    aura.save(out/"plan.json",dict(script=rows,timeline=spec,missing=missing,publish=False))
    if designer and not missing:
        aura.save(out/"designed.json",rows)
    if missing:
        aura.save(out/"design-request.json",dict(instructions=asset_design.instructions(),
                  lines=[rows[m["line"]-1] for m in missing]))
        raise ValueError(f"Resolve {len(missing)} missing visual(s) in {out/'plan.json'} before rendering")
    if mode!="plan":
        import creative,production
        materialize(spec,out,mode=="preview")
        aura.save(out/"timeline.json",spec)
        aura.save(out/"review.json",creative.inspect(spec,out))
        if mode=="movie":
            production.render(out/"timeline.json",out/"preview.mp4")
    return dict(folder=str(out),shots=len(rows),mode=mode,publish=False)
