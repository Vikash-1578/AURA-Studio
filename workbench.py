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


from bench_rig import pose, ease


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
        self.rigs = {}
        self.lit["depthmap"] = 0
        self.post["colorTex"],self.post["normalTex"] = 1,2
        self.shadow = shadow
        matrix(self.z["vp"],self.sun)
        matrix(self.lit["sun"],self.sun)

    def rig(self, realistic):
        if realistic in self.rigs:
            return self.rigs[realistic]
        c = self.ctx
        vbo = c.buffer(mesh.build(realistic).tobytes())
        obj = c.vertex_array(self.lit,[(vbo,"3f 3f 3f 1f 1f","pos","normal","tint","joint","material")])
        caster = c.vertex_array(self.z,[(vbo,"3f 24x 1f 4x","pos","joint")])
        self.rigs[realistic] = obj,caster
        return obj,caster

    def render(self, name, t, sec, finish="toon"):
        import moderngl as gl
        vp,eye,bones,heat,flow = pose(name,t,sec)
        if finish not in ("toon","studio"):
            raise ValueError("Use toon or studio finish")
        realistic = finish=="studio"
        obj,caster = self.rig(realistic)
        self.lit["studio"] = self.post["studio"] = realistic
        self.post["focus"] = float(np.linalg.norm(eye-[0,0,.9]))
        self.ctx.enable(gl.DEPTH_TEST)
        self.depth.use()
        self.depth.clear()
        matrix(self.z["bones"],bones)
        caster.render()
        self.scene.use()
        self.scene.clear(.46,.58,.65,0.)
        self.shadow.use(0)
        matrix(self.lit["bones"],bones)
        matrix(self.lit["vp"],vp)
        self.lit["eye"] = tuple(eye)
        self.lit["heat"],self.lit["time"] = heat,sec
        obj.render()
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
    im = studio().render(layer["preset"],t,f/fps,layer.get("finish","toon"))
    captions(im,layer,f,count)
    return im.convert("RGBA")


def captions(im,layer,f,count):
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
