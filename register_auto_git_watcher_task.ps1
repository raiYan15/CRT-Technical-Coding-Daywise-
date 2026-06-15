<#
.SYNOPSIS
Register the CRT auto Git watcher as a Windows Startup shortcut and Task Scheduler task.
.DESCRIPTION
This script installs a Windows Scheduled Task named "CRT Auto Git Watcher" and creates
a shortcut in the current user's Startup folder.
It uses the repository's existing startup.bat so the file watcher starts automatically
when the user logs on.
#>

[CmdletBinding()]
param()

Set-StrictMode -Version Latest
$RepoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$BatchPath = Join-Path $RepoRoot "startup.bat"
$TaskName = "CRT Auto Git Watcher"
$ShortcutName = "CRT Auto Git Watcher.lnk"

if (-not (Test-Path -Path $BatchPath)) {
    Write-Error "Expected startup.bat not found in repository root. Run this script from the repo folder."
    exit 1
}

function Create-StartupShortcut {
    $startupFolder = [Environment]::GetFolderPath("Startup")
    $shortcutPath = Join-Path $startupFolder $ShortcutName

    if (Test-Path -Path $shortcutPath) {
        Write-Host "Startup shortcut already exists: $shortcutPath"
        return
    }

    $wshShell = New-Object -ComObject WScript.Shell
    $shortcut = $wshShell.CreateShortcut($shortcutPath)
    $shortcut.TargetPath = $BatchPath
    $shortcut.WorkingDirectory = $RepoRoot
    $shortcut.WindowStyle = 7
    $shortcut.Description = "Launch CRT Auto Git Watcher"
    $shortcut.Save()

    Write-Host "Created startup shortcut: $shortcutPath"
}

function Register-ScheduledTask {
    $action = New-ScheduledTaskAction -Execute "cmd.exe" -Argument "/c start \"CRT Auto Git Watcher\" /min \"$BatchPath\""
    $trigger = New-ScheduledTaskTrigger -AtLogOn
    $principal = New-ScheduledTaskPrincipal -UserId "$env:USERNAME" -LogonType Interactive -RunLevel Highest
    $settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable
    $task = New-ScheduledTask -Action $action -Principal $principal -Trigger $trigger -Settings $settings

    try {
        if (Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue) {
            Register-ScheduledTask -TaskName $TaskName -InputObject $task -Force | Out-Null
            Write-Host "Updated existing scheduled task: $TaskName"
        } else {
            Register-ScheduledTask -TaskName $TaskName -InputObject $task | Out-Null
            Write-Host "Registered new scheduled task: $TaskName"
        }
    } catch {
        Write-Error "Failed to register scheduled task: $($_.Exception.Message)"
        exit 1
    }
}

Write-Host "Installing Task Scheduler entry and Startup shortcut for CRT Auto Git Watcher..."
Create-StartupShortcut
Register-ScheduledTask
Write-Host "Installation complete. The watcher will start automatically at next logon."