<#
  Pixel Neko 系列指针主题 - 安装脚本（当前用户，无需管理员）
  默认从主题文件夹里的 theme.art 像素模板现场生成 17 个光标文件（无需 Python，也不依赖预生成的 .cur/.ani）；
  传入 -CursorsDir 时改为复制自定义目录（例如 make_theme.py --accent 生成的目录）。
  通常由根目录的 install.bat 调用：
    .\install.bat              显示菜单（1 Pixel Neko / 2 Noir Neko / 3 Cyber Neko / 4 Vapor Neko / 0 退出）
    .\install.bat 1            直接切换到 Pixel Neko；有配色的主题会先询问配色
    .\install.bat 1 -Colorway sky   直接安装 Pixel Neko 的天空蓝配色（也接受 1–20 编号）
    .\install.bat 2|3|4        直接切换到其他主题（主题 ID 或别名也认）
  也可以直接运行（开发 / 自动化）：
    powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\install.ps1 -Menu
    powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\install.ps1 -Theme <1|2|别名|id> [-Colorway <1-20|id>] [-CursorsDir <目录>]
    powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\install.ps1 -ThemeDir .\themes\noir-neko [-Colorway <1-20|id>] [-CursorsDir <目录>]
#>
param(
  [string]$Theme = '',
  [string]$ThemeDir = '',
  [string]$CursorsDir = '',
  [string]$Colorway = '',
  [switch]$Menu
)
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot

$roles = [ordered]@{
  'Arrow'       = 'neko_arrow.cur'
  'Help'        = 'neko_help.cur'
  'AppStarting' = 'neko_working.ani'
  'Wait'        = 'neko_busy.ani'
  'Crosshair'   = 'neko_crosshair.cur'
  'IBeam'       = 'neko_ibeam.cur'
  'NWPen'       = 'neko_pen.cur'
  'No'          = 'neko_unavailable.cur'
  'SizeNS'      = 'neko_ns.cur'
  'SizeWE'      = 'neko_we.cur'
  'SizeNWSE'    = 'neko_nwse.cur'
  'SizeNESW'    = 'neko_nesw.cur'
  'SizeAll'     = 'neko_move.cur'
  'UpArrow'     = 'neko_up.cur'
  'Hand'        = 'neko_hand.cur'
  'Pin'         = 'neko_pin.cur'
  'Person'      = 'neko_person.cur'
}

function Invoke-RegExe {
  param([string[]]$Arguments)
  $prevEap = $ErrorActionPreference
  $ErrorActionPreference = 'Continue'
  try {
    $output = & reg.exe @Arguments 2>&1 | ForEach-Object { "$_" }
    $exitCode = $LASTEXITCODE
  } finally {
    $ErrorActionPreference = $prevEap
  }
  if ($exitCode -ne 0) { throw ($output -join ' ') }
  return $output
}

function Get-ThemeList {
  $themesRoot = Join-Path $root 'themes'
  $list = @()
  if (Test-Path -LiteralPath $themesRoot -PathType Container) {
    Get-ChildItem -LiteralPath $themesRoot -Directory | ForEach-Object {
      $mf = Join-Path $_.FullName 'theme.json'
      if (Test-Path -LiteralPath $mf -PathType Leaf) {
        try {
          $m = Get-Content -LiteralPath $mf -Raw -Encoding UTF8 | ConvertFrom-Json
          if ([string]::IsNullOrWhiteSpace([string]$m.id) -or [string]::IsNullOrWhiteSpace([string]$m.schemeName) -or [string]::IsNullOrWhiteSpace([string]$m.installDir)) { return }
          $order = 99
          if ($null -ne $m.order) { $order = [int]$m.order }
          $list += [pscustomobject]@{ Dir = $_.FullName; Meta = $m; Order = $order; Id = [string]$m.id }
        } catch { }
      }
    }
  }
  return @($list | Sort-Object Order, Id)
}

function Get-ColorwayList {
  param($Meta)
  if ($null -eq $Meta.colorways) { return @() }
  return @($Meta.colorways)
}

function Get-DefaultColorway {
  param($Meta)
  $list = @(Get-ColorwayList $Meta)
  foreach ($c in $list) { if ($c.default -eq $true) { return $c } }
  if ($list.Count -gt 0) { return $list[0] }
  return $null
}

function Resolve-Colorway {
  param($Meta, [string]$Value)
  $list = @(Get-ColorwayList $Meta)
  $v = $Value.Trim()
  if ([string]::IsNullOrWhiteSpace($v)) { return Get-DefaultColorway $Meta }
  $idx = 0
  if ([int]::TryParse($v, [ref]$idx)) {
    if ($idx -ge 1 -and $idx -le $list.Count) { return $list[$idx - 1] }
    return $null
  }
  foreach ($c in $list) {
    if (([string]$c.id).ToLowerInvariant() -eq $v.ToLowerInvariant() -or ([string]$c.name) -eq $v) { return $c }
  }
  return $null
}

function Get-ColorwayHint {
  param($Meta)
  $list = @(Get-ColorwayList $Meta)
  $parts = @()
  for ($i = 0; $i -lt $list.Count; $i++) { $parts += ("" + ($i + 1) + "=" + [string]$list[$i].id) }
  return ($parts -join '，')
}

function Get-SavedState {
  $p = Join-Path $env:LOCALAPPDATA 'PixelNekoSeries\state.json'
  if (-not (Test-Path -LiteralPath $p -PathType Leaf)) { return $null }
  try { return (Get-Content -LiteralPath $p -Raw -Encoding UTF8 | ConvertFrom-Json) } catch { return $null }
}

$chosenColorway = $null

if ($Menu) {
  $themes = @(Get-ThemeList)
  if ($themes.Count -eq 0) { throw 'themes 文件夹里没有可用的主题（缺少 theme.json）。' }
  $regKey = [Microsoft.Win32.Registry]::CurrentUser.OpenSubKey('Control Panel\Cursors')
  $currentScheme = ''
  if ($null -ne $regKey) {
    try { $currentScheme = [string]$regKey.GetValue('') } finally { $regKey.Close() }
  }
  $savedState = Get-SavedState
  $selected = $null
  while ($true) {
    Write-Host ''
    Write-Host 'Pixel Neko Series 安装器'
    Write-Host '请选择要安装 / 切换的主题：'
    for ($i = 0; $i -lt $themes.Count; $i++) {
      $num = $i + 1
      $t = $themes[$i]
      $desc = ''
      if ($null -ne $t.Meta.description -and -not [string]::IsNullOrWhiteSpace([string]$t.Meta.description)) { $desc = ' · ' + [string]$t.Meta.description }
      $mark = ''
      if ($currentScheme -and $currentScheme -eq [string]$t.Meta.schemeName) {
        $mark = '   ← 当前生效'
        $cwList = @(Get-ColorwayList $t.Meta)
        if ($cwList.Count -gt 0) {
          $cwNow = $null
          if ($null -ne $savedState -and [string]$savedState.theme -eq [string]$t.Meta.id -and -not [string]::IsNullOrWhiteSpace([string]$savedState.colorway)) { $cwNow = Resolve-Colorway $t.Meta ([string]$savedState.colorway) }
          if ($null -eq $cwNow) { $cwNow = Get-DefaultColorway $t.Meta }
          if ($null -ne $cwNow) { $mark += ' · 配色：' + [string]$cwNow.name }
        }
      }
      Write-Host ("  [" + $num + "] " + [string]$t.Meta.displayName + $desc + $mark)
    }
    Write-Host '  [0] 退出'
    $choice = Read-Host '请输入编号'
    if ($null -eq $choice) { Write-Host '未读取到输入，已取消。'; exit 1 }
    $choice = $choice.Trim()
    if ($choice -eq '0') { Write-Host '已取消。'; exit 0 }
    $idx = 0
    if ([int]::TryParse($choice, [ref]$idx) -and $idx -ge 1 -and $idx -le $themes.Count) {
      $selected = $themes[$idx - 1]
    } else {
      Write-Host ("输入无效，请输入 0 到 " + $themes.Count + " 之间的编号。")
      continue
    }
    $cwList = @(Get-ColorwayList $selected.Meta)
    if ($cwList.Count -gt 0) {
      $defaultCw = Get-DefaultColorway $selected.Meta
      $defaultName = [string]$defaultCw.name
      $picked = $null
      while ($true) {
        Write-Host ''
        Write-Host ("" + [string]$selected.Meta.displayName + " · 请选择配色（直接回车 = 默认：" + $defaultName + "）：")
        $groups = [ordered]@{}
        foreach ($c in $cwList) {
          $g = [string]$c.group
          if ([string]::IsNullOrWhiteSpace($g)) { $g = '其他' }
          if (-not $groups.Contains($g)) { $groups[$g] = New-Object System.Collections.Generic.List[object] }
          $groups[$g].Add($c)
        }
        $n = 1
        foreach ($g in $groups.Keys) {
          $parts = @()
          foreach ($c in $groups[$g]) {
            $label = ("" + $n + " " + [string]$c.name)
            if ($c.default -eq $true) { $label += '（默认）' }
            $parts += $label
            $n++
          }
          Write-Host ("  " + $g + "： " + ($parts -join '   '))
        }
        Write-Host ("  输入 1–" + $cwList.Count + " 编号或 id（如 sky）；0 返回主题选择。")
        $ans = Read-Host '配色'
        if ($null -eq $ans -or [string]::IsNullOrWhiteSpace($ans)) { $picked = Get-DefaultColorway $selected.Meta; break }
        $ans = $ans.Trim()
        if ($ans -eq '0') { $selected = $null; break }
        $found = Resolve-Colorway $selected.Meta $ans
        if ($null -eq $found) {
          Write-Host ("无效的配色：" + $ans + "。可用：" + (Get-ColorwayHint $selected.Meta))
          continue
        }
        $picked = $found
        break
      }
      if ($null -eq $selected) { continue }
      $chosenColorway = $picked
    }
    break
  }
  $themeDir = $selected.Dir
} elseif (-not [string]::IsNullOrWhiteSpace($ThemeDir)) {
  $themeDir = $ThemeDir
  if (-not [System.IO.Path]::IsPathRooted($themeDir)) { $themeDir = Join-Path (Get-Location).Path $themeDir }
  $themeDir = [System.IO.Path]::GetFullPath($themeDir)
} elseif (-not [string]::IsNullOrWhiteSpace($Theme)) {
  $alias = $Theme.Trim().ToLowerInvariant()
  $aliases = @{
    '1' = 'pixel-neko'; 'pixel' = 'pixel-neko'; 'pink' = 'pixel-neko'; 'pixel-neko' = 'pixel-neko'
    '2' = 'noir-neko';  'noir' = 'noir-neko';  'noir-neko' = 'noir-neko'
    '3' = 'cyber-neko'; 'cyber' = 'cyber-neko'; 'cyber-neko' = 'cyber-neko'
    '4' = 'vapor-neko'; 'vapor' = 'vapor-neko'; 'vapor-neko' = 'vapor-neko'
  }
  if ($aliases.ContainsKey($alias)) { $Theme = $aliases[$alias] }
  if ($Theme -notmatch '^[a-z0-9-]+$') { throw "无效的主题：$Theme（请输入 1–4，或 pixel-neko / noir-neko / cyber-neko / vapor-neko）" }
  $themeDir = Join-Path $root "themes\$Theme"
  if (-not (Test-Path -LiteralPath $themeDir -PathType Container)) { throw "找不到主题：$Theme（请输入 1–4，或 pixel-neko / noir-neko / cyber-neko / vapor-neko）" }
} else {
  throw '请通过根目录的 install.bat 运行，或传入 -Menu / -Theme <1|2|别名|id> / -ThemeDir <目录>。'
}
$metaFile = Join-Path $themeDir 'theme.json'
if (-not (Test-Path -LiteralPath $metaFile -PathType Leaf)) { throw "找不到主题元数据：$metaFile" }
$meta = Get-Content -LiteralPath $metaFile -Raw -Encoding UTF8 | ConvertFrom-Json
foreach ($field in 'id','displayName','schemeName','installDir') {
  if ([string]::IsNullOrWhiteSpace([string]$meta.$field)) { throw "theme.json 缺少字段：$field" }
}
$ThemeName = [string]$meta.schemeName
$installDirName = [string]$meta.installDir
$displayName = [string]$meta.displayName

# 解析并校验配色（菜单模式已经在上面选好；命令行模式在这里解析）
$colorwayList = @(Get-ColorwayList $meta)
if (-not $Menu) {
  if (-not [string]::IsNullOrWhiteSpace($Colorway)) {
    if ($colorwayList.Count -eq 0) { throw "主题 $displayName 没有可选配色（-Colorway 仅适用于支持配色的主题）。" }
    $chosenColorway = Resolve-Colorway $meta $Colorway
    if ($null -eq $chosenColorway) { throw "找不到配色：$Colorway。可用配色编号/ID：" + (Get-ColorwayHint $meta) }
  } elseif ($colorwayList.Count -gt 0) {
    $chosenColorway = Get-DefaultColorway $meta
  }
}
$colorwayId = ''
$colorwayName = ''
if ($null -ne $chosenColorway) {
  $colorwayId = [string]$chosenColorway.id
  $colorwayName = [string]$chosenColorway.name
  if ([string]::IsNullOrWhiteSpace($colorwayId)) { throw '所选配色缺少 id。' }
}

$useTemplate = [string]::IsNullOrWhiteSpace($CursorsDir)
$artFile = ''
if ($useTemplate) {
  $artFile = Join-Path $themeDir 'theme.art'
  if (-not (Test-Path -LiteralPath $artFile -PathType Leaf)) { throw "找不到主题像素模板：$artFile" }
} else {
  $src = $CursorsDir
  if (-not [System.IO.Path]::IsPathRooted($src)) { $src = Join-Path (Get-Location).Path $src }
  $src = [System.IO.Path]::GetFullPath($src)
  if (-not (Test-Path -LiteralPath $src -PathType Container)) { throw "找不到光标文件夹：$src" }
  foreach ($file in $roles.Values) {
    if (-not (Test-Path -LiteralPath (Join-Path $src $file) -PathType Leaf)) { throw "缺少光标文件：$file（目录：$src）" }
  }
}

$dest = Join-Path $env:LOCALAPPDATA "Microsoft\Windows\Cursors\$installDirName"
$dataDir = Join-Path $env:LOCALAPPDATA 'PixelNekoSeries'
$backupDir = Join-Path $dataDir 'backup'
$backupFile = Join-Path $backupDir 'cursors-original.reg'
$legacyDataDir = Join-Path $env:LOCALAPPDATA 'PixelNeko'
$legacyBackup = Join-Path $legacyDataDir 'backup\cursors-original.reg'

# 1. 首次安装前备份（所有主题共用一份；自动迁移旧版 PixelNeko 路径下的备份）
if (-not (Test-Path -LiteralPath $backupFile -PathType Leaf)) {
  New-Item -ItemType Directory -Path $backupDir -Force | Out-Null
  if (Test-Path -LiteralPath $legacyBackup -PathType Leaf) {
    Copy-Item -LiteralPath $legacyBackup -Destination $backupFile -Force
    Write-Host "已沿用旧版原始指针备份：$backupFile"
  } else {
    try { Invoke-RegExe @('export', 'HKCU\Control Panel\Cursors', $backupFile, '/y') | Out-Null }
    catch { throw "备份当前指针设置失败，已中止安装：$($_.Exception.Message)" }
    Write-Host "已备份当前指针设置：$backupFile"
  }
} else {
  Write-Host "已存在原始指针备份，本次不覆盖：$backupFile"
}
if (Test-Path -LiteralPath $legacyDataDir) { Remove-Item -LiteralPath $legacyDataDir -Recurse -Force -ErrorAction SilentlyContinue }

# 2. 生成（或复制自定义目录的）光标文件；若选了非默认配色，按配色表在目标目录里现场改色
New-Item -ItemType Directory -Path $dest -Force | Out-Null
if ($useTemplate) {
  if (-not ('PixelNeko.CursorBuilder' -as [type])) { Add-Type -Path (Join-Path $PSScriptRoot 'CursorBuilder.cs') }
  $built = [PixelNeko.CursorBuilder]::Build($artFile, $dest, $displayName)
  if ($built -ne $roles.Count) { throw "生成光标数量不符：$built（应为 $($roles.Count)）" }
  foreach ($file in $roles.Values) {
    if (-not (Test-Path -LiteralPath (Join-Path $dest $file) -PathType Leaf)) { throw "生成光标失败：缺少 $file" }
  }
  Write-Host "已按像素模板现场生成 $($roles.Count) 个光标文件。"
} else {
  Copy-Item -Path (Join-Path $src '*') -Destination $dest -Force
}
if ($null -ne $chosenColorway -and $null -ne $chosenColorway.palette) {
  $props = @($chosenColorway.palette.PSObject.Properties)
  if ($props.Count -eq 0) { throw "配色 $colorwayId 缺少 palette 数据。" }
  if (-not ('PixelNeko.Recolor' -as [type])) { Add-Type -Path (Join-Path $PSScriptRoot 'Recolor.cs') }
  $from = New-Object System.Collections.Generic.List[int]
  $to = New-Object System.Collections.Generic.List[int]
  foreach ($prop in $props) {
    $k = ([string]$prop.Name).TrimStart('#')
    $v = ([string]$prop.Value).TrimStart('#')
    if ($k -notmatch '^[0-9A-Fa-f]{6}$' -or $v -notmatch '^[0-9A-Fa-f]{6}$') { throw "配色 $colorwayId 的 palette 含无效颜色：$($prop.Name) -> $($prop.Value)" }
    $from.Add([Convert]::ToInt32($k, 16))
    $to.Add([Convert]::ToInt32($v, 16))
  }
  $fa = $from.ToArray(); $ta = $to.ToArray()
  foreach ($f in (Get-ChildItem -LiteralPath $dest -File)) {
    $bytes = [System.IO.File]::ReadAllBytes($f.FullName)
    if ($f.Extension -ieq '.ani') { $newBytes = [PixelNeko.Recolor]::Ani($bytes, $fa, $ta) } else { $newBytes = [PixelNeko.Recolor]::Cur($bytes, $fa, $ta) }
    if ($newBytes.Length -ne $bytes.Length) { throw "改色后文件大小变化：$($f.Name)" }
    [System.IO.File]::WriteAllBytes($f.FullName, $newBytes)
  }
  Write-Host "已按「$colorwayName」配色现场生成光标文件。"
}

# 3. 写入 HKCU\Control Panel\Cursors 并注册方案名
$key = [Microsoft.Win32.Registry]::CurrentUser.OpenSubKey('Control Panel\Cursors', $true)
if ($null -eq $key) { throw '无法打开注册表项 HKCU\Control Panel\Cursors' }
try {
  $key.SetValue('', $ThemeName, [Microsoft.Win32.RegistryValueKind]::String)
  $paths = New-Object System.Collections.Generic.List[string]
  foreach ($role in $roles.Keys) {
    $full = Join-Path $dest $roles[$role]
    $key.SetValue($role, $full, [Microsoft.Win32.RegistryValueKind]::String)
    $paths.Add($full)
  }
  # 1 = named custom scheme. With 2 the cursors work, but Mouse Properties shows "(无)".
  $key.SetValue('Scheme Source', 1, [Microsoft.Win32.RegistryValueKind]::DWord)
} finally {
  $key.Close()
}
$schemes = [Microsoft.Win32.Registry]::CurrentUser.CreateSubKey('Control Panel\Cursors\Schemes')
try {
  $schemes.SetValue($ThemeName, ($paths -join ','), [Microsoft.Win32.RegistryValueKind]::String)
} finally {
  $schemes.Close()
}

# 4. 记录当前主题与配色，供 status.bat 显示
New-Item -ItemType Directory -Path $dataDir -Force | Out-Null
$stateObj = [ordered]@{
  theme = [string]$meta.id
  themeName = $displayName
  colorway = $colorwayId
  colorwayName = $colorwayName
  updatedAt = (Get-Date).ToString('o')
}
$stateJson = $stateObj | ConvertTo-Json
[System.IO.File]::WriteAllText((Join-Path $dataDir 'state.json'), $stateJson, (New-Object System.Text.UTF8Encoding($false)))

# 5. 让系统立即重新加载指针
$signature = @'
using System;
using System.Runtime.InteropServices;
namespace PixelNeko {
  public static class Native {
    [DllImport("user32.dll", SetLastError = true)]
    public static extern bool SystemParametersInfo(uint uiAction, uint uiParam, IntPtr pvParam, uint fWinIni);
    public static bool RefreshCursors() {
      if (SystemParametersInfo(0x0057, 0, IntPtr.Zero, 0x0002)) return true;
      return SystemParametersInfo(0x0057, 0, IntPtr.Zero, 0x0000);
    }
  }
}
'@
if (-not ('PixelNeko.Native' -as [type])) { Add-Type -TypeDefinition $signature }
if (-not [PixelNeko.Native]::RefreshCursors()) {
  Write-Warning '已写入设置，但立即刷新指针失败；注销或重启后会生效。'
}

$appliedLabel = $displayName
if (-not [string]::IsNullOrWhiteSpace($colorwayName)) { $appliedLabel = $displayName + ' · ' + $colorwayName }
Write-Host ''
Write-Host "$appliedLabel 指针主题已应用！"
Write-Host "光标文件：$dest"
Write-Host '想切换主题或配色：再运行根目录的 install.bat，按菜单选择即可。'
Write-Host '想还原：运行根目录的 uninstall.bat。'
Write-Host '提示：Windows 11 设置里的“指针颜色/大小”只作用于系统自带光标；调整后若变回默认，再运行一次 install.bat 即可。'
