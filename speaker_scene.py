"""Build the PULSE loudspeaker in a fresh Blender background process."""
import bpy
from mathutils import Vector
from math import sin, cos, pi, radians, exp
import sys
import json
from pathlib import Path

if __name__!="__main__" or not bpy.app.background or "--factory-startup" not in sys.argv:
    raise RuntimeError("Use the lab3d command")
folder = Path(sys.argv[sys.argv.index("--")+1])
cfg = json.loads((folder/"job.json").read_text())
bpy.ops.wm.read_factory_settings(use_empty=True)
s = bpy.context.scene
s.render.engine="CYCLES"
s.cycles.samples=cfg["samples"]
s.cycles.max_bounces=3
s.cycles.use_denoising=True
s.cycles.denoiser="OPENIMAGEDENOISE"
s.render.use_persistent_data=True
s.render.resolution_x=cfg["width"]
s.render.resolution_y=cfg["width"]*16//9
s.render.resolution_percentage=100
s.render.fps=24
s.frame_end=192
s.render.image_settings.file_format="PNG"
s.render.image_settings.compression=8
s.view_settings.view_transform="AgX"
s.view_settings.look="AgX - Medium High Contrast"
s.world=bpy.data.worlds.new("Indigo studio")
s.world.color=(.035,.052,.09)
prefs=bpy.context.preferences.addons["cycles"].preferences
if cfg["gpu"]:
    for kind in ("OPTIX","CUDA","HIP","METAL"):
        try:
            prefs.compute_device_type=kind
            prefs.refresh_devices()
            if any(d.type==kind for d in prefs.devices):
                for dev in prefs.devices:
                    dev.use=dev.type==kind
                s.cycles.device="GPU"
                print("AURA GPU",kind,flush=True)
                break
        except (TypeError,RuntimeError):
            pass


def material(name,color,metal,rough):
    m=bpy.data.materials.new(name)
    m.use_nodes=True
    bs=m.node_tree.nodes.get("Principled BSDF")
    for prop,val in [("Base Color",(*color,1)),("Metallic",metal),("Roughness",rough)]:
        bs.inputs[prop].default_value=val
    return m


def obj(name,data,parent=None):
    ob=bpy.data.objects.new(name,data)
    s.collection.objects.link(ob)
    ob.parent=parent
    return ob


def mesh(name,verts,faces,mat,parent):
    data=bpy.data.meshes.new(name)
    data.from_pydata(verts,[],faces)
    data.update()
    ob=obj(name,data,parent)
    data.materials.append(mat)
    return ob


def spin(name,profile,mat,parent,segments=112):
    verts=[]
    faces=[]
    for i in range(segments):
        a=2*pi*i/segments
        verts.extend((r*cos(a),r*sin(a),z) for r,z in profile)
    n=len(profile)
    for i in range(segments):
        for j in range(n-1):
            p=i*n+j
            q=((i+1)%segments)*n+j
            faces.append((p,q,q+1,p+1))
    ob=mesh(name,verts,faces,mat,parent)
    for face in ob.data.polygons:
        face.use_smooth=True
    return ob


def band(name,inside,outside,z,h,m,parent):
    lo,hi=z-h/2,z+h/2
    b=min(.022,h*.23,(outside-inside)*.25)
    return spin(name,[(inside+b,lo),(outside-b,lo),(outside,lo+b),(outside,hi-b),
        (outside-b,hi),(inside+b,hi),(inside,hi-b),(inside,lo+b),(inside+b,lo)],m,parent)


def torus(name,r,z,w,m,parent):
    return spin(name,[(r+w*cos(i*pi/8),z+w*sin(i*pi/8)) for i in range(17)],m,parent)


def block(name,loc,dims,mat,parent,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1)
    o=bpy.context.object
    o.name=name
    o.parent=parent
    o.location=loc
    o.dimensions=dims
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    o.rotation_euler=rot
    o.data.materials.append(mat)
    mod=o.modifiers.new("Rolled edges","BEVEL")
    mod.width=min(.035,min(dims)*.22)
    mod.segments=3
    return o


ink=material("Graphite enamel",(.021,.033,.051),.68,.26)
silver=material("Machined aluminium",(.46,.54,.62),.91,.22)
rubber=material("Elastomer",(.009,.013,.023),.04,.52)
paper=material("Carbon cone",(.048,.069,.096),.22,.41)
orange=material("Signal orange",(.95,.081,.005),.28,.26)
copper=material("Copper winding",(.92,.24,.045),.84,.19)
gold=material("Champagne trim",(.94,.54,.21),.79,.22)
back=material("Midnight sweep",(.012,.026,.055),.12,.55)
root=obj("PULSE | Turntable",None)
mag,body,coil,cone,rim=[obj(name,None,root) for name in
    ("01 Magnetic motor","02 Basket","03 Voice coil","04 Diaphragm","05 Trim")]
band("Ferrite ring",.48,1.02,-.78,.43,rubber,mag)
for z in (-1.04,-.52):
    band("Pole plate",.46,1.07,z,.105,silver,mag)
band("Pole core",.003,.38,-.76,.58,ink,mag)
band("Copper ID stripe",1.018,1.034,-.78,.045,copper,mag)
band("Basket base",.54,1.08,-.375,.16,ink,body)
band("Main frame",1.34,1.65,.43,.23,orange,body)
band("Brushed reveal",1.45,1.66,.30,.05,silver,body)
for i in range(12):
    a=2*pi*i/12
    block("Radial strut",(1.22*cos(a),1.22*sin(a),-.01),(.13,.19,.86),ink,body,(0,.61,a))
band("Former",.41,.46,-.31,.73,ink,coil)
for i in range(21):
    torus("Voice coil %02d"%i,.473,-.65+i*.029,.014,copper,coil)
band("Collar",.39,.51,.034,.064,gold,coil)
spin("Diaphragm",[(.395,.055),(.44,.045),(.75,.158),(1.22,.466),(1.285,.51),
    (1.25,.55),(.75,.21),(.43,.105),(.395,.055)],paper,cone)
for i in range(5):
    torus("Cone rib",.83+i*.083,.27+i*.06,.012,ink,cone)
torus("Suspension",1.31,.544,.118,rubber,cone)
spin("Dust cap",[(.45*cos(i*pi/48),.104+.31*sin(i*pi/48)) for i in range(25)],orange,cone)
torus("Dust cap edge",.448,.113,.023,copper,cone)
band("Face ring",1.42,1.65,.606,.12,ink,rim)
torus("Polished edge",1.627,.663,.017,silver,rim)
for i in range(8):
    a=2*pi*i/8
    o=band("Fastener",.021,.049,.672,.019,silver,rim)
    o.location=(1.531*cos(a),1.531*sin(a),0)
for j,ch in enumerate("PULSE"):
    a=(j-2)*.094-pi/2
    data=bpy.data.curves.new("Raised type","FONT")
    data.body=ch
    data.align_x="CENTER"
    data.align_y="CENTER"
    data.extrude=.009
    data.size=.155
    data.bevel_depth=.002
    data.materials.append(rubber)
    o=obj("Embossed "+ch,data,body)
    o.location=(1.65*cos(a),1.65*sin(a),.433)
    o.rotation_euler=(pi/2,0,a+pi/2)

# Smooth studio cyclorama and stepped pedestal.
loop=[(-20,-4),(3,-4)]+[(3+4*sin(i*pi/32),-4*cos(i*pi/32)) for i in range(1,17)]+[(7,15)]
wall=mesh("Cyclorama",[(x,y,z) for y,z in loop for x in (-24,24)],
    [(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(loop)-1)],back,None)
for face in wall.data.polygons:
    face.use_smooth=True
band("Podium",.001,3.55,-3.86,.28,ink,None)
torus("Podium edge",3.5,-3.72,.018,copper,None)


def aim(ob,target):
    ob.rotation_euler=(Vector(target)-ob.location).to_track_quat("-Z","Y").to_euler()


def light(name,pos,color,power,w,h,target=(0,0,0)):
    lamp=bpy.data.lights.new(name,"AREA")
    lamp.shape="RECTANGLE"
    lamp.size=w
    lamp.size_y=h
    lamp.energy=power
    lamp.color=color
    ob=obj(name,lamp)
    ob.location=pos
    aim(ob,target)


light("Soft key",(-4,-5,6),(1,.89,.78),1030,4,5)
light("Glacier strip",(4,1,3),(.33,.72,1),1280,1.2,6)
light("Amber rim",(-3,3,2),(1,.32,.08),960,1,5)
light("Front fill",(1,-4,0),(.6,.77,1),220,3,5)
light("Backdrop",(0,3,1),(.14,.53,1),840,4,4,(0,7,1))
# Confine scattering to the backdrop, keeping the optics clear near the product.
fog=bpy.data.materials.new("Backdrop haze")
fog.use_nodes=True
nodes=fog.node_tree.nodes
nodes.clear()
volume=nodes.new("ShaderNodeVolumeScatter")
volume.inputs["Density"].default_value=.035
volume.inputs["Color"].default_value=(.33,.56,.92,1)
fog.node_tree.links.new(volume.outputs[0],nodes.new("ShaderNodeOutputMaterial").inputs["Volume"])
bpy.ops.mesh.primitive_cube_add(size=1,location=(0,4.5,2))
haze=bpy.context.object
haze.name="Haze volume"
haze.dimensions=(18,3.5,11)
haze.data.materials.append(fog)
beam=bpy.data.lights.new("Diagonal shaft","SPOT")
beam.energy=2900
beam.color=(.34,.62,1)
beam.spot_size=.48
beam.spot_blend=.82
shaft=obj("Diagonal shaft",beam)
shaft.location=(-3.5,4.3,6)
aim(shaft,(1.6,4,-1))
cam=obj("Orbit camera",bpy.data.cameras.new("65 mm"))
s.camera=cam
cam.data.lens=65
cam.data.sensor_fit="VERTICAL"
cam.data.sensor_height=36
for f in range(1,193):
    s.frame_set(f)
    distance,elev,angle,turn,spread,vibration=cfg["poses"][f-1]
    cam.location=(distance*cos(elev)*sin(angle),-distance*cos(elev)*cos(angle),distance*sin(elev))
    aim(cam,(0,0,-.03))
    root.rotation_euler.z=turn
    for ob,attrib in [(cam,"location"),(cam,"rotation_euler"),(root,"rotation_euler")]:
        ob.keyframe_insert(data_path=attrib,frame=f)
    for part,offset in zip((mag,body,coil,cone,rim),(-1.82,-.84,.62,1.55,2.44)):
        part.location.z=spread*offset+(vibration if part in (coil,cone) else 0)
        part.keyframe_insert(data_path="location",frame=f)
for frame,label in [(1,"Surface"),(37,"Separation"),(97,"Reassembly"),(145,"Excursion")]:
    s.timeline_markers.new(label,frame=frame)
s.frame_set(85)
s.render.filepath="//frames/speaker-"
if not (folder/"Pulse.blend").exists():
    bpy.ops.wm.save_as_mainfile(filepath=str(folder/"Pulse.blend"))
for f in cfg["selected"]:
    s.frame_set(f)
    s.render.filepath=str(folder/f"frame-{f:04}.png")
    bpy.ops.render.render(write_still=True)
