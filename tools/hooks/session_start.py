#!/usr/bin/env python3
"""SessionStart hook: tells Claude how fresh this copy is. Read-only, never blocks, always exits 0."""
import glob
import json
import os
import re
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def run(*cmd, timeout=15):
    try:
        r = subprocess.run(list(cmd), cwd=ROOT, capture_output=True, text=True, timeout=timeout)
        return r.stdout.strip() if r.returncode == 0 else None
    except Exception:
        return None


def main():
    try:
        sys.stdin.read()
    except Exception:
        pass
    facts = []
    branch = run("git", "rev-parse", "--abbrev-ref", "HEAD") or "unknown"
    facts.append(f"Branch: {branch}.")
    status = run("git", "status", "--porcelain")
    if status is not None:
        n = len([x for x in status.splitlines() if x.strip()])
        facts.append(f"Local changes not yet synced: {n} file(s)." if n else "No local unsynced changes.")
    fetched = run("git", "fetch", "--quiet", "origin", timeout=20) is not None
    counts = run("git", "rev-list", "--left-right", "--count", f"HEAD...origin/{branch}")
    if counts and fetched:
        ahead, behind = counts.split()
        facts.append(f"Compared with GitHub: {ahead} commit(s) not pushed, {behind} commit(s) not pulled.")
        if behind != "0":
            facts.append("This copy is BEHIND GitHub: pull before working (Obsidian Git: Pull).")
    elif not fetched:
        facts.append("Could not reach GitHub to compare (offline?): say so before relying on this copy.")
    notes = sorted(glob.glob(os.path.join(ROOT, "00-management", "sessions", "????-??-??.md")))
    if notes:
        facts.append(f"Latest daily note: 00-management/sessions/{os.path.basename(notes[-1])}.")
    remote = run("git", "remote", "get-url", "origin") or ""
    m = re.search(r"github\.com[:/]([^/]+)/([^/.]+)", remote)
    if m:
        prs = run("gh", "api", f"repos/{m.group(1)}/{m.group(2)}/pulls", "--jq",
                  '.[] | "#\\(.number) \\(.title)"', timeout=20)
        if prs is not None:
            facts.append("Open pull requests: " + ("; ".join(prs.splitlines()) if prs else "none") + ".")
    facts.append("Follow the session protocol in CLAUDE.md (read ROADMAP, MEMORY.md, latest daily note).")
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart",
                                             "additionalContext": "NekoWoof vault status — " + " ".join(facts)}}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
