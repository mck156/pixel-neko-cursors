
# -*- coding: utf-8 -*-
"""Generate preview.png and preview-anim.gif for the Pixel Neko cursor theme."""
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import make_theme as mt
from PIL import Image, ImageDraw, ImageFont

ROOT = HERE.parent
WIN_DIR = Path(os.environ.get("WINDIR", r"C:\Windows"))
FONT_DIR = WIN_DIR / "Fonts"
FONT = str(FONT_DIR / "msyh.ttc")
FONT_B = str(FONT_DIR / "msyhbd.ttc")
FONT_M = str(FONT_DIR / "consola.ttf")
for _f in (FONT, FONT_B, FONT_M):
    if not Path(_f).is_file():
        raise SystemExit(f"缺少系统字体：{_f}（预览图生成需要 Windows 自带的微软雅黑与 Consolas 字体）")

INK = (58, 42, 62)
INK_SOFT = (138, 116, 136)
PINK = (255, 126, 182)
DARK = (34, 30, 42)

ITEMS = [
    ("Arrow", "正常选择", mt.make_arrow()),
    ("Help", "帮助选择", mt.make_help()),
    ("AppStarting", "后台运行", mt.make_working()[0], True),
    ("Wait", "忙", mt.make_busy()[0], True),
    ("Crosshair", "精确选择", mt.make_crosshair()),
    ("IBeam", "文本选择", mt.make_ibeam()),
    ("NWPen", "手写", mt.make_pen()),
    ("No", "不可用", mt.make_unavailable()),
    ("SizeNS", "垂直调整大小", mt.make_ns()),
    ("SizeWE", "水平调整大小", mt.make_we()),
    ("SizeNWSE", "沿对角线调整大小 1", mt.make_nwse()),
    ("SizeNESW", "沿对角线调整大小 2", mt.make_nesw()),
    ("SizeAll", "移动", mt.make_move()),
    ("UpArrow", "候选", mt.make_arrow(flip=True)),
    ("Hand", "链接选择", mt.make_hand()),
    ("Pin", "位置选择", mt.make_pin()),
    ("Person", "个人选择", mt.make_person()),
]


def font(path, size):
    return ImageFont.truetype(path, size)


def paste_scaled(canvas, frame16, size, x, y):
    big = frame16.resize((size, size), Image.Resampling.NEAREST)
    if canvas.mode == "RGBA":
        canvas.alpha_composite(big, (x, y))
    else:
        canvas.paste(big, (x, y), big)


def panel(draw, box, radius, fill, outline=None):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=1)


def draw_grid(img, d, top, dark):
    panel_fill = (30, 26, 38) if dark else (255, 255, 255)
    tile_fill = (43, 37, 52) if dark else (251, 245, 249)
    tile_edge = (58, 49, 69) if dark else (243, 225, 235)
    title_col = (250, 240, 246) if dark else INK
    sub_col = (185, 168, 186) if dark else INK_SOFT
    cn_col = (250, 240, 246) if dark else INK
    en_col = (168, 151, 172) if dark else (150, 128, 148)
    f_title = font(FONT_B, 22)
    f_note = font(FONT, 15)
    f_cn = font(FONT_B, 17)
    f_en = font(FONT_M, 13)

    x0, y0, w = 48, top, 1344
    h = 612
    panel(d, (x0, y0, x0 + w, y0 + h), 26, panel_fill)
    d.text((x0 + 26, y0 + 20), "浅色背景" if not dark else "深色背景", font=f_title, fill=title_col)
    d.text((x0 + w - 26, y0 + 26), "17 个指针角色 · 浅色与深色界面各一套预览", font=f_note,
           fill=sub_col, anchor="ra")

    tw, th, gx, gy = 206, 168, 12, 14
    start_x = x0 + (w - (6 * tw + 5 * gx)) // 2
    start_y = y0 + 60
    for i, item in enumerate(ITEMS):
        role, cn, frame = item[0], item[1], item[2]
        animated = len(item) > 3
        cx = start_x + (i % 6) * (tw + gx)
        cy = start_y + (i // 6) * (th + gy)
        panel(d, (cx, cy, cx + tw, cy + th), 18, tile_fill, tile_edge)
        paste_scaled(img, frame, 96, cx + (tw - 96) // 2, cy + 10)
        d.text((cx + tw // 2, cy + 126), cn, font=f_cn, fill=cn_col, anchor="mm")
        d.text((cx + tw // 2, cy + 148), role, font=f_en, fill=en_col, anchor="mm")
        if animated:
            d.rounded_rectangle((cx + tw - 54, cy + 10, cx + tw - 12, cy + 32), 8, fill=PINK)
            d.text((cx + tw - 33, cy + 21), "动画", font=font(FONT_B, 12), fill=(255, 255, 255), anchor="mm")


def make_poster():
    W, H = 1440, 1704
    img = Image.new("RGBA", (W, H), (247, 241, 245, 255))
    d = ImageDraw.Draw(img)
    # subtle top blush strip
    d.rectangle((0, 0, W, 8), fill=PINK)
    d.text((48, 38), "Pixel Neko · 像素猫鼠标指针主题", font=font(FONT_B, 46), fill=INK)
    d.text((50, 112), "原创 16px 像素画  ·  17 个指针角色  ·  静态 5 档尺寸 32/48/64/96/128  ·  动画 4 档尺寸 32/48/64/96",
           font=font(FONT, 19), fill=INK_SOFT)
    # decorative characters
    paste_scaled(img, mt.make_person(), 84, W - 140, 40)
    paste_scaled(img, mt.make_arrow(), 56, W - 214, 76)

    draw_grid(img, d, 170, dark=False)
    draw_grid(img, d, 804, dark=True)

    # filmstrip panel
    top = 1438
    x0, w, h = 48, 1344, 196
    panel(d, (x0, top, x0 + w, top + h), 26, (255, 255, 255))
    d.text((x0 + 26, top + 20), "动画帧预览", font=font(FONT_B, 22), fill=INK)
    d.text((x0 + w - 26, top + 26), "8 帧循环 · Working ≈ 83 ms/帧 · Busy ≈ 67 ms/帧",
           font=font(FONT, 15), fill=INK_SOFT, anchor="ra")
    f_lab = font(FONT_B, 16)
    f_sub = font(FONT_M, 13)
    rows = [("后台运行", "AppStarting / Working", mt.make_working()),
            ("忙", "Wait / Busy", mt.make_busy())]
    for r, (cn, en, frames) in enumerate(rows):
        ry = top + 62 + r * 62
        d.text((x0 + 28, ry + 4), cn, font=f_lab, fill=INK)
        d.text((x0 + 28, ry + 28), en, font=f_sub, fill=INK_SOFT)
        for k, fr in enumerate(frames):
            paste_scaled(img, fr, 52, x0 + 300 + k * 58, ry + 2)

    d.text((W // 2, H - 34), "原创像素画 · 可自由使用与修改 · 安装方法见 README.md",
           font=font(FONT, 15), fill=(160, 138, 158), anchor="mm")
    img.convert("RGB").save(ROOT / "themes" / "pixel-neko" / "preview.png", optimize=True)
    print("preview.png saved", (W, H))


def make_gif():
    cw, ch = 390, 220
    W, H = cw * 2, ch * 2
    bg_light, bg_dark = (251, 247, 250), (34, 30, 42)
    f_title = font(FONT_B, 20)
    f_sub = font(FONT_M, 13)
    f_tag = font(FONT, 13)
    # columns = cursor, rows = light / dark background (matches the labels)
    cols = [("后台运行", "AppStarting · Working", mt.make_working()),
            ("忙", "Wait · Busy", mt.make_busy())]
    out_frames = []
    for k in range(8):
        im = Image.new("RGB", (W, H), bg_light)
        d = ImageDraw.Draw(im)
        d.rectangle((0, ch, W, H), fill=bg_dark)
        for c, (cn, en, frames) in enumerate(cols):
            for r in range(2):
                dark = (r == 1)
                ox = c * cw
                oy = r * ch
                col_main = (250, 240, 246) if dark else INK
                col_sub = (178, 160, 182) if dark else INK_SOFT
                big = frames[k].resize((128, 128), Image.Resampling.NEAREST)
                im.paste(big, (ox + (cw - 128) // 2, oy + 14), big)
                d.text((ox + cw // 2, oy + 166), cn, font=f_title, fill=col_main, anchor="mm")
                d.text((ox + cw // 2, oy + 192), en, font=f_sub, fill=col_sub, anchor="mm")
                d.text((ox + 14, oy + 12), "深色" if dark else "浅色", font=f_tag, fill=col_sub)
        out_frames.append(im)
    out_frames[0].save(ROOT / "themes" / "pixel-neko" / "preview-anim.gif", save_all=True, append_images=out_frames[1:],
                       duration=95, loop=0, optimize=True)
    print("preview-anim.gif saved")


if __name__ == "__main__":
    make_poster()
    make_gif()
