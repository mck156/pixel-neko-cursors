# -*- coding: utf-8 -*-
"""Verify the in-script C# renderer (scripts/CursorBuilder.cs) matches the Python generators byte for byte."""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
THEMES = [
    ("pixel-neko", "make_theme.py"),
    ("noir-neko", "make_noir_theme.py"),
    ("cyber-neko", "make_cyber_theme.py"),
    ("vapor-neko", "make_vapor_theme.py"),
]
EXPECTED_FILES = {
    "neko_arrow.cur", "neko_help.cur", "neko_working.ani", "neko_busy.ani",
    "neko_crosshair.cur", "neko_ibeam.cur", "neko_pen.cur", "neko_unavailable.cur",
    "neko_ns.cur", "neko_we.cur", "neko_nwse.cur", "neko_nesw.cur",
    "neko_move.cur", "neko_up.cur", "neko_hand.cur", "neko_pin.cur", "neko_person.cur",
}


def find_shell():
    if os.name == "nt":
        for name in ("powershell.exe", "powershell", "pwsh"):
            exe = shutil.which(name)
            if exe:
                return exe
    return shutil.which("pwsh")


def decode(b):
    return b.decode("utf-8", "replace") if isinstance(b, bytes) else (b or "")


def main():
    shell = find_shell()
    if not shell:
        print("SKIP renderer verification (PowerShell not found)")
        return 0
    failures = []
    checked = 0
    for theme_id, generator in THEMES:
        with tempfile.TemporaryDirectory(prefix="pixel-neko-render-") as tmp:
            ref = Path(tmp) / "ref"
            out = Path(tmp) / "out"
            gen = subprocess.run([sys.executable, str(HERE / generator), "--out", str(ref)], cwd=str(ROOT), capture_output=True)
            if gen.returncode != 0:
                failures.append("%s: python generator failed: %s" % (theme_id, decode(gen.stderr)))
                continue
            cmd = [shell, "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(ROOT / "scripts" / "render_theme.ps1"), "-ThemeDir", str(ROOT / "themes" / theme_id), "-OutDir", str(out)]
            ren = subprocess.run(cmd, cwd=str(ROOT), capture_output=True)
            if ren.returncode != 0:
                failures.append("%s: C# render failed: %s %s" % (theme_id, decode(ren.stdout), decode(ren.stderr)))
                continue
            ref_files = sorted(p.name for p in ref.iterdir() if p.is_file())
            out_files = sorted(p.name for p in out.iterdir() if p.is_file())
            if set(ref_files) != EXPECTED_FILES:
                failures.append("%s: python reference files unexpected: %s" % (theme_id, ref_files))
                continue
            if ref_files != out_files:
                failures.append("%s: rendered file list differs: %s" % (theme_id, out_files))
                continue
            bad = []
            for name in ref_files:
                if (ref / name).read_bytes() != (out / name).read_bytes():
                    bad.append(name)
            if bad:
                failures.append("%s: byte mismatch in %s" % (theme_id, ", ".join(bad)))
            else:
                checked += len(ref_files)
                print("OK %s: %d files byte-identical" % (theme_id, len(ref_files)))
    if failures:
        for f in failures:
            print("ERROR:", f)
        print("RENDER FAILED")
        return 1
    print("RENDER OK (%d themes; %d files byte-identical to Python generators)" % (len(THEMES), checked))
    return 0


if __name__ == "__main__":
    sys.exit(main())
