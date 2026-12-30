# -*- coding: utf-8 -*-
"""Render preview.png, preview-anim.gif and roles.png for one or all themes."""
import argparse
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import make_theme as pixel
import make_noir_theme as noir
import make_cyber_theme as cyber
import make_vapor_theme as vapor
import showcase as sc

ROOT = HERE.parent

THEMES = {
    "pixel-neko": {
        "module": pixel, "title": "Pixel Neko",
        "cn_sub": "粉彩像素猫 · 17 个指针角色", "en_sub": "Pastel pixel cat · 17 cursor roles",
        "bg": (253, 245, 250), "ink": (58, 42, 62), "soft": (146, 122, 144),
        "accent": (255, 126, 182), "accent_soft": (255, 230, 240),
        "anim": "working", "anim_label": "后台运行",
    },
    "noir-neko": {
        "module": noir, "title": "Noir Neko",
        "cn_sub": "黑白高对比像素猫 · 17 个指针角色", "en_sub": "High-contrast black & white cat · 17 cursor roles",
        "bg": (247, 247, 250), "ink": (22, 22, 30), "soft": (110, 117, 132),
        "accent": (255, 199, 44), "accent_soft": (255, 242, 205),
        "anim": "busy", "anim_label": "忙",
    },
    "cyber-neko": {
        "module": cyber, "title": "Cyber Neko",
        "cn_sub": "赛博霓虹猫 · 17 个指针角色", "en_sub": "Cyber neon cat · 17 cursor roles",
        "bg": (11, 8, 32), "ink": (240, 238, 255), "soft": (160, 156, 214),
        "accent": (44, 244, 255), "accent_soft": (34, 26, 72),
        "anim": "working", "anim_label": "后台运行",
    },
    "vapor-neko": {
        "module": vapor, "title": "Vapor Neko",
        "cn_sub": "落日蒸汽波猫 · 17 个指针角色", "en_sub": "Sunset vaporwave cat · 17 cursor roles",
        "bg": (246, 240, 255), "ink": (42, 27, 77), "soft": (122, 102, 160),
        "accent": (255, 107, 214), "accent_soft": (255, 226, 245),
        "anim": "working", "anim_label": "后台运行",
    },
}


def role_frames(module):
    unavailable = module.make_unavailable if hasattr(module, "make_unavailable") else module.make_no
    reps = [
        ("正常选择", module.make_arrow()),
        ("文本选择", module.make_ibeam()),
        ("精确选择", module.make_crosshair()),
        ("链接选择", module.make_hand()),
        ("位置选择", module.make_pin()),
    ]
    roles = [
        ("正常选择", module.make_arrow()), ("帮助选择", module.make_help()),
        ("后台运行", module.make_working()[0]), ("忙", module.make_busy()[0]),
        ("精确选择", module.make_crosshair()), ("文本选择", module.make_ibeam()),
        ("手写", module.make_pen()), ("不可用", unavailable()),
        ("垂直调整大小", module.make_ns()), ("水平调整大小", module.make_we()),
        ("沿对角线\n调整大小 1", module.make_nwse()), ("沿对角线\n调整大小 2", module.make_nesw()),
        ("移动", module.make_move()), ("候选", module.make_arrow(flip=True)),
        ("链接选择", module.make_hand()), ("位置选择", module.make_pin()),
        ("个人选择", module.make_person()),
    ]
    return reps, roles


def render(theme_id):
    cfg = THEMES[theme_id]
    module = cfg["module"]
    if theme_id == "pixel-neko":
        module.configure_palette(None)
    reps, roles = role_frames(module)
    frames = getattr(module, "make_" + cfg["anim"])()
    sc.render_theme(
        ROOT / "themes" / theme_id, cfg["title"], cfg["cn_sub"], cfg["en_sub"],
        bg=cfg["bg"], ink=cfg["ink"], soft=cfg["soft"],
        accent=cfg["accent"], accent_soft=cfg["accent_soft"],
        mascot=module.make_person(), reps=reps,
        anim_frames=frames, anim_label=cfg["anim_label"], roles=roles,
    )


def main(argv=None):
    parser = argparse.ArgumentParser(description="Render showcase images for one theme or all themes.")
    parser.add_argument("--theme", choices=list(THEMES) + ["all"], default="all",
                        help="theme id, or all (default)")
    args = parser.parse_args(argv)
    theme_ids = list(THEMES) if args.theme == "all" else [args.theme]
    for theme_id in theme_ids:
        render(theme_id)


if __name__ == "__main__":
    main()
