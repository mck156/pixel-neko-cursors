# Pixel Neko Series · Pixel Cat Cursor Themes

[![License: MIT](https://img.shields.io/badge/License-MIT-ff7eb6.svg)](LICENSE.txt)
![Platform](https://img.shields.io/badge/platform-Windows%2011%20%2824H2%20tested%29-6f42c1.svg)

[简体中文](README.md) | **English**

Two original pixel-art cat cursor themes for Windows, sharing one installer, health check and original-cursor backup, so you can switch between them at any time. Each theme has 17 cursor roles (15 static + 2 animated, 8 frames each), hand-drawn on a 16×16 pixel grid and exported as multi-size `.cur` / `.ani` files.

![Pixel Neko Series preview](series-preview.png)

## Themes

| Theme | Style | Scheme name | Installer | Full preview |
| --- | --- | --- | --- | --- |
| **Pixel Neko** | Pastel pink / cream white, soft and cute | `Pixel Neko` | `themes/pixel-neko/install.bat` | [preview.png](themes/pixel-neko/preview.png) · [animated](themes/pixel-neko/preview-anim.gif) |
| **Noir Neko** | High-contrast black & white with amber accents, crisp | `Noir Neko` | `themes/noir-neko/install.bat` | [preview.png](themes/noir-neko/preview.png) · [animated](themes/noir-neko/preview-anim.gif) |

Both themes share the same roles, sizes and animation format:

- 17 cursor roles covering every slot in Windows 11's Mouse Properties → Pointers (including the newer Pin and Person roles).
- 5 native sizes for static cursors: 32 / 48 / 64 / 96 / 128 px, crisp on high-DPI displays.
- 2 animated cursors: Working in Background (arrow + spinner) and Busy (ring + cat face), 8 frames each, at 4 native sizes 32 / 48 / 64 / 96 px.
- No third-party artwork: all pixel art is original.

## Quick start

1. Open the **`themes`** folder in the repository root.
2. Enter the theme folder you want: `pixel-neko` or `noir-neko`.
3. Double-click **`install.bat`** inside it. On first install your current cursors are backed up to `%LOCALAPPDATA%\PixelNekoSeries\backup\cursors-original.reg`; installing the other theme later just switches themes and **never overwrites** that original backup.
4. To uninstall and restore the cursors from before the first install, double-click **`uninstall.bat`** in any theme folder (it cleans up all installed themes and scheme registrations of this series).
5. To see which theme is active or whether Windows reset it, double-click **`status.bat`** in any theme folder.

> Each theme folder contains the `.bat` launchers, `theme.json`, `cursors/`, previews and its own `使用说明.txt` (plain-text quick start). The PowerShell scripts in `scripts/` are called by the `.bat` files; you do not need to run them directly. Even if Windows hides file extensions, look for the `.bat` files.
> Older versions (v1.0.1 and earlier development builds) kept the backup at `%LOCALAPPDATA%\PixelNeko\backup\cursors-original.reg`; the new installer migrates it automatically to `%LOCALAPPDATA%\PixelNekoSeries\backup\cursors-original.reg` without losing the original backup.

> **Version note** — The [Latest Release](https://github.com/mck156/pixel-neko-cursors/releases) is still **v1.0.1** (an old single-theme snapshot with `install.bat` at the repository root, no `themes/`, no Noir Neko and no `status.bat`). `main` is preparing the next version (multi-theme layout, Noir Neko and all previously unreleased changes) and has not been released yet. Use `Code → Download ZIP` for the latest state.

## Cursor roles

Both themes use the same roles and file names:

| Chinese name | Role | File | Type |
| --- | --- | --- | --- |
| 正常选择 | Arrow | neko_arrow.cur | Static |
| 帮助选择 | Help | neko_help.cur | Static |
| 后台运行 | AppStarting | neko_working.ani | Animated, 8 frames |
| 忙 | Wait | neko_busy.ani | Animated, 8 frames |
| 精确选择 | Crosshair | neko_crosshair.cur | Static |
| 文本选择 | IBeam | neko_ibeam.cur | Static |
| 手写 | NWPen | neko_pen.cur | Static |
| 不可用 | No | neko_unavailable.cur | Static |
| 垂直调整大小 | SizeNS | neko_ns.cur | Static |
| 水平调整大小 | SizeWE | neko_we.cur | Static |
| 沿对角线调整大小 1 | SizeNWSE | neko_nwse.cur | Static |
| 沿对角线调整大小 2 | SizeNESW | neko_nesw.cur | Static |
| 移动 | SizeAll | neko_move.cur | Static |
| 候选 | UpArrow | neko_up.cur | Static |
| 链接选择 | Hand | neko_hand.cur | Static |
| 位置选择 | Pin | neko_pin.cur | Static |
| 个人选择 | Person | neko_person.cur | Static |

## Notes

- **Tested on** Windows 11 24H2 (build 26100; reported as Windows 10 IoT Enterprise LTSC 2024). **Windows 10 is untested**: the scripts only write per-user registry values and use standard `.cur` / `.ani` files, so it should work in theory, but the 17-slot scheme and Pin / Person roles are Windows 11 features. Feedback from Windows 10 is welcome.
- **The "Pointer color / size" options in Windows 11 Settings only restyle built-in cursors.** Changing size or color under Settings → Accessibility → Mouse pointer and touch resets a custom scheme to the default cursors; run the active theme's `install.bat` again to restore it. Static files embed 32 / 48 / 64 / 96 / 128 px variants so Windows picks the right one for your display scaling.
- **Switching themes**: run `install.bat` in the other theme folder. The themes install to `%LOCALAPPDATA%\Microsoft\Windows\Cursors\PixelNeko\` and `...\NoirNeko\` respectively and register their own scheme names in the Mouse Properties dropdown; uninstall cleans up both.
- Animation frames are 32 / 48 / 64 / 96 px (Windows `.ani` frames accept at most 4 cursor sizes; 128 px is scaled by Windows when needed).
- If Windows shows "Windows protected your PC" because the files were downloaded from a browser or chat app, click "More info → Run anyway", or open PowerShell in the extracted folder and run `Get-ChildItem -Recurse | Unblock-File`.

## Manual install

If you prefer not to run scripts: enter a theme folder, copy its `cursors` folder to a permanent location, open **Control Panel → Mouse → Pointers**, select each role under "Customize" → "Browse" using the table above, and click "Apply". After running the installer once, `Pixel Neko` / `Noir Neko` also appear in the Scheme dropdown (reopen the dialog to see them).

## Custom colorway

Custom accent colors are currently provided by `source\make_theme.py` (Pixel Neko's art): the default theme pink is `#FF7EB6`; pass any `#RRGGBB` (3-digit shorthand works) or a preset name `pink` / `sky` / `mint` / `lemon` / `lavender`. The generated variant can be installed as the Pixel Neko scheme:

```powershell
python source\make_theme.py --accent sky --out my-sky
python source\verify.py --dir .\my-sky
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\install.ps1 -Theme pixel-neko -CursorsDir .\my-sky
```

- `--out` is resolved against the repository root; omit it to overwrite `themes/pixel-neko/cursors` (the default pink theme).
- `python source\verify.py --dir <dir>` validates the generated files; relative `-CursorsDir` paths resolve against the current working directory, and omitting it uses the `cursors/` folder in that theme folder.
- To go back to the default: run `themes\pixel-neko\install.bat` again.
- **Noir Neko** currently uses a fixed high-contrast palette (white fill + black outline + amber / cyan / grey accents) and does not take `--accent` yet.

## Regenerate & Verify

Requires Python 3 and Pillow (`pillow==12.3.0` is the tested version; preview generation additionally needs the Microsoft YaHei and Consolas fonts shipped with Windows).

```powershell
python -m pip install "pillow==12.3.0"
python source\make_theme.py         # Pixel Neko cursors -> themes\pixel-neko\cursors
python source\make_noir_theme.py    # Noir Neko cursors -> themes\noir-neko\cursors
python source\make_preview.py       # Pixel Neko preview image / GIF
python source\make_noir_preview.py  # Noir Neko preview image / GIF
python source\verify.py --theme pixel-neko
python source\verify.py --theme noir-neko
python source\package_release.py    # build dist\PixelNeko-Cursors.zip from git ls-files
```

`scripts\test_installer.ps1` performs a real multi-theme smoke test in the current account: it installs every theme (checking the backup stays identical while switching), reinstalls with an explicit `-CursorsDir`, runs the status check, then uninstalls and restores everything (it temporarily changes cursors and restores them; run it only on a test machine or dedicated account). Both `python source\verify.py` and `scripts\test_installer.ps1` can be plugged into any CI; the bundled workflow runs on push / PR (pure documentation commits touching only `**.md` or `LICENSE.txt` are skipped) and validates cursor sets in a per-theme matrix.

## Repository layout

```
.
├─ README.md                      # Chinese README
├─ README.en.md                   # English README (this file)
├─ series-preview.png             # side-by-side preview of both themes
├─ 使用说明.txt                   # plain-text quick start
├─ CHANGELOG.md / LICENSE.txt
├─ themes/
│  ├─ pixel-neko/                 # Pixel Neko · pastel pixel cat
│  │  ├─ theme.json               # metadata (id / display name / scheme / install dir)
│  │  ├─ install.bat / uninstall.bat / status.bat
│  │  ├─ 使用说明.txt
│  │  ├─ cursors/                 # 17 .cur / .ani files
│  │  └─ preview.png / preview-anim.gif
│  └─ noir-neko/                  # Noir Neko · high-contrast black & white cat
│     └─ … (same layout)
├─ scripts/                       # shared PowerShell scripts (called by theme .bat files)
│  ├─ install.ps1                 # -Theme <id> | -ThemeDir <dir> [-CursorsDir <dir>]
│  ├─ uninstall.ps1               # restore the pre-series cursors and clean up all themes
│  ├─ status.ps1                  # health check (detects the active theme)
│  └─ test_installer.ps1          # multi-theme smoke test
└─ source/                        # Python generators, validator and packaging tool
   ├─ make_theme.py / make_preview.py           # Pixel Neko
   ├─ make_noir_theme.py / make_noir_preview.py # Noir Neko
   ├─ verify.py                   # --theme <id> or --dir <folder>
   └─ package_release.py          # build the release zip from git ls-files
```

## Changelog & License

See [CHANGELOG.md](CHANGELOG.md). Latest Release is v1.0.1; all changes since then (Scheme Source fix, custom colorways, status check, CI, script reorganization, and the new multi-theme layout with Noir Neko) are listed under Unreleased.

This project (scripts, pixel art, cursor files and documentation) is licensed under the [MIT License](LICENSE.txt).

If you like this series, a Star ⭐ is welcome; Issues and PRs for artwork, new themes or compatibility fixes are welcome too.
