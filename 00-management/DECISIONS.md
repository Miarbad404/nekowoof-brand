# Decision register

Statuses: **VALIDATED** (approved by the owner) · **PROPOSED** (recommendation, not approved) · **PENDING** (waiting
for information or a choice) · **FUTURE** (target, not built or published) · **BLOCKED** (prevented by a dependency) ·
**COMPLETED** (done and verified).

Rules
- One section per area, same numbers as the folders. Newest entry first in each section, with its date.
- A PROPOSED item becomes VALIDATED only with the owner's explicit approval.
- A replaced decision is removed (history stays in Git). The register of the old repository before this move is
  `Miarbad404/nekowoof`, branch `site-spec`, commit `452b819`, file `docs/DECISIONS.md`.
- Baseline: NekoWoof Master Instructions V1.0 and Knowledge Pack V1.0 (2026-11-25). Where an entry below differs
  from them, the entry below applies.
- Paths name the place a file has in this repository (everything was moved on 2026-11-28, see [MIGRATION.md](MIGRATION.md)).

## 00. General and management

- **VALIDATED** — 2026-11-28 (owner): "je veux que le chat soit juste pour demander d'aide et conseils, et tout ce qui
  est écriture sur le repos etc se fait dans claude code" — answered "oui" to the rule "le chat conseille, Claude
  Code écrit". Claude chats (project "NekoWoof — Atelier") read this repository if they can but never write; they end
  with a block "À enregistrer dans Claude Code". Only Claude Code (on a PC, or the Code tab) writes to the repository.
- **VALIDATED** — 2026-11-28 (owner): "Je valide ton architecture Claude Code + Obsidian Vault + Obsidian Git +
  GitHub Free" and "les adaptations proposées et la gouvernance simplifiée avec les catégories A et B". The local
  copy of this repository is the Obsidian vault; the official version is GitHub `main`; Markdown links (not
  wikilinks); procedures stay notes and skills only trigger them; the phone works through Claude Code cloud.
  Categories A / B: [CLAUDE.md](../CLAUDE.md#two-categories-of-changes-owner-2026-11-28). No GitHub Pro and no
  Obsidian Sync for now.
- **VALIDATED** — 2026-11-28 (owner): infrastructure must speed up NekoWoof, not delay it: minimal setup, tested,
  then back to commercial priorities; improvements come from real missions.
- **VALIDATED** — 2026-11-28 (owner): "on oublie projet nekowoof dans claude, et on fait un autre projet qui est aussi
  toujours à jour avec github et obsidian". The old Claude project "NEKOWOOF — Fine Pet Art & Lifestyle" is no
  longer used (kept, not deleted; its docs 00–09 are outdated). New Claude project "NekoWoof — Atelier": no documents,
  only instructions that make each conversation read this repository live (see ROADMAP section C).
- **VALIDATED** — 2026-11-28 (owner): phase order — artwork creation (phase 2) comes right after the decision
  register, to prepare the 7-day production; proxavollc.com stays under `08-legal/` for now.
- **VALIDATED** — 2026-11-28 (owner): new repository `Miarbad404/nekowoof-brand`, one folder per business area, is
  the single source of truth. The old repository `Miarbad404/nekowoof` will be archived (not deleted) once
  everything is moved.
- **VALIDATED** — 2026-11-28 (owner): everything else from the old repository is moved at once (phases 2–9 in one
  pull request), without file-by-file review; documents are adjusted in practice before launch.
- **VALIDATED** — 2026-11-25: no affiliation and no generic dropshipping at launch; CJ is out of the launch scope.
- **VALIDATED** — 2026-11-25: Claude works on development; a future team of Grok bots may handle operations, without
  reactivating the eight former agents. No agent is created without the owner's approval.
- **VALIDATED** — 2026-11-25: repositories stay private; no additional GitHub subscription.
- **COMPLETED** — 2026-11-25: GitHub branch protection is not available on this plan; the owner is the only one
  who merges.
- **PENDING** — Paid GitHub plan for enforced branch protection (not needed while the owner is the only one merging).
- **VALIDATED** — International architecture; the United States is the priority launch market. Other markets only
  after owner approval and compliance checks.
- **VALIDATED** — Languages: French with the owner; English for documents and code; US English for storefront copy
  at launch.

## 01. Brand

- **VALIDATED** — 2026-11-28 (owner): NekoWoof — Fine Pet Art & Lifestyle, brand of Proxavo LLC, is described as an
  **online store** selling pet wall art (prints, canvas, framed art, digital files), gifts (mugs, cushions, phone
  cases) and personalized pet portraits, with a **bright, warm and trustworthy look**. Replaces "premium art
  gallery". Print on demand is the production method, not the positioning.
- **VALIDATED** — 2026-11-27 (owner): logo no. 10 (line-art dog in oak gold, cat in forest green) for the header and
  main logo; the same duo inside a circle for the favicon and social avatars. Redrawn as SVG by tracing; wordmark in
  Cormorant Garamond 600 and tagline in Jost 500, as paths. Files in `01-brand/logo/`, build scripts in
  `tools/logo/`. Replaces logo A.
- **VALIDATED** — 2026-11-27 (owner, after the first AI images looked too artificial): palette — background warm
  white `#FAF8F5`, text blue-charcoal `#222A30`, buttons and announcement bar forest green `#34573F`, alternate
  sections light sage `#EEF1EA`, secondary background linen `#E7E1D8`, details oak gold `#B8915F` (sparingly).
  Replaces ivory / olive / antique gold / charcoal. Values in `01-brand/tokens.css`.
- **VALIDATED** — 2026-11-27: `01-brand/references/02_HOME_FINISH_REFERENCE.png` is the target for the header and
  home layout (top bar, search left / logo centered / icons right, menu row, hero composition, proportions). Its
  colors, logo and claims ("Worldwide Shipping", "Premium Quality"…) are not validated.
- **VALIDATED** — `01-brand/references/01_WEBSITE_REFERENCE.jpg` remains a layout reference. Its colors were
  replaced by the 2026-11-27 palette, its "gallery" atmosphere by the 2026-11-28 description, and its commercial
  claims are not validated.
- **VALIDATED** — 2026-11-27 (owner, permanent): visual charter (`01-brand/VISUAL-CHARTER.md`):
  - no editorial image reused across categories, banners, pages, styles or sections (exception: a commercial
    artwork in its own product placements and collections);
  - dedicated artwork per universe, collection, category and breed;
  - banner minimums for US screens: desktop 2880 px wide (3840 recommended, not required), inner-page banners
    2880 × 1440, mobile 1300 × 1734, each composed separately for desktop and mobile; clean upscales allowed when
    recorded as `upscaled ×N` (replaces the earlier 4K-master rule);
  - native Shopify responsive images; no text or interface in images; masters, web and print files kept apart;
  - an asset registry with duplicate detection and native-vs-upscaled marking.
  The charter is a condition of **commercial** validation; it does not block technical work with provisional images.
- **VALIDATED** — 2026-11-27: site images look like real photographs (bright real interiors, natural daylight, one
  breed per image). They are staging images, never presented as customer photos or reviews. The 12 current preview
  images are provisional and do not meet the charter.
- **VALIDATED** — 2026-11-26: "We sell royal art, not a royal frame." No ornate, carved or gilded frame and no
  unconfirmed finish is shown as a product, including on Home. Sober frames may appear in concepts only; any
  commercial image must match an approved supplier reference. The brand is not royal-only: Home shows both universes
  and several art styles.
- **VALIDATED** — Typefaces: Cormorant Garamond (headings; "Cormorant" in the Shopify font library), EB Garamond
  (text), Jost (small interface text). All SIL OFL 1.1.

## 02. Offer

- **PROPOSED** — 2026-11-28: Originals catalogue plan ([02-offer/ORIGINALS-PLAN.md](../02-offer/ORIGINALS-PLAN.md)): 7 collections in 12 groups,
  72 artworks over 36 breeds, codes `NW-OR-<group>-<nnnn>`, one breed at most once per collection, colour variants
  for popular breeds.
- **VALIDATED — 2026-11-28 (owner)**: "Je valide l'option A". Originals volume = option A: the 72 planned artworks
  plus about 30 colour variants of the most popular breeds, ~100 artworks (`02-offer/ORIGINALS-PLAN.md`). Options B
  and C are not pursued.
- **VALIDATED** — Two universes: **Custom Creations** (from the customer's pet photo) and **NekoWoof Originals** (our
  own artworks, no photo). Browsing axes: by product; by style (Custom) or by collection (Originals); by breed.
- **VALIDATED** — Product families at launch: Portraits & Wall Art (Fine Art Prints, Framed Art, Gallery Canvas,
  Digital Art); Gifts & Accessories (Mugs, Cushions, Phone Cases).
- **FUTURE** — Apparel (T-Shirts, Sweatshirts, Hoodies, Caps) in both universes; hidden until validated.
- **VALIDATED** — Launch Custom styles: Heritage Oil, Soft Watercolor, Modern Minimal, Royal Regalia.
- **FUTURE** — Style extensions: Playful Portraits, Forever Loved, Vintage & Retro, Pop Art, Signature Line Art.
- **FUTURE** — Originals collections (target): The Royal, Watercolor, Playful, Forever, Modern and Heritage
  Collections; Through the Decades (1950s → 2000s). Launch selection PENDING.
- **VALIDATED** — Purchase options: Digital Only, Physical Only, Physical + Digital. The HD file is not
  systematically included with physical products.
- **VALIDATED** — Prices and product specifications stay hidden until suppliers are validated.
- **PENDING** — Launch products, sizes, prices, margins, premium inclusions.

## 03. Store

- **VALIDATED** — 2026-11-28 (owner): main menu with **six tabs**: Home · Custom Creations · NekoWoof Originals ·
  Shop by Breed · How It Works · Our Story. Shop by Breed is a top-level tab (one click to a breed); only breeds that
  have artworks are shown, never an empty page. Art Styles stays inside Custom Creations. Replaces the five-tab menu
  of 2026-11-25.
- **VALIDATED** — 2026-11-25: Custom Creations is a direct link (no mega menu); NekoWoof Originals keeps a menu by
  collection / product / breed (illustrated if the theme allows it without heavy custom code).
- **VALIDATED** — 2026-11-27 (owner): the Custom Creations page shows the same animal in the four styles.
- **PENDING** — 2026-11-27: put the new logo and favicon on the Dwell draft (needs Chrome on the owner's computer).
- **COMPLETED** — 2026-11-27: Dwell draft on `nekowoof-dev`: main menu (5 tabs, before the six-tab decision),
  announcement bar, hero (`nekowoof-hero`, height Large), intro text, three media-with-text blocks (Custom
  Creations, NekoWoof Originals, How It Works), palette applied. Placeholder product and collection sections hidden
  until real products exist. Nothing published.
- **PROPOSED** — 2026-11-27: theme **Dwell** (Horizon family, free), under test. Alternative: Horizon.
- **COMPLETED** — 2026-11-27: development store `nekowoof-dev.myshopify.com` created (Basic plan preview, no test
  data). Dwell added as an unpublished draft theme; Horizon is the store default.
- **VALIDATED** — 2026-11-27: custom theme development stopped. The store uses a **standard Shopify theme**,
  configured in the theme editor, with as little custom code as possible. Studio, the HTML prototype and all
  theme-development branches are abandoned; the test store `nekowoof-preview` was deleted; `nekowoof-pod-dev-v3`
  is not used.
- **PROPOSED** — Shopify "Digital Downloads" app (free, official) for Originals digital delivery; installing it needs
  the owner's approval.
- **VALIDATED** — 2026-11-25: motion with native CSS/JS only, discreet, `prefers-reduced-motion` respected, no
  loading screen or forced scrolling.

## 04. Creation

- **VALIDATED** — 2026-11-28 (owner): "je le telecharge et je mets le google proxavollc@gmail.com". Image storage =
  the Google Drive of the company account proxavollc@gmail.com, folder `Nekowoof-art`. Never images in Git, except
  the small web images of the site already planned ([04-creation/WORKFLOW.md](../04-creation/WORKFLOW.md)).
- **PROPOSED** — 2026-11-28: weekly backup copy of the Drive folder on an external disk.
- **PROPOSED** — 2026-11-28: the artwork registry becomes `04-creation/registry.csv` in this repository (same columns
  as [04-creation/REGISTRY.md](../04-creation/REGISTRY.md), filled by Claude Code, Drive paths only), instead of a
  cloud spreadsheet. Not created until the owner validates.
- **PROPOSED** — 2026-11-28: upscaling with Higgsfield (credits, from 2 per image; ByteDance up to 4K or Topaz by
  factor; no Topaz Generative for final artworks). One upscaled master per validated artwork, product versions derived
  from it without credits; no upscaling on days 1–6; test ByteDance and Topaz on one image first
  ([04-creation/TOOLS.md](../04-creation/TOOLS.md)).
- **VALIDATED** — 2026-11-28 (owner): "rappelle-moi d'ici 4h à acheter higgsfield offre plus annuel" and "dés qu'on
  achete on travail sur sa". Image tool **Higgsfield Plus, annual** ($300, Black Friday offer) for Originals, store
  images and social content; production starts as soon as it is bought. Not bought yet. Ultra and Business plans
  set aside (same 7-day window, or unlimited only for video). First 7 days: comparison test, then mass generation
  with unlimited models only (no credits). Facts: [04-creation/TOOLS.md](../04-creation/TOOLS.md).
- **PENDING** — AI image model per style, chosen after the comparison test.

## 05. Suppliers

- **PROPOSED** — 2026-11-28: supplier ranking 1) Prodigi, 2) Lumaprints (US wall art), 3) Gelato or Printify standard
  service as backup for gifts; FinerWorks set aside (no hold before printing, required for Custom Creations). Final
  choice between "Prodigi only" and "Lumaprints for wall art + Prodigi for gifts", after the samples
  ([05-suppliers/SUPPLIER-RECAP.md](../05-suppliers/SUPPLIER-RECAP.md) §5).
- **PROPOSED** — 2026-11-28: samples at the end of the Higgsfield week: the same print, frame and canvas (same size,
  same Originals artwork) at Prodigi (−50 % first sample) and Lumaprints ($50 credit); free accounts created during
  the week. Ordering is spending: owner approval first.
- **PROPOSED** — 2026-11-28: supplier photos only for the chosen supplier; never antique gold or silver frames
  (visual charter); keep black, white and natural.
- **PENDING** — Print-on-demand suppliers: multi-supplier architecture, regional production preferred. None
  validated. Qualification work in [05-suppliers/](../05-suppliers/README.md).

## 06. Operations

- **VALIDATED** — 2026-11-28 (owner, with `CLAUDE.md`): customer photos go only to services the owner has
  authorized and that do not train on them; never through Higgsfield. Customer portraits use the chosen model's own
  paid API. Customer photos and print masters are never stored in Git.
- **PENDING** — How the Custom Creations order collects its options and photo, replacing the abandoned 6-step
  Atelier: native product options + photo after purchase, a personalization app, or a small custom block. Decided
  once the theme and supplier references are known.
- **PENDING** — How the customer sends the photo (private upload before or after payment), private storage
  provider, retention and deletion period, list of processors.
- **PROPOSED** — 2026-11-25: reminders when the customer does not answer a proof, at 48 hours and 5 days. What
  happens after the last reminder: PENDING.
- **PENDING** — Number of revisions, refund rules, proof turnaround wording.
- **VALIDATED** — Custom Creations: payment, then AI-assisted creation, quality control, proof, approval or revision,
  final file, production or digital delivery. No artificial delays.
- **VALIDATED** — No custom physical portrait goes to production before the customer's explicit approval; no
  implicit approval. The approval proof is distinct from the HD file that is sold.
- **VALIDATED** — NekoWoof Originals: no photo, no proof; automated digital download after payment; physical orders
  routed to print on demand once the integration is tested and approved.
- **FUTURE** — Smart previews before purchase: the architecture stays compatible; not built at launch.

## 07. Marketing

- **PROPOSED** — 2026-11-28: free scheduling with Meta Business Suite (up to 75 days, Stories included) and TikTok
  Studio (10 days, videos only); one post a day prepared in batches and approved by the owner; slideshow videos first,
  mockups only with the validated supplier's real frames, AI animations later; caption recipe in 4 parts
  ([07-marketing/SOCIAL-MEDIA.md](../07-marketing/SOCIAL-MEDIA.md)).
- **FUTURE** — 2026-11-28 (owner): Instagram and TikTok posting automated with Grok bots, after the store is live.
  Until then: reserve @nekowoof on both, profile picture [01-brand/logo/social-avatar-green.svg](../01-brand/logo/social-avatar-green.svg), no posting before
  the store has products. Rules to keep when automating: official posting APIs only (Instagram Graph API with a
  professional account, TikTok Content Posting API); human approval before each post; AI-content label on
  realistic AI images; no unverified claims (prices, delays, hand-painted); no pet photos without the owner's
  consent; no paid ads without owner approval.
- **PROPOSED** — 2026-11-28: start posting 2–3 weeks before launch (Meta Business Suite and TikTok Studio first).
  Posts use web versions, never print files; the "web preview" explanation lives on product pages and in the FAQ,
  not in every post.

## 08. Legal

- **PROPOSED** — 2026-11-25: proxavollc.com repositioning — Proxavo LLC presented as the U.S. company that creates
  and operates NekoWoof, verified facts only ([08-legal/COMPANY.md](../08-legal/COMPANY.md)). Nothing published.
- **VALIDATED** — Baseline rules: no fake reviews, testimonials, certifications, promotions or guarantees; no ®
  without a valid registration; no "handcrafted", "hand-painted", museum-quality, delivery or origin claims unless
  verified; AI-assisted art is never presented as hand-painted; no customer photo in the catalogue without specific
  consent.
