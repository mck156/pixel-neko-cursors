# Pixel Neko · 像素猫鼠标指针主题

[![License: MIT](https://img.shields.io/badge/License-MIT-ff7eb6.svg)](LICENSE.txt)
![Platform](https://img.shields.io/badge/platform-Windows%2010%20%7C%2011-6f42c1.svg)

**一套原创的可爱像素风猫咪 Windows 鼠标指针主题。** 从箭头、文本光标、手型到忙碌动画，17 个指针角色全部用 16×16 像素网格手绘重制，导出自带多尺寸的 `.cur` / `.ani` 文件。

An original, cute pixel-art cat cursor theme for Windows. All 17 cursor roles are hand-drawn on a 16×16 pixel grid and exported as multi-size `.cur` / `.ani` files.

## 快速开始 / Quick start

| 想做什么 | 双击根目录里的这个文件 |
| --- | --- |
| 安装主题（首次安装会自动备份原指针） | **`install.bat`** |
| 卸载并还原安装前的指针 | **`uninstall.bat`** |
| 检查主题是否生效、是否被系统重置 | **`status.bat`** |

> 根目录只需要点这三个 `.bat`；所有 `.ps1` 已收进 `scripts/` 文件夹，由 `.bat` 自动调用，**不需要直接运行**。
> 解压后也可以先看根目录的 `使用说明.txt`。即使系统隐藏了文件扩展名，认准带 `.bat` 的三个文件即可。

**English:** extract the archive and double-click `install.bat`; use `uninstall.bat` to restore your previous cursors and `status.bat` to check the current state. PowerShell scripts live in `scripts/` and are called by the `.bat` launchers.

![Pixel Neko 预览](preview.png)

> 动态预览见 [preview-anim.gif](preview-anim.gif)（后台运行与忙两个动画光标）。
> Animated preview: [preview-anim.gif](preview-anim.gif).

## 特点 / Features

- **17 个指针角色**，覆盖 Windows 11「鼠标属性 → 指针」里的全部槽位（包括较新的「位置选择 Pin」「个人选择 Person」）。 / Covers all 17 Windows cursor roles.
- **静态光标 5 档内嵌尺寸**：32 / 48 / 64 / 96 / 128 px，高 DPI 下照样保持清晰像素，不会糊。 / Static cursors embed 5 native sizes.
- **2 个动画光标**：后台运行（箭头 + 四色旋转点）、忙（八点旋转环 + 粉色爱心），各 8 帧循环。 / Two animated cursors, 8 frames each.
- **深色描边 + 浅色主体**：在白色和深色背景上都看得清。 / Dark outline + light fills, readable on light and dark backgrounds.
- **零第三方素材**：所有像素画都是原创的。 / No third-party artwork.

## 包含的指针 / Cursor roles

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

## 安装（推荐） / Install

1. 下载仓库（`Code → Download ZIP`）或从 [Releases](../../releases) 下载 `PixelNeko-Cursors.zip`，解压到一个普通文件夹。
2. 双击 **`install.bat`**。脚本只写入当前用户设置（HKCU），**不需要管理员权限**，指针会立即切换为 Pixel Neko。
3. 想还原时双击 **`uninstall.bat`**。

> **English:** Download or clone this repository, then double-click `install.bat` (per-user, no admin required). Double-click `uninstall.bat` to restore your previous cursors.

如果文件是从浏览器 / 聊天软件下载的，Windows 可能弹出“已保护你的电脑”或提示脚本被阻止：点“更多信息 → 仍要运行”，或者先执行一次：

```powershell
Get-ChildItem -Recurse | Unblock-File
```

命令行安装 / install from a terminal:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\install.ps1
```

### 脚本做了什么 / What the installer does

- 首次安装前把原指针设置导出备份到 `%LOCALAPPDATA%\PixelNeko\backup\cursors-original.reg`。 / Backs up your current cursors to a `.reg` file once.
- 把 17 个光标文件复制到 `%LOCALAPPDATA%\Microsoft\Windows\Cursors\PixelNeko\`。 / Copies the cursor files to your local app data.
- 写入 `HKCU\Control Panel\Cursors` 下的 17 个角色路径，并在 `Schemes` 里注册方案名 **Pixel Neko**。重新打开 控制面板 → 鼠标 → 指针，“方案”下拉框会显示并选中 **Pixel Neko**。 / Writes the 17 role paths and registers the scheme name so Mouse Properties shows **Pixel Neko** as the selected scheme.
- 调用 `SystemParametersInfo(SPI_SETCURSORS)` 让指针立即刷新。 / Reloads the system cursors immediately.

卸载时 `scripts\uninstall.ps1` 会先清掉本主题写入的角色值，再导入备份（`reg import` 不会删除备份中不存在的值），然后重新加载指针并删除已安装的文件。 / The uninstaller removes the values written by this theme before importing the backup, reloads the cursors, and deletes installed files.

### 手动安装 / Manual install

如果不想运行脚本：把 `cursors` 文件夹复制到一个固定位置，打开 **控制面板 → 鼠标 → 指针**，在“自定义”列表里逐个选择角色 → “浏览”并选用上表对应文件，最后点“应用”。如果之前运行过安装脚本，“方案”下拉框里还会有 **Pixel Neko** 可直接选择（重新打开对话框即可看到）。建议勾选“启用指针阴影”。

### 状态自检 / Status check

双击 **`status.bat`**（或运行 `powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\status.ps1`）会检查：

- 17 个光标文件是否完整
- 注册表方案名与 `Scheme Source` 是否正确（是否为 **Pixel Neko**）
- 17 个指针角色是否仍指向本主题（可发现被 Windows 设置重置的情况）
- 是否有安装前的原始备份

退出码：`0` 正常、`1` 需要重新应用（例如被系统重置）、`2` 未安装、`3` 光标文件缺失。需要重新应用时运行 `install.bat` 即可，已有备份不会被覆盖。

## 注意事项 / Notes

- **测试环境**：Windows 11 24H2（版本标识 Windows 10 IoT Enterprise LTSC 2024，build 26100）。
- **Windows 11 设置里的“指针颜色 / 大小”只作用于系统自带光标。** 自定义 `.cur/.ani` 方案不受那两个选项控制：在“设置 → 辅助功能 → 鼠标指针和触控”里调整大小或颜色后，系统会把方案重置成默认光标。此时**再运行一次 `install.bat`** 即可恢复本主题；静态文件自带 32/48/64/96/128 五档，会按显示缩放自动选合适的一档。
- 动画帧尺寸为 32/48/64/96（Windows 的 `.ani` 每帧最多接受 4 个光标尺寸；128 需要时由系统放大）。
- **Tested on** Windows 11 24H2 (build 26100). Windows 11's color/size pointer options only restyle built-in cursors and will reset a custom scheme — just run `install.bat` again to reapply Pixel Neko.

## 重新生成与验证 / Regenerate & Verify

需要 Python 3 和 Pillow（预览图另需 Windows 自带的微软雅黑和 Consolas 字体）。 / Requires Python 3 and Pillow.

```powershell
pip install pillow
python source\make_theme.py        # 生成全部 .cur / .ani，写入 cursors/
python source\make_preview.py      # 重新生成 preview.png 与 preview-anim.gif
python source\verify.py            # 校验结构、尺寸、热点并用 Windows API 试加载（--dir 可指定任意输出目录）
python source\package_release.py   # 按 git ls-files 生成 dist\PixelNeko-Cursors.zip
```

`scripts\test_installer.ps1` 会在当前账户里真实执行“安装 → 重装 → 卸载”并逐项断言（会临时改指针，建议只在测试机或专用账户上跑）。`python source\verify.py` 与 `scripts\test_installer.ps1` 都可以直接接入任意 CI。仓库自带 `.github/workflows/verify.yml`，在每次 push / PR 时于 `windows-latest` 上自动运行这些检查。

### 自定义配色 / Custom colorway

主色可以用脚本重新生成（默认主题粉 `#FF7EB6`）：

```powershell
python source\make_theme.py --accent "#58C4DD" --out my-sky
python source\verify.py --dir .\my-sky
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\install.ps1 -CursorsDir .\my-sky
```

- `--accent` 接受任意 `#RRGGBB`（也支持 3 位简写），或内置预设名 `pink` / `sky` / `mint` / `lemon` / `lavender`；脚本会自动派生高光色、鼻尖/禁用符号的深色以及动画渐变，不传则生成原始粉色主题。
- `--out` 相对路径按仓库根目录解析；不传则写入仓库的 `cursors/`（默认主题）。生成到 `my-sky` 这类目录后，可用 `verify.py --dir` 校验，再用 `scripts\install.ps1 -CursorsDir` 安装（`-CursorsDir` 的相对路径基于当前工作目录）。`install.bat -CursorsDir .\my-sky` 同样可用（双击时等价于无参数）。
- 卸载、原指针备份、方案名与默认主题完全一致；想回到默认配色，直接再运行一次 `install.bat` 覆盖回默认 `cursors/` 即可。

## 仓库结构 / Repository layout

```
.
├─ install.bat                    # 双击安装 / per-user installer
├─ uninstall.bat                  # 双击卸载还原 / restore previous cursors
├─ status.bat                     # 双击状态自检 / health check
├─ 使用说明.txt                   # 纯文本快速上手 / plain-text quick start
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

## 更新记录 / Changelog

见 [CHANGELOG.md](CHANGELOG.md)。Latest Release 为 v1.0.1；之后的 Scheme Source 修复、自定义主色配色、`-CursorsDir`、状态自检、CI 优化与脚本目录整理都在 Unreleased 部分。

## 许可 / License

本项目（脚本、像素画、光标文件与文档）采用 [MIT License](LICENSE.txt)。

Licensed under the [MIT License](LICENSE.txt). You are free to use, modify and redistribute this theme, including commercially, as long as the copyright and permission notice are retained.

---

如果喜欢这个主题，欢迎 Star ⭐；也欢迎提交 Issue 或 PR 来改进像素画、增加新配色或修复兼容性问题。
