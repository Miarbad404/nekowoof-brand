# Visual charter (permanent requirement)

Status: **VALIDATED** (owner, 2026-11-27). It applies to every visual of the store and its social accounts. Banner minimums amended by the owner on 2026-11-27 (US screens: 1920 × 1080 is the most common desktop screen, StatCounter June 2026; phones mostly 375–430 points wide at 3× density). It is a condition of **commercial** validation; technical work may proceed with provisional assets, which the registry flags.
It complements the frame rule ("we sell art, not royal frames") and the honesty rules of [CLAUDE.md](../CLAUDE.md).

## Rules

| # | Rule | How it is enforced |
|---|---|---|
| 1 | **No reuse of the same editorial image** across two different categories, banners, pages, styles or sections | [04-creation/site-images/README.md](../04-creation/site-images/README.md) records every placement; an editorial image used in more than one placement is flagged |
| 2 | **Dedicated artwork** for each universe, collection, category and breed | One registry entry per slot; no slot is "done" while it borrows another slot's image |
| 3 | Final main banners have masters of **at least 2880 px wide on desktop and 1300 px wide on mobile** (3840 px desktop recommended), sized for their ratio | Minimum master sizes below; the web file is derived from the master |
| 4 | **Independent desktop and mobile compositions** for banners | Two registry entries per banner (desktop and mobile), each composed for its format, never a crop of the other |
| 5 | **Native Shopify responsive delivery** | Dwell's image settings (responsive by default); if custom code is ever added: `image_url` with `widths`, `srcset`/`sizes`, width and height, lazy below the fold, `fetchpriority="high"` for the first banner |
| 6 | **Visual asset registry** | [04-creation/site-images/README.md](../04-creation/site-images/README.md) (site images) and the artwork registry ([04-creation/REGISTRY.md](../04-creation/REGISTRY.md)) |
| 7 | **Detect identical files and reuses** under different names | Exact SHA-256 duplicates detected automatically. Visual near-duplicates (resized or re-encoded copies) need a perceptual hash (tool FUTURE, [tools/](../tools/README.md)). Until then they are reviewed by eye. |
| 8 | Separate **native HD** from **upscaled** files | Each entry records the generator's native size and the processing (`native` or `upscaled ×N`). An upscaled file is never called native HD; it is allowed for banners and cards when the upscale is clean and recorded as `upscaled ×N`. |
| 9 | **No text, buttons or navigation inside images** | Visual review before approval; live Shopify text only |
| 10 | Strict separation of **masters, web images and print files** | See the storage table below |

**Exception:** a commercial artwork (a product) may appear in all its transactional placements: product page, collection grids, related works, search, cart, wishlist, and the collections it belongs to. Rule 1 covers editorial imagery (banners, universe and category cards, style examples, covers, story visuals), not a product shown where it is sold.

## Minimum master sizes (final assets)

| Use | Ratio | Minimum master | Web file (derived) |
|---|---|---|---|
| Main banner, desktop | 12:5 | **2880 × 1200** (3840 × 1600 recommended) | 2880 × 1200 |
| Main banner, mobile | 3:4 | **1300 × 1734** | 1300 × 1734 |
| Page banners (inner pages) | 2:1 | 2880 × 1440 | 2400 × 1200 |
| Universe / category cards | 4:5 | 2400 × 3000 | 1600 × 2000 |
| Collection covers | 4:5 | 2400 × 3000 | 1600 × 2000 |
| Style examples | 4:3 | 2400 × 1800 | 1600 × 1200 |
| Breed portraits | 1:1 | 1600 × 1600 | 800 × 800 |
| Artworks for sale | per artwork | per print size; final print specifications depend on the selected suppliers | 2000 px long side |

## Storage

| Kind | Where | In Git? |
|---|---|---|
| Artistic and print masters (high resolution, lossless) | Owner's private storage, outside the repository | No |
| Print files (per supplier and size) | Private production storage | No |
| Web images (derived, JPG sRGB, quality 80–85) | [04-creation/site-images/](../04-creation/site-images/README.md) (site images), then Shopify Files | Yes (web size only) |
| Customer photos | Private storage (to be selected) | Never |

## Status of the current images
- Current site images and their status: [04-creation/site-images/README.md](../04-creation/site-images/README.md). All are provisional until they meet this charter. The hero placed on the Dwell draft on 2026-11-27 is 1672 × 941 px (below the 2880 px minimum) and has no separate mobile composition.
