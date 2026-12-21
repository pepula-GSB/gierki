#!/usr/bin/env python3
"""Applies the Ancient Origins layer to a clean pokeemerald-expansion 1.18.0 checkout.

    python3 tools/apply.py /path/to/pokeemerald-expansion

The base is reset first (only files tracked by its own git, plus files this tool
created), so the script can be run again after every change. Undo: --revert.
"""
import argparse
import json
import pathlib
import re
import shutil
import struct
import subprocess
import sys
from PIL import Image

import maplib

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE_COMMIT = "d3a888226782d146d30bc1749064e7447d63657b"   # tag expansion/1.18.0
MANIFEST = ".ancient_origins_files"
MAPS = {"FernHollow": ("FERN_HOLLOW", "FERN HOLLOW", "T"), "RustBasin": ("RUST_BASIN", "RUST BASIN", "M")}
START = ("FERN_HOLLOW", 12, 17)
OVERRIDE_OK = {"front.png", "back.png", "icon.png", "overworld.png", "footprint.png", "normal.pal", "shiny.pal", "overworld_normal.pal", "overworld_shiny.pal"}


class Base:
    def __init__(self, path):
        self.p, self.created = path, []

    def edit(self, rel, *pairs):
        """Each (old, new) must match exactly once: a changed base fails loudly."""
        f = self.p / rel
        s = f.read_text(encoding="utf-8")
        for old, new in pairs:
            if s.count(old) != 1:
                sys.exit(f"{rel}: expected exactly one match, found {s.count(old)}:\n{old}")
            s = s.replace(old, new)
        f.write_text(s, encoding="utf-8")

    def before(self, rel, anchor, text):
        self.edit(rel, (anchor, text + anchor))

    def after(self, rel, anchor, text):
        self.edit(rel, (anchor, anchor + text))

    def append(self, rel, text):
        with open(self.p / rel, "a", encoding="utf-8") as f:
            f.write(text)

    def new(self, rel, data):
        f = self.p / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_bytes(data if isinstance(data, bytes) else data.encode("utf-8"))
        self.created.append(rel)

    def json(self, rel, fn):
        f = self.p / rel
        d = json.loads(f.read_text(encoding="utf-8"))
        fn(d)
        f.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def git(path, *a):
    return subprocess.run(["git", "-C", str(path), *a], check=True, capture_output=True, text=True).stdout.strip()


def reset(path):
    if git(path, "rev-parse", "HEAD") != BASE_COMMIT:
        sys.exit(f"The base must be at tag expansion/1.18.0 ({BASE_COMMIT}).")
    m = path / MANIFEST
    if m.exists():
        for rel in m.read_text().splitlines():
            (path / rel).unlink(missing_ok=True)
        m.unlink()
        git(path, "checkout", "--", ".")
    elif git(path, "status", "--porcelain", "--untracked-files=no"):
        sys.exit("The base has local changes that this tool did not make. Commit or remove them first.")


def read_pal(path):
    return [tuple(map(int, l.split())) for l in path.read_text().split("\n")[3:19]]


def fit_icon(src, base):
    """Icons share the six palettes of the base game: choose the closest and remap."""
    im = Image.open(src)
    pal = im.getpalette()[:48]
    cols = [tuple(pal[i:i + 3]) for i in range(0, 48, 3)]
    count = [0] * 16
    for v in im.tobytes():
        count[v] += 1
    best = None
    for n in range(6):
        target = read_pal(base / f"graphics/pokemon/icon_palettes/pal{n}.pal")
        remap, err = [0], 0
        for i in range(1, 16):
            dist = [sum((a - b) ** 2 for a, b in zip(cols[i], t)) for t in target[1:]]
            remap.append(1 + dist.index(min(dist)))
            err += min(dist) * count[i]
        if best is None or err < best[0]:
            best = (err, n, remap, target)
    _, n, remap, target = best
    out = Image.frombytes("P", im.size, bytes(remap[v] for v in im.tobytes()))
    out.putpalette([v for c in target for v in c])
    return n, out


def species(b):
    entries = json.loads((ROOT / "data/pokedex/regional.json").read_text())["entries"]
    order = [e["species"] for e in sorted(entries, key=lambda e: e["number"]) if e["species"]]
    mons = {f.stem: json.loads(f.read_text()) for f in sorted((ROOT / "data/species").glob("*.json"))}
    mons = dict(sorted(mons.items(), key=lambda kv: order.index(kv[1]["constant"])))
    moves = (b.p / "include/constants/moves.h").read_text()
    info, learn, gfx, pics, consts, dex = [], [], [], [], [], []
    for slug, m in mons.items():
        C, N = m["constant"], m["name"]
        assert len(N) <= 12 and len(m["dex"]) == 4 and all(len(l) <= 42 for l in m["dex"]), slug
        for mv in [x[1] for x in m["learnset"]] + m["teachable"]:
            if not re.search(rf"\bMOVE_{mv}\b", moves):
                sys.exit(f"{slug}: unknown move {mv}")
        src, dst = ROOT / "assets/species" / slug, f"graphics/pokemon/{slug}"
        for f in ("front.png", "back.png", "overworld.png", "footprint.png", "normal.pal", "shiny.pal"):
            b.new(f"{dst}/{f}", (src / f).read_bytes())
        pal, icon = fit_icon(src / "icon.png", b.p)
        b.new(f"{dst}/icon.png", b"")
        icon.save(b.p / dst / "icon.png", bits=4)
        b.new(f"sound/direct_sound_samples/cries/{slug}.wav", (src / "cry.wav").read_bytes())
        consts.append(C)
        s = m["stats"]
        ev = "".join(f"        .evYield_{k} = {v},\n" for k, v in m["evs"].items())
        evo = ", ".join("{EVO_%s, %s, SPECIES_%s}" % tuple(e) for e in m["evolutions"])
        types = ", ".join("TYPE_" + t for t in m["types"])
        dextext = "\n".join('            "%s%s"' % (l, "\\n" if i < 3 else "") for i, l in enumerate(m["dex"]))
        offs = {}
        for side in ("front", "back"):
            a = Image.open(src / f"{side}.png")
            rows = [y for y in range(64) if any(a.getpixel((x, y)) for x in range(64))]
            offs[side] = 63 - rows[-1]
        info.append(f"""    [SPECIES_{C}] =
    {{
        .baseHP        = {s['hp']},
        .baseAttack    = {s['attack']},
        .baseDefense   = {s['defense']},
        .baseSpeed     = {s['speed']},
        .baseSpAttack  = {s['sp_attack']},
        .baseSpDefense = {s['sp_defense']},
        .types = MON_TYPES({types}),
        .catchRate = {m['catch_rate']},
        .expYield = {m['exp_yield']},
{ev}        .genderRatio = {m['gender']},
        .eggCycles = {m['egg_cycles']},
        .friendship = {m['friendship']},
        .growthRate = GROWTH_{m['growth']},
        .eggGroups = MON_EGG_GROUPS({', '.join('EGG_GROUP_' + e for e in m['egg_groups'])}),
        .abilities = {{ {', '.join('ABILITY_' + a for a in m['abilities'])} }},
        .bodyColor = BODY_COLOR_{m['body_color']},
        .speciesName = _("{N}"),
        .cryId = CRY_{C},
        .natDexNum = NATIONAL_DEX_{C},
        .categoryName = _("{m['category']}"),
        .height = {m['height']},
        .weight = {m['weight']},
        .description = COMPOUND_STRING(
{dextext}),
        .pokemonScale = 356,
        .pokemonOffset = 17,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_{N},
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = {offs['front']},
        .frontAnimFrames = sAnims_SingleFramePlaceHolder,
        .backPic = gMonBackPic_{N},
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = {offs['back']},
        .palette = gMonPalette_{N},
        .shinyPalette = gMonShinyPalette_{N},
        .iconSprite = gMonIcon_{N},
        .iconPalIndex = {pal},
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 3, SHADOW_SIZE_{m['shadow']})
        FOOTPRINT({N})
        OVERWORLD(sPicTable_{N}, SIZE_32x32, SHADOW_SIZE_M, TRACKS_FOOT, sAnimTable_Following,
            gOverworldPalette_{N}, gShinyOverworldPalette_{N})
        .levelUpLearnset = s{N}LevelUpLearnset,
        .teachableLearnset = s{N}TeachableLearnset,
""" + (f"        .evolutions = EVOLUTION({evo}),\n" if evo else "") + "    },\n")
        learn.append(f"static const struct LevelUpMove s{N}LevelUpLearnset[] = {{\n"
                     + "".join(f"    LEVEL_UP_MOVE({lv:2d}, MOVE_{mv}),\n" for lv, mv in m["learnset"]) + "    LEVEL_UP_END\n};\n")
        gfx.append(f"""    const u32 gMonFrontPic_{N}[] = INCGFX_U32("{dst}/front.png", ".4bpp.smol");
    const u16 gMonPalette_{N}[] = INCGFX_U16("{dst}/normal.pal", ".gbapal");
    const u32 gMonBackPic_{N}[] = INCGFX_U32("{dst}/back.png", ".4bpp.smol");
    const u16 gMonShinyPalette_{N}[] = INCGFX_U16("{dst}/shiny.pal", ".gbapal");
    const u8 gMonIcon_{N}[] = INCGFX_U8("{dst}/icon.png", ".4bpp.rlfast");
    const u8 gMonFootprint_{N}[] = INCGFX_U8("{dst}/footprint.png", ".1bpp");
    const u32 gObjectEventPic_{N}[] = INCGFX_COMP("{dst}/overworld.png", ".4bpp", "-mwidth 4 -mheight 4");
    const u16 gOverworldPalette_{N}[] = INCGFX_U16("{dst}/normal.pal", ".gbapal");
    const u16 gShinyOverworldPalette_{N}[] = INCGFX_U16("{dst}/shiny.pal", ".gbapal");
""")
        pics.append(f"static const struct SpriteFrameImage sPicTable_{N}[] = {{\n    overworld_ascending_frames(gObjectEventPic_{N}, 4, 4),\n}};\n")

    first = json.loads((ROOT / "data/species" / f"{list(mons)[0]}.json").read_text())["constant"]
    b.edit("include/constants/species.h", ("    SPECIES_CUSTOM_END,\n",
           "".join(f"    SPECIES_{c}{' = SPECIES_CUSTOM_START + 1' if c == first else ''},\n" for c in consts) + "    SPECIES_CUSTOM_END,\n"))
    b.edit("include/constants/pokedex.h",
           ("    NATIONAL_DEX_PECHARUNT,\n};", "    NATIONAL_DEX_PECHARUNT,\n" + "".join(f"    NATIONAL_DEX_{c},\n" for c in consts) + "};"),
           ("    #define NATIONAL_DEX_COUNT  NATIONAL_DEX_PECHARUNT", f"    #define NATIONAL_DEX_COUNT  NATIONAL_DEX_{consts[-1]}"))
    # the regional Pokédex becomes the Ancient Pokédex
    f = b.p / "include/constants/pokedex.h"
    s = f.read_text(encoding="utf-8")
    s, n = re.subn(r"#define FOREACH_SPECIES_IN_KANTO_DEX_ORDER\(F\) \\\n(?:.*\\\n)*.*\n",
                   lambda _: "#define FOREACH_SPECIES_IN_KANTO_DEX_ORDER(F) \\\n" + " \\\n".join(f"    F({c})" for c in order) + "\n", s)
    assert n == 1
    f.write_text(s, encoding="utf-8")
    s = (b.p / "src/data/pokemon/pokedex_orders.h").read_text(encoding="utf-8")
    parts = s.split("\n};")
    assert len(parts) == 4, "pokedex_orders.h layout changed"
    # sorted views: append to each table (alphabetical, weight, height)
    add = "".join(f"\n    NATIONAL_DEX_{c}," for c in consts)
    (b.p / "src/data/pokemon/pokedex_orders.h").write_text("\n};".join(p + (add if i < 3 else "") for i, p in enumerate(parts)), encoding="utf-8")

    b.new("src/data/pokemon/species_info/ancient_families.h", "\n".join(info))
    b.new("src/data/pokemon/level_up_learnsets/ancient.h", "\n".join(learn))
    b.after("src/data/pokemon/species_info.h", '    #include "species_info/gen_9_families.h"\n', '    #include "species_info/ancient_families.h"\n')
    b.before("src/pokemon.c", '#include "data/pokemon/teachable_learnsets.h"', '#include "data/pokemon/level_up_learnsets/ancient.h"\n')
    b.append("src/data/graphics/pokemon.h", "\n" + "\n".join(gfx))
    b.before("src/data/object_events/object_event_pic_tables_followers.h", "#endif //OW_POKEMON_OBJECT_EVENTS", "\n".join(pics) + "\n")
    b.json("src/data/pokemon/all_learnables.json", lambda d: d.update(
        {m["constant"]: sorted({"MOVE_" + x for x in m["teachable"]} | {"MOVE_" + x[1] for x in m["learnset"]}) for m in mons.values()}))

    end = "#endif //P_FAMILY_PECHARUNT\n"
    b.after("include/constants/cries.h", end, "".join(f"    CRY_{c},\n" for c in consts))
    names = [m["name"] for m in mons.values()]
    for macro in ("cry", "cry_reverse"):
        a = f"\t{macro} Cry_Pecharunt\n.endif @ P_FAMILY_PECHARUNT\n"
        b.after("sound/cry_tables.inc", a, "".join(f"\t{macro} Cry_{n}\n" for n in names))
    b.before("sound/direct_sound_data.inc", ".endif @ P_CRIES_ENABLED", "".join(
        f"\t.align 2\nCry_{n}::\n.if TESTING == FALSE\n\t.incbin \"sound/direct_sound_samples/cries/{sl}.bin\"\n.endif\n" for sl, n in zip(mons, names)))
    return [m["constant"] for m in mons.values()]


def tileset(b):
    src, dst = ROOT / "assets/tileset", "data/tilesets/secondary/ancient_wilds"
    for f in ("tiles.png", "metatiles.bin"):
        b.new(f"{dst}/{f}", (src / f).read_bytes())
    for i in range(16):
        b.new(f"{dst}/palettes/{i:02d}.pal", (src / f"palettes/{i:02d}.pal").read_bytes())
    table = json.loads((src / "metatiles.json").read_text())
    # behaviour numbers come from the base enum, so they stay right if it changes
    enum = re.search(r"enum\s*\{(.*?)\}", (b.p / "include/constants/metatile_behaviors.h").read_text(), re.S).group(1)
    names = re.findall(r"^\s*(MB_\w+)\s*,", enum, re.M)
    assert "=" not in re.sub(r"//.*", "", enum.split("NUM_METATILE")[0]), "behaviour enum has explicit values"
    b.new(f"{dst}/metatile_attributes.bin", b"".join(struct.pack("<I", names.index(v["behavior"]) | 1 << 29) for v in table.values()))
    pals = "\n".join(f'    INCGFX_U16("{dst}/palettes/{i:02d}.pal", ".gbapal"),' for i in range(16))
    b.append("src/data/tilesets/graphics.h", f'\nconst u32 gTilesetTiles_AncientWilds[] = INCGFX_U32("{dst}/tiles.png", ".4bpp.fastSmol");\n'
             f"const u16 ALIGNED(4) gTilesetPalettes_AncientWilds[][16] =\n{{\n{pals}\n}};\n")
    b.append("src/data/tilesets/metatiles.h", f'\nconst u16 ALIGNED(4) gMetatiles_AncientWilds[] = INCBIN_U16("{dst}/metatiles.bin");\n'
             f'const u16 ALIGNED(4) gMetatileAttributes_AncientWilds[] = INCBIN_U16("{dst}/metatile_attributes.bin");\n')
    b.append("src/data/tilesets/headers.h", """
const struct Tileset gTileset_AncientWilds =
{
    .isCompressed = TRUE,
    .isSecondary = TRUE,
    .tiles = gTilesetTiles_AncientWilds,
    .palettes = gTilesetPalettes_AncientWilds,
    .metatiles = gMetatiles_AncientWilds,
    .metatileAttributes = gMetatileAttributes_AncientWilds,
    .callback = NULL,
};
""")
    return table


def maps(b, table):
    enc = json.loads((ROOT / "data/encounters.json").read_text())
    layouts, headers = [], []
    for name, (const, title, border) in MAPS.items():
        rows = maplib.load(ROOT / "maps" / name / "layout.txt")
        # collision is bits 10-11, elevation bits 12-15 (3 = normal ground)
        cell = lambda n: table[n]["id"] | (1 << 10 if table[n]["solid"] else 3 << 12)
        b.new(f"data/layouts/{name}/map.bin", b"".join(struct.pack("<H", cell(n)) for n in maplib.names(rows)))
        b.new(f"data/layouts/{name}/border.bin", b"".join(struct.pack("<H", cell(n)) for n in maplib.names([border * 2] * 2)))
        layouts.append({"id": f"LAYOUT_{const}", "name": f"{name}_Layout", "width": len(rows[0]), "height": len(rows),
                        "border_width": 2, "border_height": 2, "primary_tileset": "gTileset_General_Frlg",
                        "secondary_tileset": "gTileset_AncientWilds", "border_filepath": f"data/layouts/{name}/border.bin",
                        "blockdata_filepath": f"data/layouts/{name}/map.bin", "layout_version": "frlg"})
        b.new(f"data/maps/{name}/map.json", (ROOT / "maps" / name / "map.json").read_bytes())
        b.new(f"data/maps/{name}/scripts.inc", (ROOT / "maps" / name / "scripts.inc").read_bytes())
        b.append("data/event_scripts.s", f'\n\t.include "data/maps/{name}/scripts.inc"\n')
        e = enc[name]
        assert len(e["slots"]) == 12, name
        headers.append({"map": f"MAP_{const}", "base_label": f"s{name}_FireRed", "land_mons": {"encounter_rate": e["rate"], "mons": [
            {"min_level": lo, "max_level": hi, "species": f"SPECIES_{s}"} for s, lo, hi in e["slots"]]}})
    b.json("data/layouts/layouts.json", lambda d: d["layouts"].extend(layouts))

    def groups(d):
        d["group_order"].append("gMapGroup_Ancient")
        d["gMapGroup_Ancient"] = list(MAPS)
    b.json("data/maps/map_groups.json", groups)
    b.json("src/data/wild_encounters.json", lambda d: d["wild_encounter_groups"][0]["encounters"].extend(headers))

    def sections(d):
        i = [s["id"] for s in d["map_sections"]].index("MAPSEC_SPECIAL_AREA")
        d["map_sections"][i:i] = [{"id": f"MAPSEC_{c}", "name": t, "x": 4 + k, "y": 11, "width": 1, "height": 1}
                                  for k, (c, t, _) in enumerate(MAPS.values())]
    b.json("src/data/region_map/region_map_sections.json", sections)
    c, x, y = START
    b.json("src/data/heal_locations.json", lambda d: d["heal_locations"].append(
        {"id": f"HEAL_LOCATION_{c}", "map": f"MAP_{c}", "x": x, "y": y, "respawn_map": f"MAP_{c}", "respawn_x": x, "respawn_y": y,
         "respawn_npc": "LOCALID_FERN_HOLLOW_ELDER"}))
    b.edit("src/new_game.c", ("SetWarpDestination(MAP_GROUP(MAP_PALLET_TOWN_PLAYERS_HOUSE_2F), MAP_NUM(MAP_PALLET_TOWN_PLAYERS_HOUSE_2F), WARP_ID_NONE, 6, 6);",
                              f"SetWarpDestination(MAP_GROUP(MAP_{c}), MAP_NUM(MAP_{c}), WARP_ID_NONE, {x}, {y});"))
    b.edit("include/constants/vars_frlg.h", ("#define VAR_GIFT_UNUSED_7          0x40BC", "#define VAR_GIFT_UNUSED_7          0x40BC\n#define VAR_ANCIENT_STORY          VAR_GIFT_UNUSED_7"))


def overrides(b):
    """Artwork the project owner supplies for species that already exist in the base."""
    d = ROOT / "assets/overrides"
    for f in sorted(d.glob("*/*")) if d.exists() else []:
        target = f"graphics/pokemon/{f.parent.name}/{f.name}"
        if f.name in OVERRIDE_OK and (b.p / target).exists():
            shutil.copyfile(f, b.p / target)
            print("override:", target)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("base", type=pathlib.Path)
    ap.add_argument("--revert", action="store_true", help="remove the layer from the base")
    a = ap.parse_args()
    path = a.base.resolve()
    reset(path)
    if a.revert:
        return print("Base restored.")
    b = Base(path)
    try:
        added = species(b)
        maps(b, tileset(b))
        overrides(b)
        b.edit("Makefile", ("    TITLE           := POKEMON FIRE\n", "    TITLE           := ANCIENT ORIG\n"))
    finally:
        (path / MANIFEST).write_text("\n".join(b.created) + "\n")
    print(f"Applied: species {', '.join(added)}; maps {', '.join(MAPS)}")


if __name__ == "__main__":
    main()
