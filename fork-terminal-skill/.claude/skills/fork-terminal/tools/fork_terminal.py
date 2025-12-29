#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# ///

import os
import subprocess
import sys


def fork_terminal(command: str, cwd: str | None = None) -> str:
    """Open a new Terminal window and run the specified command."""
    working_dir = cwd or os.getcwd()

    if sys.platform == "darwin":
        return _fork_terminal_macos(command, working_dir)
    if sys.platform == "win32":
        return _fork_terminal_windows(command, working_dir)
    return f"Error: Unsupported platform: {sys.platform}"


def _fork_terminal_macos(command: str, cwd: str) -> str:
    """Open a new Terminal window on macOS using AppleScript."""
    full_command = f'cd "{cwd}" && {command}'
    escaped = full_command.replace('\\', '\\\\').replace('"', '\\"')
    script = f'''
    tell application "Terminal"
        activate
        do script "{escaped}"
    end tell
    '''
    result = subprocess.run(
        ["osascript", "-e", script],
        capture_output=True,
        text=True
    )
    if result.returncode != 0:
        return f"Error: {result.stderr.strip()}"
    return f"Opened new terminal in {cwd} with: {command}"


def _fork_terminal_windows(command: str, cwd: str) -> str:
    """Open a new terminal window on Windows."""
    # Try Windows Terminal first, fall back to cmd.exe
    try:
        result = subprocess.run(
            ["wt", "-d", cwd, "cmd", "/k", command],
            capture_output=True,
            text=True
        )
        if result.returncode != 0:
            return f"Error: {result.stderr.strip()}"
    except FileNotFoundError:
        full_command = f'cd /d "{cwd}" && {command}'
        result = subprocess.run(
            ["cmd", "/c", "start", "cmd", "/k", full_command],
            capture_output=True,
            text=True,
            shell=True
        )
        if result.returncode != 0:
            return f"Error: {result.stderr.strip()}"
    return f"Opened new terminal in {cwd} with: {command}"


if __name__ == "__main__":
    cmd = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else "echo 'Hello from new terminal'"
    print(fork_terminal(cmd))
