"""Camera and rig shared by real-time and path-traced workbench shots."""
from math import sin, cos, pi, tau
import numpy as np
import bench_mesh as mesh


def ease(t, a=0, b=1):
    u = min(1,max(0,(t-a)/(b-a)))
    return u*u*(3-2*u)


def view(eye, target):
    z = np.subtract(eye,target)
    z = z/np.linalg.norm(z)
    x = np.cross((0,0,1),z)
    x /= np.linalg.norm(x)
    basis = np.array([x,np.cross(z,x),z])
    v = np.eye(4)
    v[:3,:3],v[:3,3] = basis,-basis@eye
    return v


def pose(name,t,sec):
    if not 0 <= t <= 1:
        raise ValueError("Expected shot progress from zero to one")
    u = ease(t)
    cover = plate = pipes = fins = screws = heat = -1.
    flow = 0
    if name == "gpu-open":
        az,el,dist = -.48+.79*u, .88-.42*u, 12.75+1.16*u
        screws = ease(t,.14,.53)
        cover = 2.35*ease(t,.41,.88)
        fins = pipes = plate = .83*ease(t,.62,1)
        target = [0,0,.68+1.43*ease(t,.35,1)]
    elif name == "gpu-die":
        az,el,dist = .62-.78*u, .98-.56*u, 6.52-1.91*u
        cover = fins = pipes = 15
        plate = 1.68*(1-ease(t,.32,.88))
        target = [0,0,.69+.18*sin(t*pi)]
        heat = -.2+1.38*ease(t,.07,.65)
    elif name == "gpu-pipes":
        az,el,dist = -.25+.9*u,.6-.29*u,6.1+4.05*u
        cover = 15
        plate = 0
        pipes = .73*(1-ease(t,.01,.29))
        fins = 2.5*(1-ease(t,.31,.79))
        heat = -.06+3.1*ease(t,.12,.83)
        target = [.73*sin(t*pi),0,.83+.36*sin(t*pi)]
    elif name == "gpu-flow":
        az,el,dist = .44-.84*u,.47+.39*u,13.98-1.08*u
        plate = pipes = fins = 0
        cover = 1.9*(1-ease(t,0,.41))
        screws = 1-ease(t,.35,.55)
        flow = ease(t,.3,.65)
        heat = 3.1-3.4*flow
        target = [0,0,.79+.78*(1-ease(t,.06,.53))]
    else:
        raise ValueError("Unknown workbench camera")
    eye = target + dist*np.array([sin(az)*cos(el),-cos(az)*cos(el),sin(el)])
    projection = np.array([[2.10*16/9,0,0,0],[0,2.10,0,0],[0,0,-1.01,-.402],[0,0,-1,0]])
    bones = np.stack([np.eye(4)]*12)
    bones[2:8,2,3] = [plate,pipes,fins,cover,cover,cover]
    for i,(x,y) in enumerate([(-1.225,0),(1.225,0),*mesh.SCREWS]):
        if i<2:
            angle = sec*6*(1+.16*i) if name=="gpu-open" else sec*6.5*ease(t,.2,.85)
        else:
            angle = max(0,screws)*tau*2
            bones[6+i,2,3] = cover+max(0,screws)*1.56
        r = np.array([[cos(angle),-sin(angle)],[sin(angle),cos(angle)]])
        bones[6+i,:2,:2] = r
        bones[6+i,:2,3] = [x,y]-r@[x,y]
    return projection@view(eye,target),eye,bones,heat,flow
