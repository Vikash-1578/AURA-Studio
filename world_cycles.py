"""Blender entry point for procedural miniature sets. No external assets."""
from pathlib import Path
from math import pi, sin, cos, tau, radians
import sys
import json
import random
import bpy
sys.path.insert(0,str(Path(__file__).resolve().parent))
from surface_nodes import surface,lathe
import environment_sets
import cinematic_fx
from scene_geometry import layout
from mathutils import Vector

root=Path(sys.argv[sys.argv.index("--")+1]).resolve()
jobs=json.loads((root/"sets.json").read_text(encoding="utf8"))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.render.engine="CYCLES"
sc.cycles.samples=8
sc.cycles.max_bounces=3
sc.cycles.use_denoising=True
sc.cycles.use_adaptive_sampling=False
sc.render.use_persistent_data=True
prefs=bpy.context.preferences.addons["cycles"].preferences
for mode in ("OPTIX","CUDA","HIP","METAL"):
    try:
        prefs.compute_device_type=mode
        prefs.refresh_devices()
        if any(d.type==mode for d in prefs.devices):
            for dev in prefs.devices:
                dev.use=dev.type==mode
            sc.cycles.device="GPU"
            if mode=="OPTIX":
                sc.cycles.denoiser="OPTIX"
            break
    except (TypeError,RuntimeError):
        continue
sc.render.resolution_x,sc.render.resolution_y=720,1280
sc.render.resolution_percentage=100
sc.render.image_settings.file_format="PNG"
sc.render.image_settings.color_mode="RGB"
sc.render.image_settings.compression=10
sc.view_settings.look="AgX - Medium High Contrast"
sc.render.fps=30

cream,red,iron,slate,gold,wood,teal="efe6ce","cf3b23","172839","3c5263","eca241","88492c","14736f"
snow,pine,glass="e1f2ff","12544b","246681"
hot="ffb54a"
cache={}


def rgb(h):
    return tuple((i/255)**2.2 for i in bytes.fromhex(h))


def paint(c,metal=False,glow=0,texture=0):
    key=c,metal,glow,texture
    if key in cache:return cache[key]
    m=bpy.data.materials.new(c)
    m.use_nodes=True
    t=m.node_tree
    bs=t.nodes.get("Principled BSDF")
    bs.inputs["Base Color"].default_value=(*rgb(c),1)
    bs.inputs["Metallic"].default_value=.78 if metal else .04
    bs.inputs["Roughness"].default_value=.24 if metal else .54
    if glow:
        bs.inputs["Emission Color"].default_value=(*rgb(c),1)
        bs.inputs["Emission Strength"].default_value=glow
    if texture:
        noise=t.nodes.new("ShaderNodeTexNoise")
        noise.inputs["Scale"].default_value=texture
        noise.inputs["Detail"].default_value=4
        bump=t.nodes.new("ShaderNodeBump")
        bump.inputs["Strength"].default_value=.42
        bump.inputs["Distance"].default_value=.075
        coord=t.nodes.new("ShaderNodeTexCoord")
        t.links.new(coord.outputs["Object"],noise.inputs["Vector"])
        t.links.new(noise.outputs["Fac"],bump.inputs["Height"])
        t.links.new(bump.outputs["Normal"],bs.inputs["Normal"])
    cache[key]=m
    return m


def empty(loc=(0,0,0),parent=None):
    o=bpy.data.objects.new("pivot",None)
    sc.collection.objects.link(o)
    o.parent=parent
    o.location=loc
    return o


def shape(form,loc,dims,c,rot=(0,0,0),bevel=.018,metal=False,glow=0,texture=0):
    if form=="box":
        bpy.ops.mesh.primitive_cube_add(size=1)
    elif form=="sphere":
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12)
    elif form=="rock":
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1)
    elif form=="ring":
        bpy.ops.mesh.primitive_torus_add(major_radius=1,minor_radius=.055,major_segments=36,minor_segments=8)
    else:
        bpy.ops.mesh.primitive_cone_add(vertices=32,radius1=1,radius2={"cone":0,"taper":.68}.get(form,1),depth=1)
    o=bpy.context.object
    o.dimensions=dims
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    o.location=loc
    o.rotation_euler=rot
    o.parent=base
    o.data.materials.append(paint(c,metal,glow,texture))
    if form in ("sphere","ring"):
        for poly in o.data.polygons:poly.use_smooth=True
    if bevel and form in ("box","cylinder","taper"):
        mod=o.modifiers.new("Soft edges","BEVEL")
        mod.width=min(bevel,min(dims)*.18)
        mod.segments=2
    return o


def box(loc,dims,c,**kw):return shape("box",loc,dims,c,**kw)
def cyl(x,y,z,r,h,c,**kw):return shape("cylinder",(x,y,z),(2*r,2*r,h),c,**kw)
def cone(x,y,z,r,h,c,**kw):return shape("cone",(x,y,z),(2*r,2*r,h),c,**kw)


def animate(o,field,end):
    o.keyframe_insert(field,frame=1)
    setattr(o,field,end)
    o.keyframe_insert(field,frame=last)


def light(kind,loc,energy,color,size=4,target=(0,0,1)):
    data=bpy.data.lights.new(kind,kind)
    data.energy=energy
    data.color=rgb(color)
    if kind=="AREA":data.shape="DISK";data.size=size
    if kind=="POINT":data.shadow_soft_size=size
    o=bpy.data.objects.new(kind,data)
    sc.collection.objects.link(o)
    o.parent=base
    o.location=loc
    o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat("-Z","Y").to_euler()
    return o


def tree(x,y,h,ice=False):
    cyl(x,y,h*.23,h*.044,h*.46,wood)
    for i in range(3):
        z=h*(.42+i*.17)
        w=h*(.249-.044*i)
        cone(x,y,z,w,h*.49,pine)
        if ice:cone(x,y,z+h*.041,w*.91,h*.438,snow)


def beacon():
    cyl(0,0,.11,.81,.22,slate)
    for i,c in enumerate((cream,red,cream,red,cream)):
        cyl(0,0,.49+.536*i,.63-i*.035,.54,c,texture=18)
        box((0,-.63+i*.035,.5+.536*i),(.123,.035,.205),iron)
        box((0,-.65+i*.035,.5+.536*i),(.071,.018,.15),hot,glow=3)
    cyl(0,0,2.95,.72,.13,iron)
    for i in range(16):
        a=i*tau/16
        cyl(.645*cos(a),.645*sin(a),3.15,.015,.34,iron)
    shape("ring",(0,0,3.31),(1.39,1.39,.047),iron)
    cyl(0,0,3.33,.36,.65,hot,glow=6)
    for i in range(8):
        a=i*tau/8
        cyl(.39*cos(a),.39*sin(a),3.33,.03,.67,iron)
    cone(0,0,3.86,.57,.44,red)
    cyl(0,0,4.14,.037,.29,gold,metal=True)
    light("POINT",(0,-.48,3.38),52,hot,.36)
    lamp=light("SPOT",(0,-.5,3.37),1400,"ffdf9c",target=(-4,-4,0))
    lamp.data.spot_size=.63
    animate(lamp,"rotation_euler",(Vector((4,-4,0))-lamp.location).to_track_quat("-Z","Y").to_euler())


def hut(tent=False):
    if not tent:
        box((0,0,.79),(2.45,2.03,1.58),wood,texture=12)
        for j in range(9):
            box((0,-1.03,.09+j*.165),(2.46,.052,.14),"ab6840")
        for x in (-.79,.79):
            box((x,-1.07,.94),(.48,.03,.55),hot,glow=4)
            box((x,-1.10,.94),(.04,.04,.57),iron)
            box((x,-1.10,.94),(.51,.04,.042),iron)
        box((0,-1.09,.6),(.63,.1,1.2),teal)
        box((.74,.41,2.2),(.36,.4,1.28),slate)
    for s in (-1,1):
        angle=1.025 if tent else .63
        box((s*.655,0,1.07 if tent else 1.91),
            (2.54 if tent else 1.69,2.55,.082 if tent else .17),
            "ee741c" if tent else snow if place=="snow" else iron,rot=(0,s*angle,0),texture=20)
        if tent:
            box((s*.657,-1.287,1.078),(2.57,.057,.05),cream,rot=(0,s*angle,0))
            box((s*.64,-1.28,.035),(1.32,.06,.058),iron)
    if tent:
        for y in (-1.24,1.24):
            mesh=bpy.data.meshes.new("canvas")
            mesh.from_pydata([(-1.3,y,0),(1.3,y,0),(0,y,2.13)],[],[(0,1,2)])
            o=bpy.data.objects.new("canvas",mesh)
            sc.collection.objects.link(o)
            o.parent=base
            mesh.materials.append(paint("ef741e",glow=.77))
        box((0,-1.265,1.045),(.042,.041,2.07),iron)
        cyl(1.38,-1.34,.23,.118,.32,hot,glow=8)
        for z in (.063,.407):cyl(1.38,-1.34,z,.144,.065,iron)
    light("POINT",(.97,-1.6,.6),94,"ff982e",.36)


def rocket():
    cyl(0,0,1.87,.456,2.89,cream)
    for z in (.6,.96,2.91,3.27):cyl(0,0,z,.46,.121,iron if z<2 else red)
    cone(0,0,3.92,.456,1.21,red)
    for x in (-.638,.638):
        cyl(x,0,1.12,.192,1.84,cream)
        cone(x,0,2.28,.192,.49,red)
        cyl(x,0,.32,.204,.16,iron)
    cyl(0,0,.25,.32,.41,slate,metal=True)
    cyl(0,-.459,2.42,.227,.062,iron,rot=(pi/2,0,0))
    cyl(0,-.50,2.42,.163,.048,glass,rot=(pi/2,0,0),metal=True)
    for j in range(4):
        box((0,-.459,1.65+j*.12),(.254,.023,.052),red)
    if motion=="rise":
        for x in (-.63,0,.63):
            shape("cone",(x,0,-.4),(.35,.35,1.13),hot,rot=(pi,0,0),glow=9)
        light("POINT",(0,0,-.3),270,hot,.5)


def turbine():
    global base
    shape("taper",(0,0,1.62),(.29,.29,3.24),cream)
    box((0,0,3.21),(.44,.83,.41),cream,bevel=.07)
    old=base
    base=empty((0,-.49,3.21),old)
    for i in range(3):
        a=tau*i/3
        box((sin(a)*.86,0,cos(a)*.86),(.134,.065,1.7),cream,rot=(0,a,.22))
        box((sin(a)*1.65,0,cos(a)*1.65),(.135,.067,.15),red,rot=(0,a,.22))
    shape("sphere",(0,-.08,0),(.34,.41,.34),iron)
    animate(base,"rotation_euler",(0,2.42,0))
    base=old


def castle():
    box((0,0,1.02),(2.38,1.72,2.04),"ba9d7e",texture=11)
    box((0,-.878,.584),(.71,.07,1.17),wood)
    for s in (-1,1):
        for y in (-.81,.81):
            x=s*1.125
            cyl(x,y,1.22,.418,2.44,"dbc29e",texture=8)
            cone(x,y,2.93,.53,1.04,"304960")
            box((x,y-.421,1.9),(.08,.04,.35),iron)
    for j in range(5):box((j*.36-.72,-.74,2.14),(.21,.25,.28),"ba9d7e")
    cyl(0,.21,2.47,.6,1.2,cream)
    cone(0,.21,3.63,.72,1.27,red)


def parcel(x=0,y=0,z=0,k=1):
    box((x,y,z+.48*k),(1.14*k,.94*k,.96*k),"bc7d45",texture=28)
    box((x,y,z+.486*k),(.17*k,.949*k,.969*k),"e5b07a")
    box((x+.29*k,y-.48*k,z+.68*k),(.32*k,.018*k,.21*k),cream)
    for i in range(6):box((x+(.19+.038*i)*k,y-.493*k,z+.68*k),(.015*k,.01*k,.12*k),iron)


def truck():
    box((0,0,.46),(3.28,1.38,.26),iron)
    box((-.56,0,1.36),(2.15,1.41,1.61),cream,bevel=.05)
    box((-.56,-.715,1.16),(2.08,.025,.21),teal)
    for i in range(10):box((-1.52+i*.208,-.716,1.73),(.028,.028,.71),"c1c7bd")
    box((1.1,0,.951),(1.015,1.42,1.19),red,bevel=.102)
    box((1.07,0,1.43),(.973,1.439,.52),iron,bevel=.054)
    box((1.07,0,1.754),(1.061,1.52,.159),red,bevel=.068)
    for s in (-1,1):
        box((1.62,s*.52,.82),(.036,.26,.157),cream,glow=4)
        for x in (-1.13,-.46,1.11):
            cyl(x,s*.663,.322,.326,.213,iron,rot=(pi/2,0,0))
            cyl(x,s*.78,.322,.172,.05,"adbdcb",metal=True,rot=(pi/2,0,0))


def warehouse():
    box((0,0,1.43),(3.96,2.41,2.86),slate)
    for i in range(18):box((-1.85+i*.217,-1.219,1.417),(.037,.07,2.81),iron)
    box((0,0,2.91),(4.17,2.64,.18),iron)
    for x in (-.93,.93):
        box((x,-1.268,1.039),(1.508,.103,2.077),gold)
        box((x,-1.33,.97),(1.333,.06,1.94),iron)
        for i in range(9):box((x,-1.371,.13+i*.21),(1.31,.028,.167),"94a5ac")
        box((x,-1.348,2.431),(1.15,.09,.09),cream,glow=5)


def product(can):
    if can:
        cyl(0,0,1.22,.664,2.35,teal,metal=True)
        for z in (.064,2.425):
            cyl(0,0,z,.626,.095,"b3c1c8",metal=True)
            shape("ring",(0,0,z), (1.34,1.34,.073),cream,metal=True)
        shape("ring",(0,-.078,2.49),(.236,.404,.023),cream,metal=True)
        for z in (.29,2.13):cyl(0,0,z,.667,.043,gold,metal=True)
        cyl(0,-.659,1.3,.361,.062,gold,rot=(pi/2,0,0),metal=True)
    else:
        box((0,0,.967),(1.55,.78,1.934),"154c49",metal=True,bevel=.126)
        box((0,-.397,1.12),(1.107,.024,1.14),cream)
        for z in (.661,1.584):box((0,-.418,z),(.883,.024,.02),gold,metal=True)
        cyl(0,0,1.992,.278,.182,gold,metal=True)
        cyl(0,0,2.327,.401,.542,iron,metal=True)
        cyl(0,0,2.132,.408,.047,gold,metal=True)


BUILD={"lighthouse":beacon,"tent":lambda:hut(True),"cabin":hut,"pine":lambda:tree(0,0,3.6,place=="snow"),
       "turbine":turbine,"rocket":rocket,"castle":castle,"parcel":parcel,"warehouse":warehouse,
       "truck":truck,"can":lambda:product(True),"bottle":lambda:product(False)}


def environment():
    night=tone=="night"
    warm=tone=="sunset"
    sc.world=bpy.data.worlds.new("Atmosphere")
    sc.world.color=rgb("374769" if night else "948997" if warm else "aac6e7")
    top,bottom=("0c173e","547bab") if night else ("604994","ffc57c") if warm else ("327dd3","cef6ff")
    sky=box((0,17,4),(90,.1,20),top,bevel=0)
    m=sky.data.materials[0]
    t=m.node_tree
    coord=t.nodes.new("ShaderNodeTexCoord")
    split=t.nodes.new("ShaderNodeSeparateXYZ")
    ramp=t.nodes.new("ShaderNodeValToRGB")
    for e,pos,col in zip(ramp.color_ramp.elements,(.26,.82),(bottom,top)):
        e.position=pos
        e.color=(*rgb(col),1)
    emit=t.nodes.new("ShaderNodeEmission")
    t.links.new(coord.outputs["Generated"],split.inputs[0])
    t.links.new(split.outputs["Z"],ramp.inputs[0])
    t.links.new(ramp.outputs[0],emit.inputs[0])
    t.links.new(emit.outputs[0],t.nodes.get("Material Output").inputs[0])
    light("AREA",(-4,-4,7),400 if night else 950,"97baff" if night else "ffd7a6" if warm else cream,5)
    light("AREA",(3,4,6),1000 if night else 1550,"82baff" if night else "ff9d4d" if warm else snow,4)
    light("AREA",(4,-5,3),135 if night else 260,"adcaff",5)
    if place=="studio":
        box((0,0,-.42),(60,60,.4),iron)
        cyl(0,0,-.13,2.54,.23,iron,metal=True)
        cyl(0,0,-.025,2.5,.05,gold,metal=True)
        cyl(0,0,-.012,2.46,.03,slate)
        shape("ring",(0,2,2.1),(5,5,.08),hot,(pi/2,0,0),glow=5)
        return
    if not tone=="day":
        shape("sphere",(-.1,11,4.9),(1.65,1.65,1.65),snow if night else hot,glow=4)
    if place=="coast":
        if "water" not in recipe.get("effects",[]):
            box((0,0,-.87),(70,60,.6),"15647c",texture=3,metal=True)
        cyl(0,0,-.39,2.32,.76,slate,texture=6)
        cyl(0,0,-.065,2.33,.13,"667858",texture=9)
        for i in range(28):
            x=i*tau/28
            shape("rock",(2.32*cos(x),2.32*sin(x),-.38),(1,.84,random.uniform(.6,1.25)),random.choice([iron,slate,"536272"]))
        for i in range(0 if "water" in recipe.get("effects",[]) else 45):
            box((random.uniform(-8,8),random.uniform(-6,10),-.563),(random.uniform(.2,1),.035,.012),"92d2dd")
        return
    ground={"forest":"678346","snow":snow,"depot":slate,"desert":"cb8052"}[place]
    box((0,0,-.2),(64,50,.4),ground,texture=7)
    if place=="depot":
        for x in range(-14,15,3):
            box((x,6,1.9),(2.98,1,3.8),iron)
            box((x,5.48,1.34),(2.35,.1,2.68),slate)
            for z in range(7):
                box((x,5.41,.3+z*.35),(2.3,.04,.025),iron)
            box((x,5.39,3.1),(1.1,.07,.08),hot,glow=6)
            box((x,0,.008),(.07,9,.016),gold)
        for i in range(-9,10):
            box((i*.54,-2.45,.008),(.34,.12,.016),cream)
        return
    for i in range(16):
        x=i*1.75-14
        h=random.uniform(3,8)
        shape("rock",(x,10,0),(6,5,h),random.choice([ground,slate if place!="desert" else wood]))
    if place in ("forest","snow"):
        for i in range(18):
            x=random.uniform(-9,9)
            tree(x,random.uniform(3,7),random.uniform(1.4,4.6),place=="snow")
        for x in (-3.3,3.3):
            tree(x,-.8,2.4,place=="snow")
    for i in range(28):
        x,y=random.uniform(-5,5),random.uniform(-4,4)
        if x*x+y*y>3:
            r=random.uniform(.12,.55)
            shape("rock",(x,y,0),(r,r*.9,r*.72),random.choice([ground,slate]))


def finish(obj,name,tint=None):
    key=(name,tint)
    if key not in cache:cache[key]=surface(name,tint)
    obj.data.materials.clear()
    obj.data.materials.append(cache[key])


def parts(items):
    for p in items:
        rot=tuple(map(radians,p.get("rotation",[0]*3)))
        if p["form"]=="tube":
            obj=environment_sets.tube(p["path"],p["radius"],base)
            if "material" not in p:obj.data.materials.append(paint(p["color"],p.get("metal",False)))
        elif p["form"]=="lathe":
            obj=lathe(p)
            obj.parent=base
            obj.location=p["at"]
            obj.rotation_euler=rot
            if "material" not in p:obj.data.materials.append(paint(p["color"],p.get("metal",False)))
        else:
            obj=shape(p["form"],p["at"],p["size"],p.get("color",cream),rot,
                      bevel=p.get("bevel",.018),metal=p.get("metal",False))
            if "material" in p and obj.modifiers:
                obj.modifiers[0].segments=5
                obj.modifiers[0].harden_normals=True
                obj.modifiers.new("Normals","WEIGHTED_NORMAL")
        if "material" in p:finish(obj,p["material"],p.get("color"))


def softbox():
    sc.world=bpy.data.worlds.new("Darkroom")
    sc.world.color=(.035,.04,.05)
    finish(box((0,0,-.11),(80,80,.22),iron),"stone","303034")
    box((0,5,6),(50,.2,14),"25232a")
    for loc,power,hue,w,h in [((-4,-3,5),810,"ffe3c5",3,5),((3,2,4),1000,"aecfff",1,5),
                              ((-2,3,5),850,"ffbf84",3,.7),((2,-5,2),160,"fffaff",1,3)]:
        lamp=light("AREA",loc,power,hue)
        lamp.data.shape="RECTANGLE"
        lamp.data.size=w
        lamp.data.size_y=h


def subject(name):
    if name:
        BUILD[name]()
        return {"parcel":2.5,"truck":1.1,"warehouse":.86,"castle":.87,"turbine":.82,
                "bottle":1.38,"can":1.38,"tent":1.18}.get(name,1)
    parts(recipe["model"])
    bpy.context.view_layer.update()
    pts=[o.matrix_local @ Vector(v) for o in base.children for v in o.bound_box]
    lo,hi=[Vector(f(p[i] for p in pts) for i in range(3)) for f in (min,max)]
    offset=(hi+lo)/2
    offset.z=lo.z
    for o in base.children:o.location-=offset
    return 3.35/max(hi-lo)


def attach(pivot):
    if recipe.get("source_xyz") is not None or not recipe.get("effects"):return
    bpy.context.view_layer.update()
    meshes=[o for o in pivot.children_recursive if o.type=="MESH"]
    if not meshes:return
    if recipe.get("label")=="mug" and "smoke" in recipe["effects"]:
        # The coffee surface is the last part of the mug recipe.
        recipe["source_xyz"]=list(meshes[-1].matrix_world.translation)
    elif "smoke" in recipe["effects"] and "fire" not in recipe["effects"]:
        high=max((o.matrix_world @ Vector(v)).z for o in meshes for v in o.bound_box)
        recipe["source_xyz"]=[pivot.location.x,pivot.location.y,high]


def compose_set(kind):
    global base
    environment_sets.build(kind,tone,shape,finish,light)
    parts(recipe.get("dressing",[]))
    groups=[]
    sizes=[]
    for item in ([recipe["model"]] if recipe["model"] else [])+recipe.get("cast",[])+recipe["objects"]:
        base=empty()
        if isinstance(item,str):BUILD[item]()
        else:parts(item)
        bpy.context.view_layer.update()
        pts=[o.matrix_world @ Vector(v) for o in base.children_recursive if o.type=="MESH" for v in o.bound_box]
        lo,hi=[Vector(f(p[i] for p in pts) for i in range(3)) for f in (min,max)]
        sizes.append(hi-lo)
        groups.append((base,Vector(((lo.x+hi.x)/2,(lo.y+hi.y)/2,lo.z))))
    base=None
    positions=layout(sizes)
    for (pivot,offset),(x,y,k) in zip(groups,positions):
        pivot.scale=(k,)*3
        pivot.location=Vector((x,y,0))-offset*k
    attach(groups[0][0])
    return max(s.z*p[2] for s,p in zip(sizes,positions))


for j,job in enumerate(jobs,1):
    random.seed(421)
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    bpy.data.orphans_purge(do_recursive=True)
    cache.clear()
    sc.frame_set(1)
    last=max(2,job["frames"])
    recipe=job["recipe"]
    place,tone,motion=recipe["place"],recipe["light"],recipe["motion"]
    base=None
    setting=recipe.get("environment")
    premium=bool(setting) or any("material" in part for part in recipe["model"] or [])
    sc.cycles.samples=40 if premium else 8
    sc.cycles.max_bounces=9 if premium else 3
    solo=bool(recipe.get("effects")) and not (recipe["model"] or recipe["objects"])
    if solo and setting:
        environment_sets.build(setting,tone,shape,finish,light)
        parts(recipe.get("dressing",[]))
        names=[]
    elif solo:
        names=[]
    elif setting:
        height=compose_set(setting)
        names=[]
    else:
        if premium and place=="studio":softbox()
        else:environment()
        parts(recipe.get("dressing",[]))
        names=([None] if recipe["model"] else [])+recipe["objects"]
    for i,name in enumerate(names):
        pos=[(-.32 if len(names)>1 else 0,0,0),(1.22,-1.24,0),(-1.25,-1.45,0),(1.44,1.18,0)][i]
        base=empty(pos)
        scale=subject(name)*((.83 if len(names)>1 else 1) if not i else .36)
        base.scale=(scale,)*3
        if premium and not i:
            base_mesh=base
            bpy.context.view_layer.update()
        if not i:attach(base)
        if not i and motion=="turn":animate(base,"rotation_euler",(0,0,1.25))
        if not i and motion=="rise":animate(base,"location",(pos[0],0,1))
    base=None
    sc.frame_end=job["frames"]
    updater=None
    if recipe.get("effects") or recipe.get("rig","original")!="original":
        updater=cinematic_fx.stage(sc,recipe,shape,finish,light,rgb,solo and not setting)
        if updater:bpy.app.handlers.frame_change_pre.append(updater)
        if solo:sc.cycles.samples=16
    cam=empty()
    data=bpy.data.cameras.new("Portrait")
    data.sensor_fit="VERTICAL"
    data.sensor_height=36
    data.lens=49 if premium else 42
    if premium:
        data.dof.use_dof=True
        data.dof.focus_distance=9.95
        data.dof.aperture_fstop=1.8
    camera=bpy.data.objects.new("Camera",data)
    sc.collection.objects.link(camera)
    sc.camera=camera
    camera.parent=cam
    camera.location=(3,-10,4.25)
    target=Vector((0,0,1.85 if motion=="rise" else 1.6))
    if premium and place=="studio" and len(names)==1:
        target.z=(max((o.matrix_local @ Vector(v)).z for o in base_mesh.children for v in o.bound_box)*scale*.5)
    if solo:
        sea="water" in recipe["effects"] and len(recipe["effects"])==1
        target=Vector((0,0,.55 if sea else 1.62))
        camera.location=(0,-8,1.28 if sea else 3.12)
        data.lens=45 if sea else 50
        data.dof.use_dof=not sea
        data.dof.focus_distance=(camera.location-target).length
        data.dof.aperture_fstop=.19
    elif setting:
        target.z=height*.53
        camera.location=(1.7,-10.5,target.z+2.6)
        data.lens=42
        data.dof.focus_distance=(camera.location-target).length-.42
        data.dof.aperture_fstop=.18
        focus=empty((0,-.38,target.z))
        data.dof.focus_object=focus
    camera.rotation_euler=(target-camera.location).to_track_quat("-Z","Y").to_euler()
    move=recipe["camera"]
    if move=="orbit":animate(cam,"rotation_euler",(0,0,-.46))
    if move=="push":animate(camera,"location",camera.location.lerp(target,.13))
    if move=="crane":
        end=Vector((2,-10,5.6) if setting else (3,-10,7))
        animate(camera,"location",end)
        animate(camera,"rotation_euler",(target-end).to_track_quat("-Z","Y").to_euler())
    folder=root/job["folder"]
    folder.mkdir()
    sc.render.filepath=str(folder/"shot-")
    sc.frame_start=1
    sc.frame_end=job["frames"]
    try:
        bpy.ops.render.render(animation=True)
    finally:
        if updater:bpy.app.handlers.frame_change_pre.remove(updater)
