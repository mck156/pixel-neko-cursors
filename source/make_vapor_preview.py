# -*- coding: utf-8 -*-
"""Generate the Vapor Neko showcase: preview.png, preview-anim.gif and roles.png."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import make_vapor_theme as vt
import showcase as sc

ROOT = HERE.parent
OUT = ROOT / "themes" / "vapor-neko"


def main():
    reps = [
        ("正常选择", vt.make_arrow()),
        ("文本选择", vt.make_ibeam()),
        ("精确选择", vt.make_crosshair()),
        ("链接选择", vt.make_hand()),
        ("位置选择", vt.make_pin()),
    ]
    roles = [
        ("正常选择", vt.make_arrow()), ("帮助选择", vt.make_help()),
        ("后台运行", vt.make_working()[0]), ("忙", vt.make_busy()[0]),
        ("精确选择", vt.make_crosshair()), ("文本选择", vt.make_ibeam()),
        ("手写", vt.make_pen()), ("不可用", vt.make_no()),
        ("垂直调整大小", vt.make_ns()), ("水平调整大小", vt.make_we()),
        ("沿对角线\n调整大小 1", vt.make_nwse()), ("沿对角线\n调整大小 2", vt.make_nesw()),
        ("移动", vt.make_move()), ("候选", vt.make_arrow(flip=True)),
        ("链接选择", vt.make_hand()), ("位置选择", vt.make_pin()),
        ("个人选择", vt.make_person()),
    ]
    sc.render_theme(
        OUT, "Vapor Neko", "落日蒸汽波猫 · 17 个指针角色", "Sunset vaporwave cat · 17 cursor roles",
        bg=(246, 240, 255), ink=(42, 27, 77), soft=(122, 102, 160),
        accent=(255, 107, 214), accent_soft=(255, 226, 245),
        mascot=vt.make_person(), reps=reps,
        anim_frames=vt.make_working(), anim_label="后台运行", roles=roles,
    )


if __name__ == "__main__":
    main()
