# Pixel Neko Series · Pixel Cat Cursor Themes

[![License: MIT](https://img.shields.io/badge/License-MIT-ff7eb6.svg)](LICENSE.txt)
![Platform](https://img.shields.io/badge/platform-Windows%2011%20%2824H2%20tested%29-6f42c1.svg)

[简体中文](README.md) | **English**

Two original pixel-art cat cursor themes for Windows, sharing one installer, health check and original-cursor backup, so you can switch between them at any time. Each theme has 17 cursor roles (15 static + 2 animated, 8 frames each), hand-drawn on a 16×16 pixel grid and exported as multi-size `.cur` / `.ani` files.

## Themes showcase

Both themes are shown side by side in two columns: the full static preview on top, and a light-background animation below — **Pixel Neko** shows “Working in Background”, **Noir Neko** shows “Busy”.

<p align="center">
  <a href="themes/pixel-neko/preview.png"><img src="themes/pixel-neko/preview.png" width="49%" alt="Pixel Neko full preview" /></a>
  <a href="themes/noir-neko/preview.png"><img src="themes/noir-neko/preview.png" width="49%" alt="Noir Neko full preview" /></a>
</p>
<p align="center">
  <img src="themes/pixel-neko/preview-anim.gif" width="300" alt="Pixel Neko Working in Background animation (light background)" />
  <img src="themes/noir-neko/preview-anim.gif" width="300" alt="Noir Neko Busy animation (light background)" />
</p>

## Themes

| Theme | Style | Scheme name | Menu number |
| --- | --- | --- | --- |
| **Pixel Neko** | Pastel pink / cream white, soft and cute | `Pixel Neko` | `1` |
| **Noir Neko** | High-contrast black & white with amber accents, crisp | `Noir Neko` | `2` |

Both themes share the same roles, sizes and animation format:

- 17 cursor roles covering every slot in Windows 11's Mouse Properties → Pointers (including the newer Pin and Person roles).
- 5 native sizes for static cursors: 32 / 48 / 64 / 96 / 128 px, crisp on high-DPI displays.
- 2 animated cursors: Working in Background (arrow + spinner) and Busy (ring + cat face), 8 frames each, at 4 native sizes 32 / 48 / 64 / 96 px.
- No third-party artwork: all pixel art is original.

## Quick start

1. Double-click **`install.bat`** in the repository root.
2. Enter a menu number: **`1`** = Pixel Neko (pastel pixel cat), **`2`** = Noir Neko (high-contrast black & white cat), **`0`** = exit. The currently active theme is marked; invalid input is re-prompted.
3. On first install your current cursors are backed up to `%LOCALAPPDATA%\PixelNekoSeries\backup\cursors-original.reg`; choosing the other theme later only switches themes and **never overwrites** that original backup.
4. To uninstall and restore the cursors from before the first install, double-click **`uninstall.bat`** in the repository root and confirm with **Y** (N or Enter cancels). It restores your original cursors and removes all themes and scheme registrations of this series.
5. To see which theme is active or whether Windows reset it, double-click **`status.bat`** in the repository root.

> All launchers live in the repository root; theme folders only hold resources (`theme.json`, `cursors/`, previews and `使用说明.txt`), no `.bat` files. The PowerShell scripts in `scripts/` are called by the root `.bat` files; you do not need to run them directly. Even if Windows hides file extensions, look for the three `.bat` files in the root.
> Older versions (v1.0.1 and earlier development builds) kept the backup at `%LOCALAPPDATA%\PixelNeko\backup\cursors-original.reg`; the new installer migrates it automatically to `%LOCALAPPDATA%\PixelNekoSeries\backup\cursors-original.reg` without losing the original backup.
>
> From a terminal you can also skip the menu by passing the number: `.\install.bat 1` (Pixel Neko) or `.\install.bat 2` (Noir Neko); theme IDs such as `.\install.bat noir-neko` are accepted too. `.\install.bat` with no argument still shows the menu, and `uninstall.bat` / `status.bat` work the same way from the repository root.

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
- **The "Pointer color / size" options in Windows 11 Settings only restyle built-in cursors.** Changing size or color under Settings → Accessibility → Mouse pointer and touch resets a custom scheme to the default cursors; run `install.bat` in the repository root again and choose the active theme to restore it. Static files embed 32 / 48 / 64 / 96 / 128 px variants so Windows picks the right one for your display scaling.
- **Switching themes**: run `install.bat` in the repository root and choose the other theme. The themes install to `%LOCALAPPDATA%\Microsoft\Windows\Cursors\PixelNeko\` and `...\NoirNeko\` respectively and register their own scheme names in the Mouse Properties dropdown; uninstall cleans up both.
- Animation frames are 32 / 48 / 64 / 96 px (Windows `.ani` frames accept at most 4 cursor sizes; 128 px is scaled by Windows when needed).
- If Windows shows "Windows protected your PC" because the files were downloaded from a browser or chat app, click "More info → Run anyway", or open PowerShell in the extracted folder and run `Get-ChildItem -Recurse | Unblock-File`.

## Manual install

If you prefer not to run scripts: enter a theme folder, copy its `cursors` folder to a permanent location, open **Control Panel → Mouse → Pointers**, select each role under "Customize" → "Browse" using the table above, and click "Apply". After running the installer once, `Pixel Neko` / `Noir Neko` also appear in the Scheme dropdown (reopen the dialog to see them).

## Custom colorway

Custom accent colors are currently provided by `source\make_theme.py` (Pixel Neko's art): the default theme pink is `#FF7EB6`; pass any `#RRGGBB` (3-digit shorthand works) or a preset name `pink` / `sky` / `mint` / `lemon` / `lavender`. The generated variant can be installed as the Pixel Neko scheme:

```powershell
python source\make_theme.py --accent sky --out my-sky
python source\verify.py --dir .\my-sky
.\install.bat 1 -CursorsDir .\my-sky
```

- `--out` is resolved against the repository root; omit it to overwrite `themes/pixel-neko/cursors` (the default pink theme).
- `python source\verify.py --dir <dir>` validates the generated files; relative `-CursorsDir` paths resolve against the current working directory, and omitting it uses the `cursors/` folder in that theme folder.
- To go back to the default: run `install.bat` in the repository root and choose `1`.
- **Noir Neko** currently uses a fixed high-contrast palette (white fill + black outline + amber / cyan / grey accents) and does not take `--accent` yet.

<details>
<summary><strong>Development &amp; verification</strong> (expand to regenerate the cursors or change code)</summary>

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

`scripts\test_installer.ps1` performs a real multi-theme smoke test in the current account: it installs every theme (checking the backup stays identical while switching), reinstalls with an explicit `-CursorsDir`, runs the status check, then uninstalls and restores everything (it temporarily changes cursors; run it only on a test machine or dedicated account). Both `verify.py` and the smoke test plug into any CI; the bundled workflow validates both themes on `windows-latest` for every push / PR (pure documentation commits are skipped).

</details>

## Changelog & License

See [CHANGELOG.md](CHANGELOG.md). Latest Release is v1.0.1; all changes since then (Scheme Source fix, custom colorways, status check, CI, script reorganization, and the new multi-theme layout with Noir Neko) are listed under Unreleased.

This project (scripts, pixel art, cursor files and documentation) is licensed under the [MIT License](LICENSE.txt).

If you like this series, a Star ⭐ is welcome; Issues and PRs for artwork, new themes or compatibility fixes are welcome too.
