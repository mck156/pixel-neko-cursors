# Smoke test for the multi-theme installer (run on CI runners or throwaway Windows accounts).
# ASCII-only on purpose so Windows PowerShell 5.1 reads it without BOM concerns.
# -PackageRoot optionally points at an extracted runtime package instead of this repository.
param([string]$PackageRoot = '')
$ErrorActionPreference = 'Stop'
$repoRoot = Split-Path -Parent $PSScriptRoot
if ([string]::IsNullOrWhiteSpace($PackageRoot)) {
    $PackageRoot = $repoRoot
} elseif (-not [System.IO.Path]::IsPathRooted($PackageRoot)) {
    $PackageRoot = Join-Path (Get-Location).Path $PackageRoot
}
$root = [System.IO.Path]::GetFullPath($PackageRoot)
$packageScripts = Join-Path $root 'scripts'
$installScript = Join-Path $packageScripts 'install.ps1'
$uninstallScript = Join-Path $packageScripts 'uninstall.ps1'
$statusScript = Join-Path $packageScripts 'status.ps1'
$themesRoot = Join-Path $root 'themes'
foreach ($requiredPath in @($installScript, $uninstallScript, $statusScript, $themesRoot)) {
    if (-not (Test-Path -LiteralPath $requiredPath)) { throw "Package root is missing required path: $requiredPath" }
}
$roleFiles = [ordered]@{
  'Arrow'='neko_arrow.cur'; 'Help'='neko_help.cur'; 'AppStarting'='neko_working.ani'; 'Wait'='neko_busy.ani'
  'Crosshair'='neko_crosshair.cur'; 'IBeam'='neko_ibeam.cur'; 'NWPen'='neko_pen.cur'; 'No'='neko_unavailable.cur'
  'SizeNS'='neko_ns.cur'; 'SizeWE'='neko_we.cur'; 'SizeNWSE'='neko_nwse.cur'; 'SizeNESW'='neko_nesw.cur'
  'SizeAll'='neko_move.cur'; 'UpArrow'='neko_up.cur'; 'Hand'='neko_hand.cur'; 'Pin'='neko_pin.cur'; 'Person'='neko_person.cur'
}
$dataDir = Join-Path $env:LOCALAPPDATA 'PixelNekoSeries'
$legacyDataDir = Join-Path $env:LOCALAPPDATA 'PixelNeko'
$backup = Join-Path $dataDir 'backup\cursors-original.reg'

function Assert-True([bool]$cond, [string]$msg) {
    if (-not $cond) { throw "ASSERT FAILED: $msg" }
}

function Read-RoleSnapshot {
    $snap = @{}
    $k = [Microsoft.Win32.Registry]::CurrentUser.OpenSubKey('Control Panel\Cursors')
    foreach ($r in $roleFiles.Keys) { $snap[$r] = $k.GetValue($r, $null) }
    $snap['__default__'] = $k.GetValue('', $null)
    $snap['__source__'] = $k.GetValue('Scheme Source', $null)
    $snap['__cursorBaseSize__'] = $k.GetValue('CursorBaseSize', $null)
    $k.Close()
    return $snap
}

function Compare-Snapshot($expected, $actual) {
    foreach ($key in $expected.Keys) {
        $exp = $expected[$key]; $act = $actual[$key]
        $same = ($exp -eq $act) -or ([string]$exp -eq [string]$act)
        Assert-True $same "restored $key after uninstall: expected [$exp] got [$act]"
    }
}


function Test-ByteSequence([byte[]]$Data, [byte[]]$Pattern) {
    if ($Pattern.Length -eq 0 -or $Data.Length -lt $Pattern.Length) { return $false }
    for ($i = 0; $i -le $Data.Length - $Pattern.Length; $i++) {
        $ok = $true
        for ($j = 0; $j -lt $Pattern.Length; $j++) {
            if ($Data[$i + $j] -ne $Pattern[$j]) { $ok = $false; break }
        }
        if ($ok) { return $true }
    }
    return $false
}

# Discover themes
$themes = @()
Get-ChildItem -LiteralPath $themesRoot -Directory | Sort-Object Name | ForEach-Object {
    $mf = Join-Path $_.FullName 'theme.json'
    Assert-True (Test-Path -LiteralPath $mf -PathType Leaf) "theme.json missing in $($_.Name)"
    $meta = Get-Content -LiteralPath $mf -Raw -Encoding UTF8 | ConvertFrom-Json
    $themes += [pscustomobject]@{ Dir = $_.FullName; Id = [string]$meta.id; Scheme = [string]$meta.schemeName; InstallDir = [string]$meta.installDir }
}
Assert-True ($themes.Count -ge 4) "expected at least four themes, found $($themes.Count)"

# Clean start
$anyDest = $false
foreach ($t in $themes) { if (Test-Path -LiteralPath (Join-Path $env:LOCALAPPDATA "Microsoft\Windows\Cursors\$($t.InstallDir)")) { $anyDest = $true } }
if ($anyDest -or (Test-Path -LiteralPath $dataDir) -or (Test-Path -LiteralPath $legacyDataDir)) {
    & $uninstallScript -Yes 2>&1 | Out-String | Out-Null
}
$pre = Read-RoleSnapshot

$firstHash = $null
foreach ($t in $themes) {
    Write-Host "== install theme $($t.Id)"
    $out = & $installScript -ThemeDir $t.Dir 2>&1 | Out-String
    if (-not $?) { throw "install $($t.Id) failed -> $out" }
    Assert-True (-not ($out -match 'WARNING')) "install $($t.Id) emitted a warning -> $out"
    $k = [Microsoft.Win32.Registry]::CurrentUser.OpenSubKey('Control Panel\Cursors')
    Assert-True ([string]$k.GetValue('') -eq $t.Scheme) "default scheme name should be $($t.Scheme)"
    Assert-True ([int]$k.GetValue('Scheme Source') -eq 1) 'Scheme Source should be 1'
    $dest = Join-Path $env:LOCALAPPDATA "Microsoft\Windows\Cursors\$($t.InstallDir)"
    foreach ($r in $roleFiles.Keys) {
        $p = [string]$k.GetValue($r)
        Assert-True ($p -and (Test-Path -LiteralPath $p -PathType Leaf)) "role $r -> $p"
        Assert-True ($p -ieq (Join-Path $dest $roleFiles[$r])) "role $r should point into $dest"
    }
    $schemes = $k.OpenSubKey('Schemes')
    $csv = [string]$schemes.GetValue($t.Scheme)
    Assert-True (($csv -split ',').Count -eq 17) "scheme $($t.Scheme) should list 17 paths"
    $k.Close(); $schemes.Close()
    Assert-True ((Get-ChildItem -LiteralPath $dest -File | Measure-Object).Count -eq 17) "17 files for $($t.Id)"
    Assert-True (Test-Path -LiteralPath $backup -PathType Leaf) 'backup exists'
    $h = (Get-FileHash -LiteralPath $backup -Algorithm SHA256).Hash
    if ($null -eq $firstHash) { $firstHash = $h } else { Assert-True ($h -eq $firstHash) 'backup must stay identical when switching themes' }
    $st = & powershell.exe -NoProfile -ExecutionPolicy Bypass -File $statusScript 2>&1 | Out-String
    Assert-True ($LASTEXITCODE -eq 0) "status should exit 0 for $($t.Id) -> $st"
}

Write-Host '== Pixel Neko colorway install (-Colorway sky)'
$pixel = $themes | Where-Object { $_.Id -eq 'pixel-neko' } | Select-Object -First 1
Assert-True ($null -ne $pixel) 'pixel-neko theme should exist'
$outCw = & $installScript -ThemeDir $pixel.Dir -Colorway sky 2>&1 | Out-String
if (-not $?) { throw "colorway install failed -> $outCw" }
Assert-True (-not ($outCw -match 'WARNING')) "colorway install emitted a warning -> $outCw"
$destCw = Join-Path $env:LOCALAPPDATA "Microsoft\Windows\Cursors\$($pixel.InstallDir)"
$bytesCw = [System.IO.File]::ReadAllBytes((Join-Path $destCw 'neko_arrow.cur'))
$skyBgra = [byte[]](0xDD, 0xC4, 0x58, 0xFF)
$pinkBgra = [byte[]](0xB6, 0x7E, 0xFF, 0xFF)
Assert-True (Test-ByteSequence $bytesCw $skyBgra) 'sky colorway should contain #58C4DD pixels in neko_arrow.cur'
Assert-True (-not (Test-ByteSequence $bytesCw $pinkBgra)) 'sky colorway should not contain strawberry #FF7EB6 pixels'
$stateFile = Join-Path $dataDir 'state.json'
Assert-True (Test-Path -LiteralPath $stateFile -PathType Leaf) 'state.json written'
$state = Get-Content -LiteralPath $stateFile -Raw -Encoding UTF8 | ConvertFrom-Json
Assert-True ([string]$state.theme -eq 'pixel-neko' -and [string]$state.colorway -eq 'sky') 'state.json records theme and colorway'
$stCw = & powershell.exe -NoProfile -ExecutionPolicy Bypass -File $statusScript 2>&1 | Out-String
Assert-True ($LASTEXITCODE -eq 0) "status should exit 0 after colorway install -> $stCw"
Assert-True ($stCw -match 'sky') "status should show colorway id sky -> $stCw"
$hCw = (Get-FileHash -LiteralPath $backup -Algorithm SHA256).Hash
Assert-True ($hCw -eq $firstHash) 'backup unchanged after colorway install'

Write-Host '== Pixel Neko colorway install by number (-Colorway 15)'
$outNum = & $installScript -ThemeDir $pixel.Dir -Colorway 15 2>&1 | Out-String
if (-not $?) { throw "numeric colorway install failed -> $outNum" }
Assert-True (-not ($outNum -match 'WARNING')) "numeric colorway install emitted a warning -> $outNum"
$stateNum = Get-Content -LiteralPath $stateFile -Raw -Encoding UTF8 | ConvertFrom-Json
Assert-True ([string]$stateNum.colorway -eq 'sky') 'numeric -Colorway 15 should resolve to sky'

Write-Host '== Pixel Neko default colorway restores original bytes'
$outDef = & $installScript -ThemeDir $pixel.Dir 2>&1 | Out-String
if (-not $?) { throw "default colorway reinstall failed -> $outDef" }
Assert-True (-not ($outDef -match 'WARNING')) "default colorway reinstall emitted a warning -> $outDef"
$bytesDef = [System.IO.File]::ReadAllBytes((Join-Path $destCw 'neko_arrow.cur'))
Assert-True (Test-ByteSequence $bytesDef $pinkBgra) 'default colorway should restore #FF7EB6 pixels'
Assert-True (-not (Test-ByteSequence $bytesDef $skyBgra)) 'default colorway should remove #58C4DD pixels'
$stateDef = Get-Content -LiteralPath $stateFile -Raw -Encoding UTF8 | ConvertFrom-Json
Assert-True ([string]$stateDef.colorway -eq 'pink') 'state.json should report pink after default reinstall'

Write-Host "== render and reinstall $($themes[0].Id) with explicit -CursorsDir"
$renderScript = Join-Path $PSScriptRoot 'render_theme.ps1'
$customDir = Join-Path ([System.IO.Path]::GetTempPath()) ("pixel-neko-custom-" + [guid]::NewGuid().ToString('N'))
try {
    $renderOut = & powershell.exe -NoProfile -ExecutionPolicy Bypass -File $renderScript -ThemeDir $themes[0].Dir -OutDir $customDir 2>&1 | Out-String
    Assert-True ($LASTEXITCODE -eq 0) "render_theme.ps1 failed -> $renderOut"
    Assert-True ((Get-ChildItem -LiteralPath $customDir -File | Measure-Object).Count -eq 17) 'rendered custom dir should contain 17 files'
    $out2 = & $installScript -ThemeDir $themes[0].Dir -CursorsDir $customDir 2>&1 | Out-String
    if (-not $?) { throw "reinstall with -CursorsDir failed -> $out2" }
    Assert-True (-not ($out2 -match 'WARNING')) "reinstall with -CursorsDir gave a warning -> $out2"
    $h2 = (Get-FileHash -LiteralPath $backup -Algorithm SHA256).Hash
    Assert-True ($h2 -eq $firstHash) 'backup unchanged after reinstall'
    $st2 = & powershell.exe -NoProfile -ExecutionPolicy Bypass -File $statusScript 2>&1 | Out-String
    Assert-True ($LASTEXITCODE -eq 0) "status should exit 0 after reinstall -> $st2"
} finally {
    if (Test-Path -LiteralPath $customDir) { Remove-Item -LiteralPath $customDir -Recurse -Force -ErrorAction SilentlyContinue }
}

Write-Host '== uninstall'
$out3 = & $uninstallScript -Yes 2>&1 | Out-String
if (-not $?) { throw "uninstall failed -> $out3" }
Assert-True (-not ($out3 -match 'WARNING')) "uninstall emitted a warning -> $out3"
$post = Read-RoleSnapshot
Compare-Snapshot $pre $post
$k = [Microsoft.Win32.Registry]::CurrentUser.OpenSubKey('Control Panel\Cursors')
$schemes = $k.OpenSubKey('Schemes')
if ($null -ne $schemes) {
    foreach ($t in $themes) { Assert-True ($null -eq $schemes.GetValue($t.Scheme)) "scheme $($t.Scheme) value removed" }
    $schemes.Close()
}
$k.Close()
foreach ($t in $themes) {
    $dest = Join-Path $env:LOCALAPPDATA "Microsoft\Windows\Cursors\$($t.InstallDir)"
    Assert-True (-not (Test-Path -LiteralPath $dest)) "installed folder removed for $($t.Id)"
}
Assert-True (-not (Test-Path -LiteralPath $dataDir)) 'series data folder removed'
Assert-True (-not (Test-Path -LiteralPath $legacyDataDir)) 'legacy data folder removed'
$st3 = & powershell.exe -NoProfile -ExecutionPolicy Bypass -File $statusScript 2>&1 | Out-String
Assert-True ($LASTEXITCODE -eq 2) "status should exit 2 after uninstall -> $st3"

Write-Host 'INSTALLER SMOKE TEST PASSED'
exit 0
