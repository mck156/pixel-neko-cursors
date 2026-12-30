# Pixel Neko Series · 像素猫指针主题系列

[![License: MIT](https://img.shields.io/badge/License-MIT-ff7eb6.svg)](LICENSE.txt)
![Platform](https://img.shields.io/badge/platform-Windows%2011%20%2824H2%20tested%29-6f42c1.svg)

**简体中文** | [English](README.en.md)

四套原创的像素猫 Windows 鼠标指针主题。每套覆盖 Windows 11 鼠标属性的全部 17 个角色（含「位置选择」「个人选择」），静态光标内嵌 32/48/64/96/128 五档尺寸，后台运行与忙两个动画各 8 帧；所有像素画均为原创。**仓库不包含预生成的 `.cur` / `.ani` 文件**：每套主题只保存 16×16 像素模板，安装时由安装器现场生成全部光标文件（无需 Python）。Pixel Neko 另有 20 种配色，同样在安装时生成。

## 主题

| 主题 | 风格 | 方案名 | 安装菜单 |
| --- | --- | --- | --- |
| **Pixel Neko** | 粉彩粉 / 奶油白，圆润可爱；20 种配色可选 | `Pixel Neko` | 1 |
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

当前生效的主题会在菜单中标出。装过一套后再运行 `install.bat` 选另一套即可切换，不需要先卸载。选择 Pixel Neko 后会进入配色菜单（见下一节）；其他主题直接安装。

终端里也可以跳过菜单：

```powershell
.\install.bat 1                  # Pixel Neko（默认草莓粉）
.\install.bat 1 -Colorway sky    # Pixel Neko 天空蓝（也接受编号 1–20）
.\install.bat 2                  # Noir Neko
.\install.bat 3                  # Cyber Neko
.\install.bat 4                  # Vapor Neko
.\install.bat cyber-neko         # 也接受主题 ID 或别名（pixel / noir / cyber / vapor）
```

- **下载**：从 [Releases](https://github.com/mck156/pixel-neko-cursors/releases) 下载 **v1.0.2** 的 `PixelNeko-Cursors.zip`（四套主题与安装器；该版本仍带预生成光标文件，也没有 Pixel Neko 的 20 色选择），或者在仓库页面点 `Code → Download ZIP` / `git clone`（`main` 为纯脚本安装版：不含预生成光标，安装时现场生成，含 20 色选择）。
- **发布包内容**：`source/package_release.py` 生成的运行包只含安装所需文件：3 个 `.bat` 入口、运行脚本、四套主题的模板与元数据、根目录使用说明和许可（18 个文件），不含预览图、美术源码、测试与 CI；这些都在 GitHub 仓库里。需要完整源码时用仓库的 Code → Download ZIP / git clone。
- **备份**：首次安装会把当前指针设置保存到 `%LOCALAPPDATA%\PixelNekoSeries\backup\cursors-original.reg`；之后切换主题不会覆盖它。旧版本保存在 `%LOCALAPPDATA%\PixelNeko` 下的备份会自动迁移。
- **卸载**：双击根目录的 `uninstall.bat`，按提示输入 `Y` 确认（`N` 或回车取消）。会还原首次安装前的指针，并清理全部主题的文件、方案注册与配色状态。
- **状态**：双击根目录的 `status.bat`，查看当前生效的主题、Pixel Neko 的当前配色，以及光标文件、原始备份是否完整。

如果 Windows 弹出“已保护你的电脑”，点“更多信息 → 仍要运行”，或在解压目录打开 PowerShell 执行 `Get-ChildItem -Recurse | Unblock-File`。

## Pixel Neko 配色

Pixel Neko 提供 20 种配色，预览见 [配色一览](themes/pixel-neko/colorways.png)。选配色只在安装时进行，不需要预打包 20 套光标文件：

- 双击 `install.bat` 并选择 Pixel Neko 后，会出现配色菜单：按分组列出 `1–20`，输入编号或 id（如 `sky`）即可；
- 直接回车使用默认的**草莓粉**；输入 `0` 返回主题选择；输错会提示重输；
- 命令行用 `-Colorway` 指定：`.\install.bat 1 -Colorway sky`（支持编号 `1–20` 或 id）。不带 `-Colorway` 的 `.\install.bat 1` 直接使用默认草莓粉，不会等待输入；
- 当前配色记录在 `%LOCALAPPDATA%\PixelNekoSeries\state.json`，`status.bat` 会显示（如 `Pixel Neko · 天空蓝`）；方案名仍是 `Pixel Neko`，安装目录仍是 `Cursors\PixelNeko`。

| 分组 | 配色（编号 名称 id） |
| --- | --- |
| 粉红系 | 1 草莓粉 `pink`（默认） · 2 蜜桃粉 `peach` · 3 樱桃红 `cherry` · 4 玫红 `rose` |
| 橙黄系 | 5 熔岩红 `lava` · 6 珊瑚橙 `coral` · 7 芒果橙 `mango` · 8 柠檬黄 `lemon` · 9 焦糖棕 `caramel` |
| 青绿系 | 10 薄荷绿 `mint` · 11 薄荷青 `teal` · 12 电光青 `aqua` · 13 青柠绿 `lime` · 14 抹茶绿 `matcha` |
| 蓝紫系 | 15 天空蓝 `sky` · 16 冰蓝 `ice` · 17 海盐蓝 `ocean` · 18 薰衣草 `lavender` · 19 葡萄紫 `grape` |
| 中性 | 20 石墨灰 `graphite` |

配色由一个主色自动派生高光、深色细节与动画渐变色。仓库只保存默认像素模板与一张「旧色 → 新色」替换表（`themes/pixel-neko/theme.json` 的 `colorways`），安装时安装器（PowerShell + Windows 自带的 C#，无 Python 依赖）先从 `theme.art` 生成默认光标，再按替换表改色；默认配色不执行改色。Noir Neko、Cyber Neko、Vapor Neko 目前保持固定配色；对它们传 `-Colorway` 会报错。

## 注意事项

- 在 Windows 11 24H2（build 26100）上实测；**Windows 10 未测试**（17 槽位方案以及位置选择 / 个人选择角色属于 Windows 11）。
- **Windows 11 设置里的“指针颜色 / 大小”只作用于系统自带光标**：调整大小或颜色会把自定义方案重置为默认光标，此时重新运行 `install.bat` 并选择当前主题即可恢复。静态光标自带五档尺寸，会随显示缩放自动选用合适的一档。
- **Windows 的浅色 / 深色模式不会切换鼠标指针。** 四套主题都采用深色描边 + 亮色主体，在白底和深底上都能看清。
- 四套主题分别安装到 `%LOCALAPPDATA%\Microsoft\Windows\Cursors\` 下的 `PixelNeko`、`NoirNeko`、`CyberNeko`、`VaporNeko` 文件夹，也各自出现在 控制面板 → 鼠标 → 指针 的“方案”下拉框中。

## 光标是怎么生成的

所有主题的光标文件都在安装时现场生成，仓库和压缩包里没有 `.cur` / `.ani`：

- 每套主题的 `themes/<主题>/theme.art` 是约 10KB 的纯文本模板：一张调色板加 31 帧 16×16 的字符像素画（15 个静态角色 + 后台运行 8 帧 + 忙 8 帧）。
- 安装器（`scripts\install.ps1`）通过 Windows 自带的 `Add-Type` 编译 `scripts\CursorBuilder.cs`，把模板按最近邻放大并封装为多尺寸 `.cur`、RIFF `.ani`，写入 `%LOCALAPPDATA%\Microsoft\Windows\Cursors\<主题目录>`；用户机器不需要 Python 或 Pillow。
- 每套主题的生成结果与对应 Python 生成器（美术源码）的输出逐字节一致；默认配色与旧版本的文件完全一致。
- 想手动选择光标文件时：在有 Python + Pillow 的机器上运行（见下方“开发与验证”）`python source\make_theme.py --out .\out`（其他主题用 `make_noir_theme.py` / `make_cyber_theme.py` / `make_vapor_theme.py`），再在 控制面板 → 鼠标 → 指针 里逐个角色点“浏览”选择 `out` 中的对应文件（见下表），最后点“应用”。正常使用不需要这一步，直接运行 `install.bat` 即可。

## 指针角色

四套主题使用同样的角色与文件名：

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

内置的 20 种配色已经覆盖常见颜色；如需列表之外的任意主色，可用 `source\make_theme.py`（Pixel Neko 画风）生成：默认主色 `#FF7EB6`，`--accent` 接受任意 `#RRGGBB`（支持 3 位简写）或预设名 `pink` / `sky` / `mint` / `lemon` / `lavender`。

```powershell
python source\make_theme.py --accent sky --out my-sky
python source\verify.py --dir .\my-sky
.\install.bat 1 -CursorsDir .\my-sky
```

`--out` 相对仓库根目录解析；不传则写入默认主题的 `cursors/`。恢复默认配色时再运行 `.\install.bat 1` 即可。这种方式生成的是整套自定义光标目录，与安装器内置的 20 种配色无关；Noir Neko、Cyber Neko、Vapor Neko 目前使用固定配色。

<details>
<summary><strong>开发与验证</strong></summary>

需要 Python 3 和 Pillow 12.3.0（重新生成预览图另需 Windows 自带的微软雅黑与 Consolas 字体）。

```powershell
python -m pip install "pillow==12.3.0"
python source\make_theme.py         # Pixel Neko 参考光标（写入已忽略的 themes\pixel-neko\cursors）
python source\make_noir_theme.py    # Noir Neko 参考光标
python source\make_cyber_theme.py   # Cyber Neko 参考光标
python source\make_vapor_theme.py   # Vapor Neko 参考光标
python source\build_theme_art.py    # 从生成器刷新 themes\*\theme.art 模板
python source\build_theme_art.py --check  # 只检查模板是否与生成器一致
python source\verify_render.py      # 对照 C# 安装器渲染与 Python 生成器（逐字节）
python source\make_preview.py       # Pixel Neko 主视觉 / 动图 / 角色一览
python source\make_noir_preview.py  # Noir Neko 主视觉 / 动图 / 角色一览
python source\make_cyber_preview.py # Cyber Neko 主视觉 / 动图 / 角色一览
python source\make_vapor_preview.py # Vapor Neko 主视觉 / 动图 / 角色一览
python source\verify.py --theme pixel-neko
python source\verify.py --theme noir-neko
python source\verify.py --theme cyber-neko
python source\verify.py --theme vapor-neko
python source\verify_colorways.py   # 校验 Pixel Neko 20 种配色的色板表
python source\package_release.py    # 生成仅含运行文件的 dist\PixelNeko-Cursors.zip
python source\package_release.py --full dist\PixelNeko-Source.zip  # 可选：整仓打包
```

`make_*_theme.py` 是美术源码，默认输出的 `themes\<主题>\cursors` 只是本地开发时的中间产物（已被 `.gitignore` 忽略）；修改美术后运行 `build_theme_art.py` 更新模板，`verify_render.py` 与 CI 会确认安装器生成的字节与 Python 生成器一致。`scripts\test_installer.ps1` 会在当前账户里真实执行多主题冒烟测试（模板生成、配色切换、重装、自定义目录、状态自检、卸载还原）；它会临时修改指针，建议只在测试机或专用账户上运行。`verify.py`、`verify_colorways.py`、`verify_render.py` 与冒烟测试都可用于 CI；仓库自带的工作流在 push / PR 时校验四套主题、模板、配色表与安装器，并把运行包解压到临时目录后再跑一遍完整冒烟测试（纯文档提交除外）。

</details>

## 许可

脚本、像素画、光标文件与文档采用 [MIT License](LICENSE.txt)。更新记录见 [CHANGELOG.md](CHANGELOG.md)，已发布版本见 [Releases](https://github.com/mck156/pixel-neko-cursors/releases)。
