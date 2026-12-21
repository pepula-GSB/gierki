#!/usr/bin/env python3
"""Draws the original Lost Species. Output: assets/species/<id>/*.png and *.pal"""
import pathlib
import numpy as np
from PIL import Image
from pixelkit import Canvas, save_indexed, save_pal

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "species"
BG = (152, 208, 160)


def h(s):
    return [tuple(int(c[i:i + 2], 16) for i in (0, 2, 4)) for c in s.split()]


# index:            1 outline | 2-5 shell | 6-9 moss | 10-12 skin | 13 white | 14 accent | 15 accent light
PAL = {
    "mossib": (h("20242c 4a4658 6f6a7e 989ab0 c4c8d4 23552c 3b8238 66b04a a4d86a 8a5a3c c08a54 e8bc84 f8f8f0 d85848 f8a070"),
               h("20242c 6a4a30 98704a c49c68 e8cc98 5c2a5c 8a3f86 bc64ac e8a0d0 3c5a70 5c8ca4 98c4d0 f8f8f0 e0a020 f8d860")),
    "bryolith": (h("1c2028 403c50 625e76 8a8aa4 b8bccc 1c4a28 2f7434 58a344 98d060 7a4e34 b07a48 dcac74 f8f8f0 d85848 f8a070"),
                 h("1c2028 5a3e28 886240 b48c5c dcbc88 4c2050 7a3678 ac589c dc94c4 344e64 507c94 88b4c4 f8f8f0 e0a020 f8d860")),
    "tarbble": (h("140f18 2a2030 41324a 5f4c6c 8a749a 7a1c10 c84018 f08028 f8d050 3a2838 584058 80607c f8f8e8 f8a030 f8e890"),
                h("140f18 1c2c34 2c4850 446c74 6c9ca0 104878 1880b8 40b8e0 a8f0f0 203038 34505a 507880 f8f8e8 60d0f0 d0f8f8")),
}
SH, MO, SK = [2, 3, 4, 5], [6, 7, 8, 9], [10, 11, 12]


def frond(c, x, y, dx, dy, n=5, w=3.4):
    """Curved fern frond made of shrinking leaflets."""
    for i in range(n):
        t = i / (n - 1)
        c.ball(x + dx * t, y + dy * t + 5 * t * t, w * (1 - 0.6 * t), w * 0.75 * (1 - 0.5 * t), MO, rot=30 * (1 if dx > 0 else -1))


def eye(c, x, y, r=3.0, look=-0.8):
    c.dot(x, y, 1, r + 0.9)
    c.dot(x, y, 13, r)
    c.dot(x + look, y + 0.4, 1, r * 0.55)


def mossib(c, view, step=0):
    if view in "WB":
        flip = view == "B"
        for i, x in enumerate((-13, -4, 5, 13)):
            c.ball(x, 15 + (step if i % 2 else -step), 3.6, 4.6, SK)
        if flip:
            c.ball(17, 5, 7, 7.5, SK)
            c.poly([(19, -1), (22, -11), (24, -10), (22, 0)], SK)
        for i, (x, y, rx, ry) in enumerate([(16, 6, 7, 9), (10, 1, 8.5, 13), (2, -1, 10, 15.5), (-6, 1, 9.5, 14)]):
            c.ball(-x if flip else x, y, rx, ry, SH, clip=lambda X, Y: Y < 14)
        if not flip:
            c.poly([(-15, -2), (-20, -12), (-18, -13), (-11, -3)], SK)
            c.poly([(-10, -3), (-11, -14), (-9, -14), (-6, -3)], SK)
            c.ball(-19, -13, 3, 3, [14, 14, 15]); c.ball(-10, -15, 3, 3, [14, 14, 15])
            c.ball(-13, 5, 8.5, 8, SK)
            eye(c, -16, 3.5, 2.5); eye(c, -9, 3.5, 2.5)
            c.poly([(-15, 9), (-9, 9), (-12, 11)], [1, 14], rim=False)
        else:
            c.ball(24, -12, 3, 3, [14, 14, 15])
        s = -1 if flip else 1
        for x, y, r in ((9, -11, 5), (3, -15, 6), (-4, -12, 5), (6, -15, 4.5), (13, -5, 4)):
            c.ball(s * x, y, r, r * 0.72, MO)
        frond(c, s * 3, -17, 8, -9); frond(c, s * 3, -17, -8, -8)
    else:
        for x in (-10, 10):
            c.ball(x, 13 + step * (1 if x > 0 else -1), 4, 4.5, SK)
        c.ball(0, 0, 16, 14, SH)
        c.ball(0, 3, 12, 11, SH) if view == "N" else None
        for x, y, r in ((-6, -9, 6), (6, -9, 6), (0, -12, 7)):
            c.ball(x, y, r, r * 0.7, MO)
        if view == "S":
            c.ball(0, 6, 10, 8, SK)
            eye(c, -4.5, 5, 2.4, 0); eye(c, 4.5, 5, 2.4, 0)
            c.ball(-9, -7, 3, 3, [14, 14, 15]); c.ball(9, -7, 3, 3, [14, 14, 15])
        frond(c, 0, -13, 7, -6); frond(c, 0, -13, -7, -6)


def bryolith(c, view, step=0):
    if view in "WB":
        s = -1 if view == "B" else 1
        for i, x in enumerate((-9, 13)):  # far legs
            c.ball(s * x, 16 - step, 4.8, 9, SK)
        c.ball(s * 22, 8, 9, 5, SH, rot=s * 28)   # tail
        c.ball(s * 27, 13, 5, 3.4, SH, rot=s * 40)
        if s < 0:
            c.ball(19, -6, 10, 9, SK)
        c.ball(s * 5, 2, 20, 15, SH)
        for x, y, r in ((17, -4, 7), (8, -9, 9), (-2, -9, 9)):
            c.poly([(s * (x - r), y + 5), (s * (x - r * 0.3), y - r), (s * (x + r * 0.6), y - r * 0.8), (s * (x + r), y + 6)], SH)
        for i, x in enumerate((-4, 18)):
            c.ball(s * x, 17 + step, 5.6, 9.5, SK)
            for t in (-3, 0, 3):
                c.dot(s * x + t, 25 + step, 13, 1.2)
        if s > 0:
            c.ball(-14, -2, 8, 10, SH, rot=-25)
            c.ball(-19, -4, 10.5, 8.5, SK)
            c.ball(-24, 0, 7.5, 5.5, SK)
            c.poly([(-25, -9), (-29, -19), (-20, -12)], [13, 13, 5])
            c.poly([(-14, -11), (-13, -22), (-8, -11)], [13, 13, 5])
            eye(c, -19, -6, 2.6)
            c.poly([(-31, 2), (-19, 3.2), (-19, 4.4), (-30, 3.6)], [1], rim=False)
            c.dot(-29, -2, 1)
        for x, y, r in ((14, -10, 5), (6, -16, 6.5), (-3, -16, 6), (20, -2, 4)):
            c.ball(s * x, y, r, r * 0.7, MO)
        for dx, dy in ((14, -9), (-13, -9), (6, -14), (-5, -14)):
            frond(c, s * 3, -17, dx, dy, 6, 4)
    else:
        for x in (-11, 11):
            c.ball(x, 15 + step * (1 if x > 0 else -1), 5, 7, SK)
        c.ball(0, 1, 18, 15, SH)
        for x in (-10, 0, 10):
            c.poly([(x - 6, -4), (x - 2, -13), (x + 3, -12), (x + 6, -3)], SH)
        if view == "S":
            c.ball(0, 5, 11, 9, SK); c.ball(0, 9, 8, 5, SK)
            c.poly([(-9, 0), (-13, -9), (-5, -2)], [13, 13, 5]); c.poly([(9, 0), (13, -9), (5, -2)], [13, 13, 5])
            eye(c, -5, 4, 2.4, 0); eye(c, 5, 4, 2.4, 0)
        for dx, dy in ((12, -7), (-12, -7), (0, -10)):
            frond(c, 0, -13, dx, dy, 5, 4)


def tarbble(c, view, step=0):
    G = [6, 7, 8, 9]
    c.ball(0, 17 , 23 + step, 6, SH)               # puddle
    c.ball(-15, 18, 6, 3.4, SH); c.ball(17, 19, 5, 3, SH)
    c.ball(0, 4 + step * 0.6, 16, 17 - step, SH)   # body
    c.ball(-15, 7, 5, 8, SH, rot=28); c.ball(15, 7, 5, 8, SH, rot=-28)
    c.ball(-19, 13, 4.5, 3.6, SH); c.ball(19, 13, 4.5, 3.6, SH)
    for x, y, r in ((-8, -13, 5.5), (3, -17, 7), (11, -11, 4.5)):   # hot bubbles
        c.ball(x, y - step, r, r, G)
        c.dot(x - r * 0.35, y - step - r * 0.4, 15, 1.2)
    if view in "NB":
        for x, y in ((-6, 2), (5, 6), (-2, 11)):
            c.poly([(x - 5, y), (x, y - 2), (x + 5, y + 1), (x, y + 1.5)], G, rim=False)
        return
    dx = -4 if view == "W" else 0
    for x in (-6, 6):
        c.ball(x + dx, 1, 4.6, 5, [1, 6, 7])
        c.ball(x + dx - (0.8 if view == "W" else 0), 1.4, 2.6, 3.2, [8, 9, 15], rim=False)
        c.dot(x + dx - (1 if view == "W" else 0), 1.6, 1, 1.1)
    c.poly([(dx - 7, 8), (dx - 3, 10), (dx, 8.5), (dx + 3, 10), (dx + 7, 8), (dx + 4, 14), (dx - 4, 14)], [6, 7, 8, 9])


DRAW = {"mossib": mossib, "bryolith": bryolith, "tarbble": tarbble}
# scale and vertical centre for: battle sprite, icon, overworld
FIT = {"mossib": (1.10, 36, .60, 20, .62, 20), "bryolith": (.98, 34, .50, 18, .56, 18), "tarbble": (1.15, 36, .60, 19, .60, 19)}


def render(name, size, scale, cy, view, step=0, cx=None):
    c = Canvas(size, size, scale, size / 2 if cx is None else cx, cy)
    DRAW[name](c, view, step)
    c.outline()
    return c.a


def main():
    sheet = Image.new("RGB", (64 * 6, 72 * len(DRAW)), BG)
    for row, (name, (norm, shiny)) in enumerate(PAL.items()):
        d = OUT / name
        d.mkdir(parents=True, exist_ok=True)
        pal, spal = [BG] + norm, [BG] + shiny
        bs, by, isc, iy, osc, oy = FIT[name]
        front = render(name, 64, bs, by, "W")
        back = render(name, 64, bs * 1.12, by + 7, "B")
        icon = np.vstack([render(name, 32, isc, iy, "W"), render(name, 32, isc, iy + 1, "W", 1)])
        # follower sheet frame order: south, south step, north, north step, west, west step
        ow = np.hstack([render(name, 32, osc, oy, v, st) for v in "SNW" for st in (0, 1.6)])
        foot = np.zeros((16, 16), np.uint8)
        yy, xx = np.mgrid[0:16, 0:16]
        for fx, fy, r in {"mossib": [(4, 5, 2.2), (11, 5, 2.2), (4, 11, 2.2), (11, 11, 2.2)],
                          "bryolith": [(7.5, 10, 4), (3, 4, 1.8), (7.5, 3, 1.8), (12, 4, 1.8)],
                          "tarbble": [(7.5, 9, 5), (3, 3, 1.4), (12, 4, 1.8)]}[name]:
            foot[(xx - fx) ** 2 + (yy - fy) ** 2 <= r * r] = 1
        for n, a in (("front", front), ("back", back), ("overworld", ow), ("icon", icon)):
            save_indexed(a, pal, d / f"{n}.png")
        f = Image.fromarray(foot, "P")
        f.putpalette([255, 255, 255, 0, 0, 0])
        f.save(d / "footprint.png", bits=1)
        save_pal(pal, d / "normal.pal")
        save_pal(spal, d / "shiny.pal")

        def rgb(a, p):
            return Image.fromarray(np.array(p, np.uint8)[a])
        sheet.paste(rgb(front, pal), (0, row * 72)); sheet.paste(rgb(back, pal), (64, row * 72))
        sheet.paste(rgb(front, spal), (128, row * 72)); sheet.paste(rgb(icon, pal), (192, row * 72))
        sheet.paste(rgb(ow[:, :96], pal), (232, row * 72)); sheet.paste(rgb(ow[:, 96:], pal), (232, row * 72 + 34))
    sheet.save(OUT / "preview.png")


if __name__ == "__main__":
    main()
