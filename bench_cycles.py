"""Standalone Blender Cycles product stage. Run via render_product.py."""
from pathlib import Path
from math import pi
import sys
import json
import bpy
import bmesh
from mathutils import Matrix, Vector

sys.path.insert(0,str(Path(__file__).resolve().parent))
import bench_mesh
from bench_rig import pose

folder = Path(sys.argv[sys.argv.index("--")+1]).resolve()
job = json.loads((folder/"job.json").read_text())
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.render.use_persistent_data = True
scene.cycles.samples = job["samples"]
scene.view_settings.exposure = -.68
scene.cycles.max_bounces = 4
scene.cycles.diffuse_bounces = 2
scene.cycles.glossy_bounces = 3
scene.cycles.use_denoising = True
scene.cycles.use_adaptive_sampling = False
scene.cycles.seed = 21
prefs = bpy.context.preferences.addons["cycles"].preferences
for mode in ("OPTIX","CUDA","HIP","METAL"):
    try:
        prefs.compute_device_type = mode
        prefs.refresh_devices()
        if any(d.type==mode for d in prefs.devices):
            for d in prefs.devices:
                d.use = d.type==mode
            scene.cycles.device = "GPU"
            if mode=="OPTIX":
                scene.cycles.denoiser = "OPTIX"
            print("Rendering on",mode,flush=True)
            break
    except (TypeError,RuntimeError):
        continue
scene.render.resolution_percentage=100
scene.render.resolution_x,scene.render.resolution_y = 720,1280
scene.render.fps=30
scene.render.image_settings.file_format="PNG"
scene.render.image_settings.color_mode="RGB"
scene.render.image_settings.compression=12
scene.render.filepath=str(folder/"image-")
scene.render.use_overwrite=False
scene.render.use_motion_blur=True
scene.render.motion_blur_shutter=.34
scene.view_settings.view_transform="AgX"
scene.view_settings.look="AgX - Medium High Contrast"
scene.world=bpy.data.worlds.new("Soft sky")
scene.world.color=(.11,.14,.19)

def obj(name,data):
    o=bpy.data.objects.new(name,data)
    scene.collection.objects.link(o)
    return o


def mat(name,col,metal,rough,grain=0):
    m=bpy.data.materials.new(name)
    m.use_nodes=True
    tree=m.node_tree
    bs=tree.nodes.get("Principled BSDF")
    bs.inputs["Base Color"].default_value=(*col,1)
    bs.inputs["Metallic"].default_value=metal
    bs.inputs["Roughness"].default_value=rough
    if grain:
        noise=tree.nodes.new("ShaderNodeTexNoise")
        noise.inputs["Scale"].default_value=grain
        noise.inputs["Detail"].default_value=2
        tex=tree.nodes.new("ShaderNodeTexCoord")
        tree.links.new(tex.outputs["Object"],noise.inputs["Vector"])
        bump=tree.nodes.new("ShaderNodeBump")
        bump.inputs["Distance"].default_value=.0018
        bump.inputs["Strength"].default_value=.26
        tree.links.new(noise.outputs["Fac"],bump.inputs["Height"])
        tree.links.new(bump.outputs["Normal"],bs.inputs["Normal"])
    return m


black=mat("Carbon polymer",(.018,.023,.031),.14,.34,120)
steel=mat("Nickel",(.54,.56,.59),.91,.23)
alloy=mat("Anodized aluminium",(.29,.33,.38),.85,.31,95)
shroud=mat("Titanium",(.16,.185,.21),.83,.27,78)
copper=mat("Oxygen-free copper",(.94,.38,.17),.93,.235,110)
gold=mat("Gold contacts",(.89,.55,.16),.87,.23)
pcb=mat("Solder mask",(.009,.045,.039),.29,.34,100)
chip=mat("Silicon",(.09,.17,.22),.88,.105)
green=mat("Enamel",(.27,.76,.065),.38,.23)
ceramic=mat("Ceramic",(.32,.21,.14),.08,.39)
fan=mat("Glass-filled nylon",(.025,.033,.044),.28,.32,100)
surface=mat("Textured slate",(.029,.033,.042),.23,.47,38)
white=mat("Laser marking",(.67,.71,.75),.32,.33)


def material(g,c):
    if g in (2,3):return copper
    if g==4:return steel
    if c in ("a8ec54","bef06b"):return green
    if c in ("efba51","ddb658","cfad61","c4a26b"):return gold
    if c in ("183840","277969","48685b","204955"):return pcb
    if c=="c49568":return ceramic
    if c=="6daec3":return chip
    if c=="f5f4eb":return shroud
    if c=="aabbd0" or c=="8b9ba8":return steel
    if c=="68ba92":return alloy
    if g in (6,7):return fan
    return black


def solid(name,triangles,bevel):
    data=bpy.data.meshes.new(name)
    points,polys,indices,slots=[],[],[],{}
    for pts,m in triangles:
        polys.append(tuple(range(len(points),len(points)+3)))
        points.extend(pts)
        if m not in slots:
            slots[m]=len(slots)
            data.materials.append(m)
        indices.append(slots[m])
    data.from_pydata(points,[],polys)
    data.polygons.foreach_set("material_index",indices)
    bm=bmesh.new()
    bm.from_mesh(data)
    bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=.00005)
    bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
    bm.to_mesh(data)
    bm.free()
    o=obj(name,data)
    mod=o.modifiers.new("Machined edges","BEVEL")
    mod.width=bevel
    mod.segments=3
    mod.use_clamp_overlap=False
    mod.harden_normals=True
    o.modifiers.new("Face normals","WEIGHTED_NORMAL")
    return o


v=bench_mesh.build(True).reshape(-1,3,11)
groups=[[] for _ in range(12)]
for tri in v:
    g=int(tri[0,9])
    if g:
        color=bytes(round(float(a)*255) for a in tri[0,6:9]).hex()
        groups[g].append((tri[:,:3].tolist(),material(g,color)))
rig=[None]+[solid("Assembly %02d"%i,groups[i],(.0025 if i in (1,4) else .011 if i in (2,5) else .003))
            for i in range(1,12)]
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,.098))
bpy.context.object.data.materials.append(surface)


if job.get("set")=="workshop":
    import bench_props
    finishes=dict(rubber=black,graphite=shroud,alloy=alloy,steel=steel,board=pcb,
                  gold=gold,copper=copper,ceramic=ceramic,
                  orange=mat("Vermilion enamel",(.89,.115,.015),.29,.29))
    for key in bench_props.PROPS:
        solid(key,[(tri,finishes[c]) for tri,c in bench_props.placed(key)],.002)


def lettering(parent,txt,xyz,size,material,front=False):
    curve=bpy.data.curves.new(txt,"FONT")
    curve.body=txt
    curve.size=size
    curve.align_x="CENTER"
    curve.align_y="CENTER"
    curve.extrude=.0006
    curve.materials.append(material)
    o=obj(txt,curve)
    o.parent=rig[parent]
    o.location=xyz
    if front:o.rotation_euler.x=pi/2


lettering(5,"A U R A     /     D U A L",(-.89,-1.291,1.19),.081,white,True)
lettering(1,"AX-24    REV 02",(0,.641,.388),.047,white)
for s in (-1,1):
    for i in range(4):
        lettering(1,"M%02d   8G"%(i+1 if s==1 else i+5),(s*1.405,-.85+.52*i,.394),.056,white)
    lettering(5,"A U R A",(s*1.93,-1.16,1.37),.068,black)


def area(name,xyz,energy,width,height,color,aim=(0,0,.75)):
    light=bpy.data.lights.new(name,"AREA")
    light.shape="RECTANGLE"
    light.size=width
    light.size_y=height
    light.energy=energy
    light.color=color
    o=obj(name,light)
    o.location=xyz
    o.rotation_euler=(Vector(aim)-o.location).to_track_quat("-Z","Y").to_euler()


area("Key",(-3.8,-3,7.6),1050,5,3.6,(1,.94,.86))
area("Strip",(.8,4.4,5.6),880,6,.85,(.66,.82,1))
area("Rim",(5,1.1,2.9),590,.6,4,(.99,.71,.48))
area("Fill",(-5.2,-.3,2.4),470,1,4,(.52,.74,1))
area("Top",(2.3,-2,7.1),450,1.1,5,(1,1,1))
camera=obj("Macro",bpy.data.cameras.new("Macro"))
scene.camera=camera
camera.data.sensor_fit="VERTICAL"
camera.data.sensor_height=36
camera.data.lens=37.8
camera.data.dof.use_dof=True
camera.data.dof.aperture_fstop=.55
camera.data.dof.aperture_blades=9
index=0
for shot in job["shots"]:
    for f in range(shot["frames"]):
        index+=1
        if f in (0,1,shot["frames"]-1):
            scene.render.motion_blur_shutter = 0.0 if f in (0,shot["frames"]-1) else .34
            scene.render.keyframe_insert("motion_blur_shutter",frame=index)
        vp,eye,bones,_,_=pose(shot["name"],f/max(1,shot["frames"]-1),f/30)
        camera.location=eye
        camera.rotation_euler=Vector(-vp[3,:3]).to_track_quat("Z","Y").to_euler()
        camera.keyframe_insert("location",frame=index)
        camera.keyframe_insert("rotation_euler",frame=index)
        camera.data.dof.focus_distance=(camera.location-Vector((0,0,.85))).length
        camera.data.dof.keyframe_insert("focus_distance",frame=index)
        for i,o in enumerate(rig[1:],1):
            o.rotation_mode="QUATERNION"
            o.matrix_world=Matrix(bones[i].tolist())
            o.keyframe_insert("location",frame=index)
            o.keyframe_insert("rotation_quaternion",frame=index)
scene.frame_start=1
scene.frame_end=index
if job.get("preview"):
    for i in job["preview"]:
        scene.frame_set(i)
        scene.render.use_overwrite=True
        scene.render.filepath=str(folder/("preview-%04d.png"%i))
        bpy.ops.render.render(write_still=True)
else:
    bpy.ops.render.render(animation=True)
