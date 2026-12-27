"""Blender-only set dressing and swept profiles."""
import bpy
from random import Random
from math import pi,cos,sin
from scene_geometry import foliage


def tube(points,radius,parent=None):
    curve=bpy.data.curves.new("Sweep","CURVE")
    curve.dimensions="3D"
    curve.resolution_u=10
    curve.bevel_depth=radius
    curve.bevel_resolution=4
    curve.use_fill_caps=True
    spline=curve.splines.new("BEZIER")
    spline.bezier_points.add(len(points)-1)
    for point,xyz in zip(spline.bezier_points,points):
        point.co=xyz
        point.handle_left_type=point.handle_right_type="AUTO"
    temp=bpy.data.objects.new("Curve",curve)
    bpy.context.scene.collection.objects.link(temp)
    mesh=bpy.data.meshes.new_from_object(temp.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(temp,do_unlink=True)
    obj=bpy.data.objects.new("Swept tube",mesh)
    bpy.context.scene.collection.objects.link(obj)
    obj.parent=parent
    return obj


def build(kind,tone,shape,finish,light):
    rng=Random(84)
    night=tone=="night"
    day=tone=="day"
    garden=kind=="garden"
    lab=kind=="lab"
    def prop(form,xyz,dims,mat,color=None,rot=0,edge=.015):
        obj=shape(form,xyz,dims,"888888",rot=(0,0,rot),bevel=edge)
        finish(obj,mat,color)
        return obj

    def block(*args,**kw):return prop("box",*args,**kw)
    def rod(*args,**kw):return prop("cylinder",*args,**kw)
    def pipe(points,r,mat):finish(tube(points,r),mat)

    def plant(x,y,z,s,seed):
        mesh=bpy.data.meshes.new("Leaves")
        verts,faces=foliage(seed)
        mesh.from_pydata(verts,[],faces)
        mesh.update()
        obj=bpy.data.objects.new("Foliage",mesh)
        bpy.context.scene.collection.objects.link(obj)
        obj.location=(x,y,z)
        obj.scale=(s,)*3
        finish(obj,"glaze",rng.choice(["2b552a","547438","315441","577846"]))

    world=bpy.data.worlds.new("Ambient")
    bpy.context.scene.world=world
    world.color=(.025,.05,.11) if night else (.16,.21,.27)
    key=light("AREA",(-4,1,6),550 if night else 1650,"97bfff" if night else "fcf5df" if day else "ffcb8d",4)
    key.data.shape="RECTANGLE"
    key.data.size_y=5
    light("AREA",(3,-4,4),320 if night else 480,"bde2ff" if lab else "ffebd5",4)
    light("AREA",(-3,-3,2),135,"bccfff",2)
    light("AREA",(3,3,5),1100,"87ddff" if lab else "ffae62",2)
    if kind=="custom":return
    if garden:
        block((0,0,-.23),(14,14,.46),"stone","8b8070",edge=.06)
        block((0,0,-1),(40,40,.55),"stone","393726")
        for x in (-2.3,2.46):
            plant(x,-3.22,.02,.85,61 if x<0 else 62)
        for i in range(25):
            x,y=rng.uniform(-10,10),rng.uniform(4,12)
            rod(xyz=(x,y,3),dims=(.45,.48,11),mat="walnut",color="483429")
            plant(x,y,-1,3.5,i)
            plant(x,y,2,4.4,i+40)
        for i in range(9):
            plant(-5+i*1.22,2.6,.01,rng.uniform(.7,1.6),i+12)
        for sign in [-1,1]:
            plant(sign*2.82,-1.2,-.18,1.2,32+sign)
        for i in range(52):
            a=rng.random()*6.28
            r=rng.uniform(2.2,3.3)
            prop("rock",(r*cos(a),r*sin(a),.05),(.33,.22,.18),"stone",rng.choice(["736657","c1ae91","464745"]),a)
        return

    # Continuous wooden boards or a dark stone laboratory counter.
    if lab:
        block((0,0,-.14),(14,6,.28),"stone","2b3b42")
    else:
        for j in range(8):
            block((0,(j-3.5)*.86,-.115),(16,.858,.23),"walnut",
                  rng.choice(["71432b","75452c","76452e"]),edge=.009)
    block((0,0,-3.1),(50,40,.3),"stone","262223")
    front=2.91 if lab else 3.34
    block((0,0,-1.66),(14,front*2,2.84),"anodized" if lab else "walnut","24313a" if lab else "3c241a")
    for x in (-3,0,3):
        block((x,-front,-.91),(2.96,.09,1.17),"anodized" if lab else "walnut","354650" if lab else "593727")
        pipe([(x-.39,-front,-.8),(x-.39,-front-.14,-.8),(x+.39,-front-.14,-.8),(x+.39,-front,-.8)],.039,"steel" if lab else "brass")
    block((0,7,3),(26,.3,16),"stone","355764" if lab else "42312b")
    for k in range(4):
        z=k*1.72-.32
        block((0,5.55,z),(18,1.2,.13),"steel" if lab else "walnut")
        shape("box",(0,5.44,z-.085),(15,.05,.045),"9ceaff" if lab else "ffbd60",glow=7)
        if lab:
            for j in range(11):
                if rng.random()<.2:continue
                x=(j-5)*.86
                h=rng.uniform(.66,1.17)
                rod((x,5.45,z+.07+h/2),(.56,.56,h),"glass","81c4cb")
                rod((x,5.45,z+.09+h),(.45,.45,.16),"anodized")
                rod((x,5.45,z+.12+h*.42),(.565,.565,.29),"linen","e1e4da")
        else:
            x=-6
            while x<6:
                d=rng.uniform(.19,.47)
                h=rng.uniform(.93,1.52)
                color=rng.choice(["493832","693326","1f4541","43362a","33313b","6f5530"])
                block((x+d/2,5.43,z+.065+h/2),(d-.009,.76,h),"leather",color)
                for band in (.19,h-.21):
                    block((x+d/2,5.046,z+.065+band),(d-.035,.018,.034),"brass")
                x+=d
    for x in (-5,-2.1,1.2,4.8):
        block((x,5.45,2.8),(.11,1.22,7),"anodized" if lab else "walnut")
    if lab:
        for x in (-2.18,2.24):
            rod((x,1.23,1.9),(.075,.075,3.8),"steel")
            rod((x,1.23,.055),(.65,.65,.11),"anodized")
            pipe([(x,1.23,3.7),(x,1.23,4.05),(x*.7,1.23,4.23),(x*.6,1.23,3.8)],.045,"copper")
            for j in range(4):
                xx=x*.76+j*.21
                rod((xx,.9,.56),(.164,.164,1.12),"glass","a0e5f5")
                rod((xx,.9,.23+j*.055),(.14,.14,.46+j*.11),"glaze","168197")
        return
    # Brass reading lamp, bound journals and a plant behind the clear subject area.
    rod((2.15,1.42,.075),(.94,.94,.15),"brass")
    pipe([(2.15,1.42,.12),(2.15,1.42,2.9),(1.95,1.42,3.35),(1.42,1.42,3.3),(1.38,1.42,3.02)],.061,"brass")
    prop("taper",(1.38,1.42,2.91),(1.36,1.36,.51),"enamel","145346")
    shape("cylinder",(1.38,1.42,2.645),(1.31,1.31,.035),"ffce80",glow=6)
    light("POINT",(1.38,1.42,2.39),85,"ffb34c",.45)
    rod((-2.01,1.59,.45),(.91,.91,.9),"porcelain","b99b76")
    plant(-2.01,1.59,.84,1.03,4)
    for i in range(3):
        angle=.12*i-.18
        for z in (.025,.225):
            block((-2.62,-.5,i*.25+z),(1.45,1.72,.05),"leather","622f21",angle)
        block((-2.62,-.5,i*.25+.125),(1.41,1.64,.2),"linen","dbc89b",angle)
