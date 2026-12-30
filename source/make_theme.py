
# -*- coding: utf-8 -*-
"""Pixel Neko cursor theme generator (Windows .cur / .ani)."""
import argparse
import colorsys
import json
import math
import struct
from pathlib import Path
from PIL import Image, ImageDraw

BASE = 16
SIZES = [32, 48, 64, 96, 128]
ANI_SIZES = [32, 48, 64, 96]  # Windows ANI frame accepts at most 4 cursor entries
ROOT = Path(__file__).resolve().parent.parent
THEME_ID = "pixel-neko"
CUR_DIR = ROOT / "themes" / THEME_ID / "cursors"

COL = {
    "K": (43, 34, 48, 255),      # outline plum
    "W": (255, 250, 252, 255),   # cream white
    "P": (255, 126, 182, 255),   # pink
    "p": (255, 194, 221, 255),   # light pink
    "R": (255, 79, 123, 255),    # coral red
    "Y": (255, 216, 102, 255),   # yellow
    "B": (122, 215, 240, 255),   # cyan
    "G": (176, 168, 196, 255),   # grey lavender
    "1": (255, 170, 205, 255),
    "2": (255, 205, 224, 255),
    "3": (255, 226, 238, 255),
    "4": (255, 240, 247, 255),
}
DEFAULT_ACCENT = "#FF7EB6"
PRESETS = {
    "pink": "#FF7EB6",
    "sky": "#58C4DD",
    "mint": "#5BD6A0",
    "lemon": "#FFC94D",
    "lavender": "#B18CFF",
}
DEFAULT_COL = {k: v for k, v in COL.items()}
TRAIL = ["Y", "P", "P", "p", "1", "2", "3", "4"]


def _parse_hex(value):
    s = str(value).strip().lstrip("#")
    if len(s) == 3:
        s = "".join(ch * 2 for ch in s)
    if len(s) != 6 or any(ch not in "0123456789abcdefABCDEF" for ch in s):
        raise ValueError("accent must be a hex color like #58C4DD")
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))


def _mix(c1, c2, t):
    return tuple(int(round(a + (b - a) * t)) for a, b in zip(c1, c2))


def _deepen(rgb, factor=0.72):
    h, l, s = colorsys.rgb_to_hls(*(v / 255.0 for v in rgb))
    rgb2 = colorsys.hls_to_rgb(h, max(0.0, l * factor), min(1.0, s * 1.08))
    return tuple(int(round(v * 255)) for v in rgb2)


def configure_palette(accent=None):
    """Reset COL to the original pink theme, or derive a palette from an accent color."""
    COL.clear()
    COL.update(DEFAULT_COL)
    if accent is None:
        return DEFAULT_ACCENT
    name = str(accent).strip().lower()
    if name in PRESETS:
        accent = PRESETS[name]
    rgb = _parse_hex(accent)
    if rgb == DEFAULT_COL["P"][:3]:
        return DEFAULT_ACCENT
    white = (255, 250, 252)
    p = _mix(rgb, white, 0.5)
    r = _deepen(rgb)
    tints = [_mix(rgb, white, t) for t in (0.34, 0.61, 0.78, 0.88)]
    COL["P"] = (*rgb, 255)
    COL["p"] = (*p, 255)
    COL["R"] = (*r, 255)
    for i, tint in enumerate(tints, 1):
        COL[str(i)] = (*tint, 255)
    return "#%02X%02X%02X" % rgb


def blank():
    return Image.new("RGBA", (BASE, BASE), (0, 0, 0, 0))


def add_outline(img, color=None):
    color = color or COL["K"]
    w, h = img.size
    src = img.load()
    out = img.copy()
    dst = out.load()
    for y in range(h):
        for x in range(w):
            if src[x, y][3] != 0:
                continue
            hit = False
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    if dx == 0 and dy == 0:
                        continue
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < w and 0 <= ny < h and src[nx, ny][3] != 0:
                        hit = True
                        break
                if hit:
                    break
            if hit:
                dst[x, y] = color
    return out


def paint_rows(img, rows, ox=0, oy=0):
    for y, row in enumerate(rows):
        assert ox + len(row) <= 16, (len(row), row)
        for x, ch in enumerate(row):
            if ch not in ". ":
                img.putpixel((ox + x, oy + y), COL[ch])


def polygon_fill(points, color="P", highlight=None, hl_color="p"):
    mask = Image.new("L", (BASE, BASE), 0)
    ImageDraw.Draw(mask).polygon(points, fill=255)
    mp = mask.load()
    img = blank()
    for y in range(BASE):
        for x in range(BASE):
            if mp[x, y]:
                if highlight and x > 0 and not mp[x - 1, y] and highlight == "left":
                    img.putpixel((x, y), COL[hl_color])
                elif highlight and y > 0 and not mp[x, y - 1] and highlight == "top":
                    img.putpixel((x, y), COL[hl_color])
                else:
                    img.putpixel((x, y), COL[color])
    return img


ARROW_PTS = [(1, 1), (1, 13.2), (3.6, 10.6), (6.2, 14.5), (8.2, 13.6), (5.6, 8.9), (9.8, 8.9)]
SMALL_ARROW_PTS = [(1, 1), (1, 9.8), (2.9, 8.1), (4.6, 11.8), (6.0, 11.1), (4.1, 7.3), (6.8, 7.3)]
HELP_QMARK = [
    ".YYY.",
    "YY.YY",
    "...YY",
    "..YY.",
    ".YY..",
    ".YY..",
    ".....",
    ".YY..",
]
RING4_SMALL = [(11, 7), (13, 11), (11, 13), (8, 11)]
RING8_BIG = [(7, 1), (12, 3), (13, 7), (12, 11), (7, 13), (2, 11), (1, 7), (2, 3)]
HEART = [
    ".PP.PP.",
    "PPPPPPP",
    "PPPPPPP",
    ".PPPPP.",
    "..PPP..",
    "...P...",
]
HAND_ROWS = [
    "................",
    "....WW..........",
    "....WW..........",
    "....WW..........",
    "....WW..........",
    "....WW..WW......",
    "....WW..WW......",
    "....WW..WW.WW...",
    "....WW..WW.WW...",
    ".W..WWWWWWWWWW..",
    ".WW.WWWWWWWWWW..",
    ".WWWWWWWWWWWW...",
    "..WWWWWWWWWWW...",
    "...WWWWWWWWW....",
    "...PPPPPPPPP....",
    "...PPPPPPPPP....",
]
PERSON_ROWS = [
    "................",
    "...PP......PP...",
    "...PPP....PPP...",
    "..PPpP....PpPP..",
    "..PPPP....PPPP..",
    "..PPPPPPPPPPPP..",
    ".PPWWWWWWWWWWPP.",
    ".PWWWWWWWWWWWWP.",
    ".PWWKWWWWWWKWWP.",
    ".PWWWWWWWWWWWWP.",
    ".PWWWWWPPWWWWWP.",
    ".PWWWWWWWWWWWWP.",
    "..PWWWWWWWWWWP..",
    "...PPPWWWWPPP...",
    "..PPPPPPPPPPPP..",
    "................",
]


def make_arrow(flip=False):
    img = polygon_fill(ARROW_PTS, "P", highlight="left")
    img = add_outline(img)
    if flip:
        img = img.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    return img


def make_help():
    img = polygon_fill(SMALL_ARROW_PTS, "P", highlight="left")
    paint_rows(img, HELP_QMARK, ox=10, oy=6)
    return add_outline(img)


def make_working():
    frames = []
    trail4 = ["Y", "P", "p", "4"]
    for k in range(8):
        img = polygon_fill(SMALL_ARROW_PTS, "P", highlight="left")
        for i, (x, y) in enumerate(RING4_SMALL):
            d = (i - k) % 4
            c = COL[trail4[d]]
            for dx in (0, 1):
                for dy in (0, 1):
                    img.putpixel((x + dx, y + dy), c)
        frames.append(add_outline(img))
    return frames


def make_busy():
    frames = []
    for k in range(8):
        img = blank()
        for i, (x, y) in enumerate(RING8_BIG):
            d = (i - k) % 8
            c = COL[TRAIL[d]]
            for dx in (0, 1):
                for dy in (0, 1):
                    img.putpixel((x + dx, y + dy), c)
        paint_rows(img, HEART, ox=4, oy=5)
        # heart highlight
        for (x, y) in [(5, 5), (6, 5), (4, 6), (5, 6)]:
            img.putpixel((x, y), COL["p"])
        frames.append(add_outline(img))
    return frames


def make_crosshair():
    img = blank()
    for y in range(1, 15):
        for x in range(1, 15):
            if (7 <= x <= 8 and 2 <= y <= 13) or (7 <= y <= 8 and 2 <= x <= 13):
                img.putpixel((x, y), COL["P"] if (7 <= x <= 8 and 7 <= y <= 8) else COL["W"])
    return add_outline(img)


def make_ibeam():
    img = blank()
    for y in range(1, 15):
        for x in range(1, 15):
            if (7 <= x <= 8 and 1 <= y <= 14) or (4 <= x <= 11 and (1 <= y <= 2 or 13 <= y <= 14)):
                img.putpixel((x, y), COL["P"] if (7 <= x <= 8 and 7 <= y <= 8) else COL["W"])
    return add_outline(img)


def make_pen():
    img = blank()
    d = ImageDraw.Draw(img)
    d.line([(2, 14), (13, 3)], fill=COL["Y"], width=3)
    d.line([(12, 2), (14, 0)], fill=COL["P"], width=3)
    d.line([(2, 14), (4, 12)], fill=COL["W"], width=3)
    d.line([(1, 15), (2, 14)], fill=COL["K"], width=2)
    # small pink band near the eraser
    d.line([(10, 5), (11, 4)], fill=COL["p"], width=3)
    return add_outline(img)


def make_no():
    img = blank()
    cx = cy = 7.5
    for y in range(BASE):
        for x in range(BASE):
            r = math.hypot(x - cx, y - cy)
            if 4.3 <= r <= 6.2:
                img.putpixel((x, y), COL["R"])
            elif r <= 5.4 and abs(x - y) <= 0.9:
                img.putpixel((x, y), COL["R"])
    return add_outline(img)


def make_ns():
    img = blank()
    for y in range(1, 15):
        for x in range(BASE):
            fill = False
            head = False
            if 1 <= y <= 4 and abs(x - 7.5) <= (y - 0.5):
                fill = head = True
            elif 11 <= y <= 14 and abs(x - 7.5) <= (14.5 - y):
                fill = head = True
            elif 5 <= y <= 10 and 6 <= x <= 9:
                fill = True
            if fill:
                img.putpixel((x, y), COL["P"] if head else COL["W"])
    return add_outline(img)


def make_nwse():
    img = blank()
    for y in range(1, 15):
        for x in range(1, 15):
            head = False
            fill = False
            if x + y <= 8 and x <= 6 and y <= 6:
                fill = head = True
            elif x + y >= 21 and x >= 9 and y >= 9:
                fill = head = True
            elif 4 <= x <= 11 and 4 <= y <= 11 and abs(x - y) <= 1:
                fill = True
            if fill:
                img.putpixel((x, y), COL["P"] if head else COL["W"])
    return add_outline(img)


def make_move():
    img = blank()
    for y in range(1, 15):
        for x in range(1, 15):
            head = False
            fill = False
            # north head (tip up) and south head (tip down)
            if y == 1 and 7 <= x <= 8:
                fill = head = True
            elif y == 2 and 6 <= x <= 9:
                fill = head = True
            elif y == 3 and 5 <= x <= 10:
                fill = head = True
            elif y == 12 and 5 <= x <= 10:
                fill = head = True
            elif y == 13 and 6 <= x <= 9:
                fill = head = True
            elif y == 14 and 7 <= x <= 8:
                fill = head = True
            # west head (tip left) and east head (tip right)
            if x == 1 and 7 <= y <= 8:
                fill = head = True
            elif x == 2 and 6 <= y <= 9:
                fill = head = True
            elif x == 3 and 5 <= y <= 10:
                fill = head = True
            elif x == 12 and 5 <= y <= 10:
                fill = head = True
            elif x == 13 and 6 <= y <= 9:
                fill = head = True
            elif x == 14 and 7 <= y <= 8:
                fill = head = True
            # shafts
            if 4 <= y <= 11 and 7 <= x <= 8:
                fill = True
            if 4 <= x <= 11 and 7 <= y <= 8:
                fill = True
            if fill:
                img.putpixel((x, y), COL["P"] if head else COL["W"])
    return add_outline(img)


def make_hand():
    img = blank()
    paint_rows(img, HAND_ROWS)
    return add_outline(img)


def make_pin():
    img = blank()
    for y in range(BASE):
        for x in range(BASE):
            inside = math.hypot(x - 7.5, y - 5.5) <= 4.7
            tail = (8 <= y <= 14) and abs(x - 7.5) <= 0.5 * (15 - y)
            if inside or tail:
                c = COL["W"] if math.hypot(x - 7.5, y - 5.5) <= 2.1 else COL["P"]
                img.putpixel((x, y), c)
    return add_outline(img)


def make_person():
    img = blank()
    paint_rows(img, PERSON_ROWS)
    return add_outline(img)


def make_unavailable():
    return make_no()


def make_nesw():
    return make_nwse().transpose(Image.Transpose.FLIP_LEFT_RIGHT)


def make_we():
    return make_ns().transpose(Image.Transpose.ROTATE_90)


def get_static():
    """Static cursor frames built from the current palette (rebuilt on every call)."""
    return {
        "neko_arrow.cur": (make_arrow(), (1, 1)),
        "neko_help.cur": (make_help(), (1, 1)),
        "neko_crosshair.cur": (make_crosshair(), (8, 8)),
        "neko_ibeam.cur": (make_ibeam(), (8, 8)),
        "neko_pen.cur": (make_pen(), (1, 15)),
        "neko_unavailable.cur": (make_unavailable(), (8, 8)),
        "neko_ns.cur": (make_ns(), (8, 8)),
        "neko_we.cur": (make_we(), (8, 8)),
        "neko_nwse.cur": (make_nwse(), (8, 8)),
        "neko_nesw.cur": (make_nesw(), (8, 8)),
        "neko_move.cur": (make_move(), (8, 8)),
        "neko_up.cur": (make_arrow(flip=True), (14, 1)),
        "neko_hand.cur": (make_hand(), (4, 1)),
        "neko_pin.cur": (make_pin(), (8, 16)),
        "neko_person.cur": (make_person(), (8, 8)),
    }


# ---------------------------------------------------------------- file writers

def bmp_entry(img):
    w, h = img.size
    rgba = img.convert("RGBA")
    px = rgba.load()
    xor = bytearray()
    for y in range(h - 1, -1, -1):
        for x in range(w):
            r, g, b, a = px[x, y]
            xor += bytes((b, g, r, a))
    row_bytes = ((w + 31) // 32) * 4
    andm = bytearray()
    for y in range(h - 1, -1, -1):
        row = bytearray(row_bytes)
        for x in range(w):
            if px[x, y][3] < 128:
                row[x // 8] |= 1 << (7 - (x % 8))
        andm += row
    header = struct.pack("<IiiHHIIiiII", 40, w, h * 2, 1, 32, 0, len(xor) + len(andm), 0, 0, 0, 0)
    return header + bytes(xor) + bytes(andm)


def scaled_frames(frame16, sizes=None):
    """returns list of (size, image)"""
    return [(s, frame16.resize((s, s), Image.Resampling.NEAREST)) for s in (sizes or SIZES)]


def build_cur(frame16, hotspot, sizes=None):
    entries = []
    blobs = []
    for s, im in scaled_frames(frame16, sizes):
        hx = int(round(hotspot[0] * s / BASE))
        hy = int(round(hotspot[1] * s / BASE))
        hx = max(0, min(s - 1, hx))
        hy = max(0, min(s - 1, hy))
        data = bmp_entry(im)
        entries.append((s, hx, hy, data))
        blobs.append(data)
    header = struct.pack("<HHH", 0, 2, len(entries))
    offset = 6 + 16 * len(entries)
    out = bytearray(header)
    for (s, hx, hy, data) in entries:
        dim = 0 if s >= 256 else s
        out += struct.pack("<BBBBHHII", dim, dim, 0, 0, hx, hy, len(data), offset)
        offset += len(data)
    for data in blobs:
        out += data
    return bytes(out)


def build_ani(name, frame_curs, jif=5):
    n = len(frame_curs)
    anih = struct.pack("<9I", 36, n, n, 0, 0, 32, 1, jif, 1)
    info_data = name.encode("ascii", "replace") + b"\x00"
    info = b"INAM" + struct.pack("<I", len(info_data)) + info_data
    if len(info_data) & 1:
        info += b"\x00"
    info_list = b"LIST" + struct.pack("<I", 4 + len(info)) + b"INFO" + info
    frames = bytearray()
    for c in frame_curs:
        frames += b"icon" + struct.pack("<I", len(c)) + c
        if len(c) & 1:
            frames += b"\x00"
    fram_list = b"LIST" + struct.pack("<I", 4 + len(frames)) + b"fram" + bytes(frames)
    body = b"ACON" + b"anih" + struct.pack("<I", len(anih)) + anih + info_list + fram_list
    return b"RIFF" + struct.pack("<I", len(body)) + body


def read_display_name(theme_id):
    meta_path = ROOT / "themes" / theme_id / "theme.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    return meta["displayName"]


def standard_animations(working_maker, busy_maker):
    """Animation metadata shared by every theme (both are 8-frame cursors)."""
    return [
        {"file": "neko_working.ani", "label": "Working", "hotspot": (1, 1), "jif": 5,
         "frames": working_maker()},
        {"file": "neko_busy.ani", "label": "Busy", "hotspot": (8, 8), "jif": 4,
         "frames": busy_maker()},
    ]


def write_cursor_theme(theme_id, static, animations, out_dir):
    """Write every static .cur and animated .ani for a theme into out_dir."""
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    for name, (img, hotspot) in static.items():
        (out_dir / name).write_bytes(build_cur(img, hotspot))
    display_name = read_display_name(theme_id)
    for anim in animations:
        cursors = [build_cur(frame, anim["hotspot"], ANI_SIZES) for frame in anim["frames"]]
        (out_dir / anim["file"]).write_bytes(
            build_ani(display_name + " " + anim["label"], cursors, jif=anim["jif"]))
    print(f"wrote {len(static) + len(animations)} files to {out_dir}")


def get_animations():
    return standard_animations(make_working, make_busy)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Generate the Pixel Neko cursor files.")
    parser.add_argument("--accent", metavar="HEX|NAME",
                        help="accent color for the main shapes: #RRGGBB or preset name "
                             "(pink, sky, mint, lemon, lavender; default: pink #FF7EB6)")
    parser.add_argument("--out", metavar="DIR",
                        help="output directory (default: repo cursors/); relative paths resolve against the repo root")
    args = parser.parse_args(argv)
    try:
        accent = configure_palette(args.accent)
    except ValueError as exc:
        parser.error(str(exc))
    out_dir = Path(args.out).expanduser() if args.out else CUR_DIR
    if not out_dir.is_absolute():
        out_dir = ROOT / out_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    if args.accent:
        print("accent:", accent)
    static = get_static()
    animations = get_animations()
    write_cursor_theme(THEME_ID, static, animations, out_dir)
    if out_dir.resolve() != CUR_DIR.resolve():
        print("output:", out_dir)
        return

    # save source frames for preview reuse
    src = ROOT / "source" / "frames"
    src.mkdir(parents=True, exist_ok=True)
    for name, (img, _) in static.items():
        img.resize((256, 256), Image.Resampling.NEAREST).save(src / (name + ".png"))
    for anim in animations:
        prefix = anim["label"].lower()
        for i, frame in enumerate(anim["frames"]):
            frame.resize((256, 256), Image.Resampling.NEAREST).save(src / f"{prefix}_{i}.png")


if __name__ == "__main__":
    main()
