"""Run only in a fresh, background Blender process."""
import bpy
from mathutils import Vector
from math import sin, cos, pi, radians
import sys
import json
import random
from pathlib import Path

if __name__ != "__main__" or not bpy.app.background or "--factory-startup" not in sys.argv:
    raise RuntimeError("Use python aura.py product from a fresh background process")
args = sys.argv[sys.argv.index("--")+1:]
folder = Path(args[0])
cfg = json.loads((folder/"job.json").read_text())
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.samples = cfg["samples"]
scene.cycles.max_bounces = 3
scene.cycles.use_denoising = True
scene.cycles.denoiser = "OPENIMAGEDENOISE"
scene.cycles.use_preview_denoising = False
scene.render.use_persistent_data = True
scene.render.resolution_x = cfg["width"]
scene.render.resolution_y = cfg["width"]*16//9
scene.render.resolution_percentage = 100
scene.render.fps = cfg["fps"]
scene.frame_end = cfg["frames"]
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.compression = 12
scene.view_settings.view_transform = "AgX"
scene.view_settings.look = "AgX - Medium High Contrast"
scene.world = bpy.data.worlds.new("Softbox world")
scene.world.color = (.34,.31,.28)
prefs = bpy.context.preferences.addons["cycles"].preferences
if cfg.get("gpu",True):
    for kind in ("OPTIX","CUDA","HIP","METAL"):
        try:
            prefs.compute_device_type = kind
            prefs.refresh_devices()
            if any(d.type == kind for d in prefs.devices):
                for dev in prefs.devices:
                    dev.use = dev.type == kind
                scene.cycles.device = "GPU"
                print("AURA GPU",kind,flush=True)
                break
        except (TypeError,RuntimeError):
            pass


def mat(name,col,metal=0,rough=.34):
    m = bpy.data.materials.new(name)
    m.use_nodes=True
    bs=m.node_tree.nodes.get("Principled BSDF")
    bs.inputs["Base Color"].default_value=(*col,1)
    bs.inputs["Roughness"].default_value=rough
    bs.inputs["Metallic"].default_value=metal
    return m


def mesh(name,verts,faces,material,parent=None):
    data=bpy.data.meshes.new(name)
    data.from_pydata(verts,[],faces)
    data.update()
    obj=bpy.data.objects.new(name,data)
    scene.collection.objects.link(obj)
    obj.parent=parent
    obj.data.materials.append(material)
    return obj


def empty(name):
    obj=bpy.data.objects.new(name,None)
    scene.collection.objects.link(obj)
    return obj


rig=empty("CAN | turntable")
silver=mat("Brushed aluminium",(.68,.72,.78),.93,.23)
dark=mat("Rolled seam",(.09,.10,.13),.85,.31)
wrap=mat("Printed aluminium",(.8,.1,.03),.24,.31)
tex=wrap.node_tree.nodes.new("ShaderNodeTexImage")
tex.image=bpy.data.images.load(str(folder/"label.png"))
tex.image.pack()
bs=wrap.node_tree.nodes.get("Principled BSDF")
wrap.node_tree.links.new(tex.outputs["Color"],bs.inputs["Base Color"])
bs.inputs["Coat Weight"].default_value=.26


def lathe(name,points,material,parent=rig):
    n=128
    verts=[(r*sin(2*pi*(j/n-.5)),-r*cos(2*pi*(j/n-.5)),z) for r,z in points for j in range(n)]
    faces=[]
    for i in range(len(points)-1):
        for j in range(n):
            a=i*n+j
            b=i*n+(j+1)%n
            faces.append((a,b,b+n,a+n))
    obj=mesh(name,verts,faces,material,parent)
    uv=obj.data.uv_layers.new()
    for poly in obj.data.polygons:
        poly.use_smooth=True
        j=poly.index%n
        for k,idx in enumerate(poly.loop_indices):
            z=verts[obj.data.loops[idx].vertex_index][2]
            uv.data[idx].uv=((j+int(k in (1,2)))/n,z/3.88+.5)
    return obj


def ring(name,r,z,t,material=silver):
    return lathe(name,[(r+t*cos(i*pi/10),z+t*sin(i*pi/10)) for i in range(21)],material)


lathe("Body",[(.82,-1.88),(.86,-1.84),(.95,-1.76),(.995,-1.66),(1,-1.59),
              (1,1.52),(.992,1.60),(.963,1.68),(.87,1.80),(.85,1.85),(.85,1.90)],wrap)
ring("Foot",.835,-1.88,.052)
ring("Rolled lip",.855,1.89,.05)
lathe("Lid",[(.86,1.9),(.808,1.91),(.793,1.824),(.765,1.815),(.72,1.853),(.01,1.853),(0,1.853)],silver)
ring("Groove",.702,1.857,.009,dark)
ring("Stamp",.66,1.86,.009)
ring("Bottom curl",.856,-1.835,.018)
lathe("Base",[(0,-1.81),(.62,-1.81),(.83,-1.90)],silver)
for y,r,scale,material in [(-.31,.255,1.3,dark),(.218,.204,.73,silver)]:
    obj=ring("Tab contour",r,0,.045 if y>0 else .012,material)
    obj.location=(0,y,1.902 if y>0 else 1.854)
    obj.scale.x=scale
tab=lathe("Rivet",[(.084,1.856),(.085,1.937),(.072,1.95),(0,1.95)],silver)
obj=ring("Tab base",.12,0,.045)
obj.location=(0,-.04,1.9)
obj.scale.x=1.37

# Linked droplets sit on the cylindrical surface.
glass=mat("Condensation",(.82,.88,.93),.07,.13)
g=glass.node_tree.nodes.get("Principled BSDF")
g.inputs["Transmission Weight"].default_value=.85
g.inputs["IOR"].default_value=1.333
rng=random.Random(1578)
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1)
drop=bpy.context.object
drop.data.materials.append(glass)
for poly in drop.data.polygons:
    poly.use_smooth=True
for i in range(720):
    a=rng.uniform(-pi,pi)
    z=rng.uniform(-1.53,1.5)
    r=.006+.035*rng.random()**4
    if abs(a)<.91 and -.32<z<1:
        r*=.46
    obj=drop if not i else bpy.data.objects.new("Dew",drop.data)
    if i:
        scene.collection.objects.link(obj)
    obj.parent=rig
    obj.location=(sin(a),-cos(a),z)
    obj.scale=(r,r*.62,r*1.19)
    obj.rotation_euler.z=a

back=mat("Mandarin sweep",(.94,.184,.024),0,.68)
plinth=mat("Tangerine lacquer",(.85,.093,.008),.09,.26)
profile=[(-30,-2.6),(2,-2.6)]+[(2+4*sin(i*pi/48),1.4-4*cos(i*pi/48)) for i in range(1,25)]+[(6,30)]
mesh("Cyclorama",[(x,y,z) for y,z in profile for x in (-35,35)],
     [(i,i+1,i+3,i+2) for i in range(0,2*len(profile)-2,2)],back)
lathe("Podium",[(2.55,-2.62),(2.55,-2.02),(2.54,-1.97),(2.5,-1.935),(0,-1.935)],plinth,None)


def aim(obj,target):
    obj.rotation_euler=(Vector(target)-obj.location).to_track_quat('-Z','Y').to_euler()


def light(name,pos,power,w,h,color,target=(0,0,0)):
    data=bpy.data.lights.new(name,'AREA')
    data.energy=power*.69
    data.shape='RECTANGLE'
    data.size=w
    data.size_y=h
    data.color=color
    obj=bpy.data.objects.new(name,data)
    scene.collection.objects.link(obj)
    obj.location=pos
    aim(obj,target)


light("Key",(-4,-4,5),690,3,6,(1,.94,.85))
light("Edge",(3,1,3),960,1.1,5,(1,.85,.55))
light("Soft fill",(4,-4,1),260,2,5,(.83,.89,1))
light("Lid",(-1,1,7),600,3,3,(1,.95,.87))
light("Pool",(-2,2,2),500,3,3,(1,.55,.19),(0,6,1))
camera=bpy.data.objects.new("Product camera",bpy.data.cameras.new("Portrait lens"))
scene.collection.objects.link(camera)
scene.camera=camera
camera.data.lens=58
camera.data.sensor_fit='VERTICAL'
camera.data.sensor_height=36
for start,end,first,last in cfg["shots"]:
    for frame,pose in ((start,first),(end,last)):
        angle,distance,height,focus,roll,turn=pose
        a=radians(angle)
        camera.location=(distance*sin(a),-distance*cos(a),height)
        aim(camera,(0,0,focus))
        rig.rotation_euler=(0,radians(roll),radians(turn))
        for ob,attr in ((camera,"location"),(camera,"rotation_euler"),(rig,"rotation_euler")):
            ob.keyframe_insert(data_path=attr,frame=frame)
scene.frame_set(1)
scene.render.filepath="//frames/frame-"
if cfg.get("save_blend"):
    bpy.ops.wm.save_as_mainfile(filepath=str(folder/"product.blend"))
for number in cfg["render_frames"]:
    scene.frame_set(number)
    scene.render.filepath=str(folder/f"frame-{number:04}.png")
    bpy.ops.render.render(write_still=True)
