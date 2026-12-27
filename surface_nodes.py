"""Cycles surfaces in local object space, with no texture files."""
import bpy
from math import tau,cos,sin
from asset_design import MATERIALS


def surface(name,tint):
    color,metal,rough,freq,depth,grain=MATERIALS[name]
    rgb=tuple((x/255)**2.2 for x in bytes.fromhex(tint or color))
    mat=bpy.data.materials.new(name)
    mat.use_nodes=True
    graph=mat.node_tree
    node=graph.nodes.new
    link=graph.links.new
    bs=graph.nodes.get("Principled BSDF")
    bs.inputs["Metallic"].default_value=metal
    if name=="glass":
        bs.inputs["Transmission Weight"].default_value=1
        bs.inputs["IOR"].default_value=1.51
    if name in ("porcelain","glaze","enamel","walnut"):
        bs.inputs["Coat Weight"].default_value=.38
        bs.inputs["Coat Roughness"].default_value=.14
    if grain>4 and metal:
        bs.inputs["Anisotropic"].default_value=.38
    mapping=node("ShaderNodeVectorMath")
    mapping.operation="MULTIPLY"
    mapping.inputs[1].default_value=(1,grain,grain)
    link(node("ShaderNodeTexCoord").outputs["Object"],mapping.inputs[0])
    noise=node("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value=freq
    noise.inputs["Detail"].default_value=4
    noise.inputs["Distortion"].default_value=1.7 if name=="walnut" else .1
    link(mapping.outputs[0],noise.inputs["Vector"])
    ramp=node("ShaderNodeValToRGB")
    variation=.68 if name in ("stone","walnut","glaze") else .16
    for e,f in zip(ramp.color_ramp.elements,(-1,1)):
        e.position=.5+f*.31
        e.color=(*(min(1,x*(1+variation*f)) for x in rgb),1)
    link(noise.outputs["Fac"],ramp.inputs[0])
    link(ramp.outputs[0],bs.inputs["Base Color"])
    vary=node("ShaderNodeMapRange")
    vary.inputs["To Min"].default_value=rough*.68
    vary.inputs["To Max"].default_value=rough*1.32
    link(noise.outputs["Fac"],vary.inputs[0])
    link(vary.outputs[0],bs.inputs["Roughness"])
    if depth:
        bump=node("ShaderNodeBump")
        bump.inputs["Distance"].default_value=depth
        bump.inputs["Strength"].default_value=.48
        link(noise.outputs["Fac"],bump.inputs["Height"])
        link(bump.outputs[0],bs.inputs["Normal"])
    return mat


def lathe(p):
    n=max(128,p.get("flutes",0)*6)
    w,d,h=p["size"]
    verts=[]
    faces=[]
    for j,(r,z) in enumerate(p["profile"]):
        for i in range(n):
            a=tau*i/n
            radius=r*(1+.024*cos(p["flutes"]*a) if p.get("flutes") else 1)/2
            verts.append((w*radius*cos(a),d*radius*sin(a),h*(z-.5)))
            if j:
                u=(j-1)*n+i
                v=(j-1)*n+(i+1)%n
                faces.append((u,v,v+n,u+n))
    faces.extend([tuple(reversed(range(n))),tuple(range(len(verts)-n,len(verts)))])
    mesh=bpy.data.meshes.new("Turned profile")
    mesh.from_pydata(verts,[],faces)
    mesh.update()
    for f in mesh.polygons:
        f.use_smooth=len(f.vertices)==4
    obj=bpy.data.objects.new("Lathe",mesh)
    bpy.context.scene.collection.objects.link(obj)
    return obj
