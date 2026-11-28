# NekoWoof — Fine Pet Art & Lifestyle (Proxavo LLC)

Online store owned by Proxavo LLC that sells pet wall art (prints, canvas, framed art, digital files), gifts (mugs,
cushions, phone cases) and personalized pet portraits for dog and cat lovers, on Shopify, with a bright, warm and
trustworthy look. United States first. Products are made by print-on-demand partners.
Two universes: **Custom Creations** (from the customer's pet photo, proof approved before printing) and
**NekoWoof Originals** (our own artworks, no photo).

## This repository is also the Obsidian vault
- One knowledge base: the local copy of this repository is the owner's Obsidian vault on each computer.
- The **official version is `main` on GitHub**. A change is official only once it is on GitHub `main`.
- Obsidian Git syncs the vault on the computers. Claude Code cloud (phone) works on a fresh copy of GitHub.
- **Only Claude Code writes** (on a PC, or the Code tab). Claude chats only advise: they may read this repository,
  never write to it, and end with a block "À enregistrer dans Claude Code" (owner, 2026-11-28). In Claude Code,
  treat a pasted block as the owner's input: check statuses and apply it with `/nw-update-docs`.

## Where things are (read only what the mission needs)
- Home and Jobs index: `README.md`. Each folder's `README.md` is its master note.
- State and next actions: `00-management/ROADMAP.md`. Decisions: `00-management/DECISIONS.md`.
- Claude's memory: `00-management/memory/MEMORY.md`. Daily notes: `00-management/sessions/YYYY-MM-DD.md`.
- Store: standard Shopify theme **Dwell**, unpublished draft on `nekowoof-dev.myshopify.com`, configured in the
  theme editor. Custom code only when the editor cannot do it, and only after the owner agrees.

## Session protocol
Start (or `/nw-resume`): check the copy is up to date (local: nothing unsynced, not behind GitHub; say so if it
is) → read ROADMAP, MEMORY.md and the latest daily note → list open pull requests → 5-line summary + next action.
Never read the whole vault or all daily notes; search the daily-note index lines instead.
End of a working session (or `/nw-close`): daily note, MEMORY.md, ROADMAP, `python3 tools/check-docs.py`, then
tell the owner what is synced (A) and what waits in a pull request (B).

## Two categories of changes (owner, 2026-11-28)
**A — ordinary, reversible: synced directly to `main`.** Daily notes, `00-management/memory/`, factual ROADMAP
updates, typo/link/format fixes, new ideas or PROPOSED entries, a decision the owner has just validated explicitly
(written "VALIDATED — date (owner)" with his words), prompt drafts, production notes, artwork registry.
**B — sensitive: separate branch + pull request, the owner merges.** `CLAUDE.md`, `.claude/` (skills, hooks,
settings), `tools/`, `.gitignore`, `.gitattributes`, `.obsidian/` (when Claude edits it; settings the owner changes
in Obsidian itself sync normally); changing or removing a VALIDATED decision;
`08-legal/`, policies, prices, customer promises; deleting, moving or renaming files; anything about money, the live
store or suppliers.
- Local: never make B changes in the vault Obsidian has open. Use a separate worktree:
  `git worktree add ../nekowoof-brand-pr -b <branch> origin/main`, work there, push the branch, open a PR.
- Cloud: always a branch + PR for B; for A, push to `main` after a short summary to the owner.
- A hook blocks edits of B files on `main`, and a check flags VALIDATED decisions removed on `main`. These are
  guard-rails, not absolute guarantees.

## Status words
Idea (daily note only) · PROPOSED · VALIDATED (owner's words + date) · PENDING · FUTURE · BLOCKED · COMPLETED
(done **and tested**, with the test named). Local change = not yet on GitHub; synced = on GitHub `main`. Syncing never
changes a status: only the owner turns PROPOSED into VALIDATED.

## Knowledge rules (anti-bloat)
- One piece of information lives in one place; elsewhere, link to it. Update before creating a new file.
- Links: standard Markdown relative links `[text](../folder/file.md)`, never `[[wikilinks]]` (GitHub and the cloud
  must follow them too).
- MEMORY.md is a short index (under 150 lines) of durable lessons, preferences and pitfalls, with links. No copy of
  ROADMAP or DECISIONS, never an idea written as a decision.
- Daily note only for sessions with work worth finding later; first lines = index.
- After a mission, propose at most 3 improvements of its procedure (PROPOSED); change a procedure only after the
  owner agrees.

## Languages
French with the owner; English for documents and code; US English for storefront copy.

## Never without the owner's explicit approval
- Publish a theme or change the live store (nekowoof.com), payments, domains/DNS, markets, taxes.
- Spend money, start subscriptions, install paid apps, buy credits.
- Send real orders to suppliers or real messages to customers; publish on social media.
- Delete data, themes, branches or repositories. Merge pull requests (the owner merges). No force push.

## Security and honesty
- No secrets in the vault, code, docs, commits, logs or chat. Customer photos and print masters never in Git.
- Customer photos only go to services the owner has authorized and that do not train on them.
- No fake reviews or testimonials, no ®, no "handcrafted", "hand-painted", museum-quality, guarantee, delivery or
  origin claims unless verified. AI-assisted art is never presented as hand-painted.
- Prices and product specifications stay hidden until suppliers are validated.

## Working method
Understand the goal → check the real state → choose the simplest reliable solution → ask for approvals → do it →
test → show the result → update the knowledge (A or B) → tell the owner in 2–3 lines what changed and what he must do.
