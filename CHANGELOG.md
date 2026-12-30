# 更新记录 / Changelog

## 未发布 / Unreleased

- PowerShell 运行库抽取：新增 `scripts/common.ps1`，集中角色表、主题目录与元数据扫描、配色解析、状态/备份路径、`reg.exe` 封装和指针刷新 C# 代码；`install.ps1`、`status.ps1`、`uninstall.ps1` 点引入公共库，删除各自重复实现。运行包清单同步加入该文件（19 个文件）；仓库模式与解压运行包模式的两套完整冒烟测试均通过。
- 生成器精简：四套主题生成器统一暴露 `get_static()` / `get_animations()`，并共用 `make_theme.write_cursor_theme()` 输出流程；`source/build_theme_art.py` 直接读取生成器元数据，不再单独维护 Pixel Neko 清单；预览脚本合并为 `source/make_preview.py --theme <id|all>`（由原四个 `make_*_preview.py` 合并，旧文件已删除）；移除未使用的 `ImageFont` 导入。四套主题的 `theme.art` 与 12 张预览图哈希保持不变，C# 渲染与 Python 生成器仍逐字节一致。
- 发布包拆分：`source/package_release.py` 默认只生成**运行包**（3 个 `.bat`、`scripts/` 下安装/状态/卸载、共享运行库与两个 C# 工具、四套主题的 `theme.json` + `theme.art`、根 `使用说明.txt`、`LICENSE.txt`，共 19 个文件，压缩后约 29KB）；预览图、Python 美术源码、测试脚本、CI 与文档只在 GitHub 仓库里。传入 `--full` 仍可整仓打包。`scripts/test_installer.ps1` 新增 `-PackageRoot` 参数；CI 的 installer 作业会构建运行包、解压到临时目录并从那里跑完整冒烟测试。根 `使用说明.txt` 已改为运行包内自洽版本（移除对未随包附带文件的引用）。
- 新功能：**Pixel Neko 20 种配色，安装时现场生成**。`themes/pixel-neko/theme.json` 新增 `colorways`（20 项：名称、分组、默认、`accent` 及由 `make_theme.configure_palette` 派生好的「旧色 → 新色」`palette` 表）；仓库只保存默认像素模板与色板表，不预打包任何配色版光标文件，不因配色增加光标文件体积。
- 安装交互：`install.bat` 选择 Pixel Neko 后进入配色二级菜单（按分组列出 1–20，支持编号或 id，回车 = 默认草莓粉，`0` 返回主题选择，输错重输）；新增 `-Colorway <1-20|id>`，如 `.\install.bat 1 -Colorway sky`。不带 `-Colorway` 的 `.\install.bat 1` 仍直接使用默认草莓粉、不等待输入；对没有配色的主题传 `-Colorway` 或传入未知配色会明确报错。
- 改色引擎：新增 `scripts/Recolor.cs`，由 `install.ps1` 用 Windows 自带的 `Add-Type` 编译（无需 Python/Pillow），解析 `.cur` 的所有 32 位 BMP 条目与 `.ani` 的每一帧，仅替换像素颜色、不改变任何字节长度；默认配色跳过改色（逐字节与旧默认一致）。已用全部 19 套非默认配色 × 17 个光标文件与 `make_theme.py --accent` 生成结果逐字节比对一致。
- 状态与清理：安装时写入 `%LOCALAPPDATA%\PixelNekoSeries\state.json`（主题 + 配色）；`status.bat` 显示当前配色（如 `Pixel Neko · 天空蓝`）；`uninstall.bat` 随数据目录一并清理。方案名仍为 `Pixel Neko`，安装目录仍为 `Cursors\PixelNeko`，原始备份逻辑不变。
- 配色预览：`themes/pixel-neko/colorways.png`（按粉红 / 橙黄 / 青绿 / 蓝紫 / 中性分组）；README 中英文、根目录与主题使用说明新增 20 色表与用法。
- 校验：新增 `source/verify_colorways.py`（校验 20 项顺序、名称、分组、默认标记与色板表同生成器一致）；CI 增加配色校验步骤；`scripts/test_installer.ps1` 增加 `-Colorway sky` / `-Colorway 15` 安装、像素颜色断言、状态记录与默认配色逐字节恢复断言。

- **纯脚本安装（全部四套主题）**：仓库与发布包不再包含任何预生成的 `.cur` / `.ani` 文件；每套主题新增 `themes/<id>/theme.art`（纯文本模板：一张 ≤16 色调色板 + 31 帧 16×16 字符像素画，约 9.7KB/套），作为美术的安装时数据。`install.ps1` 默认调用新增的 `scripts/CursorBuilder.cs`（Windows 自带 `Add-Type` 编译，无需 Python/Pillow），按最近邻生成 32/48/64/96/128 五档静态光标与 32/48/64/96 四档动画帧并封装为 `.cur` / RIFF `.ani`；`-CursorsDir` 继续用于自定义/开发者目录。
- 渲染校验：新增 `source/build_theme_art.py`（从现有 Python 美术生成器刷新/检查模板）、`source/verify_render.py` 与 `scripts/render_theme.ps1`（校验安装器 C# 渲染的四套主题共 68 个文件与 Python 生成器逐字节一致）；`scripts/test_installer.ps1` 的 `-CursorsDir` 用例改为先渲染临时目录。CI 增加模板检查与 C# 渲染对照步骤。
- 仓库移除约 12.6MB 的预生成光标文件（`themes/*/cursors/` 现被 `.gitignore` 忽略，只作为运行 `make_*_theme.py` 时的本地开发中间产物）；README 中英文、根目录与四个主题的 `使用说明.txt` 全部更新为“模板 + 安装时生成”的说明（手动安装改为先用 Python 生成器导出参考文件）。Pixel Neko 的 20 种配色仍在默认模板生成之后按色板表改色。

## v1.0.2 — 2026-12-29

- 新增 GitHub Actions 工作流 `.github/workflows/verify.yml`：在 `windows-latest` 上检查光标的可复现生成、结构/热点/WinAPI 加载，并运行安装器冒烟测试。
- CI 升级到 `actions/checkout@v7` 与 `actions/setup-python@v7`（Node 24），消除 Node 20 弃用警告。
- CI 优化：同一分支/PR 的新推送自动取消旧运行（`concurrency`），忽略纯文档改动，固定 `pillow==12.3.0`，每个作业 `timeout-minutes: 15`。
- 修复安装后“鼠标属性 → 指针”的方案下拉框显示为“(无)”的问题：安装脚本把 `Scheme Source` 写为 `1`（命名方案），现在打开对话框会直接显示并选中 `Pixel Neko`；安装器冒烟测试同步断言 `Scheme Source == 1`。
- 新功能：**自定义主色配色**。`python source/make_theme.py --accent "#58C4DD" --out my-sky` 可按任意主色重新生成整套光标并自动派生高光、深色与动画渐变；`install.ps1 -CursorsDir <目录>`（`install.bat` 也会转发参数）可从自定义目录安装，无需覆盖仓库默认的 `cursors/`。
- 增强：`source/verify.py --dir <目录>` 可校验任意生成目录；在非 Windows 平台不再因导入 `ctypes.WinDLL` 而报错（自动跳过 WinAPI 加载检查）。
- 文案修正：README 与预览图把 Windows 11 中文界面里的“个人选择”误写为“人物选择”，已更正；安装器冒烟测试覆盖了 `-CursorsDir` 安装路径。
- 新功能：**状态自检** `status.ps1` / `status.bat` —— 检查光标文件完整性、方案名与 `Scheme Source`、17 个角色是否仍指向主题、原始备份是否存在；退出码 `0` 正常 / `1` 需要重新应用 / `2` 未安装 / `3` 文件缺失。安装器冒烟测试在安装后断言退出码 0、卸载后断言退出码 2。
- 增强：`make_theme.py --accent` 也支持预设名 `pink` / `sky` / `mint` / `lemon` / `lavender`，与对应 `#RRGGBB` 的生成结果逐字节一致。
- 整理脚本与上手体验：PowerShell 脚本统一移入 `scripts/`（`install.ps1` / `uninstall.ps1` / `status.ps1` / `test_installer.ps1`），根目录只保留三个 `.bat` 入口；新增根目录 `使用说明.txt` 与 README 顶部“快速开始”速查表，避免扩展名隐藏时不知道双击哪个文件。
- README 修订：中文与英文拆成两个独立文件（`README.md` 为中文、`README.en.md` 为 English，顶部互相跳转）；新增 Latest Release（v1.0.1）与 `main` 未发布改动的版本提示；Windows 10 明确标为未实测并同步修正平台徽章；把“自定义配色”提升为独立章节；固定 `pillow==12.3.0`；Releases 改为绝对链接；注明 `Unblock-File` 需在解压目录执行、纯文档提交不会触发 CI。
- 修复 `preview-anim.gif` 的排版错误：浅色/深色标签与背景错位（右侧浅色背景被标成“深色”导致白字几乎看不见、左下深色背景被标成“浅色”）。现在按“上排浅色、下排深色、两列分别为后台运行/忙”排列，标签与背景一致。
- 新主题 **Noir Neko · 高对比像素猫**（`themes/noir-neko/`）：原创黑白高对比画风，白色填充 + 黑色描边 + 琥珀黄点睛，配以青/灰动画点缀；同为 17 个指针角色、静态 5 档尺寸、2 个 8 帧动画；新增 `source/make_noir_theme.py`、`source/make_noir_preview.py` 与 `themes/noir-neko/preview.png` / `preview-anim.gif`。
- 仓库重构为多主题结构：各主题位于 `themes/<id>/`（含 `theme.json`、入口 `.bat`、`cursors/`、预览与说明）；共享脚本改为 `scripts/install.ps1 -Theme <id> | -ThemeDir <目录>` 支持安装/切换主题，`uninstall.ps1` 清理本系列全部主题并还原，`status.ps1` 自动识别当前生效主题。原始备份位置统一为 `%LOCALAPPDATA%\PixelNekoSeries\backup\cursors-original.reg`，并自动迁移旧版 `%LOCALAPPDATA%\PixelNeko\backup\cursors-original.reg`（保留原备份内容）。
- 工具链适配多主题：`verify.py --theme <id>`、`make_theme.py` / `make_preview.py` 输出改到 `themes/pixel-neko/`、CI 光标作业按主题矩阵校验、`test_installer.ps1` 依次安装两套主题并验证切换、重装、自检与卸载还原。README / 使用说明更新为双主题系列导航，并新增 `series-preview.png` 对比图。
- README 与预览改版：删除“仓库结构”章节；把“重新生成与验证”更名为“开发与验证”并折叠为 `<details>`；两张主题静态海报移除底部分帧条（1440×1480）；动图改为仅浅色背景的单动画（390×220）：Pixel Neko 展示“后台运行”，Noir Neko 展示“忙”；README 中两套主题的“大图 + 动图”并排成两列展示，删除不再使用的 `series-preview.png`。
- 安装入口与确认：根目录新增菜单式 `install.bat`（`scripts\install.ps1 -Menu`：`1` Pixel Neko / `2` Noir Neko / `0` 退出，标出当前生效项、非法输入自动重试）；`uninstall.bat` 增加 Y/N 确认（自动化可用 `-Yes` 跳过）；根目录统一为 `install.bat` / `uninstall.bat` / `status.bat`，删除各主题文件夹里的 `.bat`；主题 `theme.json` 增加 `order` / `description` 字段。
- 简化安装命令：根目录 `install.bat` 转发参数，`.\install.bat 2` 直接切换到 Noir Neko、`.\install.bat 1` 切回 Pixel Neko，也接受 `noir-neko` / `pixel-neko` 或 `noir` / `pixel` 别名；无参数仍显示菜单。自定义配色命令简化为 `.\install.bat 1 -CursorsDir .\my-sky`；长 PowerShell 调用只保留给开发 / 自动化。
- 效果图重做：每主题改为简洁的主视觉动图（1280×640，浅色背景：大标题 + 英文 tagline + 吉祥物 + 5 个代表光标 + 单个动效；Pixel Neko 动「后台运行」，Noir Neko 动「忙」）；新增浅色底的 `roles.png`（17 个角色、中文标签、长标签换行）作为全部角色一览；移除旧的双色 17 格大海报与独立动画区，README 直接并排两张主视觉动图并链接 `roles.png`。
- README 文案精简：去掉编排/展示说明与重复的规格叙述，只保留主题介绍、安装与切换、注意事项、角色对照、自定义配色、开发验证与许可等对了解和使用项目有帮助的内容。
- 新主题 **Cyber Neko · 赛博霓虹猫**（`themes/cyber-neko/`，菜单 3）：深靛机体 + 霓虹青描边 + 荧光品红 / 酸橙点缀的赛博风格，17 个角色、多尺寸、2 个 8 帧动画与深色主视觉动图 / 角色一览。
- 新主题 **Vapor Neko · 落日蒸汽波猫**（`themes/vapor-neko/`，菜单 4）：落日粉→橙→紫渐变填充 + 深紫描边 + 电光青点缀，17 个角色、多尺寸、2 个 8 帧动画与主视觉动图 / 角色一览。
- 新增 `source/make_cyber_theme.py` / `make_cyber_preview.py`、`source/make_vapor_theme.py` / `make_vapor_preview.py`；`verify.py` 与 CI 矩阵扩展到 4 套主题，安装菜单自动显示 4 个选项，README / 使用说明同步为四主题。

## v1.0.1 — 2026-12-29

### 修复
- **光标热点（hotspot）**：对称光标（精确选择、文本选择、不可用、各方向调整大小、移动、人物选择、忙）的热点由 `7.5` 改为 16px 网格的真正中心 `8.0`，32/48/64/96/128 五档缩放后不再偏左上；位置选择 Pin 的热点移到针尖底部。
- **即时刷新失败误报**：安装/卸载脚本原先用 `SPIF_UPDATEINIFILE | SPIF_SENDCHANGE`（0x0003）调用 `SPI_SETCURSORS`，在 Windows 11 24H2 上会返回 `FALSE` 并打印“刷新失败”警告；现改为 `SPIF_SENDCHANGE`（失败时回退到无标志调用），卸载脚本也会检查刷新结果并警告。
- **Release 压缩包漂移**：新增 `source/package_release.py`，按 `git ls-files` 打包；不再混入临时脚本，并包含 `.gitattributes` / `.gitignore`。
- `reg.exe` 导出/导入的输出改为捕获到变量，失败时带入错误信息，不再产生 stderr 噪音。

### 新增
- `source/verify.py`：增加文件清单校验、每个尺寸的热点坐标断言、动画帧热点断言。
- `source/test_installer.ps1`：安装 → 重装（备份不被覆盖）→ 卸载（角色/默认值/Scheme Source 逐项还原、文件与备份目录清理）冒烟测试。
- 校验与冒烟测试脚本均可直接接入 CI（`python source/verify.py`、`source/test_installer.ps1`）。

### 验证
- 在 Windows 11 24H2（build 26100）真机执行安装、重装、卸载闭环，并通过 WinAPI `LoadCursor + GetIconInfo` 读取系统实际使用的光标位图，确认识别到 Pixel Neko 的粉色箭头/文本/十字/忙/手型，且热点在修复后为正确值。

## v1.0.0 — 2026-12-29

- 首个公开版本：17 个指针角色、静态 5 档尺寸（32/48/64/96/128）、2 个 8 帧动画光标、浅色/深色背景适配、每用户安装与备份还原脚本、MIT 许可。
