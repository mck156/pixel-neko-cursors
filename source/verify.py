# -*- coding: utf-8 -*-
"""Validate Pixel Neko cursor files: structure, sizes, hotspots and (optionally) Windows loading.

Usage:
    python source/verify.py [--theme pixel-neko|noir-neko] [--dir DIR]

Set PIXELNEKO_SKIP_WINLOAD=1 to skip the LoadCursorFromFileW check. On non-Windows
platforms the Windows loader check is skipped automatically; structural checks still run.
"""
import argparse
import ctypes
import os
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
THEMES_DIR = ROOT / "themes"
THEME_IDS = ["pixel-neko", "noir-neko", "cyber-neko", "vapor-neko"]
DEFAULT_THEME = "pixel-neko"
BASE = 16
SIZES = [32, 48, 64, 96, 128]
ANI_SIZES = [32, 48, 64, 96]

# Expected hotspot in 16-unit coordinates. (8, 8) is the true centre of the 16px grid;
# (8, 16) clamps to the bottom row and puts the Pin hotspot on its tip.
EXPECTED_CUR = {
    "neko_arrow.cur": (1, 1),
    "neko_help.cur": (1, 1),
    "neko_crosshair.cur": (8, 8),
    "neko_ibeam.cur": (8, 8),
    "neko_pen.cur": (1, 15),
    "neko_unavailable.cur": (8, 8),
    "neko_ns.cur": (8, 8),
    "neko_we.cur": (8, 8),
    "neko_nwse.cur": (8, 8),
    "neko_nesw.cur": (8, 8),
    "neko_move.cur": (8, 8),
    "neko_up.cur": (14, 1),
    "neko_hand.cur": (4, 1),
    "neko_pin.cur": (8, 16),
    "neko_person.cur": (8, 8),
}
EXPECTED_ANI = {
    "neko_working.ani": (1, 1),
    "neko_busy.ani": (8, 8),
}
EXPECTED_FILES = set(EXPECTED_CUR) | set(EXPECTED_ANI)

skip_winload = os.environ.get("PIXELNEKO_SKIP_WINLOAD") == "1"
user32 = None
if not skip_winload and sys.platform == "win32":
    from ctypes import wintypes
    user32 = ctypes.WinDLL("user32", use_last_error=True)
    user32.LoadCursorFromFileW.argtypes = [wintypes.LPCWSTR]
    user32.LoadCursorFromFileW.restype = wintypes.HANDLE
    user32.DestroyCursor.argtypes = [wintypes.HANDLE]
    user32.DestroyCursor.restype = wintypes.BOOL


def expected_hotspot(base, size):
    return tuple(max(0, min(size - 1, int(round(v * size / BASE)))) for v in base)


def parse_cur(b):
    reserved, typ, count = struct.unpack_from("<HHH", b, 0)
    assert (reserved, typ) == (0, 2), ("not a cursor", reserved, typ)
    out = []
    for i in range(count):
        w, h, cc, res, hx, hy, size, off = struct.unpack_from("<BBBBHHII", b, 6 + i * 16)
        w = w or 256
        h = h or 256
        assert off + size <= len(b), ("entry out of range", i)
        out.append((w, h, hx, hy, size, off))
    return out


def parse_ani(b):
    assert b[:4] == b"RIFF" and b[8:12] == b"ACON", "not a RIFF ACON file"
    pos = 12
    frames = []
    anih = None
    while pos + 8 <= len(b):
        cid = b[pos:pos+4]
        sz = struct.unpack_from("<I", b, pos+4)[0]
        body = pos + 8
        if cid == b"LIST":
            form = b[body:body+4]
            p2 = body + 4
            while p2 + 8 <= body + sz:
                cid2 = b[p2:p2+4]
                sz2 = struct.unpack_from("<I", b, p2+4)[0]
                if form == b"fram" and cid2 == b"icon":
                    frames.append(b[p2+8:p2+8+sz2])
                p2 += 8 + sz2 + (sz2 & 1)
        elif cid == b"anih":
            anih = struct.unpack_from("<9I", b, body)
        pos += 8 + sz + (sz & 1)
    return anih, frames


def winload(path):
    if user32 is None:
        return None
    h = user32.LoadCursorFromFileW(str(path))
    err = ctypes.get_last_error()
    if h:
        user32.DestroyCursor(h)
        return True, 0
    return False, err


def check_dir(curdir):
    ok = True
    actual_files = {p.name for p in curdir.glob("*") if p.is_file()}
    if actual_files != EXPECTED_FILES:
        ok = False
        print("BAD file set: missing", sorted(EXPECTED_FILES - actual_files),
              "unexpected", sorted(actual_files - EXPECTED_FILES))

    print("== CUR files ==")
    for name in sorted(EXPECTED_CUR):
        f = curdir / name
        if not f.is_file():
            ok = False
            print("BAD missing", name)
            continue
        b = f.read_bytes()
        entries = parse_cur(b)
        sizes = [e[0] for e in entries]
        got_hot = [(e[2], e[3]) for e in entries]
        exp_hot = [expected_hotspot(EXPECTED_CUR[name], e[0]) for e in entries]
        loaded = winload(f)
        load_ok = True if loaded is None else loaded[0]
        good = (
            load_ok
            and sizes == SIZES
            and all(e[0] == e[1] for e in entries)
            and got_hot == exp_hot
        )
        ok = ok and good
        detail = "" if good else f" sizes={sizes} hotspots={got_hot} expected={exp_hot}"
        load_txt = "skip" if loaded is None else loaded[0]
        print(("OK " if good else "BAD"), name, f"{len(b)} bytes", "winload", load_txt,
              "hotspot@32", got_hot[0] if got_hot else None, detail)

    print("== ANI files ==")
    for name in sorted(EXPECTED_ANI):
        f = curdir / name
        if not f.is_file():
            ok = False
            print("BAD missing", name)
            continue
        b = f.read_bytes()
        anih, frames = parse_ani(b)
        loaded = winload(f)
        load_ok = True if loaded is None else loaded[0]
        fsizes = [[e[0] for e in parse_cur(fr)] for fr in frames]
        fhot = [[(e[2], e[3]) for e in parse_cur(fr)] for fr in frames]
        exp_hot = [expected_hotspot(EXPECTED_ANI[name], s) for s in ANI_SIZES]
        good = (
            load_ok
            and anih is not None
            and anih[1] == len(frames)
            and anih[2] == len(frames)
            and len(frames) > 1
            and all(s == ANI_SIZES for s in fsizes)
            and all(h == exp_hot for h in fhot)
        )
        ok = ok and good
        detail = "" if good else f" framesizes={fsizes[:1]} hotspots={fhot[:1]} expected={exp_hot} anih={anih}"
        load_txt = "skip" if loaded is None else loaded[0]
        print(("OK " if good else "BAD"), name, f"{len(b)} bytes", "frames", len(frames),
              "winload", load_txt, "hotspot@32", fhot[0][0] if fhot else None, detail)
    return ok


def main(argv=None):
    parser = argparse.ArgumentParser(description="Validate Pixel Neko cursor files.")
    parser.add_argument("--theme", default=DEFAULT_THEME, choices=THEME_IDS,
                        help="theme id whose cursor set to validate (default: pixel-neko)")
    parser.add_argument("--dir", default=None,
                        help="cursor directory override (default: themes/<theme>/cursors)")
    args = parser.parse_args(argv)
    if args.dir is None:
        curdir = THEMES_DIR / args.theme / "cursors"
    else:
        curdir = Path(args.dir)
        if not curdir.is_absolute():
            curdir = Path.cwd() / curdir
    curdir = curdir.resolve()
    if not curdir.is_dir():
        print("BAD cursor directory not found:", curdir)
        return 2
    ok = check_dir(curdir)
    print("ALL OK" if ok else "FAILURES")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
