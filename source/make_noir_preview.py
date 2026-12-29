# -*- coding: utf-8 -*-
"""Generate the Noir Neko showcase: preview.png, preview-anim.gif and roles.png."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import make_noir_theme as nt
import showcase as sc

ROOT = HERE.parent
OUT = ROOT / "themes" / "noir-neko"


def main():
    reps = [
        ("正常选择", nt.make_arrow()),
        ("文本选择", nt.make_ibeam()),
        ("精确选择", nt.make_crosshair()),
        ("链接选择", nt.make_hand()),
        ("位置选择", nt.make_pin()),
    ]
    roles = [
        ("正常选择", nt.make_arrow()), ("帮助选择", nt.make_help()),
        ("后台运行", nt.make_working()[0]), ("忙", nt.make_busy()[0]),
        ("精确选择", nt.make_crosshair()), ("文本选择", nt.make_ibeam()),
        ("手写", nt.make_pen()), ("不可用", nt.make_no()),
        ("垂直调整大小", nt.make_ns()), ("水平调整大小", nt.make_we()),
        ("沿对角线\n调整大小 1", nt.make_nwse()), ("沿对角线\n调整大小 2", nt.make_nesw()),
        ("移动", nt.make_move()), ("候选", nt.make_arrow(flip=True)),
        ("链接选择", nt.make_hand()), ("位置选择", nt.make_pin()),
        ("个人选择", nt.make_person()),
    ]
    sc.render_theme(
        OUT, "Noir Neko", "黑白高对比像素猫 · 17 个指针角色", "High-contrast black & white cat · 17 cursor roles",
        bg=(247, 247, 250), ink=(22, 22, 30), soft=(110, 117, 132),
        accent=(255, 199, 44), accent_soft=(255, 242, 205),
        mascot=nt.make_person(), reps=reps,
        anim_frames=nt.make_busy(), anim_label="忙", roles=roles,
    )


if __name__ == "__main__":
    main()
