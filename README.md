# Pixel Neko Series · 像素猫指针主题系列

[![License: MIT](https://img.shields.io/badge/License-MIT-ff7eb6.svg)](LICENSE.txt)
![Platform](https://img.shields.io/badge/platform-Windows%2011%20%2824H2%20tested%29-6f42c1.svg)

**简体中文** | [English](README.en.md)

四套原创的像素猫 Windows 鼠标指针主题。每套覆盖 Windows 11 鼠标属性的全部 17 个角色（含「位置选择」「个人选择」），静态光标内嵌 32/48/64/96/128 五档尺寸，后台运行与忙两个动画各 8 帧；所有像素画均为原创。

## 主题

| 主题 | 风格 | 方案名 | 安装菜单 |
| --- | --- | --- | --- |
| **Pixel Neko** | 粉彩粉 / 奶油白，圆润可爱 | `Pixel Neko` | 1 |
| **Noir Neko** | 黑白高对比 + 琥珀黄点睛，锐利干净 | `Noir Neko` | 2 |
| **Cyber Neko** | 深靛机体 + 霓虹青描边 + 荧光品红 / 酸橙，赛博霓虹 | `Cyber Neko` | 3 |
| **Vapor Neko** | 落日粉 → 橙 → 紫渐变 + 深紫描边 + 电光青，蒸汽波 | `Vapor Neko` | 4 |

<p align="center">
  <img src="themes/pixel-neko/preview-anim.gif" width="49%" alt="Pixel Neko" />
  <img src="themes/noir-neko/preview-anim.gif" width="49%" alt="Noir Neko" />
</p>
<p align="center">
  <img src="themes/cyber-neko/preview-anim.gif" width="49%" alt="Cyber Neko" />
  <img src="themes/vapor-neko/preview-anim.gif" width="49%" alt="Vapor Neko" />
</p>

全部角色一览：[Pixel Neko](themes/pixel-neko/roles.png) · [Noir Neko](themes/noir-neko/roles.png) · [Cyber Neko](themes/cyber-neko/roles.png) · [Vapor Neko](themes/vapor-neko/roles.png)

## 安装与切换

双击仓库根目录的 **`install.bat`**，按菜单选择：

- `1` Pixel Neko
- `2` Noir Neko
- `3` Cyber Neko
- `4` Vapor Neko
- `0` 退出

当前生效的主题会在菜单中标出。装过一套后再运行 `install.bat` 选另一套即可切换，不需要先卸载。终端里也可以跳过菜单：

```powershell
.\install.bat 1          # Pixel Neko
.\install.bat 2          # Noir Neko
.\install.bat 3          # Cyber Neko
.\install.bat 4          # Vapor Neko
.\install.bat cyber-neko # 也接受主题 ID 或别名（pixel / noir / cyber / vapor）
```

- **下载**：从 [Releases](https://github.com/mck156/pixel-neko-cursors/releases) 下载最新版 **v1.0.2** 的 `PixelNeko-Cursors.zip`（包含全部四套主题与安装器），或者在仓库页面点 `Code → Download ZIP` / `git clone`。
- **备份**：首次安装会把当前指针设置保存到 `%LOCALAPPDATA%\PixelNekoSeries\backup\cursors-original.reg`；之后切换主题不会覆盖它。旧版本保存在 `%LOCALAPPDATA%\PixelNeko` 下的备份会自动迁移。
- **卸载**：双击根目录的 `uninstall.bat`，按提示输入 `Y` 确认（`N` 或回车取消）。会还原首次安装前的指针，并清理两套主题的文件与方案注册。
- **状态**：双击根目录的 `status.bat`，查看当前生效的主题，以及光标文件、原始备份是否完整。

如果 Windows 弹出“已保护你的电脑”，点“更多信息 → 仍要运行”，或在解压目录打开 PowerShell 执行 `Get-ChildItem -Recurse | Unblock-File`。

## 注意事项

- 在 Windows 11 24H2（build 26100）上实测；**Windows 10 未测试**（17 槽位方案以及位置选择 / 个人选择角色属于 Windows 11）。
- **Windows 11 设置里的“指针颜色 / 大小”只作用于系统自带光标**：调整大小或颜色会把自定义方案重置为默认光标，此时重新运行 `install.bat` 并选择当前主题即可恢复。静态光标自带五档尺寸，会随显示缩放自动选用合适的一档。
- **Windows 的浅色 / 深色模式不会切换鼠标指针。** 两套主题都采用深色描边 + 亮色主体，在白底和深底上都能看清。
- 四套主题分别安装到 `%LOCALAPPDATA%\Microsoft\Windows\Cursors\` 下的 `PixelNeko`、`NoirNeko`、`CyberNeko`、`VaporNeko` 文件夹，也各自出现在 控制面板 → 鼠标 → 指针 的“方案”下拉框中。

## 手动安装

不想运行脚本时：进入 `themes/<主题>`，把 `cursors` 文件夹复制到固定位置，在 控制面板 → 鼠标 → 指针 里逐个角色点“浏览”选择对应文件（见下表），最后点“应用”。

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

## 自定义配色

目前自定义主色由 `source\make_theme.py`（Pixel Neko 画风）支持：默认主题粉 `#FF7EB6`，`--accent` 接受任意 `#RRGGBB`（支持 3 位简写）或预设名 `pink` / `sky` / `mint` / `lemon` / `lavender`。

```powershell
python source\make_theme.py --accent sky --out my-sky
python source\verify.py --dir .\my-sky
.\install.bat 1 -CursorsDir .\my-sky
```

`--out` 相对仓库根目录解析；不传则写入默认主题的 `cursors/`。恢复默认配色时再运行 `.\install.bat 1` 即可。Noir Neko、Cyber Neko、Vapor Neko 目前使用固定配色。

<details>
<summary><strong>开发与验证</strong></summary>

需要 Python 3 和 Pillow 12.3.0（重新生成预览图另需 Windows 自带的微软雅黑与 Consolas 字体）。

```powershell
python -m pip install "pillow==12.3.0"
python source\make_theme.py         # Pixel Neko 光标
python source\make_noir_theme.py    # Noir Neko 光标
python source\make_cyber_theme.py   # Cyber Neko 光标
python source\make_vapor_theme.py   # Vapor Neko 光标
python source\make_preview.py       # Pixel Neko 主视觉 / 动图 / 角色一览
python source\make_noir_preview.py  # Noir Neko 主视觉 / 动图 / 角色一览
python source\make_cyber_preview.py # Cyber Neko 主视觉 / 动图 / 角色一览
python source\make_vapor_preview.py # Vapor Neko 主视觉 / 动图 / 角色一览
python source\verify.py --theme pixel-neko
python source\verify.py --theme noir-neko
python source\verify.py --theme cyber-neko
python source\verify.py --theme vapor-neko
python source\package_release.py    # 生成 dist\PixelNeko-Cursors.zip
```

`scripts\test_installer.ps1` 会在当前账户里真实执行多主题冒烟测试（安装、切换、重装、状态自检、卸载还原）；它会临时修改指针，建议只在测试机或专用账户上运行。`verify.py` 与冒烟测试都可用于 CI；仓库自带的工作流在 push / PR 时校验两套主题（纯文档提交除外）。

</details>

## 许可

脚本、像素画、光标文件与文档采用 [MIT License](LICENSE.txt)。更新记录见 [CHANGELOG.md](CHANGELOG.md)，已发布版本见 [Releases](https://github.com/mck156/pixel-neko-cursors/releases)。
