"""Cuts made by hand: a page rips, a sheet peels, or an object sweeps past the lens.

Each function takes the outgoing frame, the incoming frame and a progress from 0 to 1, and
returns one BGR frame. Masks come from a seed, so a cut looks the same on every render.
"""
import math

import cv2
import numpy as np

NAMES = ("cut", "rip", "peel", "sweep", "drop")


def smooth(p):
    return p*p*(3-2*p)


def over(top, under, mask):
    mask = mask[..., None]
    return cv2.convertScaleAbs(top.astype(np.float32)*mask+under.astype(np.float32)*(1-mask))


class Cutter:
    def __init__(self, width=1080, height=1920, seed=3):
        self.w, self.h = width, height
        self.rng = np.random.default_rng(seed)
        self.x, self.y = np.meshgrid(np.arange(width, dtype=np.float32), np.arange(height, dtype=np.float32))
        grain = cv2.resize(self.rng.random((height//2, width//2)).astype(np.float32), (width, height))
        self.stock = (np.full((height, width, 3), (214, 232, 240), np.float32)*(1-.10*grain[..., None])).astype(np.uint8)
        self.lines = {}

    def _ragged(self, n, size, amount):
        cells = self.rng.random((1, max(3, n//size))).astype(np.float32)
        return cv2.resize(cells, (n, 1), interpolation=cv2.INTER_CUBIC)[0]*amount

    def _line(self, angle, key):
        if key not in self.lines:
            a = math.radians(angle)
            c, s = math.cos(a), math.sin(a)
            along = (self.x-self.w/2)*c+(self.y-self.h/2)*s
            across = -(self.x-self.w/2)*s+(self.y-self.h/2)*c
            n = 2600
            i = np.clip(along+n/2, 0, n-1).astype(int)
            path = self._ragged(n, 240, 90)-45+self._ragged(n, 60, 34)-17+self._ragged(n, 12, 12)-6
            lip = self._ragged(n, 40, 26)+self._ragged(n, 7, 7)+10
            self.lines[key] = (across-path[i], lip[i], (c, s), (-s, c))
        return self.lines[key]

    def rip(self, a, b, p, angle=-34, key=0):
        """Both halves swing open around the far end of the tear, then leave the frame."""
        side, lip, (ux, uy), (nx, ny) = self._line(angle, ("rip", key))
        out = b.copy()
        turn, leave = smooth(min(1, p/.62)), max(0, (p-.3)/.7)**2
        for sign in (1, -1):
            e = side*sign
            mask = np.clip(e+.5, 0, 1) if sign > 0 else np.clip(e+lip+.5, 0, 1)
            edge = np.clip((lip-e)/2+.5, 0, 1)*(e < lip+4) if sign > 0 else np.clip((.5-e)/2+.5, 0, 1)
            half = over(self.stock, a, edge)
            m = cv2.getRotationMatrix2D((self.w/2+ux*1000, self.h/2+uy*1000), -sign*(turn*13+leave*8), 1)
            m[:, 2] += np.array([nx, ny])*sign*(leave*1500+turn*26)
            half = cv2.warpAffine(half, m, (self.w, self.h))
            mask = cv2.warpAffine(mask, m, (self.w, self.h))
            soft = cv2.GaussianBlur(cv2.resize(mask, (self.w//4, self.h//4)), (0, 0), 7)
            soft = np.roll(cv2.resize(soft, (self.w, self.h)), (26, 12), (0, 1))
            out = over(np.zeros_like(out), out, soft*.55*min(1, p*6)*(1-mask))
            out = over(half, out, mask)
        return out

    def peel(self, a, b, p, angle=58, back=(124, 99, 74)):
        """The page lifts from a corner and rolls away, showing its coloured back."""
        r = math.radians(angle)
        nx, ny = math.cos(r), math.sin(r)
        q = self.x*nx+self.y*ny
        cross = self.x*ny-self.y*nx
        low, high = float(q.min()), float(q.max())
        c = high-(high-low+520)*smooth(p)
        s = q-c+12*np.sin(cross/190)
        roll = min(430, (high-c)*.5+1)
        out = b.astype(np.float32)*(1-np.clip(1-s/170, 0, 1)*(s > 0)*.62)[..., None]
        keep = np.clip(.5-s, 0, 1)[..., None]
        out = out*(1-keep)+a*keep
        t = -s
        edge = roll-12-14*np.sin(cross/47)-9*np.sin(cross/13)
        fx, fy = self.x+2*t*nx, self.y+2*t*ny
        inside = (fx >= 0) & (fx < self.w) & (fy >= 0) & (fy < self.h)
        flap = np.clip(edge-t+.5, 0, 1)*(t > -.5)*inside
        out *= (1-np.clip(1-(t-edge)/70, 0, 1)*(t >= edge)*.5*(q > c-roll-90))[..., None]
        k = np.clip(t/max(roll, 1), 0, 1)
        shade = .52+.62*np.sin(np.clip(k*1.25+.12, 0, 1)*math.pi*.62)+.16*np.exp(-((k-.33)/.1)**2)
        lip = np.clip((t-(edge-17))/3, 0, 1)[..., None]
        sheet = (np.array(back, np.float32)*(1-lip)+self.stock*lip)*shade[..., None]
        return (out*(1-flap[..., None])+sheet*flap[..., None]).clip(0, 255).astype(np.uint8)

    def sweep(self, a, b, p, thing):
        """A cut-out from the scene fills the lens and carries the picture with it."""
        out = (a if p < .5 else b).copy()
        h, w = thing.shape[:2]
        fill = 1.25*max(self.w/w, self.h/h)
        scale = .35+(fill*1.35-.35)*math.sin(math.pi*min(1, max(0, p)))**1.2
        x = self.w/2-(p-.5)*2500*(abs(p-.5)*2)**1.3
        y = self.h/2+(.5-p)*900
        m = cv2.getRotationMatrix2D((w/2, h/2), -20+60*p, scale)
        m[:, 2] += [x-w/2, y-h/2]
        art = cv2.warpAffine(thing, m, (self.w, self.h))
        mask = art[..., 3].astype(np.float32)/255
        near = max(0, 1-abs(p-.5)/.1)
        flat = np.full_like(a, thing[..., :3][thing[..., 3] > 200].mean(0))
        colour = over(art[..., :3], flat, mask)
        mask = np.maximum(mask, near)
        soft = cv2.GaussianBlur(cv2.resize(mask, (self.w//8, self.h//8)), (0, 0), 6)
        soft = np.roll(cv2.resize(soft, (self.w, self.h)), (40, 20), (0, 1))
        out = over(np.zeros_like(out), out, soft*.55*(1-mask))
        blur = max(1, int(26*(1-abs(p-.5))))
        return over(cv2.blur(colour, (blur, max(1, blur//3))), out, mask)

    def drop(self, a, b, p, key=0):
        """The next page falls onto the last one, slightly crooked, and settles."""
        k = 1-(1-p)**3
        m = cv2.getRotationMatrix2D((self.w/2, self.h/2), (1-k)*(9 if key % 2 else -9), 1+.12*(1-k))
        m[1, 2] -= (1-k)*self.h*1.15
        page = cv2.warpAffine(b, m, (self.w, self.h))
        mask = cv2.warpAffine(np.ones((self.h, self.w), np.float32), m, (self.w, self.h))
        soft = np.roll(cv2.GaussianBlur(cv2.resize(mask, (self.w//8, self.h//8)), (0, 0), 6), 5, 0)
        out = over(np.zeros_like(a), a, cv2.resize(soft, (self.w, self.h))*.6*(1-mask))
        return over(page, out, mask)
