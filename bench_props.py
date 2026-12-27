"""Standalone tabletop assets. Local XY coordinates, base at z=0."""
from math import pi, sin, cos, tau
from bench_mesh import Mesh


def driver():
    m=Mesh()
    def segment(a,b,r,c,n=32):
        m.tube((a,0,.19),(b,0,.19),r,c,n)
    segment(-1.55,-1.42,.19,"rubber")
    segment(-1.42,-1.35,.18,"orange")
    segment(-1.35,-.04,.166,"rubber")
    for i in range(16):
        a=tau*i/16
        y,z=.162*cos(a),.19+.162*sin(a)
        m.tube((-1.28,y,z),(-.34,y,z),.013,"graphite",8)
    segment(-.30,-.23,.18,"orange")
    segment(-.22,-.08,.173,"alloy")
    segment(-.04,.18,.138,"graphite",12)
    segment(.18,.28,.102,"steel")
    segment(.28,1.31,.053,"steel")
    segment(1.31,1.46,.06,"graphite",6)
    segment(1.46,1.55,.036,"graphite",6)
    m.box(1.55,0,.19,.085,.072,.02,"steel")
    m.box(1.55,0,.19,.085,.02,.072,"steel")
    return m


def tray():
    m=Mesh()
    m.tube((0,0,0),(0,0,.055),.70,"alloy",56)
    m.tube((0,0,.055),(0,0,.175),.70,"steel",56,.65)
    m.tube((0,0,.055),(0,0,.068),.648,"rubber",56)
    for x,y,a in [(-.28,-.23,.2),(.22,-.315,1.2),(.28,.064,-.5),(-.35,.15,1.5)]:
        m.tube((x,y,.068),(x,y,.16),.11,"steel",6,.052)
        m.tube((x,y,.16),(x,y,.21),.09,"graphite",24)
        for angle in (a,a+pi/2):
            m.box(x,y,.211,.123,.025,.009,"rubber",angle=angle)
    for x,y in [(-.05,.39),(-.063,-.025),(.29,.36)]:
        m.tube((x,y,.068),(x,y,.091),.126,"copper",22,.076)
    return m


def memory():
    m=Mesh()
    m.box(0,0,.034,2.74,.74,.068,"board",.045)
    for i in range(60):
        if i!=26:
            m.box(-1.305+i*.044,-.305,.074,.034,.125,.012,"gold")
    for i in range(8):
        x=-1.11+i*.317
        m.box(x,.056,.108,.265,.378,.08,"rubber",.016)
        for y in (.165,.12):
            m.box(x,y,.15,.14,.012,.004,"alloy")
        for j in range(3):
            m.box(x-.068+.067*j,.302,.085,.033,.041,.034,"ceramic")
    return m


def bits():
    m=Mesh()
    m.box(0,0,.116,1.95,.77,.232,"rubber",.088)
    m.box(0,0,.245,1.92,.745,.028,"orange",.08)
    m.box(0,0,.28,1.88,.715,.052,"graphite",.06)
    for i in range(6):
        for j in range(2):
            x,y=(i-2.5)*.303,(j-.5)*.333
            m.tube((x,y,.308),(x,y,.346),.121,"rubber",18,.092)
            m.tube((x,y,.306),(x,y,.51),.089,"alloy",6)
            m.tube((x,y,.51),(x,y,.59),.055,"steel")
            m.tube((x,y,.59),(x,y,.68+.025*(i%3)),.031+.006*i,"graphite",6 if j else 4)
    return m


PROPS={"driver":driver,"tray":tray,"memory":memory,"bits":bits}
LAYOUT={"driver":(-.95,-2.66,.29),"tray":(1.72,-2.72,0),
        "memory":(-1.52,2.79,-.21),"bits":(1.6,2.95,.22)}


def placed(name):
    """Return triangles and material keys for a prop on the workshop table."""
    x,y,a=LAYOUT[name]
    for vertices,material,_,_ in PROPS[name]().faces:
        yield [(x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a),.098+z)
               for u,v,z in vertices],material
