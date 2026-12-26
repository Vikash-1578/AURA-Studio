"""Original illustrative night slope for the Dyatlov sequence. Run through the builder.

Reconstruction, not a survey. The slope angle follows the reported 15 degrees of the
tent site on Kholat Syakhl; the terrain shape, tent and snow are invented for staging.
"""
from math import radians, sin, cos, pi
from pathlib import Path
import sys
import bpy
from mathutils import Vector, noise

if __name__ != "__main__" or not bpy.app.background or "--factory-startup" not in sys.argv:
    raise RuntimeError("Use the Dyatlov builder")
args = sys.argv[sys.argv.index("--")+1:]
folder = Path(args[0]).absolute()  # Blender resolves a relative render path oddly
folder.mkdir(parents=True, exist_ok=True)
draft = "--draft" in args
SIZE = (216, 384) if draft else (432, 768)
SAMPLES = 8 if draft else 48
FRAMES = 36 if draft else 120
FPS = 12 if draft else 30

noise.seed_set(1959)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.samples = SAMPLES
scene.cycles.max_bounces = 3
scene.cycles.use_denoising = True
scene.render.use_persistent_data = True
scene.render.resolution_x, scene.render.resolution_y = SIZE
scene.render.fps = FPS
scene.frame_end = FRAMES
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.compression = 9
scene.view_settings.view_transform = "AgX"
scene.view_settings.look = "AgX - Medium High Contrast"
scene.render.filepath = str(folder/"slope-")

world = bpy.data.worlds.new("Night")
scene.world = world
world.use_nodes = True
sky = world.node_tree.nodes["Background"]
sky.inputs["Strength"].default_value = 1.0
# Sparse stars over a cold gradient instead of an empty band of sky.
nodes, links = world.node_tree.nodes, world.node_tree.links
coords = nodes.new("ShaderNodeTexCoord")
field = nodes.new("ShaderNodeTexVoronoi")
field.feature = "F1"
field.inputs["Scale"].default_value = 420
points = nodes.new("ShaderNodeValToRGB")
points.color_ramp.interpolation = "CONSTANT"
points.color_ramp.elements[0].position = .0
points.color_ramp.elements[0].color = (.85, .88, 1, 1)
points.color_ramp.elements[1].position = .035
points.color_ramp.elements[1].color = (0, 0, 0, 1)
horizon = nodes.new("ShaderNodeMix")
horizon.data_type = "RGBA"
height = nodes.new("ShaderNodeSeparateXYZ")
links.new(coords.outputs["Generated"], field.inputs["Vector"])
links.new(field.outputs["Distance"], points.inputs["Fac"])
links.new(coords.outputs["Generated"], height.inputs["Vector"])
links.new(height.outputs["Z"], horizon.inputs["Factor"])
horizon.inputs[6].default_value = (.030, .042, .072, 1)
horizon.inputs[7].default_value = (.006, .010, .026, 1)
add = nodes.new("ShaderNodeMix")
add.data_type = "RGBA"
add.blend_type = "ADD"
add.inputs["Factor"].default_value = .5
links.new(horizon.outputs[2], add.inputs[6])
links.new(points.outputs["Color"], add.inputs[7])
links.new(add.outputs[2], sky.inputs["Color"])

prefs = bpy.context.preferences.addons["cycles"].preferences
for backend in ("OPTIX", "CUDA", "HIP", "METAL"):
    try:
        prefs.compute_device_type = backend
        prefs.refresh_devices()
        if any(d.type == backend for d in prefs.devices):
            for device in prefs.devices:
                device.use = device.type == backend
            scene.cycles.device = "GPU"
            print("Device", backend, flush=True)
            break
    except (TypeError, RuntimeError):
        pass


def material(name, rgb, rough):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*rgb, 1)
    bsdf.inputs["Roughness"].default_value = rough
    return mat


def wind_crust(mat, scale, strength):
    """Sastrugi: wind-carved ridges on the snow surface."""
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    stretched = nodes.new("ShaderNodeMapping")
    stretched.inputs["Scale"].default_value = (1, .22, 1)
    source = nodes.new("ShaderNodeTexCoord")
    grain = nodes.new("ShaderNodeTexNoise")
    grain.inputs["Scale"].default_value = scale
    grain.inputs["Detail"].default_value = 7
    bump = nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = strength
    bump.inputs["Distance"].default_value = .05
    links.new(source.outputs["Object"], stretched.inputs["Vector"])
    links.new(stretched.outputs["Vector"], grain.inputs["Vector"])
    links.new(grain.outputs["Fac"], bump.inputs["Height"])
    links.new(bump.outputs["Normal"], nodes.get("Principled BSDF").inputs["Normal"])


# Slope: a 15 degree plane broken by drifts, dense enough to read against the sky.
bpy.ops.mesh.primitive_grid_add(x_subdivisions=160, y_subdivisions=160, size=120)
slope = bpy.context.object
slope.name = "Kholat slope"
tilt = radians(15)
for vertex in slope.data.vertices:
    x, y = vertex.co.x, vertex.co.y
    drift = noise.noise(Vector((x*.045, y*.045, 0)))*1.5
    ripple = noise.noise(Vector((x*.17, y*.035, 4)))*.45
    vertex.co.z = y*-sin(tilt) + drift + ripple
snow = material("Wind snow", (.74, .79, .88), .42)
wind_crust(snow, 26, .9)
slope.data.materials.append(snow)
slope.data.polygons.foreach_set("use_smooth", [True]*len(slope.data.polygons))

# A real ridge silhouette: sharp peaks against the sky, not a soft white band.
profile, faces, steps = [], [], 140
for i in range(steps+1):
    across = -170 + 340*i/steps
    peak = (6.0 + noise.noise(Vector((across*.022, 0, 9)))*6.5
            + max(0, noise.noise(Vector((across*.085, 3, 1))))*4.0)
    profile.append((across, 0, peak-3.5))
    profile.append((across, 0, -14))
for i in range(steps):
    faces.append((2*i, 2*i+1, 2*i+3, 2*i+2))
mesh = bpy.data.meshes.new("Far ridge")
mesh.from_pydata(profile, [], faces)
mesh.update()
ridge = bpy.data.objects.new("Far ridge", mesh)
scene.collection.objects.link(ridge)
ridge.location = (0, -96, 0)
ridge.data.materials.append(material("Far snow", (.19, .24, .35), .75))

# The tent: a ridge-pole A-frame with a sagging roof, the near end cut open.
canvas = material("Canvas", (.60, .56, .48), .82)
length, width, height, panels = 3.6, 1.45, 1.05, 12
verts, faces = [], []
for i in range(panels+1):
    along = i/panels
    y = -length/2 + length*along
    sag = -.18*sin(pi*along)  # the ridge dips between the poles
    lean = .10*sin(pi*along)  # one wall pushed in by the wind
    verts += [(0, y, height+sag), (-width/2-lean, y, 0), (width/2, y, 0)]
for i in range(panels):
    a, b = 3*i, 3*(i+1)
    faces += [(a, a+1, b+1, b), (a, b, b+2, a+2)]
faces.append((3*panels, 3*panels+1, 3*panels+2))  # far end closed
faces.append((0, 2, 1))  # near end: only a narrow flap left, the rest is the cut
tent_mesh = bpy.data.meshes.new("Tent")
tent_mesh.from_pydata(verts, [], faces)
tent_mesh.update()
tent = bpy.data.objects.new("Tent", tent_mesh)
scene.collection.objects.link(tent)
tent.location = (1.1, 2.1, .02)
tent.rotation_euler = (0, 0, radians(-16))
tent.data.materials.append(canvas)
thickness = tent.modifiers.new("Canvas", "SOLIDIFY")
thickness.thickness = .025
for polygon in tent.data.polygons:
    polygon.use_smooth = False

for side in (-1, 1):  # ridge poles leaning out of the drift
    bpy.ops.mesh.primitive_cylinder_add(radius=.035, depth=1.5, vertices=8,
                                        location=(1.1, 2.1+side*length/2*.95, .55))
    pole = bpy.context.object
    pole.name = f"Pole {side}"
    pole.rotation_euler = (radians(9*side), radians(5), 0)
    pole.data.materials.append(material("Pole", (.21, .17, .13), .85))

bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(.35, 3.5, -.25), segments=16, ring_count=10)
drift = bpy.context.object
drift.name = "Drift against the tent"
drift.scale = (2.3, 1.5, .55)
bpy.ops.object.transform_apply(scale=True)
drift.data.materials.append(snow)
for polygon in drift.data.polygons:
    polygon.use_smooth = True

# Low moon behind the ridge, cold and hard, plus a faint fill from the snow field.
moon = bpy.data.lights.new("Moon", "SUN")
moon_obj = bpy.data.objects.new("Moon", moon)
scene.collection.objects.link(moon_obj)
moon.energy = 2.6
moon.color = (.64, .74, 1)
moon.angle = radians(1.4)
moon_obj.location = (-26, -42, 20)
moon_obj.rotation_euler = (Vector((0, 4, 0))-moon_obj.location).to_track_quat("-Z", "Y").to_euler()

fill = bpy.data.lights.new("Snow bounce", "AREA")
fill_obj = bpy.data.objects.new("Snow bounce", fill)
scene.collection.objects.link(fill_obj)
fill.energy, fill.color, fill.size = 180, (.30, .40, .62), 40
fill_obj.location = (14, 16, 9)
fill_obj.rotation_euler = (Vector((0, 2, 0))-fill_obj.location).to_track_quat("-Z", "Y").to_euler()

# Camera: a slow push down the slope with a small rise and a touch of drift,
# so the tent grows in frame instead of sitting still in a locked plate.
camera_data = bpy.data.cameras.new("Shot")
camera_data.lens = 40
camera_data.dof.use_dof = True
camera_data.dof.focus_distance = 11
camera_data.dof.aperture_fstop = 2.6
camera = bpy.data.objects.new("Shot", camera_data)
scene.collection.objects.link(camera)
scene.camera = camera
bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"
start, end = Vector((7.4, 17.5, 4.1)), Vector((3.1, 9.2, 2.05))
for frame in range(1, FRAMES+1):
    progress = (frame-1)/(FRAMES-1)
    eased = progress*progress*(3-2*progress)
    position = start.lerp(end, eased)
    position.x += sin(progress*pi*1.7)*.16
    position.z += sin(progress*pi*2.6)*.05
    camera.location = position
    target = Vector((1.1, 2.0, .55+progress*.18))
    camera.rotation_euler = (target-position).to_track_quat("-Z", "Y").to_euler()
    camera.keyframe_insert("location", frame=frame)
    camera.keyframe_insert("rotation_euler", frame=frame)
    camera_data.dof.focus_distance = (position-target).length
    camera_data.keyframe_insert("dof.focus_distance", frame=frame)
folder.mkdir(parents=True, exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=str(folder/"set.blend"))
bpy.ops.render.render(animation=True)
print("Rendered", FRAMES, "frames at", SIZE, flush=True)
