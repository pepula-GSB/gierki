# -*- coding: utf-8 -*-
# kładzie w schowku tekst grafu Blueprintu z tego folderu: py "…/sb4life_schowek.py" BP_Brama_graf.txt
import ctypes
import os
import sys
import unreal

t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), sys.argv[1]), encoding="utf-8").read().replace("\n", "\r\n")
u, k = ctypes.windll.user32, ctypes.windll.kernel32
k.GlobalAlloc.restype = k.GlobalLock.restype = ctypes.c_void_p
k.GlobalAlloc.argtypes = [ctypes.c_uint, ctypes.c_size_t]
k.GlobalLock.argtypes = k.GlobalUnlock.argtypes = [ctypes.c_void_p]
u.SetClipboardData.argtypes = [ctypes.c_uint, ctypes.c_void_p]
b = t.encode("utf-16-le") + b"\0\0"
h = k.GlobalAlloc(2, len(b))
p = k.GlobalLock(h)
ctypes.memmove(p, b, len(b))
k.GlobalUnlock(h)
if not u.OpenClipboard(None):
    raise RuntimeError("Schowek zajęty")
u.EmptyClipboard()
u.SetClipboardData(13, h)
u.CloseClipboard()
unreal.log("SB4Life: w schowku " + sys.argv[1])
