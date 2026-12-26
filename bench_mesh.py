"""Small batched mesh builder. Z up, camera facing positive Y."""
from math import cos, sin, tau, pi
import numpy as np


class Mesh:
    def __init__(self):
        self.faces = []
        self.group = self.mat = 0

    def face(self, pts, color):
        for i in range(1,len(pts)-1):
            self.faces.append(([pts[0],pts[i],pts[i+1]], color, self.group, self.mat))

    def vertices(self):
        p = np.array([r[0] for r in self.faces],dtype="f4")
        n = np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0])
        n /= np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-8)
        attrs = np.array([[*(v/255 for v in bytes.fromhex(c)),g,m] for _,c,g,m in self.faces],"f4")
        return np.concatenate((p.reshape(-1,3),np.repeat(np.c_[n,attrs],3,axis=0)),axis=1)

    def prism(self, path, z, height, c):
        a,b = [[(x,y,z+d) for x,y in path] for d in (-height/2,height/2)]
        self.face(a[::-1],c)
        self.face(b,c)
        for i in range(len(a)):
            self.face([a[i-1],a[i],b[i],b[i-1]],c)

    def box(self,x,y,z,w,d,h,c,r=0,angle=0):
        a,b = w/2,d/2
        pts = [(-a,-b),(a,-b),(a,b),(-a,b)]
        if r:
            pts = [(-a+r,-b),(a-r,-b),(a,-b+r),(a,b-r),(a-r,b),(-a+r,b),(-a,b-r),(-a,-b+r)]
        self.prism([(x+u*cos(angle)-v*sin(angle),y+u*sin(angle)+v*cos(angle)) for u,v in pts],z,h,c)

    def tube(self,a,b,r,c,sides=12,inner=0):
        a,b = np.array(a),np.array(b)
        axis = b-a
        axis = axis/np.linalg.norm(axis)
        u = np.cross(axis,(0,0,1) if abs(axis[2])<.9 else (1,0,0))
        u /= np.linalg.norm(u)
        v = np.cross(axis,u)
        rays = [u*cos(i*tau/sides)+v*sin(i*tau/sides) for i in range(sides)]
        for i,q in enumerate(rays):
            p = rays[i-1]
            self.face([a+r*p,a+r*q,b+r*q,b+r*p],c)
            if inner:
                self.face([a+inner*q,a+inner*p,b+inner*p,b+inner*q],c)
            for end in (a,b):
                self.face([end+r*p,end+r*q,end+inner*q,end+inner*p] if inner else
                          [end+r*p,end+r*q,end],c)


def build(studio=False):
    m = Mesh()
    box,tube = m.box,m.tube
    ink, steel, white, copper = "253345","aabbd0","f5f4eb","ef8a43"
    # Work surface, perforated tool board, hanging wrenches, small parts.
    m.mat = 2
    box(0,0,-.24,28,17,.4,"dba164")
    m.mat = 1
    box(0,0,-.02,13,9,.04,"99bfdb",.12)
    m.mat = 3
    box(0,5,4,26,.16,9,"e2c39c")
    m.mat = 0
    box(0,4.8,.96,25,.16,1.92,"bcd7c8")
    for j in range(-5,6):
        x = j*1.17
        h = 3.1+(j%3)*.37
        tube((x,4.55,h),(x,4.9,h),.07,ink)
        tube((x,4.48,h),(x,4.59,h),.245,steel,18,.126)
        box(x,4.54,h-.73,.2,.12,1.12,steel)
        box(x,4.45,h-.9,.235,.12,.72,["da5940","334656","e69e24"][j%3],.03)
    for j in range(3):
        x = 3.55+.51*j
        tube((x,2.52,0),(x,2.52,.89),.24,["e85f43","4489ba","f0b741"][j])
        tube((x,2.52,.89),(x,2.52,1.1),.21,white)
    for j in range(3):
        x,y = -3.5+j*.5,2.75-j*.32
        tube((x,y,.085),(x+1.2,y+.5,.085),.047,steel)
        tube((x-.92,y-.38,.11),(x,y,.11),.11,["ed613e",ink,"348395"][j])
    for x,y in [(3.25,-1.6),(3.5,-1.32),(-3.32,-1.76),(-3.8,-1.5),(2.95,1.66)]:
        tube((x,y,0),(x,y,.09),.14,steel,6,.067)
    if studio:
        # Gold plated vias, solder pads and ceramic bypass capacitors.
        m.group = 1
        for s in (-1,1):
            for i in range(17):
                y = -.94 + i*.115
                x = s*(.854+.037*(i%3))
                tube((x,y,.254),(x,y,.264),.022,"cfad61",10,.011)
                box(s*1.037,y,.279,.112,.052,.048,"c49568",.009)
                for side in (-1,1):
                    box(s*1.037+side*.055,y,.279,.024,.054,.051,steel)
            for j in range(19):
                x = (j-9)*.073
                box(x,s*.632,.361,.051,.068,.024,"c4a26b")
    # PCB, traces, PCI edge contacts, power connector, die and memory.
    m.group = 1
    box(0,0,.16,5.34,2.46,.115,"183840",.1)
    box(0,0,.232,5.29,2.42,.036,"277969",.09)
    box(-.29,-1.295,.17,3.73,.25,.075,"48685b")
    for i in range(54):
        if i!=10:
            box(-2.08+i*.067,-1.318,.213,.049,.193,.014,"efba51")
    for s in (-1,1):
        for i in range(16):
            y = -.92+i*.118
            box(1.52*s,y,.253,1.89,.012,.006,"68ba92")
            box(1.97*s,y,.29,.23,.069,.068,ink)
            for j in (-1,1):
                box((1.97+j*.116)*s,y,.293,.045,.068,.073,steel)
        for j in range(4):
            box(s*1.405,-.78+.52*j,.321,.48,.42,.142,ink,.024)
            box(s*1.405,-.78+.52*j,.396,.29,.046,.009,"667487")
        for j in range(7):
            x,y = s*2.285,-.9+j*.298
            tube((x,y,.25),(x,y,.47),.104,ink)
            tube((x,y,.47),(x,y,.495),.097,steel)
            box(x,y,.5,.108,.019,.012,ink)
        for j in range(3):
            box(.63*(j-1),.913*s,.31,.49,.335,.12,"273444",.024)
    box(-2.69,0,.55,.075,2.64,1.085,steel)
    for i in range(3):
        box(-2.74,-.79+i*.79,.478,.09,.56,.325,ink)
    box(0,0,.304,1.52,1.42,.094,"204955",.07)
    box(0,0,.369,1.19,1.14,.043,"ddb658",.053)
    m.mat = 4
    box(0,0,.409,.94,.87,.05,"6daec3",.045)
    m.group = 2
    box(0,0,.504,1.32,1.28,.14,copper,.09)
    m.group = 3
    for j in range(4):
        y = (j-1.5)*.272
        tube((-2.46,y,.65),(2.46,y,.65),.092,copper,18)
        tube((-2.46,y,.65),(-2.46,y+.136,.85),.088,copper)
        tube((-2.46,y+.136,.85),(2.46,y+.136,.85),.088,copper,18)
    m.group = 4
    m.mat = 5
    for i in range(56):
        x = (i-27.5)*.088
        box(x,0,.805,.036,2.12,.516,steel,.012)
    m.mat = 0
    m.group = 5
    for s in (-1,1):
        box(0,s*1.16,1.18,5.38,.21,.37,white,.068)
        box(0,s*1.274,1.19,5.1,.028,.114,ink)
        box(.92,s*1.295,1.19,1.44,.022,.068,"a8ec54")
        box(s*2.575,0,1.205,.18,2.34,.33,white,.05)
        for i in range(5):
            box(-1.95+.193*i,s*1.16,1.371,.088,.164,.018,ink,angle=-.37)
        x = s*1.225
        tube((x,0,1.079),(x,0,1.362),1.18,white,64,1.046)
        tube((x,0,1.23),(x,0,1.368),1.069,ink,64,1.024)
        tube((x,0,1.366),(x,0,1.381),1.12,"8b9ba8",64,1.104)
    box(0,0,1.21,.27,2.3,.3,white,.067)
    for s in (-1,1):
        m.group = 6+(s==1)
        x = s*1.225
        for j in range(11):
            a = tau*j/11
            path = [(.22,-.096),(.63,-.19),(.96,-.083),(.98,.164),(.8,.122),(.54,.046),(.22,.082)]
            if studio:
                # Swept, twisted fan blades with a rounded leading edge.
                def blade(u,v,h):
                    r = .25+.747*u
                    offset = .10*u*u-.12*u+v*(.085+.105*u)
                    z = 1.231+v*(.062+.027*u)+.029*(1-v*v)+h
                    return (x+r*cos(a)-offset*sin(a),r*sin(a)+offset*cos(a),z)
                for k in range(8):
                    for side in (0,-.028):
                        left,right = k*.25-1,k*.25-.75
                        m.face([blade(0,left,side),blade(1,left,side),blade(1,right,side),
                                blade(0,right,side)],"273749")
                    for r in (0,1):
                        m.face([blade(r,left,0),blade(r,right,0),blade(r,right,-.028),
                                blade(r,left,-.028)],"17202e")
                for v in (-1,1):
                    m.face([blade(0,v,0),blade(1,v,0),blade(1,v,-.028),blade(0,v,-.028)],steel)
                continue
            m.prism([(x+u*cos(a)-v*sin(a),u*sin(a)+v*cos(a)) for u,v in path],1.237,.073,
                    "334154" if j%2 else "3e4e61")
        tube((x,0,1.155),(x,0,1.351),.327,ink,36)
        tube((x,0,1.351),(x,0,1.368),.28,steel,36)
        tube((x,0,1.368),(x,0,1.38),.226,"192b3c",36)
        for k in (-1,0,1):
            box(x+k*.092,0,1.39,.046,.188,.02,"bef06b",angle=-.39)
    for i,(x,y) in enumerate(SCREWS):
        m.group = 8+i
        tube((x,y,.876),(x,y,1.36),.046,steel)
        for k in range(8):
            tube((x,y,.903+.045*k),(x,y,.919+.045*k),.058,ink)
        tube((x,y,1.36),(x,y,1.44),.096,steel,20)
        for a in (0,pi/2):
            box(x,y,1.445,.135,.032,.012,ink,angle=a)
    return m.vertices()


SCREWS = [(x,y) for x in (-2.48,2.48) for y in (-1.157,1.157)]
