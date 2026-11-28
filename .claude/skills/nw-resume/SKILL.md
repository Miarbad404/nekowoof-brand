---
name: nw-resume
description: Resume NekoWoof work at the start of a session or after a pause ("Reprends NekoWoof", "on en est où", "reprenons"). Checks how fresh this copy is, reads ROADMAP, MEMORY.md and the latest daily note, lists open pull requests, and gives a 5-line summary with the next action.
---

# Resume NekoWoof

Current copy (computed now):
!`git status --short --branch || true`
!`git log --oneline -5 || true`

Procedure: [CLAUDE.md — Session protocol](../../../CLAUDE.md#session-protocol).

Steps:
1. Freshness: if local changes are unsynced or the copy is behind GitHub, say it first (local: ask the owner to run
   Obsidian Git "Pull" / "Commit-and-sync"; cloud: the copy is fresh from GitHub).
2. Read [00-management/ROADMAP.md](../../../00-management/ROADMAP.md), [00-management/memory/MEMORY.md](../../../00-management/memory/MEMORY.md) and the newest file in
   `00-management/sessions/` (its Index and Next actions only). Do not read other daily notes unless needed: search
   their Index lines.
3. List open pull requests (`gh api repos/<owner>/<repo>/pulls` or GitHub) and say which ones wait for the owner.
4. Answer in French, 5 lines: where we are, what waits for the owner, the single next action, any warning.
5. Do not change files in this skill.
