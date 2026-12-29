# -*- coding: utf-8 -*-
"""Generate the Pixel Neko showcase: preview.png, preview-anim.gif and roles.png."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import make_theme as mt
import showcase as sc

ROOT = HERE.parent
OUT = ROOT / "themes" / "pixel-neko"


def main():
    reps = [
        ("正常选择", mt.make_arrow()),
        ("文本选择", mt.make_ibeam()),
        ("精确选择", mt.make_crosshair()),
        ("链接选择", mt.make_hand()),
        ("位置选择", mt.make_pin()),
    ]
    roles = [
        ("正常选择", mt.make_arrow()), ("帮助选择", mt.make_help()),
        ("后台运行", mt.make_working()[0]), ("忙", mt.make_busy()[0]),
        ("精确选择", mt.make_crosshair()), ("文本选择", mt.make_ibeam()),
        ("手写", mt.make_pen()), ("不可用", mt.make_unavailable()),
        ("垂直调整大小", mt.make_ns()), ("水平调整大小", mt.make_we()),
        ("沿对角线\n调整大小 1", mt.make_nwse()), ("沿对角线\n调整大小 2", mt.make_nesw()),
        ("移动", mt.make_move()), ("候选", mt.make_arrow(flip=True)),
        ("链接选择", mt.make_hand()), ("位置选择", mt.make_pin()),
        ("个人选择", mt.make_person()),
    ]
    sc.render_theme(
        OUT, "Pixel Neko", "粉彩像素猫 · 17 个指针角色", "Pastel pixel cat · 17 cursor roles",
        bg=(253, 245, 250), ink=(58, 42, 62), soft=(146, 122, 144),
        accent=(255, 126, 182), accent_soft=(255, 230, 240),
        mascot=mt.make_person(), reps=reps,
        anim_frames=mt.make_working(), anim_label="后台运行", roles=roles,
    )


if __name__ == "__main__":
    main()
