"""Build and render a 3D set inside Blender from a JSON description. Run through set3d.py.

Topic-free. Terrain, ridge, objects, lights and the camera move all arrive as data, so a
different subject is a different description, not different code. Nothing here is a
survey: terrain and props are illustrative unless a description says otherwise.
"""
from math import radians, sin, pi
from pathlib import Path
import json
import sys
import bpy
from mathutils import Vector, noise

if __name__ != "__main__" or not bpy.app.background or "--factory-startup" not in sys.argv:
    raise RuntimeError("Use set3d.py")
args = sys.argv[sys.argv.index("--")+1:]
config = json.loads(Path(args[0]).read_text(encoding="utf-8"))
folder = Path(args[1]).absolute()
folder.mkdir(parents=True, exist_ok=True)
draft = "--draft" in args

size = config.get("draft_resolution" if draft else "resolution", [432, 768])
frames = config.get("draft_frames", 36) if draft else config.get("frames", 120)
samples = config.get("draft_samples", 8) if draft else config.get("samples", 48)
fps = config.get("draft_fps", 12) if draft else config.get("fps", 30)
noise.seed_set(int(config.get("seed", 1)))

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.samples = samples
scene.cycles.max_bounces = config.get("bounces", 3)
scene.cycles.use_denoising = True
scene.render.use_persistent_data = True
scene.render.resolution_x, scene.render.resolution_y = size
scene.render.fps = fps
scene.frame_end = frames
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.compression = 9
scene.view_settings.view_transform = config.get("view_transform", "AgX")
scene.view_settings.look = config.get("look", "AgX - Medium High Contrast")
scene.render.filepath = str(folder/(config.get("id", "set")+"-"))

world = bpy.data.worlds.new("World")
scene.world = world
world.use_nodes = True
sky = world.node_tree.nodes["Background"]
sky_spec = config.get("world", {})
sky.inputs["Strength"].default_value = sky_spec.get("strength", 1.0)
nodes, links = world.node_tree.nodes, world.node_tree.links
if sky_spec.get("stars"):
    coords = nodes.new("ShaderNodeTexCoord")
    field = nodes.new("ShaderNodeTexVoronoi")
    field.inputs["Scale"].default_value = sky_spec.get("star_scale", 420)
    points = nodes.new("ShaderNodeValToRGB")
    points.color_ramp.interpolation = "CONSTANT"
    points.color_ramp.elements[0].position = 0
    points.color_ramp.elements[0].color = (.85, .88, 1, 1)
    points.color_ramp.elements[1].position = sky_spec.get("star_density", .035)
    points.color_ramp.elements[1].color = (0, 0, 0, 1)
    height = nodes.new("ShaderNodeSeparateXYZ")
    horizon = nodes.new("ShaderNodeMix")
    horizon.data_type = "RGBA"
    horizon.inputs[6].default_value = (*sky_spec.get("high", [.030, .042, .072]), 1)
    horizon.inputs[7].default_value = (*sky_spec.get("low", [.006, .010, .026]), 1)
    blend = nodes.new("ShaderNodeMix")
    blend.data_type = "RGBA"
    blend.blend_type = "ADD"
    blend.inputs["Factor"].default_value = .5
    links.new(coords.outputs["Generated"], field.inputs["Vector"])
    links.new(field.outputs["Distance"], points.inputs["Fac"])
    links.new(coords.outputs["Generated"], height.inputs["Vector"])
    links.new(height.outputs["Z"], horizon.inputs["Factor"])
    links.new(horizon.outputs[2], blend.inputs[6])
    links.new(points.outputs["Color"], blend.inputs[7])
    links.new(blend.outputs[2], sky.inputs["Color"])
else:
    sky.inputs["Color"].default_value = (*sky_spec.get("colour", [.011, .017, .035]), 1)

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


def material(spec):
    mat = bpy.data.materials.new(spec.get("name", "Surface"))
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*spec.get("colour", [.7, .7, .7]), 1)
    bsdf.inputs["Roughness"].default_value = spec.get("roughness", .6)
    if spec.get("metallic"):
        bsdf.inputs["Metallic"].default_value = spec["metallic"]
    crust = spec.get("crust")
    if crust:
        nodes, links = mat.node_tree.nodes, mat.node_tree.links
        source = nodes.new("ShaderNodeTexCoord")
        mapping = nodes.new("ShaderNodeMapping")
        mapping.inputs["Scale"].default_value = tuple(crust.get("stretch", [1, .22, 1]))
        grain = nodes.new("ShaderNodeTexNoise")
        grain.inputs["Scale"].default_value = crust.get("scale", 26)
        grain.inputs["Detail"].default_value = crust.get("detail", 7)
        bump = nodes.new("ShaderNodeBump")
        bump.inputs["Strength"].default_value = crust.get("strength", .9)
        bump.inputs["Distance"].default_value = crust.get("distance", .05)
        links.new(source.outputs["Object"], mapping.inputs["Vector"])
        links.new(mapping.outputs["Vector"], grain.inputs["Vector"])
        links.new(grain.outputs["Fac"], bump.inputs["Height"])
        links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


materials = {name: material(dict(spec, name=name))
             for name, spec in config.get("materials", {}).items()}


def surface(name):
    if name not in materials:
        raise ValueError("Unknown material: " + str(name))
    return materials[name]


def outward(obj):
    """Point every normal out. A hand-built mesh can come out inside-first and shade black."""
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.mesh.normals_make_consistent(inside=False)
    bpy.ops.object.mode_set(mode="OBJECT")


def smooth(obj, flag=True):
    obj.data.polygons.foreach_set("use_smooth", [flag]*len(obj.data.polygons))


terrain = config.get("terrain")
if terrain:
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=terrain.get("subdivisions", 160),
                                    y_subdivisions=terrain.get("subdivisions", 160),
                                    size=terrain.get("size", 120))
    ground = bpy.context.object
    ground.name = terrain.get("name", "Terrain")
    tilt = radians(terrain.get("slope_deg", 0))
    drift, ripple = terrain.get("drift", 1.5), terrain.get("ripple", .45)
    for vertex in ground.data.vertices:
        x, y = vertex.co.x, vertex.co.y
        vertex.co.z = (y*-sin(tilt)
                       + noise.noise(Vector((x*.045, y*.045, 0)))*drift
                       + noise.noise(Vector((x*.17, y*.035, 4)))*ripple)
    ground.data.materials.append(surface(terrain.get("material", "ground")))
    smooth(ground)

ridge = config.get("ridge")
if ridge:
    profile, faces, steps = [], [], ridge.get("steps", 140)
    reach = ridge.get("width", 340)
    for i in range(steps+1):
        across = -reach/2 + reach*i/steps
        peak = (ridge.get("height", 6)
                + noise.noise(Vector((across*.022, 0, 9)))*ridge.get("roughness", 6.5)
                + max(0, noise.noise(Vector((across*.085, 3, 1))))*ridge.get("spikes", 4))
        profile += [(across, 0, peak-ridge.get("base", 3.5)), (across, 0, -14)]
    for i in range(steps):
        faces.append((2*i, 2*i+1, 2*i+3, 2*i+2))
    mesh = bpy.data.meshes.new("Ridge")
    mesh.from_pydata(profile, [], faces)
    mesh.update()
    far = bpy.data.objects.new("Ridge", mesh)
    scene.collection.objects.link(far)
    far.location = (0, -ridge.get("distance", 96), 0)
    outward(far)
    far.data.materials.append(surface(ridge.get("material", "far")))


def a_frame(spec):
    """A ridge-pole tent in canvas: sagging roof, wind-pushed wall, slack between poles.

    Cloth is what makes it read as fabric rather than a solid: the panels carry noise
    wrinkles that run with the ridge, the walls bow outward under their own weight, and
    the near end can be left open where the canvas was cut.
    """
    length = spec.get("length", 3.6)
    width, height = spec.get("width", 1.45), spec.get("height", 1.05)
    panels, ribs = spec.get("panels", 28), spec.get("ribs", 7)
    wrinkle = spec.get("wrinkle", .035)
    belly = spec.get("belly", .13)
    verts, faces = [], []
    for i in range(panels+1):
        along = i/panels
        y = -length/2 + length*along
        slack = sin(pi*along)                      # most sag midway between the poles
        ridge_z = height - spec.get("sag", .20)*slack
        for j in range(ribs+1):
            across = j/ribs                        # 0 left hem, .5 ridge, 1 right hem
            side = 1 if across > .5 else -1
            run = abs(across-.5)*2                 # 1 at the hem, 0 at the ridge
            x = side*(width/2)*run
            z = ridge_z*(1-run)
            bow = belly*slack*(1-run)*run*4        # canvas bellies out between poles
            x += side*bow
            if side < 0:
                x -= spec.get("lean", .10)*slack*(1-run)
            crease = noise.noise(Vector((along*7.5, across*5.5, 3.1)))*wrinkle
            verts.append((x, y, z + crease*(1-run*.4)))
    stride = ribs+1
    for i in range(panels):
        for j in range(ribs):
            a = i*stride+j
            faces.append((a, a+1, a+stride+1, a+stride))
    far = [panels*stride+j for j in range(stride)]
    faces.append(tuple(far))
    if not spec.get("open_end", True):
        faces.append(tuple(reversed(range(stride))))
    mesh = bpy.data.meshes.new(spec.get("name", "Tent"))
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(spec.get("name", "Tent"), mesh)
    scene.collection.objects.link(obj)
    outward(obj)
    thickness = obj.modifiers.new("Canvas", "SOLIDIFY")
    thickness.thickness = spec.get("thickness", .02)
    smooth(obj)
    return obj


def guyline(spec):
    """A rope from a point on the tent to a peg in the snow, sagging under its own weight."""
    start = Vector(tuple(spec.get("start", [0, 0, 1])))
    end = Vector(tuple(spec.get("end", [1, 0, 0])))
    steps = spec.get("steps", 10)
    radius = spec.get("radius", .012)
    drop = spec.get("drop", .05)
    points = []
    for i in range(steps+1):
        t = i/steps
        point = start.lerp(end, t)
        point.z -= drop*sin(pi*t)
        points.append(point)
    curve = bpy.data.curves.new(spec.get("name", "Guy line"), "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 2
    line = curve.splines.new("POLY")
    line.points.add(len(points)-1)
    for point, slot in zip(points, line.points):
        slot.co = (*point, 1)
    obj = bpy.data.objects.new(spec.get("name", "Guy line"), curve)
    scene.collection.objects.link(obj)
    return obj


def mound(spec):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(0, 0, 0),
                                         segments=16, ring_count=10)
    obj = bpy.context.object
    obj.name = spec.get("name", "Mound")
    obj.scale = tuple(spec.get("scale", [2, 1.4, .5]))
    bpy.ops.object.transform_apply(scale=True)
    smooth(obj)
    return obj


def pole(spec):
    bpy.ops.mesh.primitive_cylinder_add(radius=spec.get("radius", .035),
                                        depth=spec.get("depth", 1.5), vertices=8)
    obj = bpy.context.object
    obj.name = spec.get("name", "Pole")
    return obj


def block(spec):
    bpy.ops.mesh.primitive_cube_add(size=1)
    obj = bpy.context.object
    obj.name = spec.get("name", "Block")
    obj.scale = tuple(spec.get("scale", [1, 1, 1]))
    bpy.ops.object.transform_apply(scale=True)
    return obj


SHAPES = {"a-frame": a_frame, "mound": mound, "pole": pole, "block": block,
          "guyline": guyline}

for spec in config.get("objects", []):
    shape = SHAPES.get(spec.get("shape"))
    if not shape:
        raise ValueError("Unknown shape: " + str(spec.get("shape")))
    obj = shape(spec)
    obj.location = tuple(spec.get("at", [0, 0, 0]))
    if spec.get("shade_flat") and hasattr(obj.data, "polygons"):
        smooth(obj, False)
    obj.rotation_euler = tuple(radians(a) for a in spec.get("rotate_deg", [0, 0, 0]))
    obj.data.materials.append(surface(spec.get("material", "ground")))

for spec in config.get("lights", []):
    kind = spec.get("type", "SUN").upper()
    if kind not in ("SUN", "AREA", "POINT", "SPOT"):
        raise ValueError("Unknown light: " + str(kind))
    data = bpy.data.lights.new(spec.get("name", kind), kind)
    obj = bpy.data.objects.new(spec.get("name", kind), data)
    scene.collection.objects.link(obj)
    data.energy = spec.get("energy", 5)
    data.color = tuple(spec.get("colour", [1, 1, 1]))
    if kind == "AREA":
        data.size = spec.get("size", 10)
    if kind == "SUN":
        data.angle = radians(spec.get("angle_deg", 1))
    obj.location = tuple(spec.get("at", [0, 0, 10]))
    look = Vector(tuple(spec.get("target", [0, 0, 0])))
    obj.rotation_euler = (look-obj.location).to_track_quat("-Z", "Y").to_euler()

move = config.get("camera", {})
camera_data = bpy.data.cameras.new("Shot")
camera_data.lens = move.get("lens", 40)
if move.get("dof"):
    camera_data.dof.use_dof = True
    camera_data.dof.aperture_fstop = move["dof"].get("fstop", 2.8)
camera = bpy.data.objects.new("Shot", camera_data)
scene.collection.objects.link(camera)
scene.camera = camera
bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"
start = Vector(tuple(move.get("from", [6, 14, 4])))
end = Vector(tuple(move.get("to", [3, 9, 2])))
target = Vector(tuple(move.get("target", [0, 0, .5])))
sway, rise = move.get("sway", 0.0), move.get("rise", 0.0)
for frame in range(1, frames+1):
    progress = (frame-1)/max(1, frames-1)
    eased = progress*progress*(3-2*progress)  # ease in and out, like a dolly
    position = start.lerp(end, eased)
    position.x += sin(progress*pi*1.7)*sway
    position.z += sin(progress*pi*2.6)*rise
    camera.location = position
    aim = Vector((target.x, target.y, target.z+progress*move.get("tilt_up", 0.0)))
    camera.rotation_euler = (aim-position).to_track_quat("-Z", "Y").to_euler()
    camera.keyframe_insert("location", frame=frame)
    camera.keyframe_insert("rotation_euler", frame=frame)
    if move.get("dof"):
        camera_data.dof.focus_distance = (position-aim).length
        camera_data.keyframe_insert("dof.focus_distance", frame=frame)

bpy.ops.wm.save_as_mainfile(filepath=str(folder/"set.blend"))
bpy.ops.render.render(animation=True)
print("Rendered", frames, "frames at", size, flush=True)
