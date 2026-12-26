"""Run only in an isolated Blender process. Builds an animated, closed trefoil."""
from math import cos, sin, pi
from pathlib import Path
import sys
import bpy
from mathutils import Vector

if __name__ != "__main__" or not bpy.app.background or "--factory-startup" not in sys.argv:
    raise RuntimeError("Use the animation-lab command")
out = Path(sys.argv[sys.argv.index("--")+1])
out.mkdir()
bpy.ops.wm.read_factory_settings(use_empty=True)
s = bpy.context.scene
s.render.engine = "CYCLES"
s.cycles.samples = 8
s.cycles.max_bounces = 3
s.cycles.use_denoising = True
s.render.use_persistent_data = True
s.render.resolution_x = s.render.resolution_y = 720
s.render.resolution_percentage = 100
s.render.fps = 24
s.frame_end = 72
s.render.film_transparent = True
s.render.image_settings.file_format = "PNG"
s.render.image_settings.color_mode = "RGBA"
s.render.image_settings.compression = 12
s.view_settings.view_transform = "AgX"
s.view_settings.look = "AgX - Medium High Contrast"
s.world = bpy.data.worlds.new("Deep water")
s.world.color = (.052,.086,.14)
prefs = bpy.context.preferences.addons["cycles"].preferences
for kind in ("OPTIX","CUDA","HIP","METAL"):
    try:
        prefs.compute_device_type = kind
        prefs.refresh_devices()
        if any(d.type==kind for d in prefs.devices):
            for dev in prefs.devices:
                dev.use = dev.type==kind
            s.cycles.device = "GPU"
            print("TIDE device",kind,flush=True)
            break
    except (TypeError,RuntimeError):
        pass


def add(name,data,location=(0,0,0)):
    obj = bpy.data.objects.new(name,data)
    s.collection.objects.link(obj)
    obj.location = location
    if location!=(0,0,0):
        obj.rotation_euler = (-Vector(location)).to_track_quat("-Z","Y").to_euler()
    return obj


camera = add("Portrait insert",bpy.data.cameras.new("Ortho"),(0,0,12))
camera.data.type = "ORTHO"
camera.data.ortho_scale = 7.8
s.camera = camera
for name,location,color,power,size in [
    ("Warm softbox",(-4,4,6),(1,.83,.60),1150,5),
    ("Glacier edge",(4,1,2),(.27,.86,1),1050,3),
    ("Copper kicker",(-1,-4,-1),(1,.22,.065),1300,3.5)]:
    lamp = bpy.data.lights.new(name,"AREA")
    lamp.color, lamp.energy, lamp.size = color,power,size
    lamp.shape = "RECTANGLE"
    lamp.size_y = 1.6
    add(name,lamp,location)

curve = bpy.data.curves.new("Trefoil centreline","CURVE")
curve.dimensions = "3D"
curve.bevel_depth = .465
curve.bevel_resolution = 12
path = curve.splines.new("POLY")
path.points.add(479)
path.use_cyclic_u = True
for i,p in enumerate(path.points):
    a = i*2*pi/480
    p.co = (sin(a)+2*sin(2*a),cos(a)-2*cos(2*a),-sin(3*a),1)
knot = add("Tide / continuous knot",curve)
mat = bpy.data.materials.new("Patina / facing and mineral grain")
mat.use_nodes = True
nodes,links = mat.node_tree.nodes,mat.node_tree.links
bs = nodes.get("Principled BSDF")
bs.inputs["Metallic"].default_value = .67
bs.inputs["Roughness"].default_value = .245
facing = nodes.new("ShaderNodeLayerWeight")
facing.location = (-800,280)
ramp = nodes.new("ShaderNodeValToRGB")
ramp.location = (-540,300)
ramp.color_ramp.elements[0].color = (.012,.19,.22,1)
ramp.color_ramp.elements[1].color = (1,.48,.12,1)
ramp.color_ramp.elements.new(.48).color = (.045,.64,.62,1)
ramp.color_ramp.elements.new(.82).color = (.035,.09,.22,1)
links.new(facing.outputs["Facing"],ramp.inputs["Fac"])
links.new(ramp.outputs["Color"],bs.inputs["Base Color"])
noise = nodes.new("ShaderNodeTexNoise")
noise.location = (-790,-140)
noise.inputs["Scale"].default_value = 115
noise.inputs["Detail"].default_value = 3
bump = nodes.new("ShaderNodeBump")
bump.location = (-420,-90)
bump.inputs["Strength"].default_value = .17
bump.inputs["Distance"].default_value = .018
links.new(noise.outputs["Fac"],bump.inputs["Height"])
links.new(bump.outputs["Normal"],bs.inputs["Normal"])
curve.materials.append(mat)
for f in range(1,73):
    t = (f-1)/71
    knot.rotation_euler = (.38*sin(2*pi*t),.53*cos(pi*t),1.74*t-.45)
    knot.keyframe_insert(data_path="rotation_euler",frame=f)
s.frame_set(1)
s.render.filepath = "//form-"
bpy.ops.wm.save_as_mainfile(filepath=str(out/"Tide.blend"))
for f in range(1,73):
    s.frame_set(f)
    s.render.filepath = str(out/f"form-{f:04}.png")
    bpy.ops.render.render(write_still=True)
