#!/usr/bin/env python3
"""Plays the compiled ROM headlessly and checks the milestone features.

    gcc -O2 -o /tmp/gba tools/playtest/gba.c -lmgba
    python3 tools/playtest/playtest.py /tmp/gba /path/to/pokeemerald-expansion [screenshot folder]
"""
import pathlib
import sys
from gba import Game, A, B, START, LEFT, RIGHT, UP, DOWN

g = Game(sys.argv[1], sys.argv[2])
shots = pathlib.Path(sys.argv[3]) if len(sys.argv) > 3 else None
failed = []


def ok(name, cond, note=""):
    print(("PASS " if cond else "FAIL ") + name, note)
    if not cond: failed.append(name)


def shot(n):
    if shots:
        shots.mkdir(exist_ok=True)
        g.shot(shots / f"{n}.ppm")


def cb2(): return g.read("gMain", 4, 32) & ~1
def field(): return cb2() == g.sym["CB2_Overworld"]
def party(): return g.read("gPartiesCount", size=8)
def foe(): return g.species.get(g.read("gBattleMons", SIZE), "?")
R_BUTTON = 1 << 8


def walk(key, n):
    """Walks n tiles; returns False when a battle interrupts."""
    for _ in range(n):
        old = g.pos()
        for _ in range(10):
            g.run(4, key)
            if g.pos() != old or not field(): break
        g.run(14)
        if not field(): return False
    return True


# size of one battler comes from the symbol table
import subprocess
nm = subprocess.run(["arm-none-eabi-nm", "-S", sys.argv[2] + "/pokefirered.elf"], capture_output=True, text=True).stdout
SIZE = next(int(l.split()[1], 16) for l in nm.splitlines() if l.endswith(" gBattleMons")) // 4

g.run(1200)
for i in range(600):
    g.tap(START if i % 9 == 8 and i < 200 else A, 14)
    if g.read("gSaveBlock1Ptr", size=32) and g.pos()[:2] == (12, 17): break
start = g.pos()
ok("new game starts in Fern Hollow", start[:2] == (12, 17), str(start))
for i in range(150):
    g.tap(A if i % 2 else B, 24)
    if party() == 1 and i > 100: break
g.run(120)
for _ in range(25): g.tap(B, 20)
ok("starter received", party() == 1 and g.read("gParties", 84, 8) == 5, f"party {party()}, level {g.read('gParties', 84, 8)}")
ok("player can walk", walk(UP, 1) and g.pos()[1] == 16, str(g.pos()))
shot("hollow")


def hunt(want, prefix, tries=60):
    """Paces in the encounter area from a snapshot until the wanted species appears."""
    seen = {}
    g.cmd("keep")
    for t in range(tries):
        g.cmd("back")
        g.run(7 * t + 1)
        for step in range(60):
            if not walk(RIGHT if step % 2 == 0 else LEFT, 1): break
        if field(): continue
        for _ in range(60):
            g.run(20)
            if g.read("gBattleMons", SIZE): break
        s = foe()
        seen[s] = seen.get(s, 0) + 1
        if s == want:
            g.run(300)
            for _ in range(12):      # dismiss the opening messages, up to the action menu
                g.tap(B, 45)
            shot(prefix)
            ok(f"wild {want} in battle", True, f"seen {seen}")
            return True
    ok(f"wild {want} in battle", False, f"seen {seen}")
    return False


def flee():
    for _ in range(40):
        if field(): break
        g.tap(B, 30); g.tap(DOWN, 6); g.tap(RIGHT, 6); g.tap(A, 60)
    g.run(60)
    for _ in range(3): g.tap(B, 20)
    return field()


g.cmd("keep")
for t in range(10):          # the walk crosses no encounter tiles until the ferns
    if walk(UP, 10) and walk(RIGHT, 5): break
    flee()
hunt("SCREAM_TAIL", "battle_1")
ok("own MOSSIB is in battle", g.species.get(g.read("gBattleMons")) == "MOSSIB")
ok("returned to the map after the battle", flee(), str(g.pos()))
g.cmd("keep")


def go(x, y, tries=300):
    """Greedy walk to a tile, leaving any battle on the way."""
    for _ in range(tries):
        px, py, *_ = g.pos()
        if (px, py) == (x, y): return True
        if not field(): flee(); continue
        k = (LEFT if px > x else RIGHT) if px != x else (UP if py > y else DOWN)
        walk(k, 1)
    return False


here = g.pos()
ok("walk back to the path", go(12, here[1]) and go(12, 14) , str(g.pos()))
for _ in range(60):
    if g.pos()[3] != start[3] or not walk(RIGHT, 1): break
ok("map connection to Rust Basin", g.pos()[3] != start[3], str(g.pos()))
ok("reach the dry brush", go(15, 13) and go(15, 14) and go(16, 14), str(g.pos()))
shot("basin")
hunt("SANDY_SHOCKS", "battle_2")

# the R button throws the last used ball (first ball in the bag by default)
g.cmd("keep")
caught = False
for t in range(40):
    g.cmd("back"); g.run(5 * t + 1)
    g.run(6, R_BUTTON); g.run(60)
    if t == 0: shot("throw")
    for _ in range(60):
        g.run(20)
        if party() == 2: break
        g.tap(B, 6)
    if party() == 2: caught = True; break
ok("wild SANDY_SHOCKS can be caught", caught, f"attempt {t + 1}, party {party()}")
for _ in range(120):
    if field(): break
    g.tap(B, 25)
g.run(120)
ok("back on the map after the catch", field(), str(g.pos()))

# save, reset, continue
before = g.pos()
g.tap(START, 40); shot("menu")
g.cmd("keep")
saved = False
for down in range(9):
    g.cmd("back")
    for _ in range(down): g.tap(DOWN, 8)
    g.tap(A, 60)
    for _ in range(6): g.tap(A, 90)
    g.run(400)
    g.cmd("reset"); g.run(1200)
    for i in range(60):
        g.tap(START if i < 6 else A, 40)
        if field() and party() == 2: break
    if field() and party() == 2 and g.pos() == before: saved = True; break
ok("save, reset and continue", saved, f"{before} -> {g.pos()}")
shot("continued")
print("RESULT:", "all passed" if not failed else "failed: " + ", ".join(failed))
sys.exit(bool(failed))
