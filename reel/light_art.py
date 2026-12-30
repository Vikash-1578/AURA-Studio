"""Original motion illustrations for signal concepts. All distances and timing are illustrative."""
import math


def paint(path, style, seconds, seed):
    import cv2 as cv
    import numpy as np
    rng = np.random.default_rng(seed)
    w, h = 720, 1280
    n = math.ceil(seconds*30)+2
    out = cv.VideoWriter(str(path), cv.VideoWriter_fourcc(*"mp4v"), 30, (w, h))
    if not out.isOpened():
        raise ValueError("No MPEG-4 encoder for motion illustration")
    y, x = np.ogrid[:h, :w]
    fall = np.exp(-((x-340)**2+(y-540)**2)/170000)
    grain = rng.normal(0, 2, (h, w))
    base = np.uint8(np.clip([25, 15, 5]+fall[:, :, None]*[54, 53, 10]+grain[:, :, None], 0, 255))
    gold, mint = (49, 238, 246), (223, 221, 95)
    dust = rng.random((230, 3))
    if style in ("chorus", "answer", "beacon"):
        # Multiple silhouettes, tapered blades and paired leaves.
        for layer in range(3):
            for _ in range(60):
                u = rng.uniform(-100, 820)
                top = rng.uniform(370+layer*170, 1140)
                drift = rng.uniform(-220, 220)
                color = [(55, 55, 13), (35, 31, 6), (19, 14, 3)][layer]
                pts = [(int(u+drift*t*t), int(1280+(top-1280)*t)) for t in np.linspace(0, 1, 33)]
                for k in range(32):
                    cv.line(base, pts[k], pts[k+1], color, max(1, (33-k)//6), cv.LINE_AA)
                    if k in (15, 21, 27):
                        cv.ellipse(base, pts[k], (7, 35), rng.uniform(-60, 60), 0, 360, color, -1, cv.LINE_AA)
    try:
        for i in range(n):
            t = i/(n-1)
            f = base.copy()
            light = np.zeros_like(f)
            def spark(px, py, size, strength, col=gold):
                center = (round(px), round(py))
                ink = tuple(round(v*strength) for v in col)
                cv.circle(light, center, max(1, round(size)), ink, -1, cv.LINE_AA)
                if size > 5:
                    cv.circle(light, center, round(size*.52), tuple(round(255*strength) for _ in col), -1, cv.LINE_AA)
            for a, b, z in dust:
                spark(a*w+9*math.sin(b*20+t*4), b*h-21*t*z, 1+z, .08+.18*z, mint)
            if style == "reaction":
                # A visual metaphor for energy release, not a molecular structure.
                for a, b, z in dust:
                    angle = a*math.tau+1.4*t+z
                    r = (50+275*b)*(.18+1.8*abs(t-.44))
                    spark(360+r*math.cos(angle), 542+r*math.sin(angle), 2+4*z, .28+.62*z,
                          mint if a < .48 and t < .44 else gold)
                spark(360, 542, 14+43*math.exp(-90*(t-.46)**2), .86)
            elif style == "rhythm":
                for j, count in enumerate([2, 4, 3]):
                    mid = 320+j*218
                    for k in range(95):
                        u = k/94
                        offset = math.sin(u*count*math.tau)
                        amp = math.exp(-((u-t)/.24)**2)
                        spark(75+570*u, mid+offset*62, 2+2*amp, .22+.64*amp, mint if j==1 else gold)
                    spark(75+570*t, mid+62*math.sin(t*count*math.tau), 10, 1)
            elif style == "chorus":
                for a, b, z in dust[:96]:
                    power = .06+.91*math.sin(math.pi*(t*2+.04*b))**4
                    spark(a*w+20*math.cos(t*4+b*30), 210+670*b+22*math.sin(t*4+a*20), 2+5*z, power)
            elif style in ("beacon", "answer"):
                for j, (cx, cy) in enumerate([(215, 655), (493, 412)]):
                    if style == "beacon" and j:
                        continue
                    phase = t-(.54 if j else .08)
                    power = .15+.85*math.exp(-65*(phase-.14)**2)
                    if style == "beacon":
                        cx, cy = 360, 545
                    if 0 < phase < .64:
                        for r in [phase*530, phase*530-34]:
                            if r > 0:
                                cv.circle(light, (cx, cy), int(r), tuple(int(c*(.64-phase)) for c in gold), 2, cv.LINE_AA)
                    spark(cx, cy, 9+12*power, power)
            else:
                raise ValueError("Unknown motion illustration")
            small = cv.resize(light, (180, 320), interpolation=cv.INTER_AREA)
            for sigma, amount in [(3, 2.7), (11, 4.2)]:
                glow = cv.resize(cv.GaussianBlur(small, (0, 0), sigma), (w, h))
                cv.addWeighted(f, 1, glow, amount, 0, f)
            out.write(cv.add(f, light))
    finally:
        out.release()
