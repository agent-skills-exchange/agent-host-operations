#!/usr/bin/python3
"""Cease local Cursor AI processes (SIGTERM then SIGKILL). No disk damage."""

from __future__ import annotations

import os
import signal
import subprocess
import time
from pathlib import Path

PROC = Path("/proc")

def _cursor_image(exe: str) -> bool:
    """Match executable images, never untrusted command-line arguments."""
    if exe.endswith(" (deleted)"):
        return False
    image = Path(exe)
    if image in (Path("/usr/share/cursor/cursor"), Path("/usr/share/cursor/bin/cursor")):
        return True
    home = Path.home()
    agent_roots = (
        home / ".local/share/cursor-agent/versions",
        home / ".config/Cursor/User/globalStorage/anysphere.cursor-agent-worker/agent-cli/.local/share/cursor-agent/versions",
    )
    return image.name in ("cursor-agent", "node") and any(
        root in image.parents for root in agent_roots
    )


def _live_cursor_pid(pid: int) -> bool:
    if pid in (0, 1, os.getpid(), os.getppid()):
        return False
    proc = PROC / str(pid)
    try:
        if proc.stat().st_uid != os.getuid():
            return False
        # /proc/PID/stat's comm may contain spaces; state follows its final ')'.
        state = (proc / "stat").read_text(encoding="ascii").rsplit(")", 1)[1].split()[0]
        if state in ("Z", "X"):
            return False
        return _cursor_image(os.readlink(proc / "exe"))
    except (OSError, IndexError, ValueError):
        return False


def collect_ai_pids() -> set[int]:
    """Find only same-user live Cursor images, not arbitrary argv matches."""
    try:
        entries = list(PROC.iterdir())
    except OSError:
        return set()
    return {
        int(entry.name) for entry in entries
        if entry.name.isdigit() and _live_cursor_pid(int(entry.name))
    }


def cease_ai(*, dry_run: bool = False, term_wait_sec: float = 2.0) -> list[int]:
    pids = sorted(collect_ai_pids())
    if dry_run:
        return pids
    for pid in pids:
        if not _live_cursor_pid(pid):
            continue
        try:
            os.kill(pid, signal.SIGTERM)
        except (ProcessLookupError, PermissionError):
            pass
    deadline = time.monotonic() + term_wait_sec
    while time.monotonic() < deadline:
        if not any(_live_cursor_pid(pid) for pid in pids):
            return pids
        time.sleep(0.1)
    for pid in pids:
        if not _live_cursor_pid(pid):
            continue
        try:
            os.kill(pid, signal.SIGKILL)
        except (ProcessLookupError, PermissionError):
            pass
    return pids


def soft_secret_agent_lock(*, dry_run: bool = False) -> str:
    ctl = Path.home() / ".cursor" / "tools" / "secret-agent" / "secret-agentctl"
    if not ctl.is_file():
        return "skip:no-ctl"
    if dry_run:
        return "dry:would-lock"
    try:
        r = subprocess.run(
            [str(ctl), "lock"],
            capture_output=True,
            text=True,
            timeout=5,
        )
        return f"lock:rc={r.returncode}"
    except (OSError, subprocess.SubprocessError) as e:
        return f"skip:{e.__class__.__name__}"
