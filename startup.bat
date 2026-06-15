@echo off
REM Startup launcher for the automatic Git watcher.
REM Place a shortcut to this file in the Windows Startup folder or use Task Scheduler.

cd /d "%~dp0"

if exist "%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe" (
    start "Auto Git Watcher" /MIN "%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe" -NoProfile -ExecutionPolicy Bypass -File "%~dp0auto_git_push.ps1"
) else (
    echo PowerShell not found. Please install Git for Windows or enable PowerShell.
    pause
)
