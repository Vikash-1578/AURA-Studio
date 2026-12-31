"""Ventral firefly study in local body coordinates, rendered at the final frame size."""
import math
import cv2
import numpy as np

VIEWS = ("flight", "lantern", "exchange", "grove")
INK = (26, 18, 9)
RIM = (127, 186, 225)
PAIRS = ((-102, -193), (-60, -39), (-18, 92))


def pose(phase):
    legs, feelers = [], []
    for side in (-1, 1):
        for i, (base, reach) in enumerate(PAIRS):
            swing = 11*math.sin(phase+i*1.6+side*.6)
            legs.append([(side*29, base), (side*(84+9*i), base+(i-1)*34),
                         (side*(119+swing), reach), (side*(137+swing), reach+12*(i-1))])
        bend = 9*math.sin(phase+side)
        feelers.append([(side*13,-178),(side*26,-214),(side*(54+bend),-253),(side*(78+bend),-272)])
    return legs, feelers


def glow(frame, x, y, radius, power):
    x, y, r = round(x), round(y), round(radius)
    h, w = frame.shape[:2]
    left, top = max(0, x-r), max(0, y-r)
    right, bottom = min(w, x+r+1), min(h, y+r+1)
    if right <= left or bottom <= top:
        return
    yy, xx = np.ogrid[top-y:bottom-y, left-x:right-x]
    v = np.float32((xx*xx+yy*yy)/(r*r))
    strength = (np.exp(-v*6)*.38+np.exp(-v*40)*.62)*power
    part = frame[top:bottom, left:right]
    cv2.add(part, np.uint8(strength[:,:,None]*np.float32([36, 237, 255])), part)


def insect(frame, x, y, scale, angle, t, pulse):
    s, c = scale*math.sin(angle), scale*math.cos(angle)
    def pt(u, v):
        return round(x+u*c-v*s), round(y+u*s+v*c)
    def curve(points, color, width=1):
        cv2.polylines(frame, [np.int32([pt(*p) for p in points])], False, color,
                      max(1, round(scale*width)), cv2.LINE_AA)
    def oval(u, v, a, b, color, tilt=0, width=-1):
        cv2.ellipse(frame, pt(u,v), (max(1,round(a*scale)), max(1,round(b*scale))),
                    math.degrees(angle)+tilt, 0, 360, color, width, cv2.LINE_AA)
    legs, feelers = pose(t*4)
    glow(frame, *pt(0, 152), 170*scale, pulse*.65)
    # Hindwings extend from the thorax. The two hardened covers open separately.
    for side in (-1,1):
        flap = .78+.18*math.sin(t*math.tau*5.2)
        def wing(u, v):
            return (side*(34+u*flap), -42+v+.18*u*math.cos(t*math.tau*5.2))
        boundary = [wing(a,b) for a,b in [(0,0),(48,-21),(125,-53),(207,-66),(255,-57),(272,-41),
                    (270,-18),(246,4),(166,30),(85,38),(27,20),(0,0)]]
        polygon = np.int32([pt(*p) for p in boundary])
        bx, by, bw, bh = cv2.boundingRect(polygon)
        x0, y0 = max(0,bx), max(0,by)
        view = frame[y0:max(0,by+bh), x0:max(0,bx+bw)]
        if view.size:
            overlay = view.copy()
            cv2.fillPoly(overlay, [polygon-(np.int32([x0,y0]))], (209, 195, 145), cv2.LINE_AA)
            cv2.addWeighted(overlay, .39, view, .61, 0, view)
        curve(boundary, (197,211,176), 1.4)
        for u,v in [(255,-52),(266,-25),(233,7),(158,29),(104,34)]:
            curve([wing(0,0),wing(u*.34,v*.55-5),wing(u*.69,v*.86-3),wing(u,v)],(173,180,137),.8)
        for k in range(5):
            a = 90+27*k
            curve([wing(a, -a*.16), wing(a+17,-a*.245)], (156,172,125), .65)
        oval(side*92, 44, 27, 116, INK, -side*32)
        oval(side*92, 44, 24, 112, (67,50,27), -side*32)
        for j in range(-2,3):
            curve([(side*(44+j*4),-36),(side*(94+j*7),40),(side*(143+j*3),129)],(99,91,57))
        oval(side*92, 44, 27, 116, RIM, -side*32, 1)
    # Abdomen narrows into the light organ, separate from the head and limb roots.
    oval(0,74,59,120,INK)
    for i in range(7):
        v = -4+28*i
        radius = [47,54,57,56,51,43,31][i]
        luminous = i in (5,6)
        shade = (53,48,25) if not luminous else (35, round(130+114*pulse), round(142+108*pulse))
        oval(0,v,radius,23,INK)
        oval(0,v,radius-2,19,shade)
        oval(0,v-4,radius-6,12,(96,231,255) if luminous else (85,72,39))
        if luminous:
            oval(0,v-4,radius-13,8,(164,254,255))
        curve([(0,v-15),(0,v+14)], (58,125,158) if luminous else INK, 1)
    oval(0,-75,57,77,INK)
    oval(0,-76,50,71,(60,45,25))
    for v in (-101,-60,-20):
        oval(0,v,38,19,(33,26,17))
        curve([(-34,v-5),(0,v+7),(34,v-5)],(83,88,64),2)
    for v in (-101, -60, -20):
        for side in (-1, 1):
            oval(29*side,v,8,9,(100,96,54))
    for limb in legs+feelers:
        curve(limb, INK, 6 if limb in legs else 3.5)
        curve([(u-1,v-1) for u,v in limb], RIM, 1.1)
        for u,v in limb[1:-1]:
            oval(u,v,4,4,INK)
            oval(u-1,v-1,2,2,RIM)
    oval(0,-135,54,46,INK)
    oval(0,-135,51,43,(27,79,195))
    oval(0,-132,41,36,(35,46,123))
    oval(0,-140,24,37,INK)
    oval(0,-170,32,27,INK)
    for side in (-1,1):
        oval(side*24,-169,13,18,(105,97,69))
        oval(side*24,-170,11,16,(22,16,8))
        oval(side*25-3,-176,4,5,(208,232,232))
    # Reflected lantern light rolls off along the lower shell.
    glow(frame, *pt(0,148), 144*scale, pulse*.96)
    glow(frame, *pt(0,148), 218*scale, .27*pulse)


def draw(frame, view, t):
    if view not in VIEWS:
        raise ValueError("Unknown firefly composition")
    # Consistent night exposure, retaining texture in both dark and pale plates.
    levels = np.linspace(0., 1., 256, dtype=np.float32)[:,None]**1.35
    lut = np.uint8([17, 9, 3]+levels*[126, 101, 49]).reshape((256,1,3))
    frame = cv2.LUT(frame, lut)
    # Defocused lights in the distant tree layer.
    for j in range(13):
        glow(frame, (109*j+15*t)%1080, 390+(241*j)%830, 68+13*(j%5), .11+.07*math.sin(t+j))
    if view != "grove":
        frame = cv2.resize(cv2.GaussianBlur(cv2.resize(frame, (540, 960)), (0,0), 1.6), (1080, 1920))
    for i in range(32 if view != "grove" else 85):
        x = (137*i+55*math.sin(t+i))%1080
        y = 240+(317*i)%1030+24*math.sin(1.7*t+i)
        power = .18+.76*math.sin(i*4+t*2)**4
        glow(frame,x,y,13+i%35,power)
    pulse = .22+.72*math.sin(3.5*t+.2)**4
    if view == "flight":
        insect(frame,540+20*math.sin(t*2),855-85*t,1.47,-.45+.17*math.sin(2*t),t,pulse)
    elif view == "lantern":
        insect(frame,540,320+60*math.sin(t),3.24,.08*math.sin(1.6*t),t,pulse)
    elif view == "exchange":
        insect(frame,309+31*t,1000-64*t,.95,.61,t,.17+.77*math.sin(t*2.1)**6)
        insect(frame,800-29*t,447+25*t,.63,-2.57,t+.3,.17+.77*math.cos(t*2.1)**6)
    else:
        insect(frame,210+168*t,1080-147*t,.38,.71,t,pulse)
    return frame
