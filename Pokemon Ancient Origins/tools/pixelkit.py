"""Small pixel-art kit: shaded ellipsoids and polygons drawn into an indexed canvas."""
import math
import numpy as np
from PIL import Image

LIGHT = np.array([-0.45, -0.70, 0.55])
LIGHT = LIGHT / np.linalg.norm(LIGHT)


class Canvas:
    """Indexed canvas. Index 0 is transparent, 1 is the outline colour."""

    def __init__(self, w, h, scale=1.0, ox=0.0, oy=0.0):
        self.w, self.h = w, h
        self.s, self.ox, self.oy = scale, ox, oy
        self.a = np.zeros((h, w), np.uint8)
        ys, xs = np.mgrid[0:h, 0:w]
        # canvas pixels expressed in model coordinates
        self.X = (xs + 0.5 - ox) / scale
        self.Y = (ys + 0.5 - oy) / scale

    def ball(self, cx, cy, rx, ry, ramp, rot=0.0, rim=True, clip=None):
        """Ellipsoid lit from the top left; ramp runs from dark to light."""
        c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        dx, dy = self.X - cx, self.Y - cy
        u, v = (dx * c + dy * s) / rx, (-dx * s + dy * c) / ry
        r2 = u * u + v * v
        m = r2 <= 1
        if clip is not None:
            m &= clip(self.X, self.Y)
        nz = np.sqrt(np.clip(1 - r2, 0, 1))
        nx, ny = u * c - v * s, u * s + v * c
        lit = nx * LIGHT[0] + ny * LIGHT[1] + nz * LIGHT[2]
        k = np.clip(((lit + 0.35) / 1.3 * len(ramp)).astype(int), 0, len(ramp) - 1)
        self._put(m, np.array(ramp, np.uint8)[k], rim, ramp[0])

    def poly(self, pts, ramp, rim=True):
        """Flat polygon with a simple top-left to bottom-right gradient."""
        m = np.zeros(self.a.shape, bool)
        n = len(pts)
        for i in range(n):
            (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % n]
            if y1 == y2:
                continue
            hit = ((y1 > self.Y) != (y2 > self.Y)) & (
                self.X < (x2 - x1) * (self.Y - y1) / (y2 - y1) + x1)
            m ^= hit
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        t = ((self.X - min(xs)) / (max(xs) - min(xs) + 1e-6)
             + (self.Y - min(ys)) / (max(ys) - min(ys) + 1e-6)) / 2
        k = np.clip(((1 - t) * len(ramp)).astype(int), 0, len(ramp) - 1)
        self._put(m, np.array(ramp, np.uint8)[k], rim, ramp[0])

    def _put(self, m, col, rim, rimcol):
        self.a[m] = col[m]
        if rim:
            p = np.pad(m, 1)
            inner = p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:]
            self.a[m & ~inner] = rimcol

    def dot(self, x, y, c, r=0.0):
        """Single pixel, or a small disc, at model coordinates."""
        px, py = int(x * self.s + self.ox), int(y * self.s + self.oy)
        if r * self.s < 1:
            if 0 <= px < self.w and 0 <= py < self.h:
                self.a[py, px] = c
        else:
            self.a[(self.X - x) ** 2 + (self.Y - y) ** 2 <= r * r] = c

    def outline(self, c=1):
        m = self.a > 0
        p = np.pad(m, 1)
        near = p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]
        self.a[near & ~m] = c


def save_indexed(a, pal, path):
    im = Image.fromarray(a.astype(np.uint8), "P")
    flat = [v for c in (list(pal) + [(0, 0, 0)] * 16)[:16] for v in c]
    im.putpalette(flat)
    im.save(path, bits=4)


def save_pal(pal, path):
    cols = (list(pal) + [(0, 0, 0)] * 16)[:16]
    with open(path, "w", newline="\r\n") as f:
        f.write("JASC-PAL\n0100\n16\n" + "".join("%d %d %d\n" % c for c in cols))
