# -*- coding: utf-8 -*-
"""Generate the Cyber Neko showcase: preview.png, preview-anim.gif and roles.png."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import make_cyber_theme as ct
import showcase as sc

ROOT = HERE.parent
OUT = ROOT / "themes" / "cyber-neko"


def main():
    reps = [
        ("正常选择", ct.make_arrow()),
        ("文本选择", ct.make_ibeam()),
        ("精确选择", ct.make_crosshair()),
        ("链接选择", ct.make_hand()),
        ("位置选择", ct.make_pin()),
    ]
    roles = [
        ("正常选择", ct.make_arrow()), ("帮助选择", ct.make_help()),
        ("后台运行", ct.make_working()[0]), ("忙", ct.make_busy()[0]),
        ("精确选择", ct.make_crosshair()), ("文本选择", ct.make_ibeam()),
        ("手写", ct.make_pen()), ("不可用", ct.make_no()),
        ("垂直调整大小", ct.make_ns()), ("水平调整大小", ct.make_we()),
        ("沿对角线\n调整大小 1", ct.make_nwse()), ("沿对角线\n调整大小 2", ct.make_nesw()),
        ("移动", ct.make_move()), ("候选", ct.make_arrow(flip=True)),
        ("链接选择", ct.make_hand()), ("位置选择", ct.make_pin()),
        ("个人选择", ct.make_person()),
    ]
    sc.render_theme(
        OUT, "Cyber Neko", "赛博霓虹猫 · 17 个指针角色", "Cyber neon cat · 17 cursor roles",
        bg=(11, 8, 32), ink=(240, 238, 255), soft=(160, 156, 214),
        accent=(44, 244, 255), accent_soft=(34, 26, 72),
        mascot=ct.make_person(), reps=reps,
        anim_frames=ct.make_working(), anim_label="后台运行", roles=roles,
    )


if __name__ == "__main__":
    main()
