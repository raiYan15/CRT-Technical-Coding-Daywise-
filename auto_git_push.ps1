<#
.SYNOPSIS
Automatic Git add, commit and push watcher for a Windows repository.
.DESCRIPTION
This script watches the entire repository for file create/modify/delete/rename events.
It waits 60 seconds after the last change before staging all repository changes, committing
with a standardized message, and pushing to origin main.

The watcher is designed for Windows PowerShell and uses FileSystemWatcher.
It logs events to logs/auto_push.log and retries pushes automatically on failure.
#>

[CmdletBinding()]
param()

Set-StrictMode -Version Latest

$RepoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location -Path $RepoRoot

$LogDir = Join-Path $RepoRoot "logs"
$LogFile = Join-Path $LogDir "auto_push.log"
$WatchDelaySeconds = 60
$MaxPushRetries = 5
$PushRetryDelaySeconds = 15

$ChangedPaths = [System.Collections.Generic.HashSet[string]]::new()

if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    Write-Error "Git is not available in PATH. Install Git for Windows and retry."
    exit 1
}

if (-not (Test-Path -Path $LogDir)) {
    New-Item -ItemType Directory -Path $LogDir -Force | Out-Null
}

if (-not (Test-Path -Path $LogFile)) {
    "# Auto Git Push Log`n" | Out-File -FilePath $LogFile -Encoding utf8 -Force
}

function Write-Log {
    param([string]$Message)
    $timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    $line = "[$timestamp] $Message"
    $line | Out-File -FilePath $LogFile -Encoding utf8 -Append
}

function Is-IgnoredPath {
    param([string]$Path)
    if (-not $Path) { return $true }
    $normalized = $Path.Replace('/', '\')
    if ($normalized -like "*\\.git*" -or $normalized -like "*\\logs*" -or $normalized -like "*auto_push.log*") {
        return $true
    }
    return $false
}

function Get-RepositoryStatus {
    $status = git status --porcelain 2>&1
    return $status
}

function Commit-And-Push {
    if ($ChangedPaths.Count -eq 0) {
        Write-Log "Commit timer fired but no pending file list was recorded. Skipping."
        return
    }

    $paths = $ChangedPaths | Sort-Object
    $ChangedPaths.Clear()

    Write-Log "Detected file activity: $($paths -join '; ')"

    $status = Get-RepositoryStatus
    if (-not $status) {
        Write-Log "No repository changes detected after staging check. Nothing to commit."
        return
    }

    Write-Log "Staging repository changes."
    $addResult = git add -A 2>&1
    if ($LASTEXITCODE -ne 0) {
        Write-Log "git add failed: $addResult"
        return
    }

    $commitMessage = "CRT Day Update - $(Get-Date -Format 'yyyy-MM-dd')"
    Write-Log "Creating commit: $commitMessage"
    $commitResult = git commit -m "$commitMessage" 2>&1
    if ($LASTEXITCODE -ne 0) {
        if ($commitResult -match 'nothing to commit') {
            Write-Log "Commit skipped: nothing to commit."
            return
        }
        Write-Log "git commit failed: $commitResult"
        return
    }

    $commitHash = git rev-parse HEAD 2>$null
    Write-Log "Commit created: $commitHash"

    Push-With-Retry
}

function Push-With-Retry {
    param([int]$Attempt = 1)

    Write-Log "Attempting push to origin main (attempt $Attempt of $MaxPushRetries)."
    $pushResult = git push origin main 2>&1
    if ($LASTEXITCODE -eq 0) {
        Write-Log "Push succeeded: origin main"
        $commitHash = git rev-parse HEAD 2>$null
        Write-Log "Committed hash: $commitHash"
        return $true
    }

    Write-Log "Push failed: $pushResult"

    if ($Attempt -lt $MaxPushRetries) {
        Write-Log "Retrying push in $PushRetryDelaySeconds seconds."
        Start-Sleep -Seconds $PushRetryDelaySeconds
        return Push-With-Retry -Attempt ($Attempt + 1)
    }

    Write-Log "Exceeded maximum push retries. Continuing monitoring."
    return $false
}

$CommitTimer = New-Object System.Timers.Timer($WatchDelaySeconds * 1000)
$CommitTimer.AutoReset = $false
$CommitTimer.add_Elapsed({ Commit-And-Push })

function Queue-Change {
    param([string]$Path)
    if (Is-IgnoredPath -Path $Path) {
        return
    }

    $absolutePath = Resolve-Path -LiteralPath $Path -ErrorAction SilentlyContinue
    if ($absolutePath) { $Path = $absolutePath.Path }

    if (-not $ChangedPaths.Contains($Path)) {
        $ChangedPaths.Add($Path) | Out-Null
    }

    if ($CommitTimer.Enabled) {
        $CommitTimer.Stop()
    }
    $CommitTimer.Start()
    Write-Log "Queued change for commit delay: $Path"
}

function Register-Watcher {
    $watcher = New-Object System.IO.FileSystemWatcher
    $watcher.Path = $RepoRoot
    $watcher.Filter = "*.*"
    $watcher.IncludeSubdirectories = $true
    $watcher.NotifyFilter = [System.IO.NotifyFilters]::FileName -bor [System.IO.NotifyFilters]::DirectoryName -bor [System.IO.NotifyFilters]::LastWrite -bor [System.IO.NotifyFilters]::Size
    $watcher.EnableRaisingEvents = $true

    Register-ObjectEvent -InputObject $watcher -EventName Created -SourceIdentifier AutoGitWatcherCreated -Action { Queue-Change -Path $EventArgs.FullPath }
    Register-ObjectEvent -InputObject $watcher -EventName Changed -SourceIdentifier AutoGitWatcherChanged -Action { Queue-Change -Path $EventArgs.FullPath }
    Register-ObjectEvent -InputObject $watcher -EventName Deleted -SourceIdentifier AutoGitWatcherDeleted -Action { Queue-Change -Path $EventArgs.FullPath }
    Register-ObjectEvent -InputObject $watcher -EventName Renamed -SourceIdentifier AutoGitWatcherRenamed -Action { Queue-Change -Path $EventArgs.OldFullPath; Queue-Change -Path $EventArgs.FullPath }

    Write-Log "Watcher registered for folder: $RepoRoot"
}

Write-Log "Starting auto Git watcher. Repository root: $RepoRoot"
Register-Watcher
Write-Log "Monitoring file changes; committing after $WatchDelaySeconds seconds of inactivity."

try {
    while ($true) {
        Wait-Event -SourceIdentifier AutoGitWatcherCreated,AutoGitWatcherChanged,AutoGitWatcherDeleted,AutoGitWatcherRenamed -Timeout 3600 | Out-Null
    }
} finally {
    Write-Log "Auto Git watcher stopped."
}
