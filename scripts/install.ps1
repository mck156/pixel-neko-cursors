<#
  Pixel Neko 像素猫指针主题 - 安装脚本（当前用户，无需管理员）
  双击 install.bat 即可；也可在 PowerShell 中运行：
    powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\install.ps1 [-CursorsDir <目录>]
#>
param(
  [string]$CursorsDir = ''
)
$ErrorActionPreference = 'Stop'
$ThemeName = 'Pixel Neko'
if ([string]::IsNullOrWhiteSpace($CursorsDir)) {
  $src = Join-Path (Split-Path -Parent $PSScriptRoot) 'cursors'
} else {
  $src = $CursorsDir
  if (-not [System.IO.Path]::IsPathRooted($src)) { $src = Join-Path (Get-Location).Path $src }
  $src = [System.IO.Path]::GetFullPath($src)
}
if (-not (Test-Path -LiteralPath $src -PathType Container)) { throw "找不到光标文件夹：$src" }
$dest = Join-Path $env:LOCALAPPDATA 'Microsoft\Windows\Cursors\PixelNeko'
$backupDir = Join-Path $env:LOCALAPPDATA 'PixelNeko\backup'
$backupFile = Join-Path $backupDir 'cursors-original.reg'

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

# 角色 -> 光标文件（顺序与 Windows 方案列表一致）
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

# 1. 检查文件
foreach ($file in $roles.Values) {
  $path = Join-Path $src $file
  if (-not (Test-Path -LiteralPath $path -PathType Leaf)) {
    throw "缺少光标文件：$file（请确认 cursors 文件夹与脚本在同一目录）"
  }
}

# 2. 首次安装前备份当前指针设置
if (-not (Test-Path -LiteralPath $backupFile)) {
  New-Item -ItemType Directory -Path $backupDir -Force | Out-Null
  try { Invoke-RegExe @('export', 'HKCU\Control Panel\Cursors', $backupFile, '/y') | Out-Null }
  catch { throw "备份当前指针设置失败，已中止安装：$($_.Exception.Message)" }
  Write-Host "已备份当前指针设置：$backupFile"
} else {
  Write-Host "已存在原始指针备份，本次不覆盖：$backupFile"
}

# 3. 复制光标文件
New-Item -ItemType Directory -Path $dest -Force | Out-Null
Copy-Item -Path (Join-Path $src '*') -Destination $dest -Force

# 4. 写入 HKCU\Control Panel\Cursors 并注册方案名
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
  # 1 = named custom scheme from the Schemes key. With 2 the cursor roles work, but Mouse Properties shows the scheme as "(无)".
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

# 5. 让系统立即重新加载指针
$signature = @'
using System;
using System.Runtime.InteropServices;
namespace PixelNeko {
  public static class Native {
    [DllImport("user32.dll", SetLastError = true)]
    public static extern bool SystemParametersInfo(uint uiAction, uint uiParam, IntPtr pvParam, uint fWinIni);
    public static bool RefreshCursors() {
      // SPIF_SENDCHANGE only: passing SPIF_UPDATEINIFILE makes SPI_SETCURSORS return FALSE on Windows 11 24H2.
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
Write-Host 'Pixel Neko 像素猫指针主题已应用！'
Write-Host "光标文件：$dest"
Write-Host '如果想换回原来的指针：运行 uninstall.bat，或在 控制面板 > 鼠标 > 指针 里选择 Windows 默认。'
Write-Host '提示：Windows 11 设置里的“指针颜色/大小”只作用于系统自带光标；调整后若变回默认，再运行一次 install.bat 即可。'
