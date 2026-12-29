# -*- coding: utf-8 -*-
"""Shared hero image / animated hero GIF / roles overview renderer."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

FONT = "C:/Windows/Fonts/msyh.ttc"
FONT_B = "C:/Windows/Fonts/msyhbd.ttc"
FONT_M = "C:/Windows/Fonts/consola.ttf"
HERO_W, HERO_H = 1280, 640


def _font(path, size):
    return ImageFont.truetype(path, size)


def _scaled(frame, size):
    return frame.resize((size, size), Image.Resampling.NEAREST)


def render_theme(out_dir, title, cn_sub, en_sub, bg, ink, soft, accent, accent_soft,
                 mascot, reps, anim_frames, anim_label, roles):
    """Render preview.png (static hero), preview-anim.gif (animated hero) and roles.png."""
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    W, H = HERO_W, HERO_H
    n = len(reps) + 1
    margin = 72
    cell = (W - margin * 2) / n
    icon_size = 144
    y_icon = 300

    # ---- static hero base
    base = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(base)
    cx, cy, r = 1120, 142, 126
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=accent_soft)
    m = _scaled(mascot, 156)
    base.paste(m, (cx - 78, cy - 78), m)
    d.text((72, 50), title, font=_font(FONT_B, 74), fill=ink)
    d.rounded_rectangle((76, 146, 152, 154), 4, fill=accent)
    d.text((76, 172), cn_sub, font=_font(FONT_B, 25), fill=ink)
    d.text((76, 212), en_sub, font=_font(FONT, 18), fill=soft)
    for i, (label, frame) in enumerate(reps):
        sx = margin + cell * i
        icon = _scaled(frame, icon_size)
        base.paste(icon, (int(round(sx + (cell - icon_size) / 2)), y_icon), icon)
        d.text((int(round(sx + cell / 2)), y_icon + icon_size + 30), label,
               font=_font(FONT_B, 21), fill=ink, anchor="mm")
    # animated slot
    sx = margin + cell * len(reps)
    anim_xy = (int(round(sx + (cell - icon_size) / 2)), y_icon)
    d.text((int(round(sx + cell / 2)), y_icon + icon_size + 30), anim_label,
           font=_font(FONT_B, 21), fill=ink, anchor="mm")
    d.text((72, H - 44), "Pixel Neko Series", font=_font(FONT_M, 15), fill=soft)
    d.text((W - 72, H - 44), "github.com/mck156/pixel-neko-cursors",
           font=_font(FONT_M, 14), fill=soft, anchor="ra")
    preview = base.copy()
    icon0 = _scaled(anim_frames[0], icon_size)
    preview.paste(icon0, anim_xy, icon0)
    preview.save(out_dir / "preview.png", optimize=True)

    # ---- animated hero (8 frames)
    frames = []
    for k in range(8):
        f = base.copy()
        icon = _scaled(anim_frames[k % len(anim_frames)], icon_size)
        f.paste(icon, anim_xy, icon)
        frames.append(f)
    frames[0].save(out_dir / "preview-anim.gif", save_all=True, append_images=frames[1:],
                   duration=95, loop=0, optimize=True)

    # ---- roles overview (17 roles, two rows)
    RW, RH = 1200, 430
    rimg = Image.new("RGB", (RW, RH), bg)
    rd = ImageDraw.Draw(rimg)
    rd.text((56, 34), f"{title} · 全部 17 个指针角色", font=_font(FONT_B, 32), fill=ink)
    rd.rounded_rectangle((58, 84, 114, 90), 3, fill=accent)
    rows = [roles[:9], roles[9:]]
    rcell = (RW - 112) / 9
    for ri, row in enumerate(rows):
        x0 = (RW - rcell * len(row)) / 2
        y = 114 + ri * 150
        for i, (label, frame) in enumerate(row):
            x = x0 + rcell * i
            icon = _scaled(frame, 80)
            rimg.paste(icon, (int(round(x + (rcell - 80) / 2)), y), icon)
            for li, line in enumerate(label.split("\n")):
                rd.text((int(round(x + rcell / 2)), y + 100 + li * 22), line,
                        font=_font(FONT, 18), fill=ink, anchor="mm")
    rimg.save(out_dir / "roles.png", optimize=True)
    print("saved preview.png, preview-anim.gif, roles.png ->", out_dir)
