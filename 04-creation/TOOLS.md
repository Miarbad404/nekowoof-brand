# Image tools

Status: **PROPOSED** (2026-11-28), except the Higgsfield Plus annual choice (VALIDATED 2026-11-28). Nothing bought yet. The owner decides and pays; Claude never buys credits.
Source: old repository `docs/ROADMAP.md` (session of 2026-11-28 morning) and `docs/DECISIONS.md`.

## Proposed choice

| Use | Tool | Status |
|---|---|---|
| Originals artworks, store images, collection covers, event and social visuals | **Higgsfield Plus, annual** (web app higgsfield.ai) | VALIDATED 2026-11-28 (owner) — not bought yet |
| Customer portraits (Custom Creations) | The model that wins the comparison test, through **its own paid API** (OpenAI or Google), which does not train on API data by default | PENDING (after the test) |
| Upscaling print masters | Higgsfield upscale, paid in credits (from 2 per image): ByteDance (up to 4K) or Topaz (by factor); no Topaz Generative for final artworks. One upscaled master per validated artwork (~100 Originals); every product version is derived from it without credits. No upscaling on days 1–6 (keeps the refund possible); test ByteDance and Topaz on one image first | PROPOSED (2026-11-28) |

**Customer photos never go through Higgsfield**: it trains on user content by default, and no-training is offered
on Enterprise only. [VALIDATED rule, [00-management/DECISIONS.md](../00-management/DECISIONS.md) §06]
Photos of the owner's and friends' pets may be used for the Day 1 test only with their owners' consent.

## Higgsfield Plus — facts recorded on 2026-11-28 (owner's regional pricing)

Re-check every figure at checkout: prices and offers change. Prices re-checked on the plans page on 2026-11-28:
unchanged. Ultra and Business plans set aside (same 7-day window, or unlimited only for video).

| Item | Recorded value |
|---|---|
| Price | $49/month, or $25/month billed yearly ($300) in the Black Friday offer |
| Credits | 1,000 per month, not carried over |
| 7-day unlimited window | Nano Banana Pro, Seedream 5.0 Pro, GPT Image 2.6 (2K; GPT free only in low/medium quality) |
| Unlimited while subscribed | Nano Banana, Kling O1 Image, Seedream 4.5 / 5.0 Lite, Flux.2 Pro |
| Where unlimited applies | Only on higgsfield.ai, not through the Claude connector |
| Refund | First purchase, within 7 days, zero credits used, minus up to 6 % fee |
| Accounts | Separate accounts for the owner and for his brother's dropshipping project |

Open questions for Higgsfield support (owner, PENDING):
1. Is the 7-day unlimited window one-time, or renewed each month?
2. Is the Black Friday annual offer refundable under the same 7-day rule?

Buying choice (VALIDATED 2026-11-28, owner): Plus annual, $300 (Black Friday). Paid with the Proxavo LLC Wise card (invoice in the
company name). At checkout: confirm $300, turn off auto-renewal; send Claude the purchase date (the refund deadline is day 6 at the latest); production starts the
same day.

## Comparison candidates

GPT Image (OpenAI) · Google Nano Banana Pro · Seedream (ByteDance) · FLUX.2 Pro (Black Forest Labs) · Adobe Firefly.
Day 1 test protocol: [prompts/DAY-1-TEST.md](prompts/DAY-1-TEST.md). Results go in a table here (model × style: resemblance, art quality,
artifacts, speed), then the owner chooses one model per style.

| Style | Model A | Model B | Model C | Chosen |
|---|---|---|---|---|
| Heritage Oil | — | — | — | PENDING |
| Soft Watercolor | — | — | — | PENDING |
| Modern Minimal | — | — | — | PENDING |
| Royal Regalia | — | — | — | PENDING |

## Rules for any tool

- Check the terms before use: who owns the output, commercial use, training on inputs, data retention.
- Record in the registry which tool and model made each image ([REGISTRY.md](REGISTRY.md)).
- No paid plan, credits or API key without the owner's approval. API keys never in Git or chat.
