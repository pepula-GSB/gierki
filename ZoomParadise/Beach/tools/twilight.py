"""Pack only this game's ROM and per-file TWiLight Menu++ settings."""
from pathlib import Path
from struct import unpack_from
import sys
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

NAME = "ZoomParadise.nds"
PROFILE = b"[GAMESETTINGS]\r\nDSI_MODE = 0\r\nBOOST_CPU = 0\r\nBOOST_VRAM = 0\r\nUSE_BOOTSTRAP = 1\r\n"


def read_rom(path, unit):
    data = path.read_bytes()
    if data[0x12] != unit or len(data) > (131072 << data[0x14]):
        raise ValueError(f"{path}: unexpected unit code or size")
    for off in ([32, 48, 448, 464] if unit else [32, 48]):
        start, _, _, size = unpack_from("<4I", data, off)
        if not (size and 0x200 <= start < start + size <= len(data)):
            raise ValueError(f"{path}: invalid segment at {off:#x}")
    fnt, names, fat, size = unpack_from("<4I", data, 0x40)
    music = (Path(__file__).resolve().parents[1] / "assets/music.bin").read_bytes()
    if size != 8 or b"\x09music.bin" not in data[fnt:fnt+names]:
        raise ValueError(f"{path}: expected one NitroFS file, music.bin")
    begin, end = unpack_from("<2I", data, fat)
    if data[begin:end] != music:
        raise ValueError(f"{path}: invalid NitroFS music payload")
    return data.ljust(131072 << data[0x14], b"\0")


def package(ds, dual, target):
    compat = read_rom(ds, 0)
    enhanced = read_rom(dual, 2)
    for off in (32, 48):
        start, _, _, size = unpack_from("<4I", compat, off)
        if compat[start:start+size] != enhanced[start:start+size]:
            raise ValueError("DS and dual builds must share ARM9 and ARM7 code")
    entries = {"roms/nds/" + NAME: compat,
               "_nds/TWiLightMenu/gamesettings/" + NAME + ".ini": PROFILE}
    with ZipFile(target, "w") as archive:
        for name, data in entries.items():
            archive.writestr(ZipInfo(name), data, compress_type=ZIP_DEFLATED)
    with ZipFile(target) as archive:
        if {n: archive.read(n) for n in archive.namelist()} != entries:
            raise ValueError("Archive verification failed")


if __name__ == "__main__":
    package(*map(Path, sys.argv[1:]))
