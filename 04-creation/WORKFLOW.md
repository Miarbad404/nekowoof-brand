# Creation workflow

Status: **PROPOSED** (2026-11-28). Adjusted in practice during the 7-day production.

Related: [VISUAL-CHARTER](../01-brand/VISUAL-CHARTER.md) (image rules), [ORIGINALS-PLAN](../02-offer/ORIGINALS-PLAN.md) (collections, breeds), [STYLES](../02-offer/STYLES.md) (Custom styles), [decisions 04. Creation](../00-management/DECISIONS.md#04-creation).

## The 7-day production (after the owner buys the tool)

| Day | Work | Who | Rule |
|---|---|---|---|
| 0 | Buy the plan, turn off auto-renewal, send the purchase date; cloud folders already created (2026-11-28, below) | Owner | Refund deadline = day 6 |
| 1 | Comparison test: 5 pets × 4 styles × 3 models ([prompts/DAY-1-TEST.md](prompts/DAY-1-TEST.md)); choose one model per style ([TOOLS.md](TOOLS.md)) | Owner + Claude | Only unlimited models, zero credits |
| 2–3 | Originals: 72 artworks ([prompts/ORIGINALS.md](prompts/ORIGINALS.md)), 2–4 tries each, keep the best | Owner | One breed at most once per collection |
| 4 | Store images: hero, universe cards, page banners, styles, breed portraits ([prompts/SITE-IMAGES.md](prompts/SITE-IMAGES.md)) | Owner | Desktop and mobile composed separately |
| 5 | Collection covers, 9 US event visuals, social bank ([prompts/EVENTS-AND-SOCIAL.md](prompts/EVENTS-AND-SOCIAL.md)) | Owner | No text in images |
| 6 | Last generations; decide: keep the plan or ask for the refund | Owner | Zero credits used if a refund is possible |
| 7+ | Review, select, code, register, upscale, export (below) | Claude + owner | Owner approves every artwork |

## From prompt to store, for each artwork

1. **Generate** with the prompt from [prompts/](prompts/README.md). Save the raw output with its prompt and model.
2. **Review** (person, then Claude checks):
   - breed is correct (shape, coat, ears, tail, colors); anatomy is right (paws, eyes, teeth, number of legs);
   - no text, letters, signature, watermark or logo; no ornate or gilded frame;
   - fits its collection's mood; not a near-duplicate of an existing artwork ([REGISTRY.md](REGISTRY.md) checks);
   - nothing protected: no real brand, character or recognizable artwork.
3. **Select** the best version; reject the others (kept in a `rejected/` folder for 30 days, then deleted).
4. **Code and register**: give the code `NW-OR-<group>-<nnnn>` and fill the registry row.
5. **Master**: upscale to print size, record `native` or `upscaled ×N`. Print pixels = final size in inches × PPI
   (e.g. 16 × 20 in at 200 PPI = 3200 × 4000 px; 12 × 16 in at 300 PPI = 3600 × 4800 px). Exact sizes, bleed and
   wrap come from the validated supplier ([05-suppliers/](../05-suppliers/README.md)).
6. **Support versions** only for supports that suit the composition (mug wrap, cushion, phone case), once the
   supplier templates are known.
7. **Web version** for the store: JPG sRGB, quality 80–85, about 2000 px long side.
8. **Social versions**: 1080 × 1350 and 1080 × 1920, small corner logo. Web size only, never the master.
9. **Shopify** (later): product as Draft, tags collection / style / species / breed, variants per support and
   size from approved offers only.

## Composition rules for artworks

- Generate in **4:5 portrait**, the subject inside the central 80 %, so 3:4 and 1:1 crops stay possible. Re-check
  once supplier sizes are fixed.
- Plain or softly detailed backgrounds; space around the animal; no element cut at the edges.
- No text, no frame drawn in the image (frames are real products, chosen with the supplier).

## Cloud folders (outside Git)

Storage (VALIDATED 2026-11-28, owner): the Google Drive of the company account proxavollc@gmail.com, folder
`Nekowoof-art`. On PC maison: `G:\Mon Drive\Nekowoof-art` (Google Drive for desktop, "Stream" mode, folder available offline);
on another computer the drive letter may differ. Subfolders created on 2026-11-28.

```
Nekowoof-art/
  00-test/            Day 1 comparison outputs
  01-originals/<GROUP>/<code>/   raw/, master/, supports/, web/, social/
  02-site-images/<slot>/         raw/, master/, web/
  03-events/<event>/
  04-social-bank/
  05-suppliers/<supplier>/       supplier photo kits and references (e.g. prodigi/)
  rejected/           deleted after 30 days
```

Registry: PROPOSED (2026-11-28) as a CSV file in this repository, `04-creation/registry.csv`, holding only Drive paths
(not created until the owner validates; rules in [REGISTRY.md](REGISTRY.md)). Backup: a weekly copy of the Drive
folder on an external disk (PROPOSED 2026-11-28). Images never go into Git, except the small web images of the site. Only web-size site images go into Git
([site-images/](site-images/README.md)). Customer photos never go into these folders; they have their own private storage
([06-operations/CUSTOMER-PHOTOS.md](../06-operations/CUSTOMER-PHOTOS.md)).
