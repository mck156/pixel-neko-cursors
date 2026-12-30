# -*- coding: utf-8 -*-
"""Build compact palette-indexed art templates (theme.art) from the pixel-art generators.

The installer (scripts/CursorBuilder.cs) turns these templates into .cur / .ani files at
install time, so the repository no longer ships prebuilt cursor binaries.
"""
import argparse
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import make_theme as pixel
import make_noir_theme as noir
import make_cyber_theme as cyber
import make_vapor_theme as vapor

STATIC_FILES = [
    ("neko_arrow.cur", (1, 1)),
    ("neko_help.cur", (1, 1)),
    ("neko_crosshair.cur", (8, 8)),
    ("neko_ibeam.cur", (8, 8)),
    ("neko_pen.cur", (1, 15)),
    ("neko_unavailable.cur", (8, 8)),
    ("neko_ns.cur", (8, 8)),
    ("neko_we.cur", (8, 8)),
    ("neko_nwse.cur", (8, 8)),
    ("neko_nesw.cur", (8, 8)),
    ("neko_move.cur", (8, 8)),
    ("neko_up.cur", (14, 1)),
    ("neko_hand.cur", (4, 1)),
    ("neko_pin.cur", (8, 16)),
    ("neko_person.cur", (8, 8)),
]

HEX = "0123456789ABCDEF"


def pixel_theme():
    pixel.configure_palette(None)
    static = {
        "neko_arrow.cur": (pixel.make_arrow(), (1, 1)),
        "neko_help.cur": (pixel.make_help(), (1, 1)),
        "neko_crosshair.cur": (pixel.make_crosshair(), (8, 8)),
        "neko_ibeam.cur": (pixel.make_ibeam(), (8, 8)),
        "neko_pen.cur": (pixel.make_pen(), (1, 15)),
        "neko_unavailable.cur": (pixel.make_unavailable(), (8, 8)),
        "neko_ns.cur": (pixel.make_ns(), (8, 8)),
        "neko_we.cur": (pixel.make_we(), (8, 8)),
        "neko_nwse.cur": (pixel.make_nwse(), (8, 8)),
        "neko_nesw.cur": (pixel.make_nesw(), (8, 8)),
        "neko_move.cur": (pixel.make_move(), (8, 8)),
        "neko_up.cur": (pixel.make_arrow(flip=True), (14, 1)),
        "neko_hand.cur": (pixel.make_hand(), (4, 1)),
        "neko_pin.cur": (pixel.make_pin(), (8, 16)),
        "neko_person.cur": (pixel.make_person(), (8, 8)),
    }
    return static, pixel.make_working(), pixel.make_busy()


def module_theme(module):
    return dict(module.STATIC), module.make_working(), module.make_busy()


THEMES = [
    ("pixel-neko", pixel_theme),
    ("noir-neko", lambda: module_theme(noir)),
    ("cyber-neko", lambda: module_theme(cyber)),
    ("vapor-neko", lambda: module_theme(vapor)),
]


def hex_rgba(rgba):
    return "%02X%02X%02X%02X" % tuple(rgba)


def rows_for(img, palette_index):
    if img.size != (16, 16):
        raise SystemExit("expected 16x16 frame, got %r" % (img.size,))
    rows = []
    px = img.convert("RGBA").load()
    for y in range(16):
        line = []
        for x in range(16):
            rgba = px[x, y]
            if rgba not in palette_index:
                raise SystemExit("unexpected colour in frame: %r" % (rgba,))
            line.append(HEX[palette_index[rgba]])
        rows.append("".join(line))
    return rows


def pixels(im):
    rgba = im.convert("RGBA")
    fn = getattr(rgba, "get_flattened_data", None)
    return list(fn()) if fn is not None else list(rgba.getdata())


def build_text(theme_id, builder):
    static, working, busy = builder()
    missing = [name for name, _ in STATIC_FILES if name not in static]
    if missing:
        raise SystemExit("%s: missing static frames: %s" % (theme_id, missing))
    frames = {}
    for name, (img, hotspot) in static.items():
        frames[name[:-4] if name.endswith(".cur") else name] = img
    for i, img in enumerate(working):
        frames["working_%d" % i] = img
    for i, img in enumerate(busy):
        frames["busy_%d" % i] = img
    if len(working) != 8 or len(busy) != 8:
        raise SystemExit("%s: expected 8+8 animation frames, got %d+%d" % (theme_id, len(working), len(busy)))
    colours = set()
    for img in frames.values():
        colours.update(pixels(img))
    transparent = (0, 0, 0, 0)
    ordered = [transparent] + sorted(c for c in colours if c != transparent)
    if len(ordered) > 16:
        raise SystemExit("%s: %d colours do not fit in a 4-bit palette" % (theme_id, len(ordered)))
    palette_index = {c: i for i, c in enumerate(ordered)}
    lines = ["PNT1", "palette " + " ".join(hex_rgba(c) for c in ordered)]
    for name, hotspot in STATIC_FILES:
        frame = name[:-4]
        lines.append("static %s %d %d %s" % (name, hotspot[0], hotspot[1], frame))
    lines.append("anim neko_working.ani 1 1 5 Working " + " ".join("working_%d" % i for i in range(8)))
    lines.append("anim neko_busy.ani 8 8 4 Busy " + " ".join("busy_%d" % i for i in range(8)))
    for name in sorted(frames):
        lines.append("frame " + name)
        lines.extend(rows_for(frames[name], palette_index))
    return "\n".join(lines) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Build compact theme.art templates from the generators.")
    parser.add_argument("--check", action="store_true", help="check committed templates without writing")
    args = parser.parse_args(argv)
    stale = []
    for theme_id, builder in THEMES:
        path = ROOT / "themes" / theme_id / "theme.art"
        text = build_text(theme_id, builder)
        current = path.read_text(encoding="utf-8") if path.exists() else None
        if args.check:
            if current != text:
                stale.append(theme_id)
                print("STALE", theme_id)
            else:
                print("OK", theme_id)
        else:
            path.write_text(text, encoding="utf-8", newline="\n")
            print("wrote", path.relative_to(ROOT), len(text), "chars")
    if args.check and stale:
        print("Run: python source/build_theme_art.py")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
