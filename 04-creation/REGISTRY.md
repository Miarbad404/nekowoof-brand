# Artwork and image registry — rules

Status: **PROPOSED** (2026-11-28). The registry itself becomes a CSV file in this repository, `04-creation/registry.csv`
(PROPOSED 2026-11-28, not created until the owner validates), filled by Claude Code, with the columns below and only
the paths of the files in the Drive folder `Nekowoof-art` ([WORKFLOW.md](WORKFLOW.md)), never the images. This file
defines its columns and checks. Codes come from [02-offer/ORIGINALS-PLAN.md](../02-offer/ORIGINALS-PLAN.md).

Related: [VISUAL-CHARTER](../01-brand/VISUAL-CHARTER.md) (rules 6–7, registry and duplicates), [site-images registry](site-images/README.md).

## Codes

| Item | Format | Example |
|---|---|---|
| Originals artwork | `NW-OR-<group>-<nnnn>` (group: ROY, HER, WAT, MOD, PLA, FOR, D50, D60, D70, D80, D90, D00) | `NW-OR-ROY-0003` |
| Shopify variant SKU | artwork code + support + size | `NW-OR-ROY-0003-CAN-16x20` |
| Custom Creations proof | `NW-CC-<order>-v<n>` | `NW-CC-1042-v2` |
| Site image | `NW-SI-<slot>-<D or M>-v<n>` (D desktop, M mobile) | `NW-SI-HOME-HERO-D-v1` |

Numbers are never reused, even after an artwork is withdrawn.

## Sheet 1 — Originals

| Column | Content |
|---|---|
| code | `NW-OR-…` |
| title | Artwork name (US English) |
| collection / group | e.g. The Royal Collection / ROY |
| species, breed, colour | e.g. dog, Labrador, chocolate |
| pose / setting | short description, used for duplicate checks |
| tool, model | e.g. Higgsfield, Seedream 5.0 Pro |
| prompt | exact prompt used |
| date, reviewer | creation date, who approved |
| native size, processing | e.g. 2048 × 2560, `upscaled ×2` |
| sha256 | of the master file |
| supports | which supports suit it (print, framed, canvas, mug, cushion, case, digital) |
| file locations | Drive paths (inside `Nekowoof-art/`) of master, web, social, support versions |
| status | DRAFT · APPROVED · ON STORE · WITHDRAWN |

## Sheet 2 — Site images

| Column | Content |
|---|---|
| code, slot | e.g. `NW-SI-HOME-HERO-D-v1`, Home hero desktop |
| placement | the one page and section where it is used (charter rule 1) |
| breed(s) | one breed per image |
| tool, model, prompt, date | as above |
| native size, processing | `native` or `upscaled ×N` |
| sha256 | of the web file |
| status | PROVISIONAL · APPROVED · REPLACED |

## Checks before accepting a new artwork

1. Same breed already in the same group → **refused**.
2. Same breed + colour + pose anywhere else → avoided (change pose, colour or setting).
3. Exact duplicate files → detected by `sha256`.
4. Near-duplicates (resized or re-encoded copies) → compared by eye until a perceptual-hash tool exists
   (FUTURE, [tools/](../tools/README.md)).
5. A site image used in more than one placement → flagged (visual charter rule 1), except a product shown where it
   is sold.
