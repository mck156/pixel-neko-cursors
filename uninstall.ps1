<#
  Pixel Neko 像素猫指针主题 - 卸载/还原脚本（当前用户，无需管理员）
  双击 uninstall.bat 即可。
#>
$ErrorActionPreference = 'Stop'
$dest = Join-Path $env:LOCALAPPDATA 'Microsoft\Windows\Cursors\PixelNeko'
$dataDir = Join-Path $env:LOCALAPPDATA 'PixelNeko'
$backupFile = Join-Path $dataDir 'backup\cursors-original.reg'
$roleNames = @('Arrow','Help','AppStarting','Wait','Crosshair','IBeam','NWPen','No',
               'SizeNS','SizeWE','SizeNWSE','SizeNESW','SizeAll','UpArrow','Hand','Pin','Person')

# 1. 先清掉本主题写入的角色值，再用备份还原（reg import 不会删除备份里不存在的值）
try {
  $key = [Microsoft.Win32.Registry]::CurrentUser.OpenSubKey('Control Panel\Cursors', $true)
  if ($null -ne $key) {
    foreach ($role in $roleNames) {
      if ($key.GetValue($role, $null) -ne $null) {
        $val = [string]$key.GetValue($role)
        if ($val -like '*\PixelNeko\*' -or $val -like '*\Cursors\PixelNeko\*') { $key.DeleteValue($role, $false) }
      }
    }
    $key.Close()
  }
  $schemes = [Microsoft.Win32.Registry]::CurrentUser.OpenSubKey('Control Panel\Cursors\Schemes', $true)
  if ($null -ne $schemes) {
    $schemes.DeleteValue('Pixel Neko', $false)
    if ($schemes.ValueCount -eq 0 -and $schemes.SubKeyCount -eq 0) {
      $schemes.Close()
      [Microsoft.Win32.Registry]::CurrentUser.DeleteSubKey('Control Panel\Cursors\Schemes', $false)
    } else { $schemes.Close() }
  }
} catch { Write-Warning "清理注册表值时出现问题：$($_.Exception.Message)" }

# 2. 还原原始指针设置
$restored = $false
if (Test-Path -LiteralPath $backupFile) {
  & reg.exe import $backupFile | Out-Null
  if ($LASTEXITCODE -ne 0) { throw "恢复原始指针设置失败：$backupFile" }
  $restored = $true
} else {
  Write-Warning '未找到安装前的备份；已移除本主题的角色设置，指针将回落到系统默认值。'
}

# 3. 让系统立即重新加载指针
$signature = @'
using System;
using System.Runtime.InteropServices;
namespace PixelNeko {
  public static class Native {
    [DllImport("user32.dll", SetLastError = true)]
    public static extern bool SystemParametersInfo(uint uiAction, uint uiParam, IntPtr pvParam, uint fWinIni);
    public static bool RefreshCursors() {
      return SystemParametersInfo(0x0057, 0, IntPtr.Zero, 0x0003);
    }
  }
}
'@
if (-not ('PixelNeko.Native' -as [type])) { Add-Type -TypeDefinition $signature }
[void][PixelNeko.Native]::RefreshCursors()

# 4. 删除安装的文件与备份目录
if (Test-Path -LiteralPath $dest) { Remove-Item -LiteralPath $dest -Recurse -Force }
if ($restored -and (Test-Path -LiteralPath $dataDir)) { Remove-Item -LiteralPath $dataDir -Recurse -Force }

Write-Host ''
if ($restored) { Write-Host '已还原安装 Pixel Neko 之前的指针设置。' }
else { Write-Host '已卸载 Pixel Neko（没有可用的安装前备份）。' }
Write-Host '如果指针仍显示异常，请在 设置 > 辅助功能 > 鼠标指针和触控 中重新选择一次指针样式，或注销后重新登录。'
