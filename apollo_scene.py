"""Two original illustrative sets. Open only through the documentary builder."""
from math import sin, cos, pi, exp
from pathlib import Path
import random
import sys
import bpy
from mathutils import Vector, noise

if __name__!="__main__" or not bpy.app.background or "--factory-startup" not in sys.argv:
    raise RuntimeError("Use documentary builder")
folder = Path(sys.argv[sys.argv.index("--")+1])
key = folder.name
desk = key=="archive-desk"
if not desk and key!="lunar-soil":
    raise ValueError("Unknown set")
rng = random.Random(11)
noise.seed_set(11)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.samples = 10 if desk else 7
scene.cycles.max_bounces = 2
scene.cycles.use_denoising = True
scene.render.use_persistent_data = True
scene.render.resolution_x,scene.render.resolution_y = 432,768
scene.render.resolution_percentage = 100
scene.render.fps = 16
scene.frame_end = 72
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.compression = 9
scene.view_settings.view_transform = "AgX"
scene.view_settings.look = "AgX - Medium High Contrast"
scene.world = bpy.data.worlds.new("Stage")
scene.world.color = (.045,.064,.095) if desk else (.018,.019,.021)
prefs = bpy.context.preferences.addons["cycles"].preferences
for backend in ("OPTIX","CUDA","HIP","METAL"):
    try:
        prefs.compute_device_type = backend
        prefs.refresh_devices()
        if any(d.type==backend for d in prefs.devices):
            for dev in prefs.devices:
                dev.use = dev.type==backend
            scene.cycles.device = "GPU"
            print("Device",backend,flush=True)
            break
    except (TypeError,RuntimeError):
        pass


def aim(obj,point):
    obj.rotation_euler = (Vector(point)-obj.location).to_track_quat("-Z","Y").to_euler()


def light(name,kind,pos,energy,color,size):
    data = bpy.data.lights.new(name,kind)
    obj = bpy.data.objects.new(name,data)
    scene.collection.objects.link(obj)
    data.energy,data.color = energy,color
    if kind=="AREA":
        data.size = size
    if kind=="SPOT":
        data.spot_size,data.spot_blend = size,.62
    if kind=="SUN":
        data.angle = size
    obj.location = pos
    aim(obj,(0,0,0))
    return obj


def material(name,rgb,rough=.65,metal=0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bs = m.node_tree.nodes.get("Principled BSDF")
    bs.inputs["Base Color"].default_value = (*rgb,1)
    bs.inputs["Roughness"].default_value = rough
    bs.inputs["Metallic"].default_value = metal
    return m


def box(name,pos,scale,mat,angle=0,bevel=.008):
    bpy.ops.mesh.primitive_cube_add(size=2,location=pos)
    ob = bpy.context.object
    ob.name = name
    ob.scale = scale
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    ob.rotation_euler.z = angle
    ob.data.materials.append(mat)
    if bevel:
        mod = ob.modifiers.new("Soft edge","BEVEL")
        mod.width,mod.segments = bevel,3
    return ob


def grit(mat,scale,strength):
    nodes,links = mat.node_tree.nodes,mat.node_tree.links
    n = nodes.new("ShaderNodeTexNoise")
    n.inputs["Scale"].default_value = scale
    n.inputs["Detail"].default_value = 5
    b = nodes.new("ShaderNodeBump")
    b.inputs["Strength"].default_value = strength
    b.inputs["Distance"].default_value = .016
    links.new(n.outputs["Fac"],b.inputs["Height"])
    links.new(b.outputs["Normal"],nodes.get("Principled BSDF").inputs["Normal"])


if desk:
    wood = material("Slate",(.035,.065,.073))
    grit(wood,190,.52)
    box("Work surface",(0,0,-.07),(7,7,.07),wood)
    ivory = material("Baryta paper",(.81,.77,.64))
    tan = material("Manila",(.36,.17,.055))
    brass = material("Brass",(.53,.29,.075),.29,.84)
    black = material("Black enamel",(.009,.014,.017),.26,.42)
    box("File",(.52,.22,.035),(1.34,1.58,.03),tan,-.26)
    for i in range(4):
        box("Contact paper",(-.08,.06,.073+i*.009),(.98,1.05,.004),ivory,.04*i,.002)
    photo = material("AS11-40-5878",(.5,.5,.5))
    tex = photo.node_tree.nodes.new("ShaderNodeTexImage")
    tex.image = bpy.data.images.load(str(folder.parent/"apollo-print.jpg"))
    tex.image.pack()
    photo.node_tree.links.new(tex.outputs["Color"],photo.node_tree.nodes.get("Principled BSDF").inputs["Base Color"])
    bpy.ops.mesh.primitive_plane_add(size=1.83,location=(-.08,.06,.106),rotation=(0,0,.12))
    bpy.context.object.data.materials.append(photo)
    for r,z,m in [(.38,.12,black),(.35,.178,brass),(.329,.19,black),(.27,.204,brass),(.251,.215,black)]:
        bpy.ops.mesh.primitive_cylinder_add(vertices=80,radius=r,depth=.055,location=(-1.06,1.28,z))
        bpy.context.object.data.materials.append(m)
    for i in range(2):
        box("Grease pencil",(1.19+i*.13,-.34,.143),(.038,1.03,.038),[brass,black][i],-.16,.025)
    for i in range(10):
        box("Measure",(-.93+i*.175,-1.25,.021),(.005,.034 if i%2 else .064,.004),brass)
    fog = bpy.data.materials.new("Dust in the inspection light")
    fog.use_nodes = True
    tree = fog.node_tree
    tree.nodes.remove(tree.nodes.get("Principled BSDF"))
    scatter = tree.nodes.new("ShaderNodeVolumeScatter")
    scatter.inputs["Density"].default_value = .045
    scatter.inputs["Anisotropy"].default_value = .26
    tree.links.new(scatter.outputs[0],tree.nodes.get("Material Output").inputs["Volume"])
    box("Studio haze",(0,0,2.8),(5,5,2.81),fog,bevel=0)
    light("Desk lamp","SPOT",(-1.8,1.1,2.8),560,(1,.73,.43),.87)
    light("Skylight","AREA",(2,2,3),74,(.37,.65,1),2)
else:
    soil = material("Regolith",(.265,.248,.226),.94)
    grit(soil,380,.77)
    def height(x,y):
        u,v = .92*x-.39*y,.39*x+.92*y
        dist = (abs(u/.48)**3+abs(v/1.04)**3)**(1/3)
        mask = max(0,min(1,(1-dist)*25))
        tread = max(0,min(1,cos(v*38)*3+.55))
        rock = noise.fractal(Vector((x*3,y*3,1)),.81,2,5)*.062
        return rock*(1-.89*mask)+rng.uniform(-.007,.007)-mask*(.095+.043*tread)+.032*exp(-((dist-1)/.055)**2)
    n = 320
    verts = [(x/n*6-3,y/n*6-3,height(x/n*6-3,y/n*6-3)) for y in range(n+1) for x in range(n+1)]
    faces = [(i,i+1,i+n+2,i+n+1) for y in range(n) for i in range(y*(n+1),y*(n+1)+n)]
    mesh = bpy.data.meshes.new("Granular relief")
    mesh.from_pydata(verts,[],faces)
    mesh.update()
    ground = bpy.data.objects.new("Illustrative tread impression",mesh)
    scene.collection.objects.link(ground)
    mesh.materials.append(soil)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=1)
    rock = bpy.context.object
    rock.data.materials.append(soil)
    for i in range(720):
        x,y = rng.uniform(-2,2),rng.uniform(-2,2)
        if abs(.92*x-.39*y)<.54 and abs(.39*x+.92*y)<1.1:
            continue
        obj = rock.copy()
        scene.collection.objects.link(obj)
        obj.location = (x,y,height(x,y))
        r = .009+.069*rng.random()**4
        obj.scale = (r,r*.74,r*.56)
        obj.rotation_euler = (rng.random(),rng.random(),rng.random()*pi)
    bpy.data.objects.remove(rock,do_unlink=True)
    light("Grazing sunlight","SUN",(-4,2,2.2),6,(1,.96,.89),.012)

bpy.ops.object.camera_add()
camera = scene.camera = bpy.context.object
camera.data.lens = 53
camera.data.dof.use_dof = True
camera.data.dof.aperture_fstop = .42 if desk else .54
camera.data.dof.aperture_blades = 7
for i in range(1,73):
    t = (1-cos(pi*(i-1)/71))/2
    camera.location = ((.89-.94*t,-2.83+.96*t,3.41-.53*t) if desk else
                       (-.98+1.33*t,-2.37+.61*t,2.02+.57*t))
    target = (.09,-.11,.105) if desk else (0,-.17+.29*t,-.09)
    aim(camera,target)
    camera.data.dof.focus_distance = (camera.location-Vector(target)).length
    camera.data.dof.keyframe_insert(data_path="focus_distance",frame=i)
    camera.keyframe_insert(data_path="location",frame=i)
    camera.keyframe_insert(data_path="rotation_euler",frame=i)
scene.render.filepath = "//shot-"
scene.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=str(folder/"set.blend"))
for i in [36,1,72]+[f for f in range(2,72) if f!=36]:
    scene.frame_set(i)
    scene.render.filepath = str(folder/f"shot-{i:03}.png")
    bpy.ops.render.render(write_still=True)
