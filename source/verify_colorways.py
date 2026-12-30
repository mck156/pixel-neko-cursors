# -*- coding: utf-8 -*-
"""Validate the Pixel Neko colorway table against make_theme.py palette rules."""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import make_theme as mt

# (id, name, group, is_default) in menu order
EXPECTED = [
    ("pink", "草莓粉", "粉红系", True),
    ("peach", "蜜桃粉", "粉红系", False),
    ("cherry", "樱桃红", "粉红系", False),
    ("rose", "玫红", "粉红系", False),
    ("lava", "熔岩红", "橙黄系", False),
    ("coral", "珊瑚橙", "橙黄系", False),
    ("mango", "芒果橙", "橙黄系", False),
    ("lemon", "柠檬黄", "橙黄系", False),
    ("caramel", "焦糖棕", "橙黄系", False),
    ("mint", "薄荷绿", "青绿系", False),
    ("teal", "薄荷青", "青绿系", False),
    ("aqua", "电光青", "青绿系", False),
    ("lime", "青柠绿", "青绿系", False),
    ("matcha", "抹茶绿", "青绿系", False),
    ("sky", "天空蓝", "蓝紫系", False),
    ("ice", "冰蓝", "蓝紫系", False),
    ("ocean", "海盐蓝", "蓝紫系", False),
    ("lavender", "薰衣草", "蓝紫系", False),
    ("grape", "葡萄紫", "蓝紫系", False),
    ("graphite", "石墨灰", "中性", False),
]
HEX = re.compile(r"^#[0-9A-Fa-f]{6}$")
PALETTE_KEYS = ["P", "p", "R", "1", "2", "3", "4"]


def hx(rgb):
    return "#%02X%02X%02X" % tuple(rgb[:3])


def main():
    errors = []
    meta_path = ROOT / "themes" / "pixel-neko" / "theme.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8-sig"))
    colorways = meta.get("colorways") or []
    if len(colorways) != len(EXPECTED):
        errors.append("expected %d colorways, found %d" % (len(EXPECTED), len(colorways)))
    base = mt.DEFAULT_COL
    for index, (cid, name, group, is_default) in enumerate(EXPECTED):
        if index >= len(colorways):
            break
        cw = colorways[index]
        label = "colorways[%d]" % index
        if cw.get("id") != cid:
            errors.append("%s id expected %s, got %r" % (label, cid, cw.get("id")))
        if cw.get("name") != name:
            errors.append("%s name expected %s, got %r" % (label, name, cw.get("name")))
        if cw.get("group") != group:
            errors.append("%s group expected %s, got %r" % (label, group, cw.get("group")))
        if bool(cw.get("default", False)) != is_default:
            errors.append("%s default flag expected %s" % (label, is_default))
        accent = cw.get("accent")
        if not isinstance(accent, str) or not HEX.match(accent):
            errors.append("%s invalid accent %r" % (label, accent))
            continue
        if is_default:
            if accent.upper() != hx(base["P"]):
                errors.append("%s default accent should be %s" % (label, hx(base["P"])))
            if "palette" in cw:
                errors.append("%s default colorway must not carry a palette" % label)
            continue
        mt.configure_palette(accent)
        expected_palette = dict((hx(base[k]), hx(mt.COL[k])) for k in PALETTE_KEYS)
        palette = cw.get("palette")
        if palette != expected_palette:
            errors.append("%s palette does not match make_theme.configure_palette(%s)" % (label, accent))
        if any(k == v for k, v in expected_palette.items()):
            errors.append("%s palette contains an unchanged colour" % label)
        if not all(isinstance(k, str) and HEX.match(k) and isinstance(v, str) and HEX.match(v) for k, v in (palette or {}).items()):
            errors.append("%s palette contains malformed hex colours" % label)
    if errors:
        for e in errors:
            print("ERROR:", e)
        print("COLORWAYS FAILED (%d errors)" % len(errors))
        return 1
    print("COLORWAYS OK (%d colorways; palette maps match make_theme.py)" % len(colorways))
    return 0


if __name__ == "__main__":
    sys.exit(main())
