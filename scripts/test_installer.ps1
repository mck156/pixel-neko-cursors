# Smoke test for install.ps1 / uninstall.ps1.
# Intended for CI runners or throwaway Windows test accounts: it changes your cursors.
# ASCII-only on purpose so Windows PowerShell 5.1 reads it without BOM concerns.
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$installScript = Join-Path $PSScriptRoot 'install.ps1'
$uninstallScript = Join-Path $PSScriptRoot 'uninstall.ps1'
$roles = @('Arrow','Help','AppStarting','Wait','Crosshair','IBeam','NWPen','No','SizeNS','SizeWE','SizeNWSE','SizeNESW','SizeAll','UpArrow','Hand','Pin','Person')
$dest = Join-Path $env:LOCALAPPDATA 'Microsoft\Windows\Cursors\PixelNeko'
$data = Join-Path $env:LOCALAPPDATA 'PixelNeko'
$backup = Join-Path $data 'backup\cursors-original.reg'

function Assert-True([bool]$cond, [string]$msg) {
    if (-not $cond) { throw "ASSERT FAILED: $msg" }
}

function Invoke-ThemeScript([string]$path) {
    $out = & $path 2>&1 | Out-String
    if (-not $?) { throw "Script failed: $path -> $out" }
    return $out
}

function Read-RoleSnapshot {
    $snap = @{}
    $k = [Microsoft.Win32.Registry]::CurrentUser.OpenSubKey('Control Panel\Cursors')
    foreach ($r in $roles) { $snap[$r] = $k.GetValue($r, $null) }
    $snap['__default__'] = $k.GetValue('', $null)
    $snap['__source__'] = $k.GetValue('Scheme Source', $null)
    $snap['__cursorBaseSize__'] = $k.GetValue('CursorBaseSize', $null)
    $k.Close()
    return $snap
}

function Compare-Snapshot($expected, $actual) {
    foreach ($key in $expected.Keys) {
        $exp = $expected[$key]
        $act = $actual[$key]
        $same = ($exp -eq $act) -or ([string]$exp -eq [string]$act)
        Assert-True $same "restored $key after uninstall: expected [$exp] got [$act]"
    }
}

$pre = Read-RoleSnapshot

# Start from a clean state if an earlier run left the theme installed.
if (Test-Path -LiteralPath $dest) {
    Invoke-ThemeScript $uninstallScript | Out-Null
    $pre = Read-RoleSnapshot
}

Write-Host '== install.ps1'
$out = Invoke-ThemeScript $installScript
Assert-True (-not ($out -match 'WARNING')) 'install should not emit a refresh warning'
$k = [Microsoft.Win32.Registry]::CurrentUser.OpenSubKey('Control Panel\Cursors')
Assert-True ([string]$k.GetValue('') -eq 'Pixel Neko') 'default cursor scheme name'
Assert-True ([int]$k.GetValue('Scheme Source') -eq 1) 'Scheme Source should be 1 (named scheme)'
foreach ($r in $roles) {
    $p = [string]$k.GetValue($r)
    Assert-True ($p -and (Test-Path -LiteralPath $p -PathType Leaf)) "role $r points to an existing file ($p)"
}
$schemes = $k.OpenSubKey('Schemes')
Assert-True ($null -ne $schemes) 'Schemes key exists'
$csv = [string]$schemes.GetValue('Pixel Neko')
Assert-True (($csv -split ',').Count -eq 17) 'Pixel Neko scheme lists 17 paths'
$k.Close(); $schemes.Close()
Assert-True ((Get-ChildItem -LiteralPath $dest -File | Measure-Object).Count -eq 17) '17 cursor files installed'
Assert-True (Test-Path -LiteralPath $backup -PathType Leaf) 'backup .reg exists'

Write-Host '== status.ps1 (healthy)'
$statusOut = & powershell.exe -NoProfile -ExecutionPolicy Bypass -File (Join-Path $PSScriptRoot 'status.ps1') 2>&1 | Out-String
Assert-True ($LASTEXITCODE -eq 0) "status.ps1 should exit 0 after install -> $statusOut"

Write-Host '== install.ps1 again with explicit -CursorsDir (backup must not be overwritten)'
$hashBefore = (Get-FileHash -LiteralPath $backup -Algorithm SHA256).Hash
$out2 = & $installScript -CursorsDir (Join-Path $root 'cursors') 2>&1 | Out-String; if (-not $?) { throw "install with -CursorsDir failed -> $out2" }
Assert-True (-not ($out2 -match 'WARNING')) 'reinstall should not emit a refresh warning'
$hashAfter = (Get-FileHash -LiteralPath $backup -Algorithm SHA256).Hash
Assert-True ($hashBefore -eq $hashAfter) 'original backup unchanged after reinstall'

Write-Host '== uninstall.ps1'
$out3 = Invoke-ThemeScript $uninstallScript
Assert-True (-not ($out3 -match 'WARNING')) 'uninstall should not emit a refresh warning'
$post = Read-RoleSnapshot
Compare-Snapshot $pre $post
$k = [Microsoft.Win32.Registry]::CurrentUser.OpenSubKey('Control Panel\Cursors')
$schemes = $k.OpenSubKey('Schemes')
if ($null -ne $schemes) {
    Assert-True ($null -eq $schemes.GetValue('Pixel Neko')) 'Pixel Neko scheme value removed'
    $schemes.Close()
}
$k.Close()
Assert-True (-not (Test-Path -LiteralPath $dest)) 'installed cursor folder removed'
Assert-True (-not (Test-Path -LiteralPath $data)) 'backup data folder removed'

Write-Host '== status.ps1 (not installed)'
$statusOut2 = & powershell.exe -NoProfile -ExecutionPolicy Bypass -File (Join-Path $PSScriptRoot 'status.ps1') 2>&1 | Out-String
Assert-True ($LASTEXITCODE -eq 2) "status.ps1 should exit 2 after uninstall -> $statusOut2"

Write-Host 'INSTALLER SMOKE TEST PASSED'
# GitHub Actions' PowerShell wrapper appends `exit $LASTEXITCODE`; the intentional
# status.ps1 check above returned 2 (not installed), so reset the process exit code.
exit 0
