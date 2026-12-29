# -*- coding: utf-8 -*-
"""Cyber Neko — neon cyberpunk pixel cat cursor theme generator."""
import argparse
import sys
from pathlib import Path
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import make_theme as mt

ROOT = HERE.parent
CUR_DIR = ROOT / "themes" / "cyber-neko" / "cursors"
BASE = 16

K = (20, 16, 40, 255)       # deep indigo body
C = (44, 244, 255, 255)     # neon cyan outline
M = (255, 59, 212, 255)     # hot magenta
L = (198, 255, 61, 255)     # acid lime
W = (237, 233, 255, 255)    # pale lavender
V = (123, 92, 255, 255)     # electric violet

ARROW_PTS = [(1, 1), (1, 13.4), (3.7, 10.7), (6.4, 14.7), (8.6, 13.8), (5.9, 9.1), (10.2, 9.1)]
SMALL_PTS = [(1, 1), (1, 9.8), (2.9, 8.1), (4.6, 11.8), (6.0, 11.1), (4.1, 7.3), (6.8, 7.3)]
RING4 = [(11, 7), (13, 11), (11, 13), (8, 11)]
RING8 = [(7, 1), (12, 3), (13, 7), (12, 11), (7, 13), (2, 11), (1, 7), (2, 3)]
TRAIL4 = [C, L, M, W]
TRAIL8 = [C, C, M, M, L, L, W, V]
QMARK = [".MMM.", "MM.MM", "...MM", "..MM.", ".MM..", ".MM..", ".....", ".MM.."]
CAT8 = [
    "K......K",
    "KK....KK",
    "KKKKKKKK",
    "KKKKKKKK",
    "KMMKKMMK",
    "KKKKKKKK",
    "KKKLLKKK",
    ".KKKKKK.",
]
HAND_ROWS = [
    "................",
    "....KK..........",
    "....KK..........",
    "....KK..........",
    "....KK..........",
    "....KK..KK......",
    "....KK..KK......",
    "....KK..KK.KK...",
    "....KK..KK.KK...",
    ".K..KKKKKKKKKK..",
    ".KK.KKKKKKKKKK..",
    ".KKKKKKKKKKKK...",
    "..KKKKKKKKKKK...",
    "...KKKKKKKKK....",
    "...MMMMMMMMM....",
    "...MMMMMMMMM....",
]
PERSON_ROWS = [
    "................",
    "...KK......KK...",
    "...KKK....KKK...",
    "..KKVK....KVKK..",
    "..KKKK....KKKK..",
    "..KKKKKKKKKKKK..",
    ".KKKKKKKKKKKKKK.",
    ".KKKKKKKKKKKKKK.",
    ".KKMMMKKKKMMMKK.",
    ".KKMMMKKKKMMMKK.",
    ".KKKKKKLLKKKKKK.",
    ".KKKKKKKKKKKKKK.",
    "..KKKKKKKKKKKK..",
    "...KKKKKKKKKK...",
    "..KKKKKKKKKKKK..",
    "................",
]


def blank():
    return Image.new("RGBA", (BASE, BASE), (0, 0, 0, 0))


def paint(img, rows, ox=0, oy=0, pal=None):
    pal = pal or {"K": K, "C": C, "M": M, "L": L, "W": W, "V": V}
    for y, row in enumerate(rows):
        assert ox + len(row) <= BASE, (len(row), row)
        for x, ch in enumerate(row):
            if ch != ".":
                img.putpixel((ox + x, oy + y), pal[ch])


def poly(points, fill=K):
    mask = Image.new("L", (BASE, BASE), 0)
    ImageDraw.Draw(mask).polygon(points, fill=255)
    img = blank()
    mp = mask.load()
    for y in range(BASE):
        for x in range(BASE):
            if mp[x, y]:
                img.putpixel((x, y), fill)
    return img


def outline(img):
    return mt.add_outline(img, C)


def neon_block(img, x, y, color):
    d = ImageDraw.Draw(img)
    d.rectangle((x - 1, y - 1, x + 2, y + 2), fill=K)
    d.rectangle((x, y, x + 1, y + 1), fill=color)


def make_arrow(flip=False):
    img = poly(ARROW_PTS, K)
    d = ImageDraw.Draw(img)
    d.rectangle((3, 6, 6, 9), fill=L)
    d.rectangle((4, 7, 5, 8), fill=M)
    img = outline(img)
    if flip:
        img = img.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    return img


def make_help():
    img = poly(SMALL_PTS, K)
    paint(img, QMARK, ox=10, oy=6)
    return outline(img)


def make_working():
    frames = []
    for k in range(8):
        img = outline(poly(SMALL_PTS, K))
        for i, (x, y) in enumerate(RING4):
            neon_block(img, x, y, TRAIL4[(i - k) % 4])
        frames.append(img)
    return frames


def make_busy():
    frames = []
    for k in range(8):
        img = blank()
        for i, (x, y) in enumerate(RING8):
            neon_block(img, x, y, TRAIL8[(i - k) % 8])
        cat = blank()
        paint(cat, CAT8, ox=4, oy=4)
        img.alpha_composite(outline(cat))
        frames.append(img)
    return frames


def make_crosshair():
    img = blank()
    for y in range(1, 15):
        for x in range(1, 15):
            if (7 <= x <= 8 and 2 <= y <= 13) or (7 <= y <= 8 and 2 <= x <= 13):
                img.putpixel((x, y), L if (7 <= x <= 8 and 7 <= y <= 8) else K)
    return outline(img)


def make_ibeam():
    img = blank()
    for y in range(1, 15):
        for x in range(1, 15):
            if (7 <= x <= 8 and 1 <= y <= 14) or (4 <= x <= 11 and (1 <= y <= 2 or 13 <= y <= 14)):
                img.putpixel((x, y), L if (7 <= x <= 8 and 7 <= y <= 8) else K)
    return outline(img)


def make_pen():
    img = blank()
    d = ImageDraw.Draw(img)
    d.line([(2, 14), (13, 3)], fill=K, width=3)
    d.line([(12, 2), (14, 0)], fill=M, width=3)
    d.line([(10, 5), (11, 4)], fill=L, width=3)
    d.line([(2, 14), (4, 12)], fill=W, width=3)
    d.line([(1, 15), (2, 14)], fill=C, width=2)
    return outline(img)


def make_no():
    img = blank()
    for y in range(BASE):
        for x in range(BASE):
            r = ((x - 7.5) ** 2 + (y - 7.5) ** 2) ** 0.5
            if 4.3 <= r <= 6.2:
                img.putpixel((x, y), K)
            elif r <= 5.4 and abs(x - y) <= 0.9:
                img.putpixel((x, y), M)
    return outline(img)


def make_ns():
    img = blank()
    for y in range(1, 15):
        for x in range(BASE):
            fill = False
            if 1 <= y <= 4 and abs(x - 7.5) <= (y - 0.5):
                fill = True
            elif 11 <= y <= 14 and abs(x - 7.5) <= (14.5 - y):
                fill = True
            elif 5 <= y <= 10 and 6 <= x <= 9:
                fill = True
            if fill:
                img.putpixel((x, y), L if (7 <= x <= 8 and 7 <= y <= 8) else K)
    return outline(img)


def make_we():
    return make_ns().transpose(Image.Transpose.ROTATE_90)


def make_nwse():
    img = blank()
    for y in range(1, 15):
        for x in range(1, 15):
            fill = False
            if x + y <= 8 and x <= 6 and y <= 6:
                fill = True
            elif x + y >= 21 and x >= 9 and y >= 9:
                fill = True
            elif 4 <= x <= 11 and 4 <= y <= 11 and abs(x - y) <= 1:
                fill = True
            if fill:
                img.putpixel((x, y), L if (7 <= x <= 8 and 7 <= y <= 8) else K)
    return outline(img)


def make_nesw():
    return make_nwse().transpose(Image.Transpose.FLIP_LEFT_RIGHT)


def make_move():
    img = blank()
    for y in range(1, 15):
        for x in range(1, 15):
            fill = False
            if y == 1 and 7 <= x <= 8: fill = True
            elif y == 2 and 6 <= x <= 9: fill = True
            elif y == 3 and 5 <= x <= 10: fill = True
            elif y == 12 and 5 <= x <= 10: fill = True
            elif y == 13 and 6 <= x <= 9: fill = True
            elif y == 14 and 7 <= x <= 8: fill = True
            if x == 1 and 7 <= y <= 8: fill = True
            elif x == 2 and 6 <= y <= 9: fill = True
            elif x == 3 and 5 <= y <= 10: fill = True
            elif x == 12 and 5 <= y <= 10: fill = True
            elif x == 13 and 6 <= y <= 9: fill = True
            elif x == 14 and 7 <= y <= 8: fill = True
            if 4 <= y <= 11 and 7 <= x <= 8: fill = True
            if 4 <= x <= 11 and 7 <= y <= 8: fill = True
            if fill:
                img.putpixel((x, y), L if (7 <= x <= 8 and 7 <= y <= 8) else K)
    return outline(img)


def make_hand():
    img = blank()
    paint(img, HAND_ROWS)
    return outline(img)


def make_pin():
    img = blank()
    for y in range(BASE):
        for x in range(BASE):
            inside = ((x - 7.5) ** 2 + (y - 5.5) ** 2) ** 0.5 <= 4.7
            tail = (8 <= y <= 14) and abs(x - 7.5) <= 0.5 * (15 - y)
            if inside or tail:
                c = L if ((x - 7.5) ** 2 + (y - 5.5) ** 2) ** 0.5 <= 2.1 else K
                img.putpixel((x, y), c)
    return outline(img)


def make_person():
    img = blank()
    paint(img, PERSON_ROWS)
    return outline(img)


STATIC = {
    "neko_arrow.cur": (make_arrow(), (1, 1)),
    "neko_help.cur": (make_help(), (1, 1)),
    "neko_crosshair.cur": (make_crosshair(), (8, 8)),
    "neko_ibeam.cur": (make_ibeam(), (8, 8)),
    "neko_pen.cur": (make_pen(), (1, 15)),
    "neko_unavailable.cur": (make_no(), (8, 8)),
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


def main(argv=None):
    parser = argparse.ArgumentParser(description="Generate the Cyber Neko cursor files.")
    parser.add_argument("--out", metavar="DIR", help="output directory (default: themes/cyber-neko/cursors)")
    args = parser.parse_args(argv)
    out_dir = Path(args.out).expanduser() if args.out else CUR_DIR
    if not out_dir.is_absolute():
        out_dir = ROOT / out_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    working = make_working()
    busy = make_busy()
    for name, (img, hs) in STATIC.items():
        (out_dir / name).write_bytes(mt.build_cur(img, hs))
    (out_dir / "neko_working.ani").write_bytes(
        mt.build_ani("Cyber Neko Working", [mt.build_cur(f, (1, 1), mt.ANI_SIZES) for f in working], jif=5))
    (out_dir / "neko_busy.ani").write_bytes(
        mt.build_ani("Cyber Neko Busy", [mt.build_cur(f, (8, 8), mt.ANI_SIZES) for f in busy], jif=4))
    print("wrote 17 files to", out_dir)


if __name__ == "__main__":
    main()
