#!/usr/bin/env python3
"""Stop hook: before Claude ends a turn, check the files changed since the last commit.

If problems are found (broken link, wikilink, conflict marker, secret, VALIDATED decision changed on main),
exit code 2 sends the list back to Claude, which must fix it or explain why before stopping.
Runs once per stop: if Claude is already continuing because of this hook, it lets it stop (no loop).
"""
import json
import os
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        data = {}
    if data.get("stop_hook_active"):
        return 0
    try:
        r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "check-docs.py"), "--changed"],
                           cwd=ROOT, capture_output=True, text=True, timeout=60)
    except Exception:
        return 0
    if r.returncode == 1:
        sys.stderr.write(r.stdout + "\nFix these problems (or tell the owner why not) before finishing.\n")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
