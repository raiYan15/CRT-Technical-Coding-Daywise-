"""
Auto Git Push Watcher

This Python script monitors the repository on Windows using watchdog.
It waits 60 seconds after the latest change before staging, committing,
and pushing to origin main.

Use this version if you prefer Python monitoring instead of PowerShell.
"""

import os
import sys
import time
import threading
import logging
import subprocess
from datetime import date

REPO_ROOT = os.path.abspath(os.path.dirname(__file__))
LOG_DIR = os.path.join(REPO_ROOT, "logs")
LOG_FILE = os.path.join(LOG_DIR, "auto_push.log")
WATCH_DELAY_SECONDS = 60
MAX_PUSH_RETRIES = 5
PUSH_RETRY_DELAY_SECONDS = 15


def ensure_log_path():
    os.makedirs(LOG_DIR, exist_ok=True)
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, "w", encoding="utf-8") as f:
            f.write("# Auto Git Push Log\n")


def configure_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="[%(asctime)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        handlers=[logging.FileHandler(LOG_FILE, encoding="utf-8"), logging.StreamHandler(sys.stdout)],
    )


def is_ignored_path(path: str) -> bool:
    normalized = os.path.normpath(path)
    if ".git" in normalized.split(os.sep):
        return True
    if os.path.normpath(LOG_DIR) in normalized:
        return True
    return False


def run_git_command(args, capture_output=True):
    result = subprocess.run(
        ["git"] + args,
        cwd=REPO_ROOT,
        capture_output=capture_output,
        text=True,
    )
    return result


pending_changes = set()
pending_lock = threading.Lock()
commit_timer = None


def schedule_commit():
    global commit_timer
    with pending_lock:
        if commit_timer is not None:
            commit_timer.cancel()
        commit_timer = threading.Timer(WATCH_DELAY_SECONDS, commit_changes)
        commit_timer.daemon = True
        commit_timer.start()


def queue_change(path: str):
    if is_ignored_path(path):
        return
    normalized = os.path.abspath(path)
    with pending_lock:
        pending_changes.add(normalized)
    logging.info(f"Queued change for delayed commit: {normalized}")
    schedule_commit()


def commit_changes():
    with pending_lock:
        changes = sorted(pending_changes)
        pending_changes.clear()

    if not changes:
        logging.info("Commit timer fired but no changes were recorded.")
        return

    logging.info(f"Detected file activity: {'; '.join(changes)}")

    status = run_git_command(["status", "--porcelain"])
    if status.returncode != 0:
        logging.error(f"git status failed: {status.stderr.strip()}")
        return
    if not status.stdout.strip():
        logging.info("No git changes detected after status check. Skipping commit.")
        return

    add_result = run_git_command(["add", "-A"])
    if add_result.returncode != 0:
        logging.error(f"git add failed: {add_result.stderr.strip()}")
        return

    commit_message = f"CRT Day Update - {date.today().isoformat()}"
    logging.info(f"Creating commit: {commit_message}")
    commit_result = run_git_command(["commit", "-m", commit_message])
    if commit_result.returncode != 0:
        stderr = commit_result.stderr.strip()
        if "nothing to commit" in stderr.lower():
            logging.info("Commit skipped: nothing to commit.")
            return
        logging.error(f"git commit failed: {stderr}")
        return

    hash_result = run_git_command(["rev-parse", "HEAD"])
    if hash_result.returncode == 0:
        logging.info(f"Commit created: {hash_result.stdout.strip()}")

    push_with_retry()


def push_with_retry(attempt: int = 1):
    logging.info(f"Attempting push to origin main (attempt {attempt} of {MAX_PUSH_RETRIES}).")
    push_result = run_git_command(["push", "origin", "main"])
    if push_result.returncode == 0:
        logging.info("Push succeeded: origin main")
        return True

    stderr = push_result.stderr.strip() or push_result.stdout.strip()
    logging.error(f"Push failed: {stderr}")
    if attempt < MAX_PUSH_RETRIES:
        logging.info(f"Retrying in {PUSH_RETRY_DELAY_SECONDS} seconds.")
        time.sleep(PUSH_RETRY_DELAY_SECONDS)
        return push_with_retry(attempt + 1)

    logging.error("Exceeded maximum push retries. Continuing monitoring.")
    return False


class GitEventHandler:
    def __init__(self):
        from watchdog.events import FileSystemEventHandler

        class Handler(FileSystemEventHandler):
            def on_modified(self, event):
                if event.is_directory:
                    return
                queue_change(event.src_path)

            def on_created(self, event):
                if event.is_directory:
                    return
                queue_change(event.src_path)

            def on_deleted(self, event):
                if event.is_directory:
                    return
                queue_change(event.src_path)

            def on_moved(self, event):
                if event.is_directory:
                    return
                queue_change(event.src_path)
                queue_change(event.dest_path)

        self.handler = Handler()


def main():
    try:
        from watchdog.observers import Observer
    except ImportError:
        print("The Python watchdog package is required. Install it with: pip install watchdog")
        sys.exit(1)

    ensure_log_path()
    configure_logging()

    logging.info(f"Starting Python auto Git watcher for repository: {REPO_ROOT}")
    observer = Observer()
    observer.schedule(GitEventHandler().handler, REPO_ROOT, recursive=True)
    observer.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        logging.info("Stopping auto Git watcher.")
        observer.stop()
    observer.join()


if __name__ == "__main__":
    main()
