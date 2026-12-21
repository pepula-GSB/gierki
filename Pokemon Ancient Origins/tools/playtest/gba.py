"""Python side of the headless emulator."""
import pathlib
import re
import subprocess

A, B, SELECT, START, RIGHT, LEFT, UP, DOWN = (1 << i for i in range(8))


class Game:
    def __init__(self, driver, base):
        base = pathlib.Path(base)
        nm = subprocess.run(["arm-none-eabi-nm", str(base / "pokefirered.elf")], capture_output=True, text=True, check=True).stdout
        self.sym = {p[2]: int(p[0], 16) for p in (l.split() for l in nm.splitlines()) if len(p) == 3}
        text = (base / "include/constants/species.h").read_text()
        self.species = {int(v): k for k, v in re.findall(r"SPECIES_(\w+) = (\d+)", text)}
        last = max(self.species)      # custom species are numbered right after the last official one
        block = text.split("SPECIES_CUSTOM_START = ")[1].split("SPECIES_CUSTOM_END,")[0]
        for i, name in enumerate(re.findall(r"^\s+SPECIES_(\w+)(?: = SPECIES_CUSTOM_START \+ 1)?,", block, re.M)):
            if not name.startswith("GLIMMORA"): self.species[last + 1 + len([s for s in self.species if s > last])] = name
        self.p = subprocess.Popen([str(driver), str(base / "pokefirered.gba")], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)

    def cmd(self, s):
        self.p.stdin.write(s + "\n"); self.p.stdin.flush()
        return self.p.stdout.readline().strip()

    def run(self, n, keys=0): self.cmd(f"run {n} {keys}")

    def tap(self, key, wait=12):
        self.run(4, key); self.run(wait)

    def read(self, name_or_addr, off=0, size=16):
        a = self.sym[name_or_addr] if isinstance(name_or_addr, str) else name_or_addr
        return int(self.cmd(f"r{size} {a + off:x}"))

    def write16(self, a, v): self.cmd(f"w16 {a:x} {v:x}")

    def shot(self, path): self.cmd(f"shot {path}")

    def pos(self):
        s = self.read("gSaveBlock1Ptr", size=32)
        return self.read(s), self.read(s + 2), self.read(s + 4, size=8), self.read(s + 5, size=8)
