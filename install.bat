@echo off
cd /d "%~dp0"
if "%~1"=="" (
  powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0scripts\install.ps1" -Menu
) else (
  powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0scripts\install.ps1" %*
)
echo.
pause
