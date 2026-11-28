#!/usr/bin/env python3
"""PreToolUse hook: on branch `main`, refuse edits of category B files (see CLAUDE.md).

Guard-rail only: it covers Claude's Edit/Write tools, not changes made by other means.
"""
import json
import os
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
B_FILES = {"CLAUDE.md", ".gitignore", ".gitattributes"}
B_DIRS = (".claude/", "tools/", ".obsidian/", "08-legal/")


def branch():
    try:
        r = subprocess.run(["git", "-C", ROOT, "rev-parse", "--abbrev-ref", "HEAD"],
                           capture_output=True, text=True, timeout=10)
        return r.stdout.strip() if r.returncode == 0 else None
    except Exception:
        return None


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        return 0
    tool_input = data.get("tool_input") or {}
    path = tool_input.get("file_path") or tool_input.get("notebook_path")
    if not path:
        return 0
    project = os.path.abspath(os.environ.get("CLAUDE_PROJECT_DIR") or ROOT)
    rel = os.path.relpath(os.path.abspath(path), project).replace("\\", "/")
    if rel.startswith(".."):
        return 0  # outside this vault (e.g. a separate worktree): allowed
    if branch() != "main":
        return 0
    if rel in B_FILES or rel.startswith(B_DIRS):
        reason = (f"{rel} is a category B file and this copy is on main. Make the change in a separate worktree "
                  "(git worktree add ../nekowoof-brand-pr -b <branch> origin/main) and open a pull request.")
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
                                                 "permissionDecision": "deny",
                                                 "permissionDecisionReason": reason}}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
