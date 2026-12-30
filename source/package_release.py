# -*- coding: utf-8 -*-
"""Build the release zip.

Usage:
    python source/package_release.py [output.zip] [--prefix NAME] [--full]

By default this creates a runtime-only installer package: the three .bat entry
points, the scripts they call, each theme's theme.json + theme.art, the short
usage guide and the license. Previews, Python art sources, tests and CI stay in
the repository. Pass --full to package every git-tracked file instead.
"""
import argparse
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Files the installer / uninstaller / status commands actually need.
RUNTIME_FILES = (
    "install.bat",
    "uninstall.bat",
    "status.bat",
    "scripts/install.ps1",
    "scripts/uninstall.ps1",
    "scripts/status.ps1",
    "scripts/common.ps1",
    "scripts/CursorBuilder.cs",
    "scripts/Recolor.cs",
    "LICENSE.txt",
    "使用说明.txt",
)
THEME_FILES = ("theme.json", "theme.art")
FORBIDDEN_RUNTIME_SUFFIXES = (".cur", ".ani", ".png", ".gif", ".jpg", ".jpeg")


def git_tracked_files(root):
    res = subprocess.run(["git", "-C", str(root), "ls-files", "-z"], capture_output=True)
    if res.returncode != 0:
        sys.exit("git ls-files failed: " + res.stderr.decode("utf-8", "replace"))
    return [n.decode("utf-8") for n in res.stdout.split(b"\0") if n]


def runtime_files(root, tracked):
    files = []
    missing = []
    for rel in RUNTIME_FILES:
        if not (root / rel).is_file():
            missing.append(rel)
        files.append(rel)
    theme_dirs = sorted(p for p in (root / "themes").iterdir() if p.is_dir()) if (root / "themes").is_dir() else []
    if not theme_dirs:
        sys.exit("No theme folders found under themes/.")
    for theme_dir in theme_dirs:
        for name in THEME_FILES:
            rel = "themes/%s/%s" % (theme_dir.name, name)
            if not (root / rel).is_file():
                missing.append(rel)
            files.append(rel)
    if missing:
        sys.exit("Runtime files missing: " + ", ".join(missing))
    untracked = [rel for rel in files if rel not in tracked]
    if untracked:
        sys.exit("Runtime files are not tracked by git (commit them first): " + ", ".join(untracked))
    forbidden = [rel for rel in files if Path(rel).suffix.lower() in FORBIDDEN_RUNTIME_SUFFIXES]
    if forbidden:
        sys.exit("Runtime package must not contain cursor binaries or preview images: " + ", ".join(forbidden))
    return sorted(files)


def write_zip(out, files, root, prefix):
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for rel in files:
            src = root / rel
            if not src.is_file():
                sys.exit("Tracked file missing on disk: " + rel)
            zf.write(src, prefix + "/" + rel)
    with zipfile.ZipFile(out) as zf:
        bad = zf.testzip()
        if bad:
            sys.exit("Corrupt zip entry: " + bad)
        names = zf.namelist()
    expected = sorted(prefix + "/" + rel for rel in files)
    if sorted(names) != expected:
        sys.exit("Zip contents do not match the selected file list.")
    return names


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", nargs="?", default=str(ROOT / "dist" / "PixelNeko-Cursors.zip"))
    parser.add_argument("--prefix", default=ROOT.name, help="top-level folder inside the zip")
    parser.add_argument("--full", action="store_true", help="package every git-tracked file instead of the runtime-only set")
    args = parser.parse_args()
    out = Path(args.output)
    if not out.is_absolute():
        out = (Path.cwd() / out).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    tracked = git_tracked_files(ROOT)
    if not tracked:
        sys.exit("No tracked files found. Stage or commit files before packaging.")
    if args.full:
        files = sorted(tracked)
        kind = "full"
    else:
        files = runtime_files(ROOT, tracked)
        kind = "runtime"
    names = write_zip(out, files, ROOT, args.prefix)
    print(f"wrote {out} ({out.stat().st_size} bytes, {len(names)} entries, prefix={args.prefix}/, {kind})")
    if kind == "runtime":
        print("runtime package files: %d (entry points, runtime scripts, theme data, guide, license)" % len(files))


if __name__ == "__main__":
    main()
