"""Turns the ASCII layouts in maps/*/layout.txt into metatile names."""
AUTO = {"p": "path", "c": "clay", "w": "water", "t": "tar"}
SINGLE = {".": "grass", ",": "flowers", "f": "fern", "r": "rust", "b": "brush", "R": "rock", "F": "fire", "S": "slab", "B": "ribs"}
BLOCK = {"T": ("tree", 2, 2), "M": ("spire", 2, 2)}   # repeating blocks aligned to even coordinates


def load(path):
    rows = [l for l in path.read_text().splitlines() if l and not l.startswith("#")]
    w = len(rows[0])
    for i, r in enumerate(rows):
        assert len(r) == w, f"{path}: row {i} has {len(r)} characters, expected {w}"
    return rows


def names(rows):
    hh, w = len(rows), len(rows[0])
    at = lambda x, y: rows[y][x] if 0 <= x < w and 0 <= y < hh else None
    out = []
    for y in range(hh):
        for x in range(w):
            ch = rows[y][x]
            if ch in AUTO:
                m = 0
                for bit, (dx, dy) in enumerate(((0, -1), (1, 0), (0, 1), (-1, 0))):
                    if at(x + dx, y + dy) in (ch, None): m |= 1 << bit
                out.append(f"{AUTO[ch]}{m}")
            elif ch in BLOCK:
                n, bw, bh = BLOCK[ch]
                ax, ay = x - x % bw, y - y % bh
                assert all(at(ax + i, ay + j) in (ch, None) for i in range(bw) for j in range(bh)), f"broken {n} block at {x},{y}"
                out.append(f"{n}{y % bh * bw + x % bw}")
            elif ch == "H":
                x0 = x
                while at(x0 - 1, y) == "H": x0 -= 1
                y0 = y
                while at(x, y0 - 1) == "H": y0 -= 1
                out.append(f"hut{(y - y0) % 3 * 3 + (x - x0) % 3}")
            else:
                out.append(SINGLE[ch])
    return out
