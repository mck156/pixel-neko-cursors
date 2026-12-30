# Render a theme's cursors from its theme.art template (developer helper; no registry changes).
param(
  [Parameter(Mandatory = $true)][string]$ThemeDir,
  [Parameter(Mandatory = $true)][string]$OutDir
)
$ErrorActionPreference = 'Stop'
if (-not [System.IO.Path]::IsPathRooted($ThemeDir)) { $ThemeDir = Join-Path (Get-Location).Path $ThemeDir }
$ThemeDir = [System.IO.Path]::GetFullPath($ThemeDir)
if (-not [System.IO.Path]::IsPathRooted($OutDir)) { $OutDir = Join-Path (Get-Location).Path $OutDir }
$OutDir = [System.IO.Path]::GetFullPath($OutDir)
$metaFile = Join-Path $ThemeDir 'theme.json'
$artFile = Join-Path $ThemeDir 'theme.art'
if (-not (Test-Path -LiteralPath $metaFile -PathType Leaf)) { throw "theme.json not found: $metaFile" }
if (-not (Test-Path -LiteralPath $artFile -PathType Leaf)) { throw "theme.art not found: $artFile" }
$meta = Get-Content -LiteralPath $metaFile -Raw -Encoding UTF8 | ConvertFrom-Json
if (-not ('PixelNeko.CursorBuilder' -as [type])) { Add-Type -Path (Join-Path $PSScriptRoot 'CursorBuilder.cs') }
$count = [PixelNeko.CursorBuilder]::Build($artFile, $OutDir, [string]$meta.displayName)
Write-Host ("rendered {0} cursor files for {1} -> {2}" -f $count, [string]$meta.id, $OutDir)
