"""Deterministic GPU cutaway renderer. No remote assets or model downloads."""
from functools import lru_cache
from math import sin, cos, pi, tau
import numpy as np
from PIL import Image, ImageDraw, ImageFont

import bench_mesh as mesh
import bench_shader as shader


def sound(spec, score):
    events = {"gpu-open":[("ratchet",.15,.36,-19),("sweep",.43,.44,-18)],
              "gpu-die":[("impact",.84,.15,-18)],
              "gpu-pipes":[("sweep",.15,.5,-18),("ratchet",.73,.1,-23)],
              "gpu-flow":[("impact",.39,.15,-18),("fan",.42,.57,-20)]}
    start = 0
    for shot in spec["scenes"]:
        length = shot["frames"]/spec["fps"]
        name = shot["layers"][0].get("preset")
        if name in events:
            score["effects"] = [e for e in score["effects"] if not start<=e[1]<start+length]
            for kind, at, span, level in events[name]:
                duration = min(6.,length*span)
                if duration>=.05:
                    score["effects"].append([kind,start+at*length,duration,level,-.18,.18])
        start += length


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


def matrix(uniform, mat):
    uniform.write(mat.swapaxes(-1,-2).astype("f4").tobytes())


class Studio:
    def __init__(self):
        import moderngl as gl
        self.ctx = c = gl.create_standalone_context(require=330)
        self.size = size = (1440,2560)
        self.sun = np.diag([.112,.112,-.066,1.])
        self.sun[2,3] = -1
        self.sun = self.sun@view([-6.,-4.5,12.],[0,0,0])
        shadow = c.depth_texture((2048,2048))
        shadow.repeat_x = shadow.repeat_y = False
        self.depth = c.framebuffer(depth_attachment=shadow)
        self.color = c.texture(size,4)
        self.normals = c.texture(size,4,dtype="f2")
        self.scene = c.framebuffer([self.color,self.normals],c.depth_renderbuffer(size))
        self.final = c.simple_framebuffer(size,components=3)
        self.lit = c.program(vertex_shader=shader.VERT,fragment_shader=shader.SHADE)
        self.z = c.program(vertex_shader=shader.VERT,fragment_shader="#version 330\nvoid main(){}")
        self.post = c.program(vertex_shader=shader.SCREEN,fragment_shader=shader.INK)
        self.screen = c.vertex_array(self.post,[])
        vbo = c.buffer(mesh.build().tobytes())
        self.object = c.vertex_array(self.lit,[(vbo,"3f 3f 3f 1f 1f","pos","normal","tint","joint","material")])
        self.caster = c.vertex_array(self.z,[(vbo,"3f 24x 1f 4x","pos","joint")])
        self.lit["depthmap"] = 0
        self.post["colorTex"],self.post["normalTex"] = 1,2
        self.shadow = shadow
        matrix(self.z["vp"],self.sun)
        matrix(self.lit["sun"],self.sun)

    def render(self, name, t, sec):
        import moderngl as gl
        vp,eye,bones,heat,flow = pose(name,t,sec)
        self.ctx.enable(gl.DEPTH_TEST)
        self.depth.use()
        self.depth.clear()
        matrix(self.z["bones"],bones)
        self.caster.render()
        self.scene.use()
        self.scene.clear(.46,.58,.65,0.)
        self.shadow.use(0)
        matrix(self.lit["bones"],bones)
        matrix(self.lit["vp"],vp)
        self.lit["eye"] = tuple(eye)
        self.lit["heat"],self.lit["time"] = heat,sec
        self.object.render()
        self.ctx.disable(gl.DEPTH_TEST)
        self.final.use()
        self.color.use(1)
        self.normals.use(2)
        self.screen.render(vertices=3)
        image = Image.frombytes("RGB",self.size,self.final.read(components=3),"raw","RGB",0,-1)
        if flow:
            air(image, vp, sec, flow)
        return image.resize((720,1280),Image.Resampling.LANCZOS)


def air(image,vp,sec,flow):
    draw = ImageDraw.Draw(image,"RGBA")
    for i in range(12):
        x = (-1.225 if i<6 else 1.225)+.262*((i%6)-2.5)
        phase = (sec*1.6+i*.37)%1
        pts = []
        for j in range(13):
            u = phase+.016*j
            y = -.53-2.66*ease(u,.31,1.18)
            z = 3.1-2.38*ease(u,0,.72)+.39*ease(u,.76,1.18)
            if z<1.4 and y> -1.28:
                continue
            p = vp@[x+.073*sin(u*5+i),y,z,1]
            pts.append((720*(1+p[0]/p[3]),1280*(1-p[1]/p[3])))
        if len(pts)>1:
            draw.line(pts,(155,249,255,int(233*flow*sin(pi*phase))),width=7)


@lru_cache(1)
def studio():
    return Studio()


@lru_cache(8)
def font(size):
    for name in ("segoeuib.ttf","DejaVuSans-Bold.ttf"):
        try:
            return ImageFont.truetype(name,size)
        except OSError:
            pass
    return ImageFont.load_default(size)


def caption(image, phrase, active, channel):
    d = ImageDraw.Draw(image)
    f = font(48)
    if f.getlength(phrase)>626:
        f = font(int(48*626/f.getlength(phrase)))
    width = f.getlength(phrase)
    words = phrase.split()
    x,y = (720-width)/2,193
    for i,w in enumerate(words):
        size = f.getlength(w)
        if i==active:
            color = "#5897ff" if channel=="veriova" else "#b8f150"
            d.rectangle((x-6,y-28,x+size+6,y+35),outline=color,width=2)
            for a,b in ((x-6,y-28),(x+size+6,y+35)):
                d.ellipse((a-5,b-5,a+5,b+5),fill=color,outline="white",width=2)
        d.text((x,y),w,font=f,anchor="lm",fill="#ffffff" if i==active else "#ededf0",
               stroke_width=1,stroke_fill="#253242")
        x += size+f.getlength(" ")


def frame(layer,f,count,fps):
    t = f/max(1,count-1)
    im = studio().render(layer["preset"],t,f/fps)
    groups = layer.get("captions",[])
    if groups:
        lead = layer.get("lead",0)
        phase = (f-lead)/max(1,count-lead-layer.get("tail",0))
        if 0<=phase<1:
            weights = [sum(len(w)+2 for w in p.split()) for p in groups]
            cursor = phase*sum(weights)
            for phrase,weight in zip(groups,weights):
                if cursor<weight:
                    words = phrase.split()
                    for i,word in enumerate(words):
                        cursor -= len(word)+2
                        if cursor<0:
                            caption(im,phrase,i,layer["channel"])
                            break
                    break
                cursor -= weight
    return im.convert("RGBA")
