# Roadmap

Updated 2026-11-28 (evening). Statuses: VALIDATED · PROPOSED · PENDING · FUTURE · BLOCKED · COMPLETED.

## A. Build this repository (phase by phase, owner validates each phase)

| Phase | Content | Status |
|---|---|---|
| 0 | Structure: folders, README per area, rules ([CLAUDE.md](../CLAUDE.md)), migration map | COMPLETED (PR #1 merged 2026-11-28) |
| 1 | Steering: decision register regrouped by area, roadmap | COMPLETED (PR #2 merged 2026-11-28) |
| 2 | **Creation first** (owner, 2026-11-28): tools comparison, workflow, prompt books for the 7-day production, registry rules, site images — plus what it needs from other areas: [01-brand/VISUAL-CHARTER.md](../01-brand/VISUAL-CHARTER.md) and [02-offer/ORIGINALS-PLAN.md](../02-offer/ORIGINALS-PLAN.md) | COMPLETED (PR #3 merged 2026-11-28) |
| 3 | Brand: platform, visual identity, logo, fonts, references | COMPLETED (PR #3 merged 2026-11-28) |
| 4 | Offer: universes, families, styles, pricing placeholder (Originals plan already done in phase 2) | COMPLETED (PR #3 merged 2026-11-28) |
| 5 | Store: architecture, page-by-page content, Dwell configuration log, apps, live-store safety | COMPLETED (PR #3 merged 2026-11-28) |
| 6 | Suppliers: qualification, comparison, approval gate | COMPLETED (PR #3 merged 2026-11-28) |
| 7 | Operations: order flows, proofs and approval, customer photos, delivery, support | COMPLETED (PR #3 merged 2026-11-28) |
| 8 | Marketing: social media, calendar, launch, automation rules | COMPLETED (PR #3 merged 2026-11-28) |
| 9 | Legal: policy drafts, AI disclosure, trademark checks, company obligations | COMPLETED (PR #3 merged 2026-11-28) |
| 10 | Check against the old repository and the Claude project (done 2026-11-28); owner archives the old repository | PENDING (owner) |

Folder numbers stay the same (one folder per area); only the order of the phases changed. Phases 2–9 were moved in
one pull request (owner, 2026-11-28); documents are adjusted in practice before launch.

## C. Working environment (Obsidian vault, owner 2026-11-28)

| Step | Who | Status |
|---|---|---|
| PR "Préparation du coffre Obsidian" (CLAUDE.md protocol, MEMORY.md, daily notes, master-note links, skills, hooks, check script, Obsidian settings) | Claude | COMPLETED (PR #4 merged 2026-11-28; check script and hooks tested in the cloud; the 4 skills load in cloud sessions) |
| **PC travail** (Windows): Git done (2.56.1). Next: GitHub Desktop, clone to `C:\NekoWoof\nekowoof-brand`, Obsidian (Git plugin and settings arrive with the vault), Python (install manager + aliases), Claude Code update, `gh` | Owner + Claude | PENDING — remind the owner |
| **PC maison** (Windows, hostname SetupGame) | Owner + Claude | COMPLETED 2026-11-28 — tested: Git, GitHub Desktop, clone `C:\NekoWoof\nekowoof-brand`, Obsidian links and daily notes, manual then automatic sync (every 10 min, commit `a699e17`), merge without overwrite (commit `b0fa4cf`), Python, Claude Code 2.1.332, resume (`/nw-resume` auto-selected, start hook), protection of B files (hook), end-of-turn check (broken link), memory written in the vault and synced, `gh` CLI |
| New Claude project "NekoWoof — Atelier" = advice only (no documents; reads the repository, never writes; ends with "À enregistrer dans Claude Code"). Owner pastes the advice-only instructions | Owner | COMPLETED 2026-11-28 — project created with the advice-only instructions (owner); tested: its "À enregistrer dans Claude Code" block was applied here |
| PC portable (Windows), phone (Claude Code cloud) — remind the owner when he works from them | Owner + Claude | FUTURE |

## Next work (Claude)

1. Start the 7-day production on the day Higgsfield Plus annual is bought ([04-creation/WORKFLOW.md](../04-creation/WORKFLOW.md)).
2. Dwell draft: logo, favicon, Shop by Breed tab, new images ([03-store/THEME-LOG.md](../03-store/THEME-LOG.md)).
3. Translate the supplier documents to English when `05-suppliers/COMPARISON.md` is written.

## B. Project steps waiting outside this repository

| Step | Owner | Status |
|---|---|---|
| Create the empty private repository `Miarbad404/nekowoof-brand` | Owner | COMPLETED (2026-11-28) |
| Old repository: merge PR #4 (`site-spec` → `main`), delete branches `dev` and `docs/suppliers`, then archive it (Settings → Archive) | Owner | PENDING |
| Change the test store password; reserve @nekowoof on Instagram and TikTok | Owner | PENDING |
| Update the expense spreadsheet "Dépenses DropShip" (Wise instead of Mercury in "Payé avec", Encaissements sheet, the 3 lines "à vérifier", dates of the Shopify and Wise lines, Higgsfield line after the purchase) | Owner | PENDING |
| Before the Higgsfield purchase: 5 pet photos for the Day 1 test, with their owners' consent (including sending them to Higgsfield) | Owner | PENDING |
| Before the Higgsfield purchase: create the cloud folders `Nekowoof-art/` ([04-creation/WORKFLOW.md](../04-creation/WORKFLOW.md)) | Owner + Claude | COMPLETED 2026-11-28 — folder created by the owner in the Drive of proxavollc@gmail.com; 7 subfolders created by Claude; tested: listed in `G:\Mon Drive\Nekowoof-art` |
| Choose the Originals volume option | Owner | COMPLETED 2026-11-28 — option A (~100 artworks) VALIDATED |
| Buy Higgsfield Plus annual ($300, Black Friday) — VALIDATED 2026-11-28; support questions (window renewal, refund) still open | Owner | PENDING (not bought yet) |
| 7-day production plan (test, Originals, site images, events, social bank) | Owner + Claude | FUTURE |
| Put the new logo and favicon on the Dwell draft | Claude (needs Chrome on the owner's computer) | PENDING |
| Add the Shop by Breed tab to the Dwell menu (once breed pages have artworks) | Claude (needs Chrome) | PENDING |
| Suppliers: create free Prodigi and Lumaprints accounts during the Higgsfield week; send the Lumaprints account email to Ivan ($50 sample credit) | Owner | PENDING |
| Suppliers: store the Prodigi photo kit in the cloud (`Nekowoof-art/05-suppliers/prodigi/`), never in Git; re-read its terms of use | Owner | PENDING |
| Suppliers: end of the Higgsfield week, order the same samples at Prodigi and Lumaprints (needs owner approval: spending) | Owner | PENDING |
| Suppliers: final choice "Prodigi only" or "Lumaprints wall art + Prodigi gifts" after the samples (ranking PROPOSED) | Owner + Claude | PENDING |
| Supplier validation → prices and product specifications | Owner + suppliers work | PENDING |
