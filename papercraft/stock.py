"""Paper stock: turn real photographs into torn prints, cut-outs, traces and silhouettes.

Every picture in a paper film starts as a file the brief names. Nothing here generates a
subject. Each function takes an RGB or RGBA array and returns an RGBA array, and the only
randomness comes from a seed, so a scene redraws the same way every time.
"""
import cv2
import numpy as np

CREAM = np.array([1, .975, .92])


def noise(rng, h, w, size):
    cells = rng.random((h//size+2, w//size+2)).astype(np.float32)
    return cv2.resize(cells, (w, h), interpolation=cv2.INTER_CUBIC)


def _edge(rng, n, amount, size):
    cells = rng.random((1, max(3, n//size))).astype(np.float32)
    return cv2.resize(cells, (n, 1), interpolation=cv2.INTER_CUBIC)[0]*amount


def mono(rgb, contrast=1.2, keep=None, gain=1.0):
    """Silver print: stretched greys on warm stock. keep is a mask that stays in colour."""
    grey = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY).astype(np.float32)
    lo, hi = np.percentile(grey, (1, 99))
    grey = np.clip((grey-lo)/max(1, hi-lo), 0, 1)
    grey = np.clip((grey-.5)*contrast+.5, 0, 1)
    out = np.stack([grey, grey*.985, grey*.95], -1)*255*gain
    if keep is not None:
        out = out*(1-keep[..., None])+rgb*keep[..., None]
    return out.clip(0, 255).astype(np.uint8)


def reds(rgb):
    """Where the photograph is red, for the one accent colour that survives the grade."""
    hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)
    mask = ((hsv[..., 0] < 16) | (hsv[..., 0] > 164)) & (hsv[..., 1] > 60) & (hsv[..., 2] > 60)
    mask = cv2.morphologyEx(mask.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((25, 25)))
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((9, 9)))
    return cv2.GaussianBlur(mask.astype(np.float32), (7, 7), 0)


def tone(rgb, name="mono", contrast=1.2, gain=1.0):
    if name == "colour":
        return (rgb.astype(np.float32)*gain).clip(0, 255).astype(np.uint8)
    if name == "red":
        return mono(rgb, contrast, reds(rgb), gain)
    if name == "mono":
        return mono(rgb, contrast, None, gain)
    if name == "night":
        grey = mono(rgb, contrast)[..., 0].astype(np.float32)/255
        ramp = np.stack([np.interp(grey, (0, .5, 1), v) for v in
                         ((6, 40, 176), (14, 96, 226), (20, 108, 226))], -1)
        return (ramp*gain).clip(0, 255).astype(np.uint8)
    if name == "chart":
        # An old sea chart: the relief of the photograph stays, its colours become ink on parchment.
        grey = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
        small = cv2.resize(grey, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA)
        soft = cv2.resize(cv2.GaussianBlur(small, (0, 0), max(4, small.shape[1]/150)), grey.shape[::-1], interpolation=cv2.INTER_LINEAR)
        lift = (np.clip((grey.astype(np.float32)-soft)*contrast, -70, 34)/255)[..., None]
        blot = cv2.resize(np.random.default_rng(3).normal(0, 1, (24, 48)).astype(np.float32), grey.shape[::-1], interpolation=cv2.INTER_CUBIC)[..., None]
        return ((np.array([232, 208, 160], np.float32)*(1+lift*1.5+blot*.025))*gain).clip(0, 255).astype(np.uint8)
    raise ValueError("Unknown tone: "+str(name))


def cover(rgb, w, h, cx=.5, cy=.5, zoom=1.0):
    """Fill w by h from the photograph, looking at the point (cx, cy)."""
    k = max(w/rgb.shape[1], h/rgb.shape[0])*zoom
    big = cv2.resize(rgb, (int(np.ceil(rgb.shape[1]*k)), int(np.ceil(rgb.shape[0]*k))),
                     interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC)
    x, y = int((big.shape[1]-w)*cx), int((big.shape[0]-h)*cy)
    return big[y:y+h, x:x+w]


def cutout(rgba, width, border=22, look="mono", contrast=1.18, whole=False, seed=1):
    """Lift a subject out and leave the torn white margin scissors would have left."""
    rng = np.random.default_rng(seed)
    alpha = rgba[..., 3]
    ys, xs = np.where(alpha > 140)
    if not len(xs):
        raise ValueError("The cut-out photograph has no subject")
    rgba = rgba[ys.min():ys.max()+1, xs.min():xs.max()+1]
    height = max(1, round(rgba.shape[0]*width/rgba.shape[1]))
    rgba = cv2.resize(rgba, (width, height), interpolation=cv2.INTER_AREA
                      if width < rgba.shape[1] else cv2.INTER_CUBIC)
    pad = border*3+4
    rgba = np.pad(rgba, ((pad, pad), (pad, pad), (0, 0)))
    rgb, alpha = rgba[..., :3].copy(), rgba[..., 3]
    if not whole:
        count, labels, stats, _ = cv2.connectedComponentsWithStats((alpha > 140).astype(np.uint8))
        biggest = 1+int(np.argmax(stats[1:, 4]))
        alpha = alpha*cv2.dilate((labels == biggest).astype(np.uint8), np.ones((5, 5)))
    alpha = np.clip((alpha.astype(np.float32)-60)/140, 0, 1)
    h, w = alpha.shape
    away = cv2.distanceTransform((alpha < .5).astype(np.uint8), cv2.DIST_L2, 5)
    limit = border*(.55+.6*noise(rng, h, w, 38))+7*(noise(rng, h, w, 5)-.5)
    paper = np.clip(limit-away+.5, 0, 1) if border else np.zeros_like(alpha)
    stock = (243-16*noise(rng, h, w, 3)-14*np.clip(away/max(1, border), 0, 1))[..., None]*CREAM
    art = tone(rgb, look, contrast).astype(np.float32)
    out = stock*(1-alpha[..., None])+art*alpha[..., None]
    return np.dstack([out, np.maximum(paper, alpha)*255]).clip(0, 255).astype(np.uint8)


def torn(rgb, border=22, seed=1, solid=False):
    """Tear a print out of a page: ragged outline, white core showing at the edge."""
    rng = np.random.default_rng(seed)
    pad = border+30
    art = np.pad(rgb, ((pad, pad), (pad, pad), (0, 0)), "edge").astype(np.float32)
    h, w = art.shape[:2]
    y, x = np.arange(h)[:, None], np.arange(w)[None]
    side = lambda n: _edge(rng, n, 38, 150)+_edge(rng, n, 14, 34)+_edge(rng, n, 5, 6)
    inset = np.minimum(np.minimum(y-pad+20-side(w)[None], h-pad+20-side(w)[None]-y),
                       np.minimum(x-pad+20-side(h)[:, None], w-pad+20-side(h)[:, None]-x))
    alpha = np.clip(inset+.5, 0, 1)
    if solid:
        out = art*(1-.12*noise(rng, h, w, 3)[..., None])
    else:
        lip = border*(.35+.9*noise(rng, h, w, 60))+5*(noise(rng, h, w, 5)-.5)
        core = np.clip(inset-lip, 0, 1)[..., None]
        stock = (244-18*noise(rng, h, w, 3))[..., None]*CREAM
        out = art*core+stock*(1-core)
    return np.dstack([out, alpha*255]).clip(0, 255).astype(np.uint8)


def card(colour, w=1080, h=1920, seed=1):
    """Heavy coloured card with fibre and a few soft creases."""
    rng = np.random.default_rng(seed)
    t = 1+.07*(noise(rng, h, w, 2)-.5)+.06*(noise(rng, h, w, 9)-.5)+.13*(noise(rng, h, w, 190)-.5)
    yy, xx = np.mgrid[0:h, 0:w]
    for _ in range(7):
        a, c = rng.random()*3.14, rng.random()*1500
        d = np.abs(xx*np.cos(a)+yy*np.sin(a)-c)
        t += .028*np.exp(-d/2.2)-.02*np.exp(-np.abs(d-5)/4)
    return (np.array(colour)*t[..., None]).clip(0, 255).astype(np.uint8)


def strip(colour, w=980, h=250, seed=1):
    """A torn label."""
    rng = np.random.default_rng(seed)
    y, x = np.arange(h)[:, None], np.arange(w)[None]
    top, low = (_edge(rng, w, 14, 60)+_edge(rng, w, 6, 7)+8 for _ in range(2))
    left, right = (_edge(rng, h, 12, 30)+_edge(rng, h, 6, 6)+6 for _ in range(2))
    inset = np.minimum(np.minimum(y-top[None], h-low[None]-y),
                       np.minimum(x-left[:, None], w-right[:, None]-x))
    core = np.clip(inset-5-5*noise(rng, h, w, 6), 0, 1)[..., None]
    grain = (1-.10*noise(rng, h, w, 3)-.07*noise(rng, h, w, 40))[..., None]
    out = (np.array([246, 241, 230])*(1-core)+np.array(colour)*core)*grain
    return np.dstack([out, np.clip(inset+.5, 0, 1)*255]).clip(0, 255).astype(np.uint8)


def screen(rgb, cell=9, angle=45, ink=(24, 22, 20), soft=1.0):
    """Halftone: the photograph as ink dots on a transparent sheet."""
    grey = mono(rgb, 1.25)[..., 0].astype(np.float32)/255
    h, w = grey.shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    a = np.deg2rad(angle)
    u, v = (xx*np.cos(a)+yy*np.sin(a))/cell, (yy*np.cos(a)-xx*np.sin(a))/cell
    dot = (np.cos(2*np.pi*u)+np.cos(2*np.pi*v))/4+.5
    grey = cv2.GaussianBlur(grey, (0, 0), cell*.22)
    cover_ = np.clip((dot-grey*1.08+.04)*cell*.55/soft+.5, 0, 1)
    return np.dstack([np.full((h, w, 3), ink, np.float32), cover_*255]).astype(np.uint8)


def trace(rgb, alpha=None, ink=(38, 44, 58)):
    """Pencil outlines found in the photograph, for a sheet of tracing paper."""
    rng = np.random.default_rng(4)
    grey = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    if alpha is not None:
        grey = np.where(alpha > 128, grey, 255).astype(np.uint8)
    grey = cv2.bilateralFilter(grey, 9, 40, 9)
    a, b = (cv2.GaussianBlur(grey, (0, 0), s).astype(np.float32) for s in (1.4, 3.4))
    line = np.clip((b-a-1.2)/5.5, 0, 1)
    h, w = line.shape
    line *= .55+.6*noise(rng, h, w, 3)
    return np.dstack([np.full((h, w, 3), ink, np.float32), line.clip(0, 1)*255]).astype(np.uint8)


def emboss(rgb, alpha=None, depth=1.0):
    """The photograph as relief in blank paper: only light and shade, no ink."""
    grey = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY).astype(np.float32)
    inside = np.ones_like(grey) if alpha is None else (alpha > 128).astype(np.float32)
    height = cv2.GaussianBlur((90+grey*.55)*inside, (0, 0), 2.2)+cv2.GaussianBlur(inside*150, (0, 0), 5)
    light = (cv2.Sobel(height, cv2.CV_32F, 1, 0, ksize=3)+cv2.Sobel(height, cv2.CV_32F, 0, 1, ksize=3))*depth
    level = np.clip(light/75, -1, 1)
    colour = np.where(level > 0, 255, 74).astype(np.uint8)
    return np.dstack([colour, colour, (colour*.93).astype(np.uint8), (np.abs(level)**.8*225).astype(np.uint8)])


def silhouette(alpha, soft=0.0):
    a = alpha.astype(np.float32)
    if soft:
        a = cv2.GaussianBlur(a, (0, 0), soft)
    h, w = a.shape
    return np.dstack([np.full((h, w, 3), (20, 10, 5), np.float32), a]).astype(np.uint8)


def ridge(rgb, level=95, floor=.86):
    """The dark mass of a landscape, lifted off its sky."""
    grey = mono(rgb, 1.25)[..., 0].astype(np.float32)
    h, w = grey.shape
    alpha = np.clip((level-cv2.GaussianBlur(grey, (3, 3), 0))/50, 0, 1)
    ground = np.clip((np.arange(h)[:, None]-h*floor)/(h*.05), 0, 1)*np.ones((1, w))
    dark = grey*.45
    return np.dstack([dark, dark, dark*.97, np.maximum(alpha, ground)*255]).astype(np.uint8)


def pieces(rgb, count=6, border=12, seed=1):
    """Tear one print into pieces that fit back together. Returns (image, x, y) each."""
    rng = np.random.default_rng(seed)
    h, w = rgb.shape[:2]
    columns = 2
    rows = int(np.ceil(count/columns))
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    wx = xx+70*(noise(rng, h, w, 210)-.5)+22*(noise(rng, h, w, 40)-.5)+7*(noise(rng, h, w, 7)-.5)
    wy = yy+70*(noise(rng, h, w, 190)-.5)+22*(noise(rng, h, w, 44)-.5)+7*(noise(rng, h, w, 6)-.5)
    label = np.clip((wy/h*rows).astype(int), 0, rows-1)*columns+np.clip((wx/w*columns).astype(int), 0, columns-1)
    stock = (244-18*noise(rng, h, w, 3))[..., None]*CREAM
    out = []
    for i in range(rows*columns):
        mask = (label == i).astype(np.uint8)
        if not mask.any():
            continue
        depth = cv2.distanceTransform(np.pad(mask, 1), cv2.DIST_L2, 5)[1:-1, 1:-1]
        lip = border*(.3+.8*noise(rng, h, w, 30))
        core = np.clip(depth-lip, 0, 1)[..., None]
        art = rgb*core+stock*(1-core)
        ys, xs = np.where(mask)
        y0, y1, x0, x1 = ys.min(), ys.max()+1, xs.min(), xs.max()+1
        soft = cv2.GaussianBlur(mask.astype(np.float32), (3, 3), 0)
        tile = np.dstack([art, soft*255])[y0:y1, x0:x1].clip(0, 255).astype(np.uint8)
        out.append((tile, int(x0), int(y0)))
    return out


def crumple(rgb, stages=8, seed=1):
    """A print unfolding from a ball: facets, shading and outline relax stage by stage."""
    rng = np.random.default_rng(seed)
    h, w = rgb.shape[:2]
    pad = 60
    H, W = h+2*pad, w+2*pad
    points = np.column_stack([rng.random(90)*W, rng.random(90)*H]).astype(np.float32)
    heights = rng.random(90).astype(np.float32)
    small = (W//4, H//4)
    yy, xx = np.mgrid[0:small[1], 0:small[0]].astype(np.float32)*4
    d = (xx[..., None]-points[:, 0])**2+(yy[..., None]-points[:, 1])**2
    near = np.argsort(d, axis=2)[..., :3]
    weight = 1/(np.take_along_axis(d, near, 2)+60)
    field = (heights[near]*weight).sum(2)/weight.sum(2)
    field = cv2.resize(cv2.GaussianBlur(field, (0, 0), 1.1), (W, H), interpolation=cv2.INTER_CUBIC)
    gx, gy = cv2.Sobel(field, cv2.CV_32F, 1, 0, ksize=5), cv2.Sobel(field, cv2.CV_32F, 0, 1, ksize=5)
    size = np.sqrt(gx*gx+gy*gy).mean()+1e-6
    gx, gy = np.clip(gx/size, -3, 3), np.clip(gy/size, -3, 3)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    cx, cy = W/2, H/2
    base = np.dstack([rgb, np.full((h, w), 255, np.uint8)])
    base = np.pad(base, ((pad, pad), (pad, pad), (0, 0)))
    angle = np.arctan2(y-cy, x-cx)
    wave = sum(np.sin(angle*k+rng.random()*6)/k for k in (3, 5, 8, 13))
    frames = []
    for i in range(stages):
        tight = (1-i/(stages-1))**1.35
        scale = 1-.62*tight
        warp = 26*tight+2.2
        mx = cx+(x-cx)/scale*(1+.10*tight*wave)+gx*warp
        my = cy+(y-cy)/scale*(1+.10*tight*wave)+gy*warp
        out = cv2.remap(base, mx, my, cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0)).astype(np.float32)
        light = 1+(gx*.62+gy*.78)*(.055+.17*tight)-.10*tight
        out[..., :3] *= light[..., None]
        frames.append(out.clip(0, 255).astype(np.uint8))
    return frames


def window(colour, hole=.36, seed=1, w=1500, h=2400):
    """A sheet of card with a ragged opening cut through it."""
    rng = np.random.default_rng(seed)
    base = card(colour, w, h, seed).astype(np.float32)
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    dx, dy = (x-w/2)/(w*hole), (y-h/2)/(h*hole*.92)
    a = np.arctan2(dy, dx)
    r = np.sqrt(dx*dx+dy*dy)
    edge = 1+sum(np.sin(a*k+rng.random()*6.3)*.16/k**.7 for k in (2, 3, 5, 8, 13))
    away = (r-edge)*w*hole*.8+6*(noise(rng, h, w, 6)-.5)
    lip = np.clip(away-13*(.4+noise(rng, h, w, 26)), 0, 1)[..., None]
    stock = (244-18*noise(rng, h, w, 3))[..., None]*CREAM
    out = base*lip+stock*(1-lip)
    return np.dstack([out, np.clip(away+.5, 0, 1)*255]).clip(0, 255).astype(np.uint8)
