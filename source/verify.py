
# -*- coding: utf-8 -*-
import ctypes, struct, sys
from ctypes import wintypes
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CURDIR = ROOT / "cursors"
SIZES = [32, 48, 64, 96, 128]
ANI_SIZES = [32, 48, 64, 96]

user32 = ctypes.WinDLL("user32", use_last_error=True)
user32.LoadCursorFromFileW.argtypes = [wintypes.LPCWSTR]
user32.LoadCursorFromFileW.restype = wintypes.HANDLE
user32.DestroyCursor.argtypes = [wintypes.HANDLE]
user32.DestroyCursor.restype = wintypes.BOOL

def parse_cur(b):
    reserved, typ, count = struct.unpack_from("<HHH", b, 0)
    assert (reserved, typ) == (0, 2), ("not a cursor", reserved, typ)
    out = []
    for i in range(count):
        w, h, cc, res, hx, hy, size, off = struct.unpack_from("<BBBBHHII", b, 6 + i * 16)
        w = w or 256; h = h or 256
        out.append((w, h, hx, hy, size, off))
        assert off + size <= len(b)
    return out

def parse_ani(b):
    assert b[:4] == b"RIFF" and b[8:12] == b"ACON"
    pos = 12
    frames = []
    anih = None
    while pos + 8 <= len(b):
        cid = b[pos:pos+4]; sz = struct.unpack_from("<I", b, pos+4)[0]
        body = pos + 8
        if cid == b"LIST":
            form = b[body:body+4]
            p2 = body + 4
            while p2 + 8 <= body + sz:
                cid2 = b[p2:p2+4]; sz2 = struct.unpack_from("<I", b, p2+4)[0]
                if cid2 == b"icon":
                    frames.append(b[p2+8:p2+8+sz2])
                p2 += 8 + sz2 + (sz2 & 1)
        elif cid == b"anih":
            anih = struct.unpack_from("<9I", b, body)
        pos += 8 + sz + (sz & 1)
    return anih, frames

ok = True
print("== CUR files ==")
for f in sorted(CURDIR.glob("*.cur")):
    b = f.read_bytes()
    entries = parse_cur(b)
    sizes = [e[0] for e in entries]
    h = user32.LoadCursorFromFileW(str(f))
    err = ctypes.get_last_error()
    loaded = bool(h)
    if h:
        user32.DestroyCursor(h)
    good = loaded and sizes == SIZES and all(e[1] == e[0] for e in entries)
    ok = ok and good
    print(("OK " if good else "BAD"), f.name, f"{len(b)} bytes", "sizes", sizes,
          "hotspots", [(e[2], e[3]) for e in entries][-1], "winload", loaded, "err", err if not loaded else 0)

print("== ANI files ==")
for f in sorted(CURDIR.glob("*.ani")):
    b = f.read_bytes()
    anih, frames = parse_ani(b)
    h = user32.LoadCursorFromFileW(str(f))
    err = ctypes.get_last_error()
    loaded = bool(h)
    if h:
        user32.DestroyCursor(h)
    # each frame must itself be a valid multi-size CUR
    fsizes = [ [e[0] for e in parse_cur(fr)] for fr in frames ]
    good = loaded and anih[1] == len(frames) and len(frames) > 1 and all(s == ANI_SIZES for s in fsizes)
    ok = ok and good
    print(("OK " if good else "BAD"), f.name, f"{len(b)} bytes", "anih", anih, "frames", len(frames),
          "frame sizes", fsizes[0], "winload", loaded, "err", err if not loaded else 0)

print("ALL OK" if ok else "FAILURES")
sys.exit(0 if ok else 1)
