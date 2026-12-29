# Pixel Neko Series · 像素猫指针主题系列

[![License: MIT](https://img.shields.io/badge/License-MIT-ff7eb6.svg)](LICENSE.txt)
![Platform](https://img.shields.io/badge/platform-Windows%2011%20%2824H2%20tested%29-6f42c1.svg)

**简体中文** | [English](README.en.md)

两套原创的像素猫 Windows 鼠标指针主题，共用同一套安装器、状态自检与原始备份，可以随时来回切换。每套都包含 17 个指针角色（15 个静态 + 2 个 8 帧动画），全部用 16×16 像素网格手绘重制，导出自带多尺寸的 `.cur` / `.ani` 文件。

## 主题展示

两套主题并排成两列：上方是完整静态大图，下方是浅色背景动图——**Pixel Neko** 展示「后台运行」，**Noir Neko** 展示「忙」。

<p align="center">
  <a href="themes/pixel-neko/preview.png"><img src="themes/pixel-neko/preview.png" width="49%" alt="Pixel Neko 完整预览" /></a>
  <a href="themes/noir-neko/preview.png"><img src="themes/noir-neko/preview.png" width="49%" alt="Noir Neko 完整预览" /></a>
</p>
<p align="center">
  <img src="themes/pixel-neko/preview-anim.gif" width="300" alt="Pixel Neko 后台运行动画（浅色背景）" />
  <img src="themes/noir-neko/preview-anim.gif" width="300" alt="Noir Neko 忙动画（浅色背景）" />
</p>

## 主题一览

| 主题 | 风格 | 方案名 | 菜单编号 |
| --- | --- | --- | --- |
| **Pixel Neko** | 粉彩粉 / 奶油白，圆润可爱 | `Pixel Neko` | `1` |
| **Noir Neko** | 黑白高对比 + 琥珀黄点睛，锐利干净 | `Noir Neko` | `2` |

两套主题的角色、尺寸档位与动画规格一致：

- 17 个指针角色，覆盖 Windows 11「鼠标属性 → 指针」的全部槽位（含较新的「位置选择 Pin」「个人选择 Person」）。
- 静态光标 5 档内嵌尺寸：32 / 48 / 64 / 96 / 128 px，高 DPI 下照样清晰。
- 2 个动画光标：后台运行（箭头 + 旋转点）与忙（旋转环 + 中心猫脸），各 8 帧，动画帧 4 档尺寸 32 / 48 / 64 / 96 px。
- 零第三方素材：所有像素画均为原创。

## 快速开始

1. 在仓库根目录双击 **`install.bat`**。
2. 按菜单输入编号：**`1`** = Pixel Neko（粉彩像素猫），**`2`** = Noir Neko（黑白高对比像素猫），**`0`** = 退出。菜单会标出当前生效的主题；输入无效会提示重新输入。
3. 首次安装会把当前指针设置备份到 `%LOCALAPPDATA%\PixelNekoSeries\backup\cursors-original.reg`；之后再选另一套只是切换，**不会覆盖**这份原始备份。
4. 想卸载并还原首次安装前的指针：双击根目录的 **`uninstall.bat`**，输入 **Y** 确认（N 或回车取消）。它会还原原始指针，并清理本系列所有主题的文件与方案注册。
5. 想确认当前生效的是哪套主题、是否被系统重置：双击根目录的 **`status.bat`**。

> 入口都在根目录；各主题文件夹只保存资源（`theme.json`、`cursors/`、预览图和 `使用说明.txt`），不再放 `.bat`。`scripts/` 里的 PowerShell 脚本由根目录的 `.bat` 自动调用，不需要手动运行；如果系统隐藏扩展名，认准根目录的三个 `.bat` 文件即可。
> 旧版（v1.0.1 及之前的开发版）把备份放在 `%LOCALAPPDATA%\PixelNeko\backup\cursors-original.reg`；新安装器会自动把它迁移到 `%LOCALAPPDATA%\PixelNekoSeries\backup\cursors-original.reg`，不会丢失原始备份。
>
> 终端里也可以跳过菜单直接带编号：`.\install.bat 1`（Pixel Neko）、`.\install.bat 2`（Noir Neko）；主题 ID 如 `.\install.bat noir-neko` 也认。不带参数的 `.\install.bat` 仍显示菜单；`uninstall.bat` 与 `status.bat` 同样在根目录直接运行。

> **版本提示** — [Latest Release](https://github.com/mck156/pixel-neko-cursors/releases) 仍是 **v1.0.1**（旧的单主题稳定快照：根目录直接是 `install.bat`，没有 `themes/`、Noir Neko 与 `status.bat`）。`main` 正在准备下一版（多主题结构、Noir Neko 以及此前所有未发布改动），尚未发版。想用最新内容请用 `Code → Download ZIP`。

## 指针角色

两套主题使用同样的角色与文件名：

| 中文名 | Role | 文件 | 类型 |
| --- | --- | --- | --- |
| 正常选择 | Arrow | neko_arrow.cur | 静态 |
| 帮助选择 | Help | neko_help.cur | 静态 |
| 后台运行 | AppStarting | neko_working.ani | 动画 8 帧 |
| 忙 | Wait | neko_busy.ani | 动画 8 帧 |
| 精确选择 | Crosshair | neko_crosshair.cur | 静态 |
| 文本选择 | IBeam | neko_ibeam.cur | 静态 |
| 手写 | NWPen | neko_pen.cur | 静态 |
| 不可用 | No | neko_unavailable.cur | 静态 |
| 垂直调整大小 | SizeNS | neko_ns.cur | 静态 |
| 水平调整大小 | SizeWE | neko_we.cur | 静态 |
| 沿对角线调整大小 1 | SizeNWSE | neko_nwse.cur | 静态 |
| 沿对角线调整大小 2 | SizeNESW | neko_nesw.cur | 静态 |
| 移动 | SizeAll | neko_move.cur | 静态 |
| 候选 | UpArrow | neko_up.cur | 静态 |
| 链接选择 | Hand | neko_hand.cur | 静态 |
| 位置选择 | Pin | neko_pin.cur | 静态 |
| 个人选择 | Person | neko_person.cur | 静态 |

## 注意事项

- **测试环境**：Windows 11 24H2（build 26100；系统版本标识为 Windows 10 IoT Enterprise LTSC 2024）。**Windows 10 未实测**：脚本只写当前用户注册表并使用标准 `.cur` / `.ani`，理论上可用，但 17 槽位方案与 `Pin` / `Person` 角色属于 Windows 11，欢迎反馈。
- **Windows 11 设置里的“指针颜色 / 大小”只作用于系统自带光标。** 在“设置 → 辅助功能 → 鼠标指针和触控”里调整大小或颜色后，系统会把方案重置成默认光标；此时**再运行一次根目录的 `install.bat` 并选择当前主题**即可恢复。静态文件自带 32/48/64/96/128 五档，会按显示缩放自动选合适的一档。
- **切换主题**：再运行根目录的 `install.bat`，按菜单选择另一套。两套主题分别安装到 `%LOCALAPPDATA%\Microsoft\Windows\Cursors\PixelNeko\` 与 `...\NoirNeko\`，并在鼠标属性的“方案”下拉框里各自注册；卸载时会一并清理。
- 动画帧尺寸为 32/48/64/96（Windows 的 `.ani` 每帧最多接受 4 个光标尺寸；128 需要时由系统放大）。
- 如果文件是从浏览器 / 聊天软件下载的，Windows 可能弹出“已保护你的电脑”：点“更多信息 → 仍要运行”，或在解压后的文件夹里打开 PowerShell 执行 `Get-ChildItem -Recurse | Unblock-File`。

## 手动安装

如果不想运行脚本：进入主题文件夹，把它的 `cursors` 文件夹复制到一个固定位置，打开 **控制面板 → 鼠标 → 指针**，在“自定义”列表里逐个选择角色 → “浏览”并选用上表对应文件，最后点“应用”。运行过安装脚本后，鼠标属性的“方案”下拉框里还会出现 `Pixel Neko` / `Noir Neko` 可直接选择（重新打开对话框即可看到）。

## 自定义配色

目前自定义主色由 `source\make_theme.py`（Pixel Neko 的画风）支持：默认主题粉 `#FF7EB6`，可用任意 `#RRGGBB`（支持 3 位简写）或预设名 `pink` / `sky` / `mint` / `lemon` / `lavender`。生成的配色变体可用于 Pixel Neko 方案：

```powershell
python source\make_theme.py --accent sky --out my-sky
python source\verify.py --dir .\my-sky
.\install.bat 1 -CursorsDir .\my-sky
```

- `--out` 相对路径按仓库根目录解析；不传则写入 `themes/pixel-neko/cursors`（默认粉主题）。
- `python source\verify.py --dir <目录>` 校验生成的光标文件；`-CursorsDir` 的相对路径基于当前工作目录，不传时使用该主题文件夹里的 `cursors/`。
- 想恢复默认：再运行一次根目录的 `install.bat`，选择 `1` 即可。
- **Noir Neko** 目前是固定的黑白高对比配色（白填充 + 黑描边 + 琥珀 / 青 / 灰点缀），暂不参与 `--accent` 自定义。

<details>
<summary><strong>开发与验证</strong>（想重新生成光标或改代码时点开）</summary>

需要 Python 3 和 Pillow（已验证版本 `pillow==12.3.0`；预览图另需 Windows 自带的微软雅黑与 Consolas 字体）。

```powershell
python -m pip install "pillow==12.3.0"
python source\make_theme.py         # Pixel Neko 光标 -> themes\pixel-neko\cursors
python source\make_noir_theme.py    # Noir Neko 光标 -> themes\noir-neko\cursors
python source\make_preview.py       # Pixel Neko 预览图 / 动图
python source\make_noir_preview.py  # Noir Neko 预览图 / 动图
python source\verify.py --theme pixel-neko
python source\verify.py --theme noir-neko
python source\package_release.py    # 按 git ls-files 生成 dist\PixelNeko-Cursors.zip
```

`scripts\test_installer.ps1` 会在当前账户里真实执行多主题冒烟测试：安装每套主题（验证切换时备份不变）、带 `-CursorsDir` 重装、状态自检，最后卸载并逐项还原（会临时改指针，建议只在测试机或专用账户上跑）。`verify.py` 与冒烟测试都可接入任意 CI；仓库自带工作流会在 push / PR 时于 `windows-latest` 上分别校验两套主题（纯文档提交会被忽略）。

</details>

## 更新记录与许可

见 [CHANGELOG.md](CHANGELOG.md)。Latest Release 为 v1.0.1；之后的所有改动（Scheme Source 修复、自定义配色、状态自检、CI、脚本目录整理，以及本次多主题结构与 Noir Neko）都在 Unreleased 部分。

本项目（脚本、像素画、光标文件与文档）采用 [MIT License](LICENSE.txt)。

如果喜欢这个系列，欢迎 Star ⭐；也欢迎提交 Issue 或 PR 来改进像素画、增加新主题或修复兼容性问题。
