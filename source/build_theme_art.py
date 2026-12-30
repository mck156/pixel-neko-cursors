# -*- coding: utf-8 -*-
"""Build compact palette-indexed art templates (theme.art) from the generators."""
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

THEMES = [
    ("pixel-neko", pixel),
    ("noir-neko", noir),
    ("cyber-neko", cyber),
    ("vapor-neko", vapor),
]
HEX = "0123456789ABCDEF"


def pixels(im):
    rgba = im.convert("RGBA")
    fn = getattr(rgba, "get_flattened_data", None)
    return list(fn()) if fn is not None else list(rgba.getdata())


def hex_rgba(rgba):
    return "%02X%02X%02X%02X" % tuple(rgba)


def static_frame_name(file_name):
    return file_name[:-4] if file_name.endswith(".cur") else file_name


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


def build_text(theme_id, module):
    static = module.get_static()
    animations = module.get_animations()
    if len(static) != 15 or len(animations) != 2:
        raise SystemExit("%s: expected 15 static + 2 animated cursors, got %d + %d" % (theme_id, len(static), len(animations)))
    frames = {}
    for name, (img, _hotspot) in static.items():
        frames[static_frame_name(name)] = img
    for anim in animations:
        prefix = anim["label"].lower()
        if len(anim["frames"]) != 8:
            raise SystemExit("%s: %s should have 8 frames" % (theme_id, anim["label"]))
        for i, img in enumerate(anim["frames"]):
            frames["%s_%d" % (prefix, i)] = img
    colours = set()
    for img in frames.values():
        colours.update(pixels(img))
    transparent = (0, 0, 0, 0)
    ordered = [transparent] + sorted(c for c in colours if c != transparent)
    if len(ordered) > 16:
        raise SystemExit("%s: %d colours do not fit in a 4-bit palette" % (theme_id, len(ordered)))
    palette_index = {c: i for i, c in enumerate(ordered)}
    lines = ["PNT1", "palette " + " ".join(hex_rgba(c) for c in ordered)]
    for name, (_img, hotspot) in static.items():
        lines.append("static %s %d %d %s" % (name, hotspot[0], hotspot[1], static_frame_name(name)))
    for anim in animations:
        prefix = anim["label"].lower()
        frame_names = " ".join("%s_%d" % (prefix, i) for i in range(len(anim["frames"])))
        hx, hy = anim["hotspot"]
        lines.append("anim %s %d %d %d %s %s" % (anim["file"], hx, hy, anim["jif"], anim["label"], frame_names))
    for name in sorted(frames):
        lines.append("frame " + name)
        lines.extend(rows_for(frames[name], palette_index))
    return "\n".join(lines) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Build compact theme.art templates from the generators.")
    parser.add_argument("--check", action="store_true", help="check committed templates without writing")
    args = parser.parse_args(argv)
    stale = []
    for theme_id, module in THEMES:
        if theme_id == "pixel-neko":
            module.configure_palette(None)
        path = ROOT / "themes" / theme_id / "theme.art"
        text = build_text(theme_id, module)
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
