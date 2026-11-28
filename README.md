# NekoWoof — Fine Pet Art & Lifestyle

Private repository and Obsidian vault of **NekoWoof**, an online store owned by **Proxavo LLC** that sells **pet wall
art** (prints, canvas, framed art, digital files), **gifts** (mugs, cushions, phone cases) and **personalized pet
portraits** for dog and cat lovers, with a bright, warm and trustworthy look. United States first.
Storefront: nekowoof.com on Shopify. Company site: proxavollc.com.

This repository is the single source of truth; the official version is `main` on GitHub. Rules for Claude and for
changes: [CLAUDE.md](CLAUDE.md).

## Start here
- [ROADMAP](00-management/ROADMAP.md) — where we are, next actions, owner actions
- [DECISIONS](00-management/DECISIONS.md) — what is decided, by area
- [MEMORY](00-management/memory/MEMORY.md) — Claude's lessons, preferences and pitfalls
- [Daily notes](00-management/sessions/) — what happened, newest last

## Areas (each README is the master note of its area)

| Folder | Area | Main documents |
|---|---|---|
| [00-management](00-management/README.md) | Steering | Roadmap, decisions, memory, daily notes, migration |
| [01-brand](01-brand/README.md) | Identity | Brand platform, visual identity, logo, fonts, colors, visual charter |
| [02-offer](02-offer/README.md) | What we sell | Universes, product families, styles, Originals plan |
| [03-store](03-store/README.md) | Shopify store | Site architecture, pages, Dwell configuration log, apps, safety |
| [04-creation](04-creation/README.md) | Artwork production | AI tools, workflow, prompt books, registry, site images |
| [05-suppliers](05-suppliers/README.md) | Print on demand | Supplier file, qualification, approval gate |
| [06-operations](06-operations/README.md) | After the order | Order flows, proofs, customer photos, digital delivery, support |
| [07-marketing](07-marketing/README.md) | Audience | Social media, content calendar, launch plan, automation |
| [08-legal](08-legal/README.md) | Compliance | Policies, AI disclosure, trademarks, company |
| [tools](tools/README.md) | Scripts | Logo build, documentation check, hooks |

## Jobs

A job = a mission Claude can run from a simple instruction. The procedure (SOP) is a note in this vault; the skill
in `.claude/skills/` only triggers it (type `/name` to be sure it runs).

| Mission | Procedure (SOP) | Skill | Status |
|---|---|---|---|
| Resume work | [CLAUDE.md — Session protocol](CLAUDE.md#session-protocol) | `/nw-resume` | PROPOSED, to test |
| Close a working session | [Daily-note template](00-management/templates/daily-note.md) | `/nw-close` | PROPOSED, to test |
| Record a decision and its consequences | [DECISIONS](00-management/DECISIONS.md) | `/nw-update-docs` | PROPOSED, to test |
| Produce and check an artwork | [WORKFLOW](04-creation/WORKFLOW.md), [REGISTRY](04-creation/REGISTRY.md), [prompts](04-creation/prompts/README.md) | `/nw-artwork-qc` | PROPOSED, to test |
| Configure the Dwell theme | [THEME-LOG](03-store/THEME-LOG.md), [SHOPIFY-SAFETY](03-store/SHOPIFY-SAFETY.md) | — | later |
| Custom order and proof | [ORDER-FLOWS](06-operations/ORDER-FLOWS.md), [PROOF-AND-APPROVAL](06-operations/PROOF-AND-APPROVAL.md) | — | later |
| Social media content | [SOCIAL-MEDIA](07-marketing/SOCIAL-MEDIA.md), [events and social prompts](04-creation/prompts/EVENTS-AND-SOCIAL.md) | — | later |

## Rules
- Owner communication in French; documents and code in English; storefront copy in US English.
- Statuses: VALIDATED · PROPOSED · PENDING · FUTURE · BLOCKED · COMPLETED (see [CLAUDE.md](CLAUDE.md#status-words)).
- Never in Git: secrets, customer photos, print masters and production files.
