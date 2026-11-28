# Site architecture

Status: navigation **VALIDATED** (six tabs, 2026-11-28); the rest is the reference for configuring Dwell, adjusted in
practice. Sources: old repository `docs/SITE-ARCHITECTURE.md` §1, §5 and `docs/MASTER-SPECIFICATION.md` §4–5,
§15–17, §20–25, §29. Page content: [Home](PAGES/HOME.md), [Custom Creations](PAGES/CUSTOM-CREATIONS.md), [Originals](PAGES/ORIGINALS.md), [How It Works](PAGES/HOW-IT-WORKS.md), [Our Story](PAGES/OUR-STORY.md), [other pages](PAGES/OTHER-PAGES.md). Order and photo rules: [06-operations/](../06-operations/README.md).

The store uses the standard theme **Dwell** configured in the editor. This file says *what* the store must do;
custom code only where the editor cannot do it, after the owner agrees.

Rules on every page:
- Two universes, equal weight: Custom Creations and NekoWoof Originals.
- Not royal-only: Royal Regalia is one style out of four, The Royal Collection one collection out of several.
- No price, product, size or finish unless it is a real, approved offer. No empty category is published.
- Text, buttons and claims are live theme text, never inside images.

## 1. Main menu — six tabs [VALIDATED 2026-11-28]

```mermaid
flowchart LR
  H[Header] --> N1[Home]
  H --> N2[Custom Creations<br/>direct link]
  H --> N3[NekoWoof Originals<br/>dropdown]
  H --> N4[Shop by Breed]
  H --> N5[How It Works]
  H --> N6[Our Story]
  H -.utilities.-> U[Search · Account · Wishlist · Cart · locale]
  N3 --> M1[Shop by Collection]
  N3 --> M2[Shop by Product]
  N3 --> M3[Shop by Breed]
  N3 --> M4[Featured collection]
```

| Tab | Destination | Behaviour |
|---|---|---|
| Home | `/` | — |
| Custom Creations | Custom Creations page | Direct link, no dropdown. Art Styles live inside this page. |
| NekoWoof Originals | Originals landing | Dropdown on desktop (collections / products / breeds, featured collection card); accordion in the mobile drawer. Illustrated only if the theme allows it without heavy custom code. |
| Shop by Breed | Breed index page | Dogs / Cats, one click to a breed. Only breeds that have artworks; never an empty page. |
| How It Works | How It Works page | Two tracks: Custom and Originals |
| Our Story | Our Story page | — |

Status on the Dwell draft: five tabs configured on 27/11; **Shop by Breed to add** once breed pages have artworks
([00-management/ROADMAP.md](../00-management/ROADMAP.md)).

Utilities: search, account, wishlist, cart, order tracking (native order status page), country/currency selector
hidden while only the US is active, contact, FAQ, policies.

## 2. Header

**Desktop** (target: [01-brand/references/02_HOME_FINISH_REFERENCE.png](../01-brand/references/02_HOME_FINISH_REFERENCE.png)):
1. thin forest-green announcement bar, verified messages only;
2. search left, logo centered, account / wishlist / cart (and locale if needed) right;
3. the six tabs centered below the logo. Compact sticky header on scroll.

**Mobile:** menu button, centered logo, search, cart; side drawer with accordion navigation (Originals opens
Collections / Products / Breeds); account, wishlist and locale at the bottom of the drawer.

## 3. Desktop, tablet and mobile

Breakpoints follow the theme (typically mobile < 750 px · tablet 750–989 px · desktop ≥ 990 px): check Dwell's real
breakpoints on the draft.

| Element | Desktop (≥ 990) | Tablet (750–989, touch) | Mobile (< 750, touch) |
|---|---|---|---|
| Header | Full header, six tabs | Menu button + logo + search + cart; tabs in the drawer; landscape ≥ 990 uses desktop | Menu / logo / search + cart |
| Originals menu | Dropdown, keyboard accessible | Accordion in the drawer, featured card last | Same |
| Drawer | — | Side panel ~60 % width, focus trapped, Escape and close button | Full-width panel |
| Hero | 12:5 image, text in the calm zone | Portrait: 3:4 image; landscape: 12:5 | 3:4 separate composition, CTAs side by side |
| Trust bar | 4 in a row | 2 × 2 | 2 × 2 |
| Universe cards | 2 equal cards | Side by side | Stacked |
| Styles, collections, breeds | Grids of 3–4 | Grids of 2–3 or rails | Rails with scroll snap, next item partly visible |
| Artwork grid | 4 per row, filters in a side column | 3 per row, filters in a drawer | 2 per row, filters in a drawer |
| Photo input | File picker + drag and drop | Picker or camera | Picker or camera (images only) |
| Motion | Full, discreet | Lighter depth | Reveal only, no parallax |

Common rules: touch targets ≥ 44 × 44 px; nothing hover-only (tap and keyboard work, iPad keyboards included);
sticky bars respect the iPhone safe area; no horizontal overflow; responsive, lazy images below the fold.
Test on iOS and Android, main screen sizes.

## 4. Search, filters, wishlist

- **Search** finds an artwork, collection, breed, style or product type; illustrated suggestions; a no-results page
  with alternatives. Native predictive search; styles and breeds need tags or metafields to be searchable.
- **Filters:** Dogs/Cats, breed, collection, style, product type, format, price, availability. A filter with no
  possible result is never shown. Search & Discovery app (free, official) — store-wide, see [SHOPIFY-SAFETY.md](SHOPIFY-SAFETY.md).
- **Wishlist:** theme or browser storage first; sync through the customer account later.

## 5. Cart and checkout

- Native Shopify cart and checkout, with the payment methods actually enabled (owner only).
- The cart shows product and universe, quantity, style or artwork, size / finish / options, price, total, useful
  delivery information; items can be edited and removed. Custom choices stay attached to the line (line item
  properties).
- The customer photo is never exposed by a public URL ([06-operations/CUSTOMER-PHOTOS.md](../06-operations/CUSTOMER-PHOTOS.md)).
- No fake prices, fake discounts or hidden fees. Test data on the dev store is marked as test.

## 6. Customer account

Orders, tracking, custom orders, **proofs (view, approve, request a revision)**, digital downloads, personal details.
Shopify's native account does not handle proofs: at launch the private proof page is reached by a signed link in
the email ([06-operations/PROOF-AND-APPROVAL.md](../06-operations/PROOF-AND-APPROVAL.md)); integration into the account later (app). [PROPOSED]

## 7. Footer

| Column | Links |
|---|---|
| Explore | Custom Creations, NekoWoof Originals, Shop by Breed, How It Works |
| Customer Care | Contact, FAQ, Track Your Order, My Account, Shipping Information |
| About NekoWoof | Our Story |
| Legal | Privacy Policy, Terms of Service, Refund Policy, Shipping Policy, Cookie Preferences (native banner if needed) |
| Newsletter and social | Active accounts only; newsletter with explicit consent |

## 8. Motion [VALIDATED 2026-11-25]

Alive but never over-animated. Theme's native reveal and hover effects first. Micro-interactions 150–300 ms,
transitions 400–700 ms. Forbidden: loading screens, forced scrolling, permanent distracting motion, heavy 3D or
parallax on mobile, anything blocking purchase or reading. `prefers-reduced-motion` respected.

## 9. SEO and analytics

- Editable SEO titles and descriptions, readable URLs, image alt texts, product structured data, collection pages
  with text, internal links, Shopify sitemap and canonical URLs.
- Events to measure: artwork view, personalization start, style and format selected, photo upload succeeded
  (**the photo itself never goes to ad tools**), add to cart, checkout start, purchase. Consent respected
  (Shopify Customer Privacy API + Web Pixels, PROPOSED). Goal: see where personalization is abandoned.

## 10. Performance, accessibility, quality [VALIDATED]

Fast loading, compressed responsive images, lazy loading. Keyboard navigation, visible focus, contrast, labels,
screen readers, reduced motion. Target **WCAG 2.2 AA**. Checks: Lighthouse / accessibility tools and manual tests on
computer and phone, with captures for the owner.

## 11. Ready to launch — acceptance criteria

**First preview:** identity and emotion, both universes balanced, artwork presentation, menu, proportions,
desktop / tablet / mobile. Ordering and payment not required.

**Commercial launch** only when: identity matches the references; both universes are clear; menu and Originals
dropdown work; ordering works for Digital Only and each physical support; choices stay coherent when going back;
prices match available offers; customer photos are protected; custom orders are blocked before approval; collection
and artwork pages work; payment and delivery are tested; mobile is satisfying; commercial images match what is
sold; no unverified claim is shown; **the owner has approved before publication**.
