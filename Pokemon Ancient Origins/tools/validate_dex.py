#!/usr/bin/env python3
"""Checks the regional Pokédex against the real data of the base with the layer applied.

    python3 tools/validate_dex.py /path/to/pokeemerald-expansion [--report docs/POKEDEX.md]

Species data is read from the preprocessed C source, so official values always come from
the base. Exit code 1 = structural error. Incomplete entries are listed, not hidden;
--strict makes them fail as well.
"""
import argparse
import ast
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CATS = {"existing": "Istniejący", "ancient_form": "Forma Pradawna", "lost_species": "Zaginiony Gatunek", "paradox": "Paradox"}
HABITATS = {"jungle", "volcano", "plains", "swamp", "caves", "mountains", "coast", "badlands"}
STATS = ("HP", "Attack", "Defense", "SpAttack", "SpDefense", "Speed")


def number(expr):
    """Evaluates the constant C expressions used for stats, including a ? b : c."""
    e = expr.strip()
    depth, q = 0, None
    for i, c in enumerate(e):
        depth += (c == "(") - (c == ")")
        if c == "?" and depth == 0:
            q = i
            break
    if q is not None:
        depth = nest = 0
        for j in range(q + 1, len(e)):
            c = e[j]
            depth += (c == "(") - (c == ")")
            if depth == 0 and c == "?": nest += 1
            if depth == 0 and c == ":":
                if nest == 0:
                    return number(e[q + 1:j]) if number(e[:q]) else number(e[j + 1:])
                nest -= 1
    while e.startswith("(") and e.endswith(")") and "?" in e:
        return number(e[1:-1])
    tree = ast.parse(e.replace("&&", " and ").replace("||", " or "), mode="eval")
    ok = (ast.Expression, ast.Constant, ast.BinOp, ast.Compare, ast.BoolOp, ast.UnaryOp, ast.operator, ast.cmpop, ast.boolop, ast.unaryop)
    if not all(isinstance(n, ok) for n in ast.walk(tree)):
        raise ValueError(expr)
    return int(eval(compile(tree, "stat", "eval"), {"__builtins__": {}}))


def close(s, i):
    """Index just after the brace block that opens at s[i]; skips string literals."""
    d, instr = 0, False
    while True:
        c = s[i]
        if instr:
            if c == "\\": i += 1
            elif c == '"': instr = False
        elif c == '"': instr = True
        elif c == "{": d += 1
        elif c == "}":
            d -= 1
            if d == 0: return i + 1
        i += 1


def fields(block):
    """Top-level .name = value pairs of a designated initialiser."""
    out, i, d, start, instr = {}, 1, 0, 1, False
    parts = []
    while i < len(block) - 1:
        c = block[i]
        if instr:
            if c == "\\": i += 1
            elif c == '"': instr = False
        elif c == '"': instr = True
        elif c in "({[": d += 1
        elif c in ")}]": d -= 1
        elif c == "," and d == 0:
            parts.append(block[start:i]); start = i + 1
        i += 1
    parts.append(block[start:-1])
    for p in parts:
        m = re.match(r"\s*\.(\w+)\s*=\s*(.*)", p, re.S)
        if m: out[m.group(1)] = m.group(2).strip()
    return out


def load_base(base):
    cmd = ["arm-none-eabi-gcc", "-E", "-P", "-x", "c", "-iquote", "include", "-iquote", "src", "-Isrc", "-Iinclude", "-Igflib",
           "-DMODERN=1", "-DFIRERED", "-DIS_FRLG=1", "-DTESTING=0", "-std=gnu17", "src/pokemon.c"]
    r = subprocess.run(cmd, cwd=base, capture_output=True, text=True)
    if not r.stdout:
        sys.exit("preprocessing failed:\n" + r.stderr[-1500:])
    s = r.stdout
    start = s.index("gSpeciesInfo[]", s.index("sAnim_GeneralFrame0"))
    mons = {}
    for m in re.finditer(r"\[SPECIES_(\w+)\]\s*=\s*\{", s[start:]):
        i = start + m.end() - 1
        mons.setdefault(m.group(1), fields(s[i:close(s, i)]))
    arrays = {m.group(1): s[m.end() - 1:close(s, m.end() - 1)]
              for m in re.finditer(r"\b(s\w+(?:LevelUp|Teachable|EggMove)Learnset)\[\]\s*=\s*\{", s)}
    gfx = (base / "src/data/graphics/pokemon.h").read_text()
    paths = dict(re.findall(r'(g\w+)\[\]\s*=\s*INCGFX_\w+\("([^"]+)"', gfx))
    enums = {k: set(re.findall(rf"\b{p}_\w+", (base / f"include/constants/{f}.h").read_text()))
             for k, p, f in (("move", "MOVE", "moves"), ("ability", "ABILITY", "abilities"), ("type", "TYPE", "pokemon"))}
    return mons, arrays, paths, enums


def check(base):
    dex = json.loads((ROOT / "data/pokedex/regional.json").read_text())
    enc = json.loads((ROOT / "data/encounters.json").read_text())
    mons, arrays, paths, enums = load_base(base)
    errors, rows = [], []
    entries = dex["entries"]
    if len(entries) != dex["target"]: errors.append(f"expected {dex['target']} entries, found {len(entries)}")
    nums = [e["number"] for e in entries]
    if sorted(nums) != list(range(1, len(nums) + 1)): errors.append("regional numbers are not unique and continuous")
    ids = [e["species"] for e in entries if e["species"]]
    for x in sorted({i for i in ids if ids.count(i) > 1}): errors.append(f"duplicate species {x}")
    for must in ("SCREAM_TAIL", "SANDY_SHOCKS"):
        if [e["category"] for e in entries if e["species"] == must] != ["paradox"]: errors.append(f"{must} missing or not marked as paradox")
    where = {}
    for m, t in enc.items():
        if not (ROOT / "maps" / m / "map.json").exists(): errors.append(f"encounters: unknown map {m}")
        for sp, lo, hi in t["slots"]:
            if sp not in ids: errors.append(f"encounters: {sp} on {m} is not in the regional Pokédex")
            if not 1 <= lo <= hi <= 100: errors.append(f"encounters: bad levels for {sp} on {m}")
            where.setdefault(sp, set()).add(m)
    evolved, children = {}, {}
    for sp in ids:
        for target in re.findall(r"SPECIES_(\w+)", mons.get(sp, {}).get("evolutions", "")):
            if target != "NONE":
                evolved.setdefault(target, sp); children.setdefault(sp, set()).add(target)
    for e in sorted(entries, key=lambda e: e["number"]):
        sp, miss, row = e["species"], [], dict(e)
        if e["category"] not in CATS: errors.append(f"#{e['number']}: unknown category")
        rows.append(row)
        row["missing"] = miss
        if not sp:
            miss.append("gatunek nieustalony")
            continue
        f = mons.get(sp)
        if f is None:
            errors.append(f"#{e['number']} {sp}: no species data in the base")
            continue
        if e["habitat"] not in HABITATS: miss.append("habitat")
        try:
            st = [number(f["base" + k]) for k in STATS]
            row["stats"] = st
            if not all(1 <= v <= 255 for v in st): errors.append(f"{sp}: stat outside 1-255")
        except (KeyError, ValueError, SyntaxError) as x:
            miss.append(f"statystyki ({x})")
        name = re.search(r'"([^"]+)"', f.get("speciesName", ""))
        row["name"] = name.group(1) if name else sp
        if not name: miss.append("nazwa")
        types = list(dict.fromkeys(re.findall(r"TYPE_\w+", f.get("types", ""))))
        row["types"] = [t[5:].title() for t in types]
        if not types or not set(types) <= enums["type"] or len(types) > 2: errors.append(f"{sp}: invalid types {types}")
        ab = [a for a in re.findall(r"ABILITY_\w+", f.get("abilities", ""))]
        row["abilities"] = [a[8:].replace("_", " ").title() for a in ab if a != "ABILITY_NONE"]
        if not row["abilities"] or not set(ab) <= enums["ability"]: errors.append(f"{sp}: invalid abilities {ab}")
        for key, label in (("levelUpLearnset", "ruchy z poziomu"), ("teachableLearnset", "zgodność z TM")):
            a = arrays.get(f.get(key, ""), "")
            mv = set(re.findall(r"MOVE_\w+", a)) - {"MOVE_NONE", "MOVE_UNAVAILABLE"}
            if not mv: miss.append(label)
            if mv - enums["move"]: errors.append(f"{sp}: unknown moves {sorted(mv - enums['move'])}")
        for key, label in (("height", "wzrost"), ("weight", "waga"), ("catchRate", "catch rate"), ("expYield", "exp"), ("description", "opis")):
            if not f.get(key): miss.append(label)
        for key, label in (("frontPic", "sprite przód"), ("backPic", "sprite tył"), ("iconSprite", "ikona"), ("palette", "paleta")):
            p = paths.get(f.get(key, ""))
            if not p or not (base / p).exists(): miss.append(label)
        if "overworldData" not in f: miss.append("sprite na mapie")
        lost = children.get(sp, set()) - set(ids)
        if lost: errors.append(f"{sp}: evolution target outside the regional Pokédex: {', '.join(sorted(lost))}")
        for pre, g in mons.items():
            if pre not in ids and re.search(rf"\bSPECIES_{sp}\b", g.get("evolutions", "")): errors.append(f"{sp}: earlier stage {pre} is not in the regional Pokédex")
        row["evolves_from"] = evolved.get(sp)
        row["maps"] = sorted(where.get(sp, []))
        line = sp
        while line and line not in where: line = evolved.get(line)
        if not line: miss.append("miejsce występowania")
        elif not row["maps"]: row["maps"] = ["ewolucja"]
    return errors, rows


def report(errors, rows):
    done = [r for r in rows if not r["missing"]]
    open_ = [r for r in rows if not r["species"]]
    out = ["# Pokédex regionalny", "", "Plik generuje `tools/validate_dex.py`. Nie edytuj go ręcznie: źródłem jest `data/pokedex/regional.json`.", "",
           f"- Wpisy: {len(rows)}", f"- Z ustalonym gatunkiem: {len(rows) - len(open_)}", f"- Kompletne: {len(done)}",
           f"- Otwarte numery bez gatunku: {len(open_)}", f"- Błędy struktury: {len(errors)}", ""]
    out += [f"- BŁĄD: {e}" for e in errors] + ([""] if errors else [])
    out += ["| Nr | Gatunek | Kategoria | Typ | HP/Atk/Def/SpA/SpD/Spe | Suma | Zdolności | Habitat | Występowanie | Braki |", "|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        st = r.get("stats")
        out.append("| {:03d} | {} | {} | {} | {} | {} | {} | {} | {} | {} |".format(
            r["number"], r.get("name", "-"), CATS.get(r["category"], "?"), "/".join(r.get("types", [])) or "-", "/".join(map(str, st)) if st else "-",
            sum(st) if st else "-", ", ".join(r.get("abilities", [])) or "-", r["habitat"] or "-", ", ".join(r.get("maps", [])) or "-", ", ".join(r["missing"]) or "komplet"))
    return "\n".join(out) + "\n", done, open_


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("base", type=pathlib.Path)
    ap.add_argument("--report", type=pathlib.Path)
    ap.add_argument("--strict", action="store_true")
    a = ap.parse_args()
    errors, rows = check(a.base.resolve())
    text, done, open_ = report(errors, rows)
    if a.report: a.report.write_text(text, encoding="utf-8")
    print(f"entries {len(rows)}, assigned {len(rows) - len(open_)}, complete {len(done)}, open {len(open_)}, errors {len(errors)}")
    for e in errors: print("ERROR", e)
    kinds = {}
    for r in rows:
        for m in r["missing"]: kinds[m] = kinds.get(m, 0) + 1
    for k, v in kinds.items(): print(f"incomplete: {k}: {v}")
    sys.exit(1 if errors or (a.strict and len(done) < len(rows)) else 0)


if __name__ == "__main__":
    main()
