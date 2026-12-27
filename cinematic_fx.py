"""Local Cycles effects. Analytic motion, no disk bakes."""
from math import sin,cos,pi,tau
from random import Random
import bpy
import numpy as np
from mathutils import Vector
import aura_physics as physics

# Key, rim, ambient and key power, in scene units.
LOOKS={
    "moon":("89afff","82cdff","142141",150),
    "amber":("ffbb77","ff8837","715575",510),
    "cool":("c8e9ff","5196ff","293451",440),
    "soft":("ffeddb","b4dfff","888899",740),
    "noir":("ffc78a","93cfff","141525",120),
    "storm":("7895dd","9fcdff","182540",140)
}


def apply_rig(sc,fx,light,rgb):
    rig=fx["rig"]
    if rig=="original":return
    for o in sc.objects:
        if o.type=="LIGHT" and o.data.type=="AREA":o.data.energy*=.12
    key,rim,sky,watts=LOOKS[rig]
    sc.world.use_nodes=True
    bg=sc.world.node_tree.nodes.get("Background")
    bg.inputs[0].default_value=(*rgb(sky),1)
    bg.inputs[1].default_value=.32
    light("AREA",(-4,-2,6),watts,key,6 if rig=="soft" else 3)
    strip=light("AREA",(2,3,4),watts*2.6,rim,1.3)
    strip.data.shape="RECTANGLE"
    strip.data.size_y=5
    if rig=="storm":
        flash=light("AREA",(-3,1,6),0,"c1daff",6)
        for frame in range(1,sc.frame_end+1):
            flash.data.energy={6:3800,7:1250,10:5500,11:2200,12:900}.get(frame%69,0)
            flash.data.keyframe_insert("energy",frame=frame)


def water(origin,fx,finish):
    # Dense near field and progressively larger cells to the horizon.
    n,m=241,361
    x,y=np.meshgrid(np.linspace(-10,10,n),np.linspace(-1,1,m))
    y=6+16*y+12*y**2+9*y**3
    xyz=np.stack((x,y,x*0),axis=-1).astype("f").reshape(-1,3)
    mesh=bpy.data.meshes.new("Gravity waves")
    faces=[(i,i+1,i+n+1,i+n) for i in range(n*(m-1)) if i%n!=n-1]
    mesh.from_pydata(xyz.tolist(),[],faces)
    mesh.polygons.foreach_set("use_smooth",np.ones(len(faces),dtype=bool))
    sea=bpy.data.objects.new("Water",mesh)
    bpy.context.scene.collection.objects.link(sea)
    sea.location=origin
    mat=bpy.data.materials.new("Fresnel water")
    mat.use_nodes=True
    shader=mat.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Base Color"].default_value=(.012,.074,.10,1)
    shader.inputs["IOR"].default_value=1.333
    shader.inputs["Roughness"].default_value=.095
    shader.inputs["Transmission Weight"].default_value=.73
    mesh.materials.append(mat)
    def update(scene,*_):
        xyz[:,2]=physics.heights(x,y,(scene.frame_current-1)/30,fx["wind"],fx["intensity"]).ravel()
        mesh.vertices.foreach_set("co",xyz.ravel())
        mesh.update()
    update(bpy.context.scene)
    return update


def plume(origin,fx,shape,fire):
    # A tapered volume in advected noise coordinates. The driver only reads the frame.
    h=2.95 if fire else 4.45
    width=3.6 if fire else 4.15
    obj=shape("box",Vector(origin)+Vector((0,0,h/2)),(width,width,h),"aaaaaa",bevel=0)
    mat=bpy.data.materials.new("Radiant gas" if fire else "Soot")
    mat.use_nodes=True
    mat.cycles.volume_step_rate=.65
    obj.data.materials.clear()
    obj.data.materials.append(mat)
    tree=mat.node_tree
    tree.nodes.clear()
    new=tree.nodes.new
    link=tree.links.new
    def plug(value,socket):
        if isinstance(value,bpy.types.NodeSocket):link(value,socket)
        else:socket.default_value=value
    def op(kind,a,b=0):
        node=new("ShaderNodeMath")
        node.operation=kind
        plug(a,node.inputs[0])
        plug(b,node.inputs[1])
        return node.outputs[0]
    def mul(a,b):return op("MULTIPLY",a,b)
    def add(a,b):return op("ADD",a,b)
    def sub(a,b):return op("SUBTRACT",a,b)
    def positive(a):return op("MAXIMUM",a,0)
    def vector(a,b,c):
        node=new("ShaderNodeCombineXYZ")
        for v,s in zip((a,b,c),node.inputs):plug(v,s)
        return node.outputs[0]
    def split(v):
        node=new("ShaderNodeSeparateXYZ")
        link(v,node.inputs[0])
        return node.outputs
    x,y,z=split(new("ShaderNodeTexCoord").outputs["Generated"])
    time=new("ShaderNodeValue").outputs[0]
    time.driver_add("default_value").driver.expression="(frame-1)/30.0"
    u=sub(sub(x,.5),mul(z,.23*fx["wind"]))
    v=sub(y,.5)
    flow=vector(u,v,sub(z,mul(time,.71 if fire else .32)))
    def noise(scale,detail):
        n=new("ShaderNodeTexNoise")
        link(flow,n.inputs[0])
        n.inputs["Scale"].default_value=scale
        n.inputs["Detail"].default_value=detail
        n.inputs["Roughness"].default_value=.62
        return n
    a,b,c=split(noise(3.8 if fire else 2.9,3).outputs["Color"])
    spread=add(.17 if fire else .024,mul(z,.48 if fire else .88))
    u=add(u,mul(sub(a,.5),spread))
    v=add(v,mul(sub(b,.5),spread))
    dist=op("SQRT",add(mul(u,u),mul(v,v)))
    grain=noise(10 if fire else 8,4).outputs["Fac"]
    rad=sub(.29,mul(z,.28)) if fire else add(.012,mul(z,.14))
    boundary=add(sub(rad,dist),mul(sub(grain,.5),.42 if fire else .19))
    field=mul(positive(boundary),positive(sub(1,z)))
    if fire:
        tongues=new("ShaderNodeTexNoise")
        link(vector(mul(u,2.2),mul(v,2.2),sub(z,mul(time,1.25))),tongues.inputs[0])
        tongues.inputs["Scale"].default_value=4.1
        tongues.inputs["Detail"].default_value=2.7
        field=mul(field,positive(mul(sub(tongues.outputs["Fac"],.46),14)))
    vol=new("ShaderNodeVolumePrincipled")
    out=new("ShaderNodeOutputMaterial")
    link(vol.outputs[0],out.inputs["Volume"])
    if fire:
        ramp=new("ShaderNodeValToRGB")
        stops=ramp.color_ramp.elements
        stops[0].color=(.78,.031,.0008,1)
        stops[1].position=.15
        stops[1].color=(1,.64,.12,1)
        stops.new(.055).color=(1,.235,.003,1)
        link(field,ramp.inputs[0])
        emit=new("ShaderNodeEmission")
        link(ramp.outputs[0],emit.inputs[0])
        link(mul(field,100*fx["intensity"]),emit.inputs[1])
        link(emit.outputs[0],out.inputs["Volume"])
    else:
        vol.inputs["Color"].default_value=(.57,.67,.78,1)
        link(mul(field,15*fx["intensity"]),vol.inputs["Density"])
    return obj


def stone(shape,finish,loc,size,angle):
    obj=shape("rock",loc,size,"333333",(0,.09,angle))
    mod=obj.modifiers.new("Eroded edges","SUBSURF")
    mod.render_levels=3
    mod.levels=2
    disp=obj.modifiers.new("Grain","DISPLACE")
    disp.texture=bpy.data.textures.new("Rock grain","CLOUDS")
    disp.texture.noise_scale=.21
    disp.strength=.17
    for poly in obj.data.polygons:poly.use_smooth=True
    finish(obj,"stone","514941")


def stage(sc,fx,shape,finish,light,rgb,solo):
    rng=Random(712)
    effects=fx["effects"]
    fire="fire" in effects
    sea="water" in effects
    smoke="smoke" in effects
    if solo:
        sc.world=bpy.data.worlds.new("Location")
        sc.world.color=(.025,.03,.045)
    apply_rig(sc,fx,light,rgb)
    if not effects:return None
    if solo and not sea:
        finish(shape("box",(0,0,-.12),(36,36,.24),"123456"),"stone","242229")
        if fire:
            for j in range(15):
                a=tau*j/15
                stone(shape,finish,(1.49*cos(a),1.49*sin(a),.11),(.97,.83,rng.uniform(.65,.98)),a)
            for i in range(6):
                a=i*pi/3
                log=shape("cylinder",(.56*cos(a),.56*sin(a),.45),(.43,.43,1.86),"211716",(0,-1.12,a))
                finish(log,"walnut","24160f")
                for j in range(11):
                    ang=tau*j/11
                    bark=shape("cylinder",(.212*cos(ang),.212*sin(ang),0),(.054,.054,rng.uniform(1.62,1.88)),"25140e",texture=16)
                    bark.parent=log
            for i in range(34):
                shape("rock",(rng.uniform(-.9,.9),rng.uniform(-.9,.9),.18),(.25,.26,.22),"ef4214",glow=rng.uniform(.2,4))
        else:
            for z,w,h,mat in [(.09,1.28,.18,"brass"),(.26,.82,.28,"anodized"),(.45,1.08,.14,"brass"),(.54,.89,.06,"anodized")]:
                finish(shape("cylinder",(0,0,z),(w,w,h),"bbbbbb"),mat)
        for i in range(32):
            x,y=rng.uniform(-9,9),rng.uniform(5,13)
            shape("sphere",(x,y,rng.uniform(.1,4)),(.056,)*3,rng.choice(["ffa348","ff7722","87baff"]),glow=6)
    if sea and solo:
        dusk=fx["rig"]=="amber"
        panel=shape("box",(0,24,5),(84,.1,23),"474852",bevel=0)
        t=panel.data.materials[0].node_tree
        new=t.nodes.new
        link=t.links.new
        separate=new("ShaderNodeSeparateXYZ")
        link(new("ShaderNodeTexCoord").outputs["Generated"],separate.inputs[0])
        ramp=new("ShaderNodeValToRGB")
        stops=ramp.color_ramp.elements
        stops[0].position=.27
        stops[0].color=(*rgb("ff7934" if dusk else "6188ae"),1)
        stops[1].position=.92
        stops[1].color=(*rgb("2b2856" if dusk else "060e23"),1)
        stops.new(.49).color=(*rgb("c05244" if dusk else "273957"),1)
        link(separate.outputs["Z"],ramp.inputs[0])
        emit=new("ShaderNodeEmission")
        link(ramp.outputs[0],emit.inputs[0])
        emit.inputs[1].default_value=1.35
        link(emit.outputs[0],t.nodes.get("Material Output").inputs[0])
        shape("sphere",(0,14,2.65),(2.2,)*3,"ffb462" if dusk else "e7f6ff",glow=7)
        for i in range(21):
            x=i*1.4-14
            shape("rock",(x,17,0),(5,5,.72+abs(x)*rng.uniform(.15,.58)),"252437")
        for x,y,r in [(-2,1,1.2),(2.5,3,1.5),(-1.8,-3,.73),(3,-2,.7)]:
            stone(shape,finish,(x,y,0),(r*2,r,r),x)
    src=Vector(fx["source_xyz"] or ((0,0,.52) if solo else (1.37,-.7,.04)))
    update=None
    if sea:
        level=-.58 if fx["place"]=="coast" and not solo else .015
        update=water((0,0,level),fx,finish)
    if fire:
        plume(src,fx,shape,True)
        lamp=light("POINT",src+Vector((0,0,.74)),500,"ff822c",.58)
        for frame in range(1,sc.frame_end+1):
            lamp.data.energy=290*physics.flicker(frame/30)*fx["intensity"]
            lamp.data.keyframe_insert("energy",frame=frame)
        for i in range(24):
            spark=shape("rock",src,(.017,.017,.052),"ff8a26",glow=9)
            for frame in range(1,sc.frame_end+2,2):
                pos,size=physics.spark(i,frame/30,fx["wind"])
                spark.location=src+Vector(pos)
                spark.scale=(max(.001,size),)*3
                spark.keyframe_insert("location",frame=frame)
                spark.keyframe_insert("scale",frame=frame)
    if smoke:
        plume(src+Vector((0,0,.72 if fire else 0)),fx,shape,False)
        light("AREA",(-1,1.8,3.8),110 if fire else 460,"98c7ff",2,target=src+Vector((0,0,1)))
    return update
