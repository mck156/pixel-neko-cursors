# Pixel Neko Series · Pixel Cat Cursor Themes

[![License: MIT](https://img.shields.io/badge/License-MIT-ff7eb6.svg)](LICENSE.txt)
![Platform](https://img.shields.io/badge/platform-Windows%2011%20%2824H2%20tested%29-6f42c1.svg)

[简体中文](README.md) | **English**

Four original pixel-art cat cursor themes for Windows. Each covers all 17 cursor roles in Windows 11's Mouse Properties (including Pin and Person), embeds five sizes for static cursors (32 / 48 / 64 / 96 / 128 px), and includes two 8-frame animations (Working in Background and Busy). All pixel art is original. **The repository ships no prebuilt `.cur` / `.ani` files**: each theme stores a 16x16 pixel template, and the installer generates all cursor files at install time (no Python needed). Pixel Neko adds 20 optional colorways, also generated during installation.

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

- **Download**: get **v1.0.2** `PixelNeko-Cursors.zip` from [Releases](https://github.com/mck156/pixel-neko-cursors/releases) (all four themes and the installer; that release still contains prebuilt cursor files and has no Pixel Neko colorways), or use `Code → Download ZIP` / `git clone` on the repository page (`main` is the script-generated installer: no prebuilt cursors, generated at install time, with the 20 colorways).
- **Package contents**: the runtime package built by `source/package_release.py` contains only what installation needs: the three `.bat` entry points, runtime scripts, each theme's template and metadata, the root usage guide and the license (18 files). Previews, art sources, tests and CI stay in the GitHub repository; use Code → Download ZIP / git clone there for the full source.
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

A colorway is derived from one accent color (highlights, dark details and animation gradients are generated automatically). The repository stores only the default pixel template and an old-to-new color table in `colorways` inside `themes/pixel-neko/theme.json`. During installation the PowerShell + C# installer (built into Windows, no Python required) first generates the default cursors from `theme.art`, then applies the color table; the default colorway skips recoloring. Noir Neko, Cyber Neko and Vapor Neko keep fixed palettes for now; passing `-Colorway` for them is an error.

## Notes

- Tested on Windows 11 24H2 (build 26100); **Windows 10 is untested** (the 17-slot scheme and Pin / Person roles are Windows 11 features).
- **"Pointer color / size" in Windows 11 Settings only restyle built-in cursors**: changing them resets a custom scheme to the default cursors; run `install.bat` again and choose the active theme to restore it. Static cursors embed five native sizes so Windows can pick the right one for your display scaling.
- **Windows light/dark mode does not switch mouse cursors.** All themes use dark outlines with bright fills, so they stay readable on light and dark backgrounds.
- The themes install to the `PixelNeko`, `NoirNeko`, `CyberNeko` and `VaporNeko` folders under `%LOCALAPPDATA%\Microsoft\Windows\Cursors\`, and each appears in the Scheme dropdown under Control Panel → Mouse → Pointers.

## How cursors are generated

Every theme's cursor files are generated at install time; neither the repository nor the zip contains `.cur` / `.ani` files:

- Each `themes/<theme>/theme.art` is a plain-text template of about 10KB: one palette plus 31 frames of 16x16 character pixel art (15 static roles + 8 Working frames + 8 Busy frames).
- The installer (`scripts\install.ps1`) compiles `scripts\CursorBuilder.cs` through Windows' built-in `Add-Type`, scales the frames with nearest-neighbor and packs them into multi-size `.cur` files and RIFF `.ani` files under `%LOCALAPPDATA%\Microsoft\Windows\Cursors\<theme folder>`. No Python or Pillow is needed on the user's machine.
- Each theme's generated bytes are identical to the output of its Python generator (the art source); the default Pixel Neko files are identical to those from older releases.
- To pick cursor files by hand: on a machine with Python + Pillow, run `python source\make_theme.py --out .\out` (use `make_noir_theme.py` / `make_cyber_theme.py` / `make_vapor_theme.py` for the other themes), then in Control Panel → Mouse → Pointers click "Browse" for each role (see the table below) and choose the matching file in `out`, then click "Apply". Normal use does not need this; just run `install.bat`.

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
python source\make_theme.py         # Pixel Neko reference cursors (ignored themes\pixel-neko\cursors)
python source\make_noir_theme.py    # Noir Neko reference cursors
python source\make_cyber_theme.py   # Cyber Neko reference cursors
python source\make_vapor_theme.py   # Vapor Neko reference cursors
python source\build_theme_art.py    # refresh themes\*\theme.art templates from the generators
python source\build_theme_art.py --check  # check templates without writing
python source\verify_render.py      # compare the C# installer renderer with the Python generators
python source\make_preview.py       # Pixel Neko hero / GIF / roles sheet
python source\make_noir_preview.py  # Noir Neko hero / GIF / roles sheet
python source\make_cyber_preview.py # Cyber Neko hero / GIF / roles sheet
python source\make_vapor_preview.py # Vapor Neko hero / GIF / roles sheet
python source\verify.py --theme pixel-neko
python source\verify.py --theme noir-neko
python source\verify.py --theme cyber-neko
python source\verify.py --theme vapor-neko
python source\verify_colorways.py   # validate the 20 Pixel Neko colorway palettes
python source\package_release.py    # build the runtime-only dist\PixelNeko-Cursors.zip
python source\package_release.py --full dist\PixelNeko-Source.zip  # optional: package the whole repository
```

`make_*_theme.py` are the art sources; by default they write `themes\<theme>\cursors`, which is only a local development artifact (ignored by `.gitignore`). After changing the art, run `build_theme_art.py` to refresh the templates; `verify_render.py` and CI confirm that the installer generates exactly the Python generators' bytes. `scripts\test_installer.ps1` runs a real multi-theme smoke test in the current account (template generation, colorway switch, reinstall, custom directory, status check, uninstall and restore); it temporarily changes cursors, so run it only on a test machine or dedicated account. `verify.py`, `verify_colorways.py`, `verify_render.py` and the smoke test can all be used in CI; the bundled workflow validates all four themes, the templates, the colorway table and the installer on push / PR, and also extracts the runtime package into a temporary directory and runs the full smoke test from there (documentation-only commits are skipped).

</details>

## License

Scripts, pixel art, cursor files and documentation are licensed under the [MIT License](LICENSE.txt). See [CHANGELOG.md](CHANGELOG.md) for the change history and [Releases](https://github.com/mck156/pixel-neko-cursors/releases) for published versions.
