@echo off
cd /d "%~dp0"
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0..\..\scripts\install.ps1" -ThemeDir "%~dp0." %*
echo.
pause
