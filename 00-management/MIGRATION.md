# Migration from `Miarbad404/nekowoof` (branch `site-spec`, commit `452b819`)

Each source is **rewritten** into the new structure, not copied blindly: only what is still true is kept.
Status per line: TODO · DONE.

| Source (old repo / Claude project) | Destination | What to keep | Status |
|---|---|---|---|
| `CLAUDE.md` | [CLAUDE.md](../CLAUDE.md) | Rules, approvals, honesty | DONE |
| `docs/DECISIONS.md` | [00-management/DECISIONS.md](DECISIONS.md) | All current entries, regrouped by area | DONE |
| `docs/ROADMAP.md` | [00-management/ROADMAP.md](ROADMAP.md) | Next steps | DONE (new version) |
| `docs/MASTER-SPECIFICATION.md` §1–3, §30 | [01-brand/BRAND-PLATFORM.md](../01-brand/BRAND-PLATFORM.md), [VISUAL-IDENTITY.md](../01-brand/VISUAL-IDENTITY.md) | Positioning, atmosphere, frame rule, images | DONE |
| `docs/VISUAL-CHARTER.md` | [01-brand/VISUAL-CHARTER.md](../01-brand/VISUAL-CHARTER.md) | All rules (amended banner sizes) | DONE |
| `brand/tokens.css`, `brand/logo/current/`, `brand/logo/sources/`, `brand/fonts/`, `brand/reference/` | [01-brand/](../01-brand/README.md) | Files as they are | DONE |
| `docs/MASTER-SPECIFICATION.md` §2, §9–11 | [02-offer/OFFER.md](../02-offer/OFFER.md), [STYLES.md](../02-offer/STYLES.md) | Universes, families, styles, options | DONE |
| `docs/ORIGINALS-PLAN.md` | [02-offer/ORIGINALS-PLAN.md](../02-offer/ORIGINALS-PLAN.md) | Whole plan | DONE |
| `docs/SITE-ARCHITECTURE.md` §1–2, §5; MASTER-SPEC §4–7, §12–17, §20–22, §24–25 | [03-store/SITE-ARCHITECTURE.md](../03-store/SITE-ARCHITECTURE.md), [PAGES/](../03-store/README.md) | Navigation, pages, devices, SEO, performance | DONE |
| `docs/SHOPIFY-ISOLATION.md` | [03-store/SHOPIFY-SAFETY.md](../03-store/SHOPIFY-SAFETY.md) | Live-store protection | DONE |
| Dwell draft settings (27/11) | [03-store/THEME-LOG.md](../03-store/THEME-LOG.md) | What is configured | DONE |
| Higgsfield research, tool comparison (28/11) | [04-creation/TOOLS.md](../04-creation/TOOLS.md) | Facts with sources | DONE |
| `brand/site-images/` | [04-creation/site-images/](../04-creation/site-images/README.md) (registry with sizes and SHA-256) | Images + statuses | DONE |
| `tools/logo/` | [tools/logo/](../tools/logo/README.md) | Scripts (paths updated) | DONE |
| `docs/suppliers/*` | [05-suppliers/](../05-suppliers/README.md) (handoff renamed [APPROVAL-GATE.md](../05-suppliers/APPROVAL-GATE.md), kept in French) | Qualification, data contract, approval gate | DONE |
| `docs/SITE-ARCHITECTURE.md` §3–4; MASTER-SPEC §8, §18–19 | [06-operations/](../06-operations/README.md) | Photo privacy, order states, approval lock | DONE |
| Social media decisions (28/11) | [07-marketing/](../07-marketing/README.md) | Accounts, formats, automation rules | DONE |
| `docs/PROXAVO-REPOSITIONING.md` | [08-legal/COMPANY.md](../08-legal/COMPANY.md) | Proposal | DONE |
| Claude project docs `00_READ_FIRST` … `05_DECISIONS_AND_ROADMAP`, `claude/07`, `claude/08` | Checked against the above | Anything missing | DONE |

Phase 10 check (2026-11-28): project docs `05_DECISIONS_AND_ROADMAP`, `claude/07`, `claude/08`, `claude/09` compared;
added the 25/11 decisions on dropshipping/CJ and former agents, and the 24/11 economic simulation. Docs `00`–`04`
are the 25/11 baseline (Master Instructions / Knowledge Pack), superseded where the register says so.

After migration: the owner archives `Miarbad404/nekowoof` on GitHub (Settings → Archive). Nothing is deleted.
