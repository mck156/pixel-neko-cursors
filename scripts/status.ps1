<#
  Pixel Neko 系列指针主题 - 状态自检
  用法: powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\status.ps1
  退出码: 0 正常; 1 需要重新应用/修复; 2 未安装; 3 光标文件缺失
#>
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
. (Join-Path $PSScriptRoot 'common.ps1')
$roles = Get-CursorRoleMap
$seriesPaths = Get-SeriesPaths
$backupExists = (Test-Path -LiteralPath $seriesPaths.BackupFile -PathType Leaf) -or (Test-Path -LiteralPath $seriesPaths.LegacyBackupFile -PathType Leaf)

# 读取所有主题元数据
$themes = @(Get-ThemeCatalog -RootPath $root | ForEach-Object { $_.Meta })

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

$results = @()
foreach ($meta in $themes) {
  $dest = Join-Path $env:LOCALAPPDATA "Microsoft\Windows\Cursors\$([string]$meta.installDir)"
  $missing = @()
  $roleBad = @()
  foreach ($role in $roles.Keys) {
    $expected = Join-Path $dest $roles[$role]
    if (-not (Test-Path -LiteralPath $expected -PathType Leaf)) { $missing += $roles[$role] }
    $actual = $roleValues[$role]
    if ([string]::IsNullOrWhiteSpace($actual) -or ($actual -ine $expected)) { $roleBad += $role }
  }
  $goodRoles = $roles.Count - $roleBad.Count
  $schemeMatch = ($defaultName -eq [string]$meta.schemeName)
  $destExists = Test-Path -LiteralPath $dest -PathType Container
  $results += [pscustomobject]@{
    Meta = $meta; Dest = $dest; Missing = $missing; RoleBad = $roleBad; GoodRoles = $goodRoles
    SchemeMatch = $schemeMatch; DestExists = $destExists
  }
}

$candidates = @($results | Where-Object { $_.GoodRoles -gt 0 -or $_.SchemeMatch -or $_.DestExists })
if ($candidates.Count -eq 0) {
  Write-Host '本系列主题未安装（或已卸载干净）。'
  Write-Host '双击根目录的 install.bat，按菜单选择主题安装。'
  exit 2
}
$active = $candidates | Sort-Object @{ Expression = 'GoodRoles'; Descending = $true }, @{ Expression = 'SchemeMatch'; Descending = $true } | Select-Object -First 1
$meta = $active.Meta
$present = $roles.Count - $active.Missing.Count

# 当前配色（来自安装时写入的 state.json；缺失时回退到主题默认配色）
$activeColorway = $null
$cwList = @(Get-ColorwayList $meta)
if ($cwList.Count -gt 0) {
  $savedColorway = ''
  $state = Get-SeriesState
  if ($null -ne $state -and [string]$state.theme -eq [string]$meta.id) { $savedColorway = [string]$state.colorway }
  if (-not [string]::IsNullOrWhiteSpace($savedColorway)) { $activeColorway = Resolve-Colorway $meta $savedColorway }
  if ($null -eq $activeColorway) { $activeColorway = Get-DefaultColorway $meta }
}

Write-Host 'Pixel Neko 系列 · 状态自检'
Write-Host '----------------------------------------'
Write-Host ("当前主题   : " + [string]$meta.displayName + "（" + [string]$meta.id + "）")
if ($null -ne $activeColorway) {
  Write-Host ("当前配色   : " + [string]$activeColorway.name + "（" + [string]$activeColorway.id + "）")
}
Write-Host ("安装目录   : " + $active.Dest)
if ($active.Missing.Count -gt 0) {
  Write-Host ("光标文件   : " + $present + "/" + $roles.Count + "（缺少: " + ($active.Missing -join ', ') + "）")
} else {
  Write-Host ("光标文件   : " + $present + "/" + $roles.Count + " 完整")
}
if ($active.SchemeMatch) {
  Write-Host ("当前方案   : " + [string]$meta.schemeName + "（Scheme Source=" + $source + "）")
} else {
  Write-Host ("当前方案   : [" + $defaultName + "]（不是 " + [string]$meta.schemeName + "，Scheme Source=" + $source + "）")
}
if ($active.RoleBad.Count -gt 0) {
  Write-Host ("已生效角色 : " + $active.GoodRoles + "/" + $roles.Count + "（未指向主题: " + ($active.RoleBad -join ', ') + "）")
} else {
  Write-Host ("已生效角色 : " + $roles.Count + "/" + $roles.Count)
}
if ($backupExists) { Write-Host '原始备份   : 存在（所有主题共用）' } else { Write-Host '原始备份   : 不存在' }
Write-Host '----------------------------------------'

if ($active.Missing.Count -gt 0) {
  Write-Host '结论: 光标文件不完整或安装目录缺失。'
  Write-Host '再运行根目录的 install.bat 并选择该主题可复制并修复。'
  exit 3
}
$warnings = @()
if ($active.RoleBad.Count -gt 0) { $warnings += '部分指针未指向当前主题（可能被 Windows 设置或系统主题重置）' }
if (-not $active.SchemeMatch) { $warnings += '当前方案不是 ' + [string]$meta.schemeName }
if ($source -ne 1) { $warnings += 'Scheme Source 不是 1，鼠标属性里的方案可能显示为“(无)”' }
if (-not $backupExists) { $warnings += '缺少安装前的原始备份（卸载将无法还原到安装前的方案）' }
if ($warnings.Count -gt 0) {
  Write-Host ('结论: 需要重新应用 —— ' + ($warnings -join '；') + '。')
  Write-Host '再运行根目录的 install.bat 并选择该主题即可（不会覆盖已有的原始备份）。'
  exit 1
}
$conclusionName = [string]$meta.displayName
if ($null -ne $activeColorway) { $conclusionName += ' · ' + [string]$activeColorway.name }
Write-Host ('结论: 正常，' + $conclusionName + ' 已生效。')
exit 0
