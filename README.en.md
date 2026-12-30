# Pixel Neko Series · Pixel Cat Cursor Themes

[![License: MIT](https://img.shields.io/badge/License-MIT-ff7eb6.svg)](LICENSE.txt)
![Platform](https://img.shields.io/badge/platform-Windows%2011%20%2824H2%20tested%29-6f42c1.svg)

[简体中文](README.md) | **English**

Four original pixel-art cat cursor themes for Windows. Each covers all 17 cursor roles in Windows 11's Mouse Properties (including Pin and Person), embeds five sizes for static cursors (32 / 48 / 64 / 96 / 128 px), and includes two 8-frame animations (Working in Background and Busy). All pixel art is original. Pixel Neko adds 20 optional colorways, generated during installation.

## Themes

| Theme | Style | Scheme name | Menu |
| --- | --- | --- | --- |
| **Pixel Neko** | Pastel pink / cream white, soft and cute; 20 colorways | `Pixel Neko` | 1 |
| **Noir Neko** | High-contrast black & white with amber accents, crisp | `Noir Neko` | 2 |
| **Cyber Neko** | Deep indigo body, neon cyan outline, magenta / acid-lime accents, cyberpunk | `Cyber Neko` | 3 |
| **Vapor Neko** | Sunset pink → orange → violet gradient, indigo outline, aqua accents, vaporwave | `Vapor Neko` | 4 |

<p align="center">
  <img src="themes/pixel-neko/preview-anim.gif" width="49%" alt="Pixel Neko" />
  <img src="themes/noir-neko/preview-anim.gif" width="49%" alt="Noir Neko" />
</p>
<p align="center">
  <img src="themes/cyber-neko/preview-anim.gif" width="49%" alt="Cyber Neko" />
  <img src="themes/vapor-neko/preview-anim.gif" width="49%" alt="Vapor Neko" />
</p>

All cursor roles: [Pixel Neko](themes/pixel-neko/roles.png) · [Noir Neko](themes/noir-neko/roles.png) · [Cyber Neko](themes/cyber-neko/roles.png) · [Vapor Neko](themes/vapor-neko/roles.png)

## Install & switch

Double-click **`install.bat`** in the repository root and choose from the menu:

- `1` Pixel Neko
- `2` Noir Neko
- `3` Cyber Neko
- `4` Vapor Neko
- `0` Exit

The active theme is marked in the menu. To switch, run `install.bat` again and pick the other theme; no uninstall is needed. Choosing Pixel Neko opens the colorway menu (see below); the other themes install directly.

From a terminal you can skip the menu:

```powershell
.\install.bat 1                  # Pixel Neko (default Strawberry Pink)
.\install.bat 1 -Colorway sky    # Pixel Neko in Sky Blue (numbers 1-20 also work)
.\install.bat 2                  # Noir Neko
.\install.bat 3                  # Cyber Neko
.\install.bat 4                  # Vapor Neko
.\install.bat cyber-neko         # theme IDs and aliases (pixel / noir / cyber / vapor) also work
```

- **Download**: get **v1.0.2** `PixelNeko-Cursors.zip` from [Releases](https://github.com/mck156/pixel-neko-cursors/releases) (all four themes and the installer; the 20 Pixel Neko colorways are on `main` and not yet in that Release), or use `Code → Download ZIP` / `git clone` on the repository page for the latest colorway support.
- **Backup**: the first install saves your current cursors to `%LOCALAPPDATA%\PixelNekoSeries\backup\cursors-original.reg`; switching themes never overwrites it. A backup saved by older versions under `%LOCALAPPDATA%\PixelNeko` is migrated automatically.
- **Uninstall**: double-click `uninstall.bat` in the repository root and confirm with `Y` (`N` or Enter cancels). It restores the cursors from before the first install and removes all themes' files, scheme registrations and colorway state.
- **Status**: double-click `status.bat` in the repository root to see the active theme, Pixel Neko's current colorway, and whether cursor files and the original backup are intact.

If Windows shows "Windows protected your PC", click "More info → Run anyway", or open PowerShell in the extracted folder and run `Get-ChildItem -Recurse | Unblock-File`.

## Pixel Neko colorways

Pixel Neko offers 20 colorways; see the [colorway preview](themes/pixel-neko/colorways.png). Colorways are chosen at install time and require no pre-bundled cursor sets:

- Double-click `install.bat` and choose Pixel Neko; a colorway menu then lists `1-20` by color family. Enter a number or an id such as `sky`.
- Press Enter to use the default **Strawberry Pink**. Enter `0` to go back to the theme menu; invalid input asks again.
- From a terminal use `-Colorway`: `.\install.bat 1 -Colorway sky` (a number `1-20` or an id). `.\install.bat 1` without `-Colorway` installs the default Strawberry Pink directly and never waits for input.
- The current colorway is recorded in `%LOCALAPPDATA%\PixelNekoSeries\state.json` and shown by `status.bat` (for example `Pixel Neko · Sky Blue`). The scheme name stays `Pixel Neko` and the install folder stays `Cursors\PixelNeko`.

| Family | Colorways (number, name, id) |
| --- | --- |
| Pinks | 1 Strawberry Pink `pink` (default) · 2 Peach Pink `peach` · 3 Cherry Red `cherry` · 4 Rose `rose` |
| Oranges & yellows | 5 Lava Red `lava` · 6 Coral Orange `coral` · 7 Mango Orange `mango` · 8 Lemon Yellow `lemon` · 9 Caramel `caramel` |
| Greens & teals | 10 Mint Green `mint` · 11 Mint Teal `teal` · 12 Electric Aqua `aqua` · 13 Lime `lime` · 14 Matcha Green `matcha` |
| Blues & purples | 15 Sky Blue `sky` · 16 Ice Blue `ice` · 17 Sea Salt Blue `ocean` · 18 Lavender `lavender` · 19 Grape Purple `grape` |
| Neutral | 20 Graphite `graphite` |

A colorway is derived from one accent color (highlights, dark details and animation gradients are generated automatically). The repository stores only the default cursor files and an old-to-new color table in `colorways` inside `themes/pixel-neko/theme.json`. During installation a PowerShell + C# helper (built into Windows, no Python required) recolors the copied cursor files in place. The default colorway skips recoloring and is byte-identical to the original files. Noir Neko, Cyber Neko and Vapor Neko keep fixed palettes for now; passing `-Colorway` for them is an error.

## Notes

- Tested on Windows 11 24H2 (build 26100); **Windows 10 is untested** (the 17-slot scheme and Pin / Person roles are Windows 11 features).
- **"Pointer color / size" in Windows 11 Settings only restyle built-in cursors**: changing them resets a custom scheme to the default cursors; run `install.bat` again and choose the active theme to restore it. Static cursors embed five native sizes so Windows can pick the right one for your display scaling.
- **Windows light/dark mode does not switch mouse cursors.** All themes use dark outlines with bright fills, so they stay readable on light and dark backgrounds.
- The themes install to the `PixelNeko`, `NoirNeko`, `CyberNeko` and `VaporNeko` folders under `%LOCALAPPDATA%\Microsoft\Windows\Cursors\`, and each appears in the Scheme dropdown under Control Panel → Mouse → Pointers.

## Manual install

If you prefer not to run scripts: open `themes/<theme>`, copy its `cursors` folder to a permanent location, then use Control Panel → Mouse → Pointers to "Browse" to the matching file for each role (see the table below) and click "Apply".

## Cursor roles

All themes use the same roles and file names:

| 中文名 | Role | 文件 | 类型 |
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

## Custom colorway

The 20 built-in colorways cover the common choices. For any other accent on Pixel Neko's art, use `source\make_theme.py`: the default accent is `#FF7EB6`; `--accent` accepts any `#RRGGBB` (3-digit shorthand works) or a preset name `pink` / `sky` / `mint` / `lemon` / `lavender`.

```powershell
python source\make_theme.py --accent sky --out my-sky
python source\verify.py --dir .\my-sky
.\install.bat 1 -CursorsDir .\my-sky
```

`--out` is resolved against the repository root; omit it to write into the default theme's `cursors/`. Run `.\install.bat 1` again to return to the default colors. This generates a complete custom cursor folder and is separate from the 20 built-in colorways; Noir Neko, Cyber Neko and Vapor Neko currently use fixed palettes.

<details>
<summary><strong>Development &amp; verification</strong></summary>

Requires Python 3 and Pillow 12.3.0 (preview generation additionally needs the Microsoft YaHei and Consolas fonts shipped with Windows).

```powershell
python -m pip install "pillow==12.3.0"
python source\make_theme.py         # Pixel Neko cursors
python source\make_noir_theme.py    # Noir Neko cursors
python source\make_cyber_theme.py   # Cyber Neko cursors
python source\make_vapor_theme.py   # Vapor Neko cursors
python source\make_preview.py       # Pixel Neko hero / GIF / roles sheet
python source\make_noir_preview.py  # Noir Neko hero / GIF / roles sheet
python source\make_cyber_preview.py # Cyber Neko hero / GIF / roles sheet
python source\make_vapor_preview.py # Vapor Neko hero / GIF / roles sheet
python source\verify.py --theme pixel-neko
python source\verify.py --theme noir-neko
python source\verify.py --theme cyber-neko
python source\verify.py --theme vapor-neko
python source\verify_colorways.py   # validate the 20 Pixel Neko colorway palettes
python source\package_release.py    # build dist\PixelNeko-Cursors.zip
```

`scripts\test_installer.ps1` runs a real multi-theme smoke test in the current account (install, colorway switch, reinstall, status check, uninstall and restore); it temporarily changes cursors, so run it only on a test machine or dedicated account. `verify.py`, `verify_colorways.py` and the smoke test can all be used in CI; the bundled workflow validates all four themes and the colorway table on push / PR (documentation-only commits are skipped).

</details>

## License

Scripts, pixel art, cursor files and documentation are licensed under the [MIT License](LICENSE.txt). See [CHANGELOG.md](CHANGELOG.md) for the change history and [Releases](https://github.com/mck156/pixel-neko-cursors/releases) for published versions.
