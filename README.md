# Pixel Neko · 像素猫鼠标指针主题

[![License: MIT](https://img.shields.io/badge/License-MIT-ff7eb6.svg)](LICENSE.txt)
![Platform](https://img.shields.io/badge/platform-Windows%2011%20%2824H2%20tested%29-6f42c1.svg)

**简体中文** · [English](#english)


## 简体中文

一套原创的可爱像素风猫咪 Windows 鼠标指针主题。17 个指针角色全部用 16×16 像素网格手绘重制，导出自带多尺寸的 `.cur` / `.ani` 文件。

### 快速开始

| 想做什么 | 双击根目录里的这个文件 |
| --- | --- |
| 安装主题（首次安装会自动备份原指针） | **`install.bat`** |
| 卸载并还原安装前的指针 | **`uninstall.bat`** |
| 检查主题是否生效、是否被系统重置 | **`status.bat`** |

> 根目录只需要点这三个 `.bat`；所有 `.ps1` 都在 `scripts/` 文件夹里，由 `.bat` 自动调用，**不需要直接运行**。解压后也可以先看根目录的 `使用说明.txt`。即使系统隐藏了文件扩展名，认准带 `.bat` 的三个文件即可。

> **版本提示** — 目前 [Latest Release](https://github.com/mck156/pixel-neko-cursors/releases) 是 **v1.0.1**（2026-12-29 的稳定快照，目录结构较旧，没有 `status.bat`、自定义配色与 `scripts/`）。`main` 分支包含之后尚未发版的改动（Scheme Source 修复、自定义主色配色、`-CursorsDir`、状态自检、脚本目录整理等）。想用最新改动请用 `Code → Download ZIP`；只要已发布的稳定版请到 Releases 下载。

![Pixel Neko 预览](preview.png)

> 动态预览见 [preview-anim.gif](preview-anim.gif)（后台运行与忙两个动画光标）。

### 特点

- **17 个指针角色**，覆盖 Windows 11「鼠标属性 → 指针」里的全部槽位（包括较新的「位置选择 Pin」「个人选择 Person」）。
- **静态光标 5 档内嵌尺寸**：32 / 48 / 64 / 96 / 128 px，高 DPI 下照样保持清晰像素，不会糊。
- **2 个动画光标**：后台运行（箭头 + 四色旋转点）、忙（八点旋转环 + 爱心；默认主题为粉色），各 8 帧循环。
- **深色描边 + 浅色主体**：在白色和深色背景上都看得清。
- **零第三方素材**：所有像素画都是原创的。

### 包含的指针

| 中文名 | Role | 文件 | 类型 |
| --- | --- | --- | --- |
| 正常选择 | Arrow | [neko_arrow.cur](cursors/neko_arrow.cur) | 静态 |
| 帮助选择 | Help | [neko_help.cur](cursors/neko_help.cur) | 静态 |
| 后台运行 | AppStarting | [neko_working.ani](cursors/neko_working.ani) | 动画 8 帧 |
| 忙 | Wait | [neko_busy.ani](cursors/neko_busy.ani) | 动画 8 帧 |
| 精确选择 | Crosshair | [neko_crosshair.cur](cursors/neko_crosshair.cur) | 静态 |
| 文本选择 | IBeam | [neko_ibeam.cur](cursors/neko_ibeam.cur) | 静态 |
| 手写 | NWPen | [neko_pen.cur](cursors/neko_pen.cur) | 静态 |
| 不可用 | No | [neko_unavailable.cur](cursors/neko_unavailable.cur) | 静态 |
| 垂直调整大小 | SizeNS | [neko_ns.cur](cursors/neko_ns.cur) | 静态 |
| 水平调整大小 | SizeWE | [neko_we.cur](cursors/neko_we.cur) | 静态 |
| 沿对角线调整大小 1 | SizeNWSE | [neko_nwse.cur](cursors/neko_nwse.cur) | 静态 |
| 沿对角线调整大小 2 | SizeNESW | [neko_nesw.cur](cursors/neko_nesw.cur) | 静态 |
| 移动 | SizeAll | [neko_move.cur](cursors/neko_move.cur) | 静态 |
| 候选 | UpArrow | [neko_up.cur](cursors/neko_up.cur) | 静态 |
| 链接选择 | Hand | [neko_hand.cur](cursors/neko_hand.cur) | 静态 |
| 位置选择 | Pin | [neko_pin.cur](cursors/neko_pin.cur) | 静态 |
| 个人选择 | Person | [neko_person.cur](cursors/neko_person.cur) | 静态 |

### 安装

1. **获取文件**：从当前 `main` 页面点 `Code → Download ZIP`（最新改动，但尚未发版），或 `git clone`。如果想要已发布的稳定快照，从 [Releases](https://github.com/mck156/pixel-neko-cursors/releases) 下载 `PixelNeko-Cursors.zip`（当前 Latest 为 v1.0.1，**不含**未发布改动）。解压到一个普通文件夹。
2. 双击 **`install.bat`**。脚本只写入当前用户设置（HKCU），**不需要管理员权限**，使用系统自带的 Windows PowerShell 5.1+ 运行；指针会立即切换为 Pixel Neko，首次安装前会先备份原指针设置。
3. 想还原时双击 **`uninstall.bat`**；想确认是否生效时双击 **`status.bat`**。

如果文件是从浏览器 / 聊天软件下载的，Windows 可能弹出“已保护你的电脑”或提示脚本被阻止：点“更多信息 → 仍要运行”，或者**在解压后的文件夹里打开 PowerShell**，先执行一次：

```powershell
Get-ChildItem -Recurse | Unblock-File
```

命令行安装（在仓库根目录执行）：

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\install.ps1
```

#### 脚本做了什么

- 首次安装前把原指针设置导出备份到 `%LOCALAPPDATA%\PixelNeko\backup\cursors-original.reg`。
- 把 17 个光标文件复制到 `%LOCALAPPDATA%\Microsoft\Windows\Cursors\PixelNeko\`。
- 写入 `HKCU\Control Panel\Cursors` 下的 17 个角色路径，并在 `Schemes` 里注册方案名 **Pixel Neko**。重新打开 控制面板 → 鼠标 → 指针，“方案”下拉框会显示并选中 **Pixel Neko**。
- 调用 `SystemParametersInfo(SPI_SETCURSORS)` 让指针立即刷新。

卸载时 `scripts\uninstall.ps1` 会先清掉本主题写入的角色值，再导入备份（`reg import` 不会删除备份中不存在的值），然后重新加载指针并删除已安装的文件。

#### 手动安装

如果不想运行脚本：把 `cursors` 文件夹复制到一个固定位置，打开 **控制面板 → 鼠标 → 指针**，在“自定义”列表里逐个选择角色 → “浏览”并选用上表对应文件，最后点“应用”。如果之前运行过安装脚本，“方案”下拉框里还会有 **Pixel Neko** 可直接选择（重新打开对话框即可看到）。想开启指针阴影可勾选“启用指针阴影”。

### 状态自检

双击 **`status.bat`**（或运行 `powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\status.ps1`）会检查：

- 17 个光标文件是否完整
- 注册表方案名与 `Scheme Source` 是否正确（是否为 **Pixel Neko**）
- 17 个指针角色是否仍指向本主题（可发现被 Windows 设置重置的情况）
- 是否有安装前的原始备份

退出码：`0` 正常、`1` 需要重新应用（例如被系统重置）、`2` 未安装、`3` 光标文件缺失。需要重新应用时运行 `install.bat` 即可，已有备份不会被覆盖。

### 注意事项

- **测试环境**：Windows 11 24H2（build 26100；系统版本标识为 Windows 10 IoT Enterprise LTSC 2024）。**Windows 10 未实测**：脚本只写当前用户注册表并使用标准 `.cur` / `.ani`，理论上可用，但 17 槽位方案与 `Pin` / `Person` 角色属于 Windows 11，欢迎在 Windows 10 上反馈结果。
- **Windows 11 设置里的“指针颜色 / 大小”只作用于系统自带光标。** 自定义 `.cur/.ani` 方案不受那两个选项控制：在“设置 → 辅助功能 → 鼠标指针和触控”里调整大小或颜色后，系统会把方案重置成默认光标。此时**再运行一次 `install.bat`** 即可恢复本主题；静态文件自带 32/48/64/96/128 五档，会按显示缩放自动选合适的一档。
- 动画帧尺寸为 32/48/64/96（Windows 的 `.ani` 每帧最多接受 4 个光标尺寸；128 需要时由系统放大）。

### 自定义配色

主色可以用脚本重新生成（默认主题粉 `#FF7EB6`，预设名 `sky` 即 `#58C4DD`）：

```powershell
python source\make_theme.py --accent sky --out my-sky
python source\verify.py --dir .\my-sky
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\install.ps1 -CursorsDir .\my-sky
```

- `--accent` 接受任意 `#RRGGBB`（也支持 3 位简写），或内置预设名 `pink` / `sky` / `mint` / `lemon` / `lavender`；脚本会自动派生高光色、鼻尖/禁用符号的深色以及动画渐变，不传则生成原始粉色主题。
- `--out` 相对路径按仓库根目录解析；不传则写入仓库的 `cursors/`（默认主题）。生成到 `my-sky` 这类目录后，可用 `verify.py --dir` 校验，再用 `scripts\install.ps1 -CursorsDir` 安装（`-CursorsDir` 的相对路径基于当前工作目录）。在仓库根目录执行 `install.bat -CursorsDir .\my-sky` 同样可用（双击时等价于无参数）。
- 卸载、原指针备份、方案名与默认主题完全一致；想回到默认配色，直接再运行一次 `install.bat` 覆盖回默认 `cursors/` 即可。

### 重新生成与验证

需要 Python 3 和 Pillow（已验证版本为 `pillow==12.3.0`；预览图另需 Windows 自带的微软雅黑与 Consolas 字体）。

```powershell
python -m pip install "pillow==12.3.0"
python source\make_theme.py        # 生成全部 .cur / .ani，写入 cursors/
python source\make_preview.py      # 重新生成 preview.png 与 preview-anim.gif
python source\verify.py            # 校验结构、尺寸、热点并用 Windows API 试加载（--dir 可指定任意输出目录）
python source\package_release.py   # 按 git ls-files 生成 dist\PixelNeko-Cursors.zip
```

`scripts\test_installer.ps1` 会在当前账户里真实执行“安装 → 重装 → 卸载”并逐项断言（会临时改指针并在结束时还原，建议只在测试机或专用账户上跑）。`python source\verify.py` 与 `scripts\test_installer.ps1` 都可以直接接入任意 CI。仓库自带工作流会在每次 push / PR 时于 `windows-latest` 自动运行这些检查（仅修改 `**.md` 或 `LICENSE.txt` 的纯文档提交会被忽略）。

### 仓库结构

```
.
├─ install.bat                    # 双击安装
├─ uninstall.bat                  # 双击卸载还原
├─ status.bat                     # 双击状态自检
├─ 使用说明.txt                   # 纯文本快速上手
├─ cursors/                       # 17 个 .cur / .ani 光标文件
├─ preview.png                    # 浅色 + 深色 + 动画帧预览
├─ preview-anim.gif               # 动图预览
├─ README.md
├─ CHANGELOG.md                   # 更新记录
├─ LICENSE.txt
├─ scripts/                       # 入口 .bat 调用的 PowerShell 脚本
│  ├─ install.ps1
│  ├─ uninstall.ps1
│  ├─ status.ps1
│  └─ test_installer.ps1          # 安装 / 重装 / 卸载冒烟测试
└─ source/                        # Python 生成器与校验/打包工具
   ├─ make_theme.py               # 生成全部光标文件
   ├─ make_preview.py             # 生成预览图 / 动图
   ├─ verify.py                   # 校验结构、热点并可被 Windows 加载
   └─ package_release.py          # 按 git ls-files 打 Release 压缩包
```

### 更新记录

见 [CHANGELOG.md](CHANGELOG.md)。Latest Release 为 v1.0.1；之后的 Scheme Source 修复、自定义主色配色、`-CursorsDir`、状态自检、CI 优化与脚本目录整理都在 Unreleased 部分。

### 许可

本项目（脚本、像素画、光标文件与文档）采用 [MIT License](LICENSE.txt)。

如果喜欢这个主题，欢迎 Star ⭐；也欢迎提交 Issue 或 PR 来改进像素画、增加新配色或修复兼容性问题。

---

## English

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
├─ README.md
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
