# NekoWoof — Fine Pet Art & Lifestyle

Private repository of **NekoWoof**, an online store owned by **Proxavo LLC** that sells **pet wall art** (prints,
canvas, framed art, digital files), **gifts** (mugs, cushions, phone cases) and **personalized pet portraits** for dog
and cat lovers, with a bright, warm and trustworthy look. United States first.
Storefront: nekowoof.com on Shopify. Company site: proxavollc.com.

This repository is the single source of truth for the project: brand, offer, store, artwork creation, suppliers,
operations, marketing and legal. It replaces `Miarbad404/nekowoof` (to be archived by the owner once everything
useful has been moved here).

## How this repository is organised

Each numbered folder is one area of the business. Each has a `README.md` saying what it contains, its status and
who decides. Folders are filled phase by phase (see `00-management/ROADMAP.md`).

| Folder | Area | Main documents |
|---|---|---|
| `00-management/` | Steering | Roadmap, decision register, session log |
| `01-brand/` | Identity | Brand platform, visual identity, logo, fonts, colors, visual charter, references |
| `02-offer/` | What we sell | Universes, product families, styles, Originals collections and catalogue plan, pricing |
| `03-store/` | Shopify store | Site architecture, pages and copy, theme configuration log, apps |
| `04-creation/` | Artwork production | AI tools, workflow, prompt books, artwork registry, file rules |
| `05-suppliers/` | Print on demand | Supplier qualification, comparison, offers, approval gate |
| `06-operations/` | After the order | Order flows, proof and approval, customer photos, digital delivery, support |
| `07-marketing/` | Audience | Social media, content calendar, launch plan, automation (Grok bots, later) |
| `08-legal/` | Compliance | Policies, privacy, AI disclosure, trademarks, company obligations |
| `tools/` | Small scripts | Logo build, image exports, checks |

## Rules

- Owner communication in French; documents and code in English; storefront copy in US English.
- Statuses everywhere: VALIDATED · PROPOSED · PENDING · FUTURE · BLOCKED · COMPLETED. A PROPOSED item becomes
  VALIDATED only with the owner's explicit approval.
- Never in Git: secrets, customer photos, print masters and production files.
- See `CLAUDE.md` for what always needs the owner's approval.
