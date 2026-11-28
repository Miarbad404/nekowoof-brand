# MEMORY — index

Claude's durable memory for NekoWoof: lessons, preferences, pitfalls. Short index (under 150 lines); details live in
the linked notes. State and next actions are **not** here: see [ROADMAP](../ROADMAP.md). Decisions: see
[DECISIONS](../DECISIONS.md). Category A (synced directly).

## Owner preferences
- Speaks French; wants short answers, one concrete step at a time during installations, plain `.txt` files for long
  reports. Prefers execution over new analyses (2026-11-28).
- Validates by explicit words only; "ok" on a list means the list, not other open questions.
- Owner merges every pull request himself.

## Owner's devices (2026-11-28)
- 3 Windows computers: **PC travail** (pilot computer, setup started 2026-11-28), **PC maison**, **PC portable**;
  plus a phone (Claude Code cloud). When the owner works from PC maison or PC portable and it is not set up yet,
  remind him to install it (same steps as PC travail, see [ROADMAP](../ROADMAP.md) section C).
- PC maison = Windows hostname **SetupGame** (appears in vault commit messages); fully set up and tested 2026-11-28.
- PC maison: GitHub CLI `gh` installed and signed in to the account Miarbad404 (owner, 2026-11-28).
- Images folder: Google Drive of proxavollc@gmail.com, `Nekowoof-art`; on PC maison `G:\Mon Drive\Nekowoof-art`
  (on another PC the drive letter may change). Layout: [WORKFLOW](../../04-creation/WORKFLOW.md) (2026-11-28).

## Company money (Proxavo LLC)
- Bank: Wise (company card, USD balance); Mercury is no longer used (owner, 2026-11-28). Tools such as Higgsfield
  are paid with the company Wise card; invoices in the name of Proxavo LLC, kept with the accounting.
- Expense spreadsheet "Dépenses DropShip" (Google Sheets) in the company Drive (proxavollc@gmail.com), folder
  `Proxavo-Finances` (on PC maison `G:\Mon Drive\Proxavo-Finances`; the drive letter may change on another PC). Outdated (still cites Mercury); the owner updates it. Never copy it into Git.

## How we work
- Chat advises, Claude Code writes (owner, 2026-11-28): chats in "NekoWoof — Atelier" never write to the repository;
  decisions arrive in Claude Code as a pasted "À enregistrer dans Claude Code" block. The old project "NEKOWOOF —
  Fine Pet Art & Lifestyle" and its docs 00–09 are outdated: never rely on them.
- Repository = Obsidian vault; official version = GitHub `main`. Categories A / B: see [CLAUDE.md](../../CLAUDE.md).
- Procedures (Jobs) are notes in the vault; skills in `.claude/skills/` only trigger them: see the Jobs index in
  [README](../../README.md#jobs).
- Daily notes: [sessions/](../sessions/), template in [templates/daily-note.md](../templates/daily-note.md).

## Pitfalls (verified)
- Which conversations can update the vault: not decided by the URL (this claude.ai `/chat/` conversation had
  repository tools and pushed to GitHub). Test at the start: "Reprends NekoWoof" must show the real repository state
  (open PRs, ROADMAP); if not, no decision is taken there (2026-11-28).
- Windows: a program installed while terminals are open (git, gh) is invisible until ALL terminal windows are
  closed; restart Claude Code from a new window (2026-11-28).
- Windows Python: install with the Python install manager (`py install default`); `python`/`python3` work only
  once the "Python (default)" app execution aliases are re-enabled (Store stubs intercept them) (2026-11-28).
- Vault folder on every PC: `C:\NekoWoof\nekowoof-brand` (not Documents/OneDrive; user names differ) (2026-11-28).
- Obsidian Git default commit message is "vault backup: {{date}}" — manual syncs look like automatic ones (2026-11-28).
- Windows: after installing Git, close and reopen PowerShell, otherwise `git` is not found (2026-11-28).
- Git for Windows choices used on PC travail: default branch `main`, editor Notepad (not Vim), PATH "recommended",
  bundled OpenSSH, pull = Merge, Git Credential Manager (2026-11-28).
- GitHub Free private repo: no branch protection or rulesets ("Upgrade to GitHub Pro") — governance relies on
  Claude's rules and the owner's habits (2026-11-28).
- Cloud sessions: GitHub GraphQL is blocked; use `gh api` REST calls (2026-11-28).
- Obsidian Git on mobile is unstable (author's warning): the phone works through Claude Code cloud (2026-11-28).
- Status documents copied elsewhere go stale within minutes (ROADMAP after PR #3): compute state from Git/GitHub,
  do not copy it (2026-11-28).
- Claude on Windows: backslashes in Bash heredocs get collapsed; write Python helpers to a file (Write tool) and
  build Windows paths with `chr(92)` (2026-11-28).
- `autoMemoryDirectory` is accepted only in user/local settings with an absolute path; test before relying on it.

## Lessons
- (add here, one line each, with date and link to the note that explains it)
