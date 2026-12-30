<#
  Pixel Neko 系列共享运行库（角色表、主题发现、路径、配色与指针刷新）。
  由 install.ps1 / status.ps1 / uninstall.ps1 点引入，不直接运行。
#>

function Get-CursorRoleMap {
  $map = [ordered]@{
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
  return ,$map
}

function Get-ThemeCatalog {
  param([string]$RootPath)
  $themesRoot = Join-Path $RootPath 'themes'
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

function Get-SeriesPaths {
  $local = $env:LOCALAPPDATA
  $dataDir = Join-Path $local 'PixelNekoSeries'
  $legacyDataDir = Join-Path $local 'PixelNeko'
  return [pscustomobject]@{
    DataDir = $dataDir
    BackupDir = Join-Path $dataDir 'backup'
    BackupFile = Join-Path $dataDir 'backup\cursors-original.reg'
    StateFile = Join-Path $dataDir 'state.json'
    LegacyDataDir = $legacyDataDir
    LegacyBackupFile = Join-Path $legacyDataDir 'backup\cursors-original.reg'
  }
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

function Get-SeriesState {
  $p = (Get-SeriesPaths).StateFile
  if (-not (Test-Path -LiteralPath $p -PathType Leaf)) { return $null }
  try { return (Get-Content -LiteralPath $p -Raw -Encoding UTF8 | ConvertFrom-Json) } catch { return $null }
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

function Invoke-CursorRefresh {
  if (-not ('PixelNeko.Native' -as [type])) {
    Add-Type -TypeDefinition @'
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
  }
  return [PixelNeko.Native]::RefreshCursors()
}
