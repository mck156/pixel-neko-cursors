# -*- coding: utf-8 -*-
"""Build the release zip straight from files tracked by git.

Usage:
    python source/package_release.py [output.zip] [--prefix NAME]

Defaults: dist/PixelNeko-Cursors.zip, prefix = repository folder name.
Nothing untracked (temporary scripts, caches, local test files) can leak in.
"""
import argparse
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def git_tracked_files(root):
    res = subprocess.run(["git", "-C", str(root), "ls-files", "-z"], capture_output=True)
    if res.returncode != 0:
        sys.exit("git ls-files failed: " + res.stderr.decode("utf-8", "replace"))
    return [n.decode("utf-8") for n in res.stdout.split(b"\0") if n]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", nargs="?", default=str(ROOT / "dist" / "PixelNeko-Cursors.zip"))
    parser.add_argument("--prefix", default=ROOT.name, help="top-level folder inside the zip")
    args = parser.parse_args()
    out = Path(args.output)
    if not out.is_absolute():
        out = (Path.cwd() / out).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    files = git_tracked_files(ROOT)
    if not files:
        sys.exit("No tracked files found. Stage or commit files before packaging.")
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for rel in files:
            src = ROOT / rel
            if not src.is_file():
                sys.exit("Tracked file missing on disk: " + rel)
            zf.write(src, args.prefix + "/" + rel)
    with zipfile.ZipFile(out) as zf:
        bad = zf.testzip()
        if bad:
            sys.exit("Corrupt zip entry: " + bad)
        names = zf.namelist()
    print(f"wrote {out} ({out.stat().st_size} bytes, {len(names)} entries, prefix={args.prefix}/)")


if __name__ == "__main__":
    main()
