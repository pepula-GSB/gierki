#!/usr/bin/env python3
"""Draws the original "Ancient" tileset and packs it into the GBA secondary tileset format.

Output in assets/tileset/: tiles.png, metatiles.bin, metatile_attributes.bin,
palettes/00-15.pal, metatiles.json (name -> id, used by apply.py) and preview.png.
"""
import json
import pathlib
import random
import struct
import numpy as np
from PIL import Image
from pixelkit import Canvas, save_pal

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "tileset"
FIRST = 640          # secondary tiles and metatiles start here in FRLG layouts
COVERED = 1 << 29    # layer type: drawn below the player
BEHAVIOR = {"normal": "MB_NORMAL", "grass": "MB_TALL_GRASS", "cave": "MB_CAVE", "water": "MB_POND_WATER"}


def h(s):
    return [tuple(int(c[i:i + 2], 16) for i in (0, 2, 4)) for c in s.split()]


# Palette slots 7-12 belong to the secondary tileset. Index 0 is transparent.
PALS = {
    7: h("80c070 1c2c24 2c5a34 3c8040 58a850 80c868 a8e080 6c4a34 946a44 bc9060 dcb888 e8d8a8 e8e078 d86878 48985c 70b860"),   # jungle
    8: h("d08858 2c1c20 5c342c 84483a a8623e c87c4c dc9860 ecb880 f4d4a0 686068 8c8288 b4a8a8 d8ccc4 987038 c0a050 e0c878"),   # rust basin
    9: h("80c070 18283c 285c90 3880b8 58a8d8 90d0f0 d0f0f8 201824 382c40 544460 806c8c e07828 58a850 80c868 c87c4c dc9860"),   # water and tar
    10: h("80c070 281c1c 5c3828 885838 b48050 d8ac74 f0d4a0 f8f0d8 c8c0a8 b02c18 e86820 f8b030 f8e888 58a850 80c868 6c6468"),  # camp
}
G, R = (7, 5), (8, 5)   # (palette, base index) of grass and rust ground
rnd = random.Random(7)


def ground(kind):
    if kind == "grass":
        a = np.full((16, 16), 5, np.uint8)
        for x, y in ((2, 3), (10, 1), (6, 9), (13, 11), (3, 13)):
            a[y, x] = a[y - 1, x + 1] = 4
            a[y, x + 2] = 6
    else:
        a = np.full((16, 16), 5, np.uint8)
        for x, y in ((3, 2), (11, 5), (6, 10), (13, 13), (1, 12)):
            a[y, x] = a[y, x + 1] = 4
            a[y + 1, x] = 6
    return a


def auto(mask, inner, base, edge, shade):
    """One of 16 terrain variants. Mask bits: up 1, right 2, down 4, left 8 = same terrain there."""
    a = inner.copy()
    wob = [0, 1, 1, 0, 0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 1, 0]
    for y in range(16):
        for x in range(16):
            d = []
            if not mask & 1: d.append(y - wob[x])
            if not mask & 2: d.append(15 - x - wob[y])
            if not mask & 4: d.append(15 - y - wob[x])
            if not mask & 8: d.append(x - wob[y])
            m = min(d) if d else 9
            near = sorted(d)[:2]
            if len(near) == 2 and sum(near) < 5 and near[1] < 5:
                m = min(m, 1)          # round the corners
            if m < 2: a[y, x] = base[y, x]
            elif m == 2: a[y, x] = edge
            elif m == 3 and not mask & 1 and y < 6: a[y, x] = shade
    return a


def speck(fill, spots):
    a = np.full((16, 16), fill, np.uint8)
    for x, y, c in spots:
        a[y, x] = a[y, (x + 1) % 16] = c
    return a


def big(w, hh, fn, base):
    """Large object split into metatiles; returns the bottom layer and object layer."""
    c = Canvas(w, hh)
    fn(c)
    c.outline()
    return c.a


def tree(c):
    c.poly([(13, 18), (19, 18), (21, 31), (11, 31)], [7, 8, 9])
    for y in (21, 24, 27): c.poly([(12, y), (20, y), (20, y + 1), (12, y + 1)], [7], rim=False)
    g = [2, 3, 4, 5]
    for dx, dy, rot in ((-9, 3, -30), (9, 3, 30), (-7, -5, 25), (7, -5, -25), (0, 5, 90), (0, -6, 90)):
        c.ball(16 + dx * .9, 12 + dy, 8, 4.2, g, rot=rot)
    c.ball(16, 11, 4, 3.4, [3, 4, 5, 6])


def spire(c):
    r = [2, 3, 4, 5, 6]
    c.poly([(2, 31), (5, 14), (9, 8), (14, 13), (16, 31)], r)
    c.poly([(11, 31), (13, 8), (18, 1), (24, 7), (27, 31)], r)
    c.poly([(21, 31), (23, 19), (27, 15), (30, 31)], r)
    for y, x0, x1 in ((12, 14, 24), (19, 13, 25), (25, 4, 15)):
        c.poly([(x0, y), (x1, y + 1), (x1, y + 2), (x0, y + 1)], [2], rim=False)


def hut(c):
    c.ball(24, 40, 21, 34, [3, 4, 5, 6], clip=lambda X, Y: Y < 44)
    for x in (12, 24, 36):
        c.poly([(23.5, 7), (24.5, 7), (x + 1, 43), (x - 1, 43)], [3], rim=False)
    c.poly([(24, 18), (32, 43), (16, 43)], [1, 2])
    for x0, x1 in ((17, 29), (31, 19)):
        c.poly([(x0, 1), (x0 + 2, 0), (x1, 11), (x1 - 2, 12)], [7, 8, 7])
    for x in (5, 11, 37, 43): c.ball(x, 43, 3.2, 2.6, [15, 8, 7])


def small(fn, pal, base):
    c = Canvas(16, 16)
    fn(c)
    c.outline()
    return c.a


def rock(c):
    c.ball(8, 9, 6.6, 5.8, [2, 9, 10, 11, 12]); c.ball(11, 11.5, 3.6, 3, [9, 10, 11])


def fire(c):
    for x, y in ((3, 12), (6, 13.5), (10, 13.5), (13, 12)): c.ball(x, y, 2.4, 2, [15, 8, 7])
    c.ball(8, 8, 4, 5.4, [9, 10, 10, 11]); c.poly([(5, 7), (8, 0), (10, 6)], [10, 11], rim=False)
    c.ball(8, 10, 2, 2.8, [11, 12], rim=False)


def slab(c):
    c.poly([(3, 14), (4, 3), (8, 1), (12, 3), (13, 14)], [15, 8, 7])
    for x, y in ((6, 5), (9, 5), (7, 8), (10, 8), (6, 11), (9, 11)): c.poly([(x, y), (x + 2, y), (x + 2, y + 1), (x, y + 1)], [2], rim=False)


def ribs(c):
    c.ball(8, 13, 7, 1.8, [8, 7])
    for x in (3, 7, 11): c.poly([(x, 13), (x - 1, 6), (x + 1, 3), (x + 2, 4), (x + 1, 7), (x + 2, 13)], [8, 7])


def main():
    (OUT / "palettes").mkdir(parents=True, exist_ok=True)
    grass, rust = ground("grass"), ground("rust")
    metas = []           # name, [(pal, 16x16) bottom, (pal, 16x16) top or None], behaviour, walkable, above player

    def add(name, bottom, top=None, beh="normal", solid=False, above=False):
        metas.append((name, bottom, top, beh, solid, above))

    add("grass", (7, grass))
    fl = grass.copy()
    for x, y, k in ((4, 5, 13), (11, 9, 12), (6, 12, 13)):
        fl[y, x] = 11; fl[y - 1, x] = fl[y + 1, x] = fl[y, x - 1] = fl[y, x + 1] = k
    add("flowers", (7, fl))
    fern = np.full((16, 16), 14, np.uint8)
    for cy in (3, 11):
        for cx in (3, 11):
            for i in range(4):
                for s in (-1, 1):
                    fern[(cy - 2 + i) % 16, (cx + s * i) % 16] = 6
                    fern[(cy - 1 + i) % 16, (cx + s * i) % 16] = 3
            fern[cy - 2:cy + 4, cx] = 2
    add("fern", (7, fern), beh="grass")
    add("rust", (8, rust))
    br = rust.copy()
    for cx, cy in ((3, 6), (11, 6), (7, 14), (15, 14)):
        for s, k in ((-2, 13), (-1, 15), (0, 14), (1, 15), (2, 13)):
            for i in range(5): br[cy - i, (cx + s * i // 3) % 16] = k
    add("brush", (8, br), beh="cave")

    dirt = speck(9, [(3, 4, 8), (10, 7, 10), (5, 11, 10), (12, 13, 8), (13, 2, 10)])
    clay = speck(7, [(3, 4, 6), (10, 7, 8), (5, 11, 8), (12, 13, 6), (13, 2, 8)])
    water = speck(3, [(2, 4, 4), (3, 5, 4), (9, 9, 4), (10, 10, 5), (4, 13, 4), (12, 2, 5)])
    tar = speck(8, [(3, 5, 9), (4, 4, 10), (10, 10, 9), (11, 9, 10), (6, 13, 7), (13, 3, 7)])
    grass9 = np.where(grass == 5, 13, 12).astype(np.uint8)
    rust9 = np.where(rust == 4, 14, 15).astype(np.uint8)
    rust9[rust == 5] = 14
    for m in range(16):
        add(f"path{m}", (7, auto(m, dirt, grass, 8, 8)))
        add(f"clay{m}", (8, auto(m, clay, rust, 4, 6)))
        add(f"water{m}", (9, auto(m, water, grass9, 1, 2)), beh="water", solid=True)
        add(f"tar{m}", (9, auto(m, tar, rust9, 7, 10)), solid=True)

    for name, fn, w, hh, pal, base in (("tree", tree, 2, 2, 7, (7, grass)), ("spire", spire, 2, 2, 8, (8, rust)), ("hut", hut, 3, 3, 10, (7, grass))):
        a = big(w * 16, hh * 16, fn, base)
        for y in range(hh):
            for x in range(w):
                add(f"{name}{y * w + x}", base, (pal, a[y * 16:y * 16 + 16, x * 16:x * 16 + 16]), solid=True)
    for name, fn, pal, base in (("rock", rock, 8, (8, rust)), ("fire", fire, 10, (7, grass)), ("slab", slab, 10, (7, grass)), ("ribs", ribs, 10, (8, rust))):
        add(name, base, (pal, small(fn, pal, base)), solid=True)

    tiles, index = [np.zeros((8, 8), np.uint8)], {bytes(64): 0}

    def entry(layer, qx, qy):
        if layer is None:
            return 0x7000 | FIRST          # transparent tile 0 of this tileset
        pal, img = layer
        t = img[qy * 8:qy * 8 + 8, qx * 8:qx * 8 + 8]
        for flip, v in ((0, t), (1, t[:, ::-1]), (2, t[::-1]), (3, t[::-1, ::-1])):
            if v.tobytes() in index:
                return pal << 12 | flip << 10 | FIRST + index[v.tobytes()]
        index[t.tobytes()] = len(tiles)
        tiles.append(t)
        return pal << 12 | FIRST + len(tiles) - 1

    mb, table = b"", {}
    for i, (name, bottom, top, beh, solid, above) in enumerate(metas):
        for layer in (bottom, top):
            for qy in (0, 1):
                for qx in (0, 1):
                    mb += struct.pack("<H", entry(layer, qx, qy))
        table[name] = {"id": FIRST + i, "behavior": BEHAVIOR[beh], "solid": solid}
    assert len(tiles) <= 384, len(tiles)
    (OUT / "metatiles.bin").write_bytes(mb)
    (OUT / "metatiles.json").write_text(json.dumps(table, indent=1) + "\n")

    rows = (len(tiles) + 15) // 16
    sheet = np.zeros((rows * 8, 128), np.uint8)
    for i, t in enumerate(tiles):
        sheet[i // 16 * 8:i // 16 * 8 + 8, i % 16 * 8:i % 16 * 8 + 8] = t
    im = Image.fromarray(sheet, "P")
    im.putpalette([v for c in PALS[7] for v in c])
    im.save(OUT / "tiles.png", bits=4)
    for i in range(16):
        save_pal(PALS.get(i, [(0, 0, 0)] * 16), OUT / "palettes" / f"{i:02d}.pal")

    prev = np.zeros(((len(metas) + 15) // 16 * 17, 16 * 17, 3), np.uint8)
    for i, m in enumerate(metas):
        prev[i // 16 * 17:i // 16 * 17 + 16, i % 16 * 17:i % 16 * 17 + 16] = compose(m[1], m[2])
    Image.fromarray(prev).save(OUT / "preview.png")
    print(f"{len(metas)} metatiles, {len(tiles)} tiles")
    return {m[0]: compose(m[1], m[2]) for m in metas}


def compose(bottom, top):
    rgb = np.array(PALS[bottom[0]], np.uint8)[bottom[1]]
    if top is not None:
        t = np.array(PALS[top[0]], np.uint8)[top[1]]
        rgb = np.where(top[1][..., None] > 0, t, rgb)
    return rgb


if __name__ == "__main__":
    main()
