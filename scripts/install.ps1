<#
  Pixel Neko 系列指针主题 - 安装脚本（当前用户，无需管理员）
  由主题文件夹里的 install.bat 调用；也可以手动运行：
    powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\install.ps1 -Theme pixel-neko
    powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\install.ps1 -ThemeDir .\themes\noir-neko [-CursorsDir <目录>]
#>
param(
  [string]$Theme = '',
  [string]$ThemeDir = '',
  [string]$CursorsDir = ''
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

if (-not [string]::IsNullOrWhiteSpace($ThemeDir)) {
  $themeDir = $ThemeDir
  if (-not [System.IO.Path]::IsPathRooted($themeDir)) { $themeDir = Join-Path (Get-Location).Path $themeDir }
  $themeDir = [System.IO.Path]::GetFullPath($themeDir)
} elseif (-not [string]::IsNullOrWhiteSpace($Theme)) {
  if ($Theme -notmatch '^[a-z0-9-]+$') { throw "无效的主题 ID：$Theme" }
  $themeDir = Join-Path $root "themes\$Theme"
} else {
  throw '请通过主题文件夹里的 install.bat 运行，或传入 -Theme <id> / -ThemeDir <目录>。'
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

if ([string]::IsNullOrWhiteSpace($CursorsDir)) {
  $src = Join-Path $themeDir 'cursors'
} else {
  $src = $CursorsDir
  if (-not [System.IO.Path]::IsPathRooted($src)) { $src = Join-Path (Get-Location).Path $src }
  $src = [System.IO.Path]::GetFullPath($src)
}
if (-not (Test-Path -LiteralPath $src -PathType Container)) { throw "找不到光标文件夹：$src" }
foreach ($file in $roles.Values) {
  if (-not (Test-Path -LiteralPath (Join-Path $src $file) -PathType Leaf)) { throw "缺少光标文件：$file（目录：$src）" }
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

# 2. 复制光标文件
New-Item -ItemType Directory -Path $dest -Force | Out-Null
Copy-Item -Path (Join-Path $src '*') -Destination $dest -Force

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

# 4. 让系统立即重新加载指针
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

Write-Host ''
Write-Host "$displayName 指针主题已应用！"
Write-Host "光标文件：$dest"
Write-Host '想切换主题：打开 themes 文件夹，进入另一主题并双击它的 install.bat。'
Write-Host '想还原：运行任意主题文件夹里的 uninstall.bat。'
Write-Host '提示：Windows 11 设置里的“指针颜色/大小”只作用于系统自带光标；调整后若变回默认，再运行一次 install.bat 即可。'
