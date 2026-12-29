# Pixel Neko · Pixel Cat Cursor Theme

[![License: MIT](https://img.shields.io/badge/License-MIT-ff7eb6.svg)](LICENSE.txt)
![Platform](https://img.shields.io/badge/platform-Windows%2011%20%2824H2%20tested%29-6f42c1.svg)

[简体中文](README.md) | **English**

An original, cute pixel-art cat cursor theme for Windows. All 17 cursor roles are hand-drawn on a 16×16 pixel grid and exported as multi-size `.cur` / `.ani` files.

### Quick start

| What you want | Double-click this file in the repository root |
| --- | --- |
| Install the theme (the current cursors are backed up on first run) | **`install.bat`** |
| Uninstall and restore your previous cursors | **`uninstall.bat`** |
| Check whether the theme is active or was reset | **`status.bat`** |

> Only these three `.bat` files need to be clicked. All `.ps1` scripts live in `scripts/` and are called by the `.bat` launchers, so you do not need to run them directly. After extracting, you can also read `使用说明.txt` (plain-text quick start). Even if Windows hides file extensions, look for the three `.bat` files.

> **Version note** — The [Latest Release](https://github.com/mck156/pixel-neko-cursors/releases) is **v1.0.1** (a stable snapshot from 2026-12-29 with the older layout: no `status.bat`, custom colorways or `scripts/` folder). The `main` branch contains unreleased improvements (Scheme Source fix, custom accent colorways, `-CursorsDir`, status check, script reorganization, etc.). Use `Code → Download ZIP` for the latest `main`, or Releases for the published snapshot.

![Pixel Neko preview](preview.png)

> Animated preview: [preview-anim.gif](preview-anim.gif) (Working in Background and Busy cursors).

### Features

- **17 cursor roles** covering every slot in Windows 11's Mouse Properties → Pointers (including the newer Pin and Person roles).
- **5 native sizes for static cursors**: 32 / 48 / 64 / 96 / 128 px, crisp on high-DPI displays.
- **2 animated cursors**: Working in Background (arrow + four-colour spinner) and Busy (eight-dot ring + heart in the accent colour; pink in the default theme), 8 frames each.
- **Dark outline + light fills**: readable on both light and dark backgrounds.
- **No third-party artwork**: all pixel art is original.

### Cursor roles

| Chinese name | Role | File | Type |
| --- | --- | --- | --- |
| 正常选择 | Arrow | [neko_arrow.cur](cursors/neko_arrow.cur) | Static |
| 帮助选择 | Help | [neko_help.cur](cursors/neko_help.cur) | Static |
| 后台运行 | AppStarting | [neko_working.ani](cursors/neko_working.ani) | Animated, 8 frames |
| 忙 | Wait | [neko_busy.ani](cursors/neko_busy.ani) | Animated, 8 frames |
| 精确选择 | Crosshair | [neko_crosshair.cur](cursors/neko_crosshair.cur) | Static |
| 文本选择 | IBeam | [neko_ibeam.cur](cursors/neko_ibeam.cur) | Static |
| 手写 | NWPen | [neko_pen.cur](cursors/neko_pen.cur) | Static |
| 不可用 | No | [neko_unavailable.cur](cursors/neko_unavailable.cur) | Static |
| 垂直调整大小 | SizeNS | [neko_ns.cur](cursors/neko_ns.cur) | Static |
| 水平调整大小 | SizeWE | [neko_we.cur](cursors/neko_we.cur) | Static |
| 沿对角线调整大小 1 | SizeNWSE | [neko_nwse.cur](cursors/neko_nwse.cur) | Static |
| 沿对角线调整大小 2 | SizeNESW | [neko_nesw.cur](cursors/neko_nesw.cur) | Static |
| 移动 | SizeAll | [neko_move.cur](cursors/neko_move.cur) | Static |
| 候选 | UpArrow | [neko_up.cur](cursors/neko_up.cur) | Static |
| 链接选择 | Hand | [neko_hand.cur](cursors/neko_hand.cur) | Static |
| 位置选择 | Pin | [neko_pin.cur](cursors/neko_pin.cur) | Static |
| 个人选择 | Person | [neko_person.cur](cursors/neko_person.cur) | Static |

### Install

1. **Get the files**: click `Code → Download ZIP` on the current `main` (latest changes, unreleased) or use `git clone`. For the published stable snapshot, download `PixelNeko-Cursors.zip` from [Releases](https://github.com/mck156/pixel-neko-cursors/releases) (Latest is v1.0.1 and does **not** include the unreleased changes). Extract to a normal folder.
2. Double-click **`install.bat`**. It writes only to the current user (HKCU), needs **no administrator rights**, runs with built-in Windows PowerShell 5.1+, backs up your current cursor settings on first run, and switches to Pixel Neko immediately.
3. Double-click **`uninstall.bat`** to restore the previous cursors, or **`status.bat`** to check whether the theme is active.

If Windows shows "Windows protected your PC" or blocks the script because the files were downloaded from a browser or chat app, click "More info → Run anyway", or open PowerShell **in the extracted folder** and run:

```powershell
Get-ChildItem -Recurse | Unblock-File
```

Install from a terminal (from the repository root):

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\install.ps1
```

#### What the installer does

- Backs up the current cursor settings to `%LOCALAPPDATA%\PixelNeko\backup\cursors-original.reg` once before the first install.
- Copies the 17 cursor files to `%LOCALAPPDATA%\Microsoft\Windows\Cursors\PixelNeko\`.
- Writes the 17 role paths under `HKCU\Control Panel\Cursors` and registers the scheme name **Pixel Neko** under `Schemes`. Reopening Control Panel → Mouse → Pointers shows **Pixel Neko** selected in the Scheme dropdown.
- Calls `SystemParametersInfo(SPI_SETCURSORS)` to reload the cursors immediately.

`scripts\uninstall.ps1` removes the role values written by this theme, imports the backup (`reg import` does not delete values absent from the backup), reloads the cursors and deletes the installed files.

#### Manual install

If you prefer not to run scripts: copy the `cursors` folder to a permanent location, open **Control Panel → Mouse → Pointers**, select each role under "Customize" → "Browse" using the table above, and click "Apply". If you ran the installer before, **Pixel Neko** will also be available in the Scheme dropdown (reopen the dialog to see it). Optionally enable pointer shadow.

### Status check

Double-click **`status.bat`** (or run `powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\status.ps1`). It checks:

- all 17 cursor files are present;
- the scheme name and `Scheme Source` (whether **Pixel Neko** is selected);
- all 17 roles still point to this theme (detects a reset by Windows settings);
- the original backup exists.

Exit codes: `0` healthy, `1` needs re-apply (e.g. reset by Windows), `2` not installed, `3` cursor files missing. Run `install.bat` to re-apply; an existing backup is never overwritten.

### Notes

- **Tested on** Windows 11 24H2 (build 26100; reported as Windows 10 IoT Enterprise LTSC 2024). **Windows 10 is untested**: the scripts only write per-user registry values and use standard `.cur` / `.ani` files, so it should work in theory, but the 17-slot scheme and Pin / Person roles are Windows 11 features. Feedback from Windows 10 is welcome.
- **The "Pointer color / size" options in Windows 11 Settings only restyle built-in cursors.** A custom `.cur/.ani` scheme is not controlled by those options: changing size or color under Settings → Accessibility → Mouse pointer and touch resets the scheme to the default cursors. Run `install.bat` again to reapply Pixel Neko; static files embed 32 / 48 / 64 / 96 / 128 px variants so Windows picks the right one for your display scaling.
- Animation frames are 32 / 48 / 64 / 96 px (Windows `.ani` frames accept at most 4 cursor sizes; 128 px is scaled by Windows when needed).

### Custom colorway

Regenerate the theme with any accent colour (default theme pink `#FF7EB6`; preset `sky` = `#58C4DD`):

```powershell
python source\make_theme.py --accent sky --out my-sky
python source\verify.py --dir .\my-sky
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\install.ps1 -CursorsDir .\my-sky
```

- `--accent` accepts any `#RRGGBB` (3-digit shorthand works) or a preset name: `pink` / `sky` / `mint` / `lemon` / `lavender`. Highlight, dark accent (nose / unavailable sign) and animation tints are derived automatically; omit it for the original pink theme.
- `--out` is resolved against the repository root; omit it to overwrite the repository's `cursors/` (default theme). Generated folders such as `my-sky` can be checked with `verify.py --dir` and installed with `scripts\install.ps1 -CursorsDir` (relative `-CursorsDir` paths resolve against the current working directory). From the repository root, `install.bat -CursorsDir .\my-sky` also works (double-clicking passes no arguments).
- Uninstall, backup and scheme name behave exactly like the default theme. Run `install.bat` again to return to the default pink files.

### Regenerate & Verify

Requires Python 3 and Pillow (`pillow==12.3.0` is the tested version; preview generation additionally needs the Microsoft YaHei and Consolas fonts shipped with Windows).

```powershell
python -m pip install "pillow==12.3.0"
python source\make_theme.py        # generate all .cur / .ani into cursors/
python source\make_preview.py      # regenerate preview.png and preview-anim.gif
python source\verify.py            # validate structure, sizes, hotspots and Windows loading (--dir for any output folder)
python source\package_release.py   # build dist\PixelNeko-Cursors.zip from git ls-files
```

`scripts\test_installer.ps1` performs a real "install → reinstall → uninstall" smoke test in the current account with assertions (it temporarily changes cursors and restores them; run it only on a test machine or dedicated account). Both `python source\verify.py` and `scripts\test_installer.ps1` can be plugged into any CI. The bundled workflow runs these checks on `windows-latest` for every push / PR (pure documentation commits touching only `**.md` or `LICENSE.txt` are skipped).

### Repository layout

```
.
├─ install.bat                    # per-user installer
├─ uninstall.bat                  # restore previous cursors
├─ status.bat                     # health check
├─ 使用说明.txt                   # plain-text quick start
├─ cursors/                       # 17 .cur / .ani cursor files
├─ preview.png                    # light + dark + animation frames preview
├─ preview-anim.gif               # animated preview
├─ README.md                      # Chinese README
├─ README.en.md                   # English README (this file)
├─ CHANGELOG.md                   # changelog
├─ LICENSE.txt
├─ scripts/                       # PowerShell scripts called by the .bat launchers
│  ├─ install.ps1
│  ├─ uninstall.ps1
│  ├─ status.ps1
│  └─ test_installer.ps1          # install / reinstall / uninstall smoke test
└─ source/                        # Python generators, validator and packaging tool
   ├─ make_theme.py               # generate all cursor files
   ├─ make_preview.py             # generate preview image / GIF
   ├─ verify.py                   # validate structure, hotspots and Windows loading
   └─ package_release.py          # build the release zip from git ls-files
```

### Changelog

See [CHANGELOG.md](CHANGELOG.md). Latest Release is v1.0.1; the Scheme Source fix, custom accent colorways, `-CursorsDir`, status check, CI improvements and script reorganization are listed under Unreleased.

### License

This project (scripts, pixel art, cursor files and documentation) is licensed under the [MIT License](LICENSE.txt).

If you like this theme, a Star ⭐ is welcome; Issues and PRs for artwork, new colorways or compatibility fixes are welcome too.
