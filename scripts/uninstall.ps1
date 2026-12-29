<#
  Pixel Neko 系列指针主题 - 卸载/还原脚本（当前用户，无需管理员）
  还原安装系列中任意主题之前的指针设置，并清理所有主题的光标文件与方案注册。
  默认会先询问 Y/N 确认；传入 -Yes 可跳过确认（测试 / 自动化用）。
#>
param(
  [switch]$Yes
)
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$themesRoot = Join-Path $root 'themes'
$dataDir = Join-Path $env:LOCALAPPDATA 'PixelNekoSeries'
$backupFile = Join-Path $dataDir 'backup\cursors-original.reg'
$legacyDataDir = Join-Path $env:LOCALAPPDATA 'PixelNeko'
$legacyBackup = Join-Path $legacyDataDir 'backup\cursors-original.reg'
$roleNames = @('Arrow','Help','AppStarting','Wait','Crosshair','IBeam','NWPen','No',
               'SizeNS','SizeWE','SizeNWSE','SizeNESW','SizeAll','UpArrow','Hand','Pin','Person')

if (-not $Yes) {
  $answer = Read-Host '将还原安装前的指针设置并清理本系列全部主题文件，确定继续吗？(Y/N)'
  if ($null -eq $answer) { Write-Host '已取消。'; exit 0 }
  if ($answer.Trim() -notmatch '(?i)^(y|yes|是)$') { Write-Host '已取消。'; exit 0 }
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

# 发现仓库里的所有主题
$themes = @()
if (Test-Path -LiteralPath $themesRoot -PathType Container) {
  Get-ChildItem -LiteralPath $themesRoot -Directory | ForEach-Object {
    $mf = Join-Path $_.FullName 'theme.json'
    if (Test-Path -LiteralPath $mf -PathType Leaf) {
      try {
        $meta = Get-Content -LiteralPath $mf -Raw -Encoding UTF8 | ConvertFrom-Json
        if ($meta.installDir -and $meta.schemeName) { $themes += $meta }
      } catch { }
    }
  }
}

# 1. 先清掉本系列写入的角色值（指向任一主题的目标目录），再删方案名
try {
  $key = [Microsoft.Win32.Registry]::CurrentUser.OpenSubKey('Control Panel\Cursors', $true)
  if ($null -ne $key) {
    foreach ($role in $roleNames) {
      $val = [string]$key.GetValue($role, $null)
      if (-not [string]::IsNullOrWhiteSpace($val)) {
        foreach ($meta in $themes) {
          $pattern = '*\Cursors\' + [string]$meta.installDir + '\*'
          if ($val -like $pattern) { $key.DeleteValue($role, $false); break }
        }
      }
    }
    $key.Close()
  }
  $schemes = [Microsoft.Win32.Registry]::CurrentUser.OpenSubKey('Control Panel\Cursors\Schemes', $true)
  if ($null -ne $schemes) {
    foreach ($meta in $themes) { $schemes.DeleteValue([string]$meta.schemeName, $false) }
    if ($schemes.ValueCount -eq 0 -and $schemes.SubKeyCount -eq 0) {
      $schemes.Close()
      [Microsoft.Win32.Registry]::CurrentUser.DeleteSubKey('Control Panel\Cursors\Schemes', $false)
    } else { $schemes.Close() }
  }
} catch { Write-Warning "清理注册表值时出现问题：$($_.Exception.Message)" }

# 2. 还原原始指针设置（优先新备份位置，其次旧版路径）
$restoreFile = $null
if (Test-Path -LiteralPath $backupFile -PathType Leaf) { $restoreFile = $backupFile }
elseif (Test-Path -LiteralPath $legacyBackup -PathType Leaf) { $restoreFile = $legacyBackup }

$restored = $false
if ($null -ne $restoreFile) {
  try { Invoke-RegExe @('import', $restoreFile) | Out-Null }
  catch { throw "恢复原始指针设置失败：$restoreFile（$($_.Exception.Message)）" }
  $restored = $true
} else {
  Write-Warning '未找到安装前的备份；已移除本系列主题的角色设置，指针将回落到系统默认值。'
}

# 3. 立即刷新指针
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
  Write-Warning '已恢复注册表设置，但立即刷新指针失败；注销或重启后会生效。'
}

# 4. 删除所有主题已安装的文件与备份目录
foreach ($meta in $themes) {
  $dest = Join-Path $env:LOCALAPPDATA "Microsoft\Windows\Cursors\$([string]$meta.installDir)"
  if (Test-Path -LiteralPath $dest) { Remove-Item -LiteralPath $dest -Recurse -Force }
}
if ($restored) {
  if (Test-Path -LiteralPath $dataDir) { Remove-Item -LiteralPath $dataDir -Recurse -Force }
  if (Test-Path -LiteralPath $legacyDataDir) { Remove-Item -LiteralPath $legacyDataDir -Recurse -Force }
}

Write-Host ''
if ($restored) { Write-Host '已还原安装本系列主题之前的指针设置。' }
else { Write-Host '已卸载本系列主题（没有可用的安装前备份）。' }
Write-Host '如果指针仍显示异常，请在 设置 > 辅助功能 > 鼠标指针和触控 中重新选择一次指针样式，或注销后重新登录。'
