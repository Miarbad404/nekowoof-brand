---
name: nw-close
description: Close a NekoWoof working session ("on s'arrête", "fin de session", "termine", "/nw-close"). Writes or updates today's daily note, updates MEMORY.md and ROADMAP when something durable changed, runs the vault check, and tells the owner what is synced (category A) and what waits in a pull request (category B).
---

# Close the session

Changed since the last commit:
!`git status --short || true`

Procedure: [CLAUDE.md — Session protocol](../../../CLAUDE.md#session-protocol); notes: [MEMORY.md](../../../00-management/memory/MEMORY.md), [ROADMAP.md](../../../00-management/ROADMAP.md), [daily notes](../../../00-management/sessions/).

Steps:
1. Daily note `00-management/sessions/YYYY-MM-DD.md` (today, create from [00-management/templates/daily-note.md](../../../00-management/templates/daily-note.md) if
   missing; update if it exists). Index first (one line per topic), then the sections of the template. Write
   decisions with their real status; an idea stays an idea.
2. MEMORY.md: add or update one line only for a durable lesson, preference or pitfall (with date and link).
   Consolidate instead of adding when a similar line exists. Stay under 150 lines.
3. ROADMAP: update facts that changed (statuses, next actions, owner actions). Never mark COMPLETED without a test.
4. Propose at most 3 improvements of the procedures used today (PROPOSED, in the daily note).
5. Run `python3 tools/check-docs.py` ([check script](../../../tools/check-docs.py)) and fix what it reports.
6. Classify the changes: A (synced directly — locally Obsidian Git syncs them; in the cloud, push to main after a
   short summary) or B (separate branch + pull request). See [CLAUDE.md — Two categories of changes](../../../CLAUDE.md#two-categories-of-changes-owner-2026-11-28).
7. Tell the owner in French, 3 lines: what was done, what is synced, what he must do (e.g. merge PR #n).
