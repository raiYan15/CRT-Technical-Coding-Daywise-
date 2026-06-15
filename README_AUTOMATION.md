# Automatic Git Workflow for CRT Daywise Coding Repository

## Overview
This repository now includes a Windows-native automated Git workflow that detects file changes, commits them, and pushes to `origin main` without manual `git add`, `git commit`, or `git push` commands.

The recommended implementation is the PowerShell watcher (`auto_git_push.ps1`). A Python alternative (`auto_git_push.py`) is also provided.

## Files Created
- `auto_git_push.ps1` — PowerShell file watcher and auto-push automation script.
- `auto_git_push.py` — Python watchdog-based auto-push automation script.
- `startup.bat` — Batch startup launcher for Windows Startup folder or Task Scheduler.
- `.vscode/tasks.json` — VS Code task definitions for starting the watcher.
- `.gitignore` — Recommended ignores for logs and editor/system files.
- `logs/auto_push.log` — Local log file for watcher events, commits and push results.

## Recommended Option
Use **PowerShell FileSystemWatcher** as the primary automation method.
- Native Windows support
- No extra packages required
- Stable event handling for file create/modify/delete/rename
- Best fit for Windows startup automation

The Python version is provided as an alternative when you want a Python-based watcher or if you prefer `watchdog`.

## Folder Structure Diagram
```
DSA Training/
  .gitignore
  auto_git_push.ps1
  auto_git_push.py
  startup.bat
  README_AUTOMATION.md
  logs/
    auto_push.log
  .vscode/
    tasks.json
  Day - 16 (9-5-26)/
  Day - 22 (15-6-1/
  Day - 7 ( 30-5-26)/
  ... existing folders and files ...
```

## Installation Steps
1. Place these files in the repository root.
2. Create the `.vscode` folder if it does not exist and add `.vscode/tasks.json`.
3. Confirm your repository has the correct remote:
   - `git remote add origin https://github.com/raiYan15/CRT-Technical-Coding-Daywise-.git`
4. Configure Git credential helper and identity once:
   - `git config --global credential.helper manager-core`
   - `git config --global user.name "RAIYAN AZIZ"`
   - `git config --global user.email "215950194+231fa04c91@users.noreply.github.com"`
5. Open PowerShell in the repository root and run:
   - `powershell -NoProfile -ExecutionPolicy Bypass -File .\auto_git_push.ps1`
6. Allow GitHub login once if prompted. Future pushes will use Git Credential Manager.
7. Optionally, start the watcher via VS Code using the task: **Start Auto Git Watcher (PowerShell)**.

## Task Scheduler Setup
1. Open Task Scheduler.
2. Select Create Task.
3. Name it `CRT Auto Git Watcher`.
4. Trigger: At log on.
5. Action: Start a program.
   - Program/script: `startup.bat`
   - Start in: repository root path.
6. Check `Run only when user is logged on` or `Run whether user is logged on or not`.
7. Check `Run with highest privileges`.
8. Save the task.

## Windows Startup Folder Setup
1. Press `Win + R`, paste `%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup`, and press Enter.
2. Create a shortcut to `startup.bat` in that folder.
3. The batch file will launch the watcher automatically when Windows starts.

## VS Code Integration
1. Open the workspace in VS Code.
2. Open the Command Palette (`Ctrl+Shift+P`).
3. Run `Tasks: Run Task` and choose `Start Auto Git Watcher (PowerShell)`.
4. The watcher runs in the background with no commit confirmation popups.

## Logging
- The script writes to `logs/auto_push.log`.
- It records:
  - Timestamp
  - Files changed
  - Commit hash
  - Push status
  - Retry attempts and errors

## Troubleshooting Guide
### If commits are not appearing
- Confirm `startup.bat` or `auto_git_push.ps1` is running.
- Check `logs/auto_push.log` for recent activity.
- Make sure `git remote -v` shows `origin`.
- Verify branch is `main` with `git branch --show-current`.

### If push fails repeatedly
- Ensure GitHub remote is set correctly.
- Run `git pull origin main` manually to ensure remote auth works.
- Confirm credential helper is installed:
  - `git config --global credential.helper`
- If the push fails because of authentication, re-run a manual `git push` to accept the credential prompt once.

### If the Python watcher is preferred
- Install watchdog: `pip install watchdog`
- Start with `python .\auto_git_push.py`

### If VS Code is not starting the task
- Verify `.vscode/tasks.json` is present and valid JSON.
- Use the `Terminal` > `Run Task` menu.

## Verification Checklist
- [ ] `auto_git_push.ps1` exists in repository root.
- [ ] `.vscode/tasks.json` exists.
- [ ] `startup.bat` exists.
- [ ] `logs/auto_push.log` exists.
- [ ] `.gitignore` contains `logs/`.
- [ ] `git config user.name` and `git config user.email` are correct.
- [ ] `git remote -v` includes `origin`.
- [ ] The watcher commits after 60 seconds of inactivity.
- [ ] Pushes reach `origin main` successfully.
- [ ] GitHub contributions are updated after a successful push.

## Final Goal
Open VS Code, write CRT code, save files, and let the automation system detect changes, commit them, and push them to GitHub automatically while maintaining your contribution streak.
