<#
  Pixel Neko 像素猫指针主题 - 状态自检
  用法: powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\status.ps1
  退出码: 0 正常; 1 需要重新应用/修复; 2 未安装; 3 光标文件缺失
#>
$ErrorActionPreference = 'Stop'
$ThemeName = 'Pixel Neko'
$dest = Join-Path $env:LOCALAPPDATA 'Microsoft\Windows\Cursors\PixelNeko'
$backupFile = Join-Path $env:LOCALAPPDATA 'PixelNeko\backup\cursors-original.reg'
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

$key = [Microsoft.Win32.Registry]::CurrentUser.OpenSubKey('Control Panel\Cursors')
if ($null -eq $key) { throw '无法打开注册表项 HKCU\Control Panel\Cursors' }
$defaultName = ''
$source = $null
$roleValues = @{}
try {
  $defaultName = [string]$key.GetValue('')
  $source = $key.GetValue('Scheme Source')
  foreach ($role in $roles.Keys) { $roleValues[$role] = [string]$key.GetValue($role) }
} finally {
  $key.Close()
}

$destExists = Test-Path -LiteralPath $dest -PathType Container
$backupExists = Test-Path -LiteralPath $backupFile -PathType Leaf
$missingFiles = @()
$roleBad = @()
$themeReferenced = $false
foreach ($role in $roles.Keys) {
  $expected = Join-Path $dest $roles[$role]
  if (-not (Test-Path -LiteralPath $expected -PathType Leaf)) { $missingFiles += $roles[$role] }
  $actual = $roleValues[$role]
  if ([string]::IsNullOrWhiteSpace($actual) -or ($actual -ine $expected)) { $roleBad += $role }
  if ($actual -like '*\PixelNeko\*') { $themeReferenced = $true }
}
$presentFiles = $roles.Count - $missingFiles.Count

if (-not $destExists -and -not $backupExists -and -not $themeReferenced -and $defaultName -ne $ThemeName) {
  Write-Host 'Pixel Neko 未安装（或已卸载干净）。'
  Write-Host '运行 install.bat 安装；更多信息见 README.md。'
  exit 2
}

Write-Host 'Pixel Neko 状态自检'
Write-Host '----------------------------------------'
Write-Host ("安装目录   : " + $dest)
if ($missingFiles.Count -gt 0) {
  Write-Host ("光标文件   : " + $presentFiles + "/" + $roles.Count + "（缺少: " + ($missingFiles -join ', ') + "）")
} else {
  Write-Host ("光标文件   : " + $presentFiles + "/" + $roles.Count + " 完整")
}
if ($defaultName -eq $ThemeName) {
  Write-Host ("当前方案   : " + $ThemeName + "（Scheme Source=" + $source + "）")
} else {
  Write-Host ("当前方案   : [" + $defaultName + "]（不是 Pixel Neko，Scheme Source=" + $source + "）")
}
if ($roleBad.Count -gt 0) {
  Write-Host ("已生效角色 : " + ($roles.Count - $roleBad.Count) + "/" + $roles.Count + "（未指向主题: " + ($roleBad -join ', ') + "）")
} else {
  Write-Host ("已生效角色 : " + $roles.Count + "/" + $roles.Count)
}
if ($backupExists) { Write-Host '原始备份   : 存在' } else { Write-Host '原始备份   : 不存在' }
Write-Host '----------------------------------------'

if ($missingFiles.Count -gt 0) {
  Write-Host '结论: 光标文件不完整或安装目录缺失。'
  Write-Host '运行 install.bat 可重新复制并修复。'
  exit 3
}
$warnings = @()
if ($roleBad.Count -gt 0) { $warnings += '部分指针未指向 Pixel Neko（可能被 Windows 设置或系统主题重置）' }
if ($defaultName -ne $ThemeName) { $warnings += '当前方案不是 Pixel Neko' }
if ($source -ne 1) { $warnings += 'Scheme Source 不是 1，鼠标属性里的方案可能显示为“(无)”' }
if (-not $backupExists) { $warnings += '缺少安装前的原始备份（卸载将无法还原到安装前的方案）' }
if ($warnings.Count -gt 0) {
  Write-Host ('结论: 需要重新应用 —— ' + ($warnings -join '；') + '。')
  Write-Host '运行 install.bat 即可重新应用（不会覆盖已有的原始备份）。'
  exit 1
}
Write-Host '结论: 正常，Pixel Neko 已生效。'
exit 0
