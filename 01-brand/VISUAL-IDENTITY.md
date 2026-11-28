# Visual identity

Status: **VALIDATED** (palette and logo 2026-11-27, fonts 2026-11-25). Source: old repository
`docs/MASTER-SPECIFICATION.md` §3, `brand/README.md`, `brand/logo/README.md`, `brand/fonts/README.md`.

## Atmosphere

Bright, warm, trustworthy, artistic and emotional. Large artworks, natural light, real-looking interiors,
harmonious spacing; avoid a monotonous run of commercial grids. [VALIDATED 2026-11-28 description]

## Colors — source of truth [tokens.css](tokens.css)

| Role | Name | Value |
|---|---|---|
| Page background | Warm white | `#FAF8F5` |
| Text | Blue-charcoal | `#222A30` |
| Buttons, announcement bar, dark sections | Forest green | `#34573F` |
| Alternate sections | Light sage | `#EEF1EA` |
| Secondary backgrounds, dividers | Linen | `#E7E1D8` |
| Details only (rules, logo accents) | Oak gold | `#B8915F` |

Check contrast (WCAG AA) before using a color on text. Oak gold is never used for body text on light backgrounds.

## Typography

| Use | Family | Shopify font library |
|---|---|---|
| Headings | Cormorant Garamond 500 / 500 italic / 600 | "Cormorant" |
| Text | EB Garamond 400 / 400 italic / 500 | EB Garamond |
| Small interface text | Jost 400 / 500 | Jost |

Web files in `fonts/files/`, licenses (SIL OFL 1.1) in `fonts/licenses/`. The logo build uses these files.

## Logo — `logo/`

Emblem from ChatGPT proposal no. 10 (gold line-art dog, green cat, closed eyes), redrawn as vector SVG. Wordmark
"NekoWoof" in Cormorant Garamond 600 and tagline "Fine Pet Art & Lifestyle" in Jost 500, both converted to paths
(no font needed). Colors forest green `#34573F` and oak gold `#B8915F`. No ®.

| File | Use |
|---|---|
| [logo-horizontal.svg](logo/logo-horizontal.svg) | Site header (emblem left, name and tagline right) |
| [logo-mobile.svg](logo/logo-mobile.svg) | Small header, without tagline |
| [logo-primary.svg](logo/logo-primary.svg) | Stacked logo: documents, packaging, Our Story |
| [logo-white.svg](logo/logo-white.svg), [logo-horizontal-white.svg](logo/logo-horizontal-white.svg) | On dark or photo backgrounds |
| [emblem.svg](logo/emblem.svg) | Emblem alone |
| [favicon.svg](logo/favicon.svg) | Circle emblem, full detail: large icons |
| [favicon-small.svg](logo/favicon-small.svg) | Circle emblem, bolder lines, no eyes or whiskers: browser favicon (16–48 px) |
| [social-avatar-light.svg](logo/social-avatar-light.svg), [social-avatar-green.svg](logo/social-avatar-green.svg) | Instagram / TikTok / Facebook profile pictures, 1080 × 1080 (platforms crop to a circle, so no ring). Green recommended. |
| `png/` | PNG exports: header logo 1400 px, primary 1600 px, favicon 512 px, profile pictures 1080 px |
| `sources/` | ChatGPT rasters used for the trace (owner, 2026-11-27) |

Rebuild: see [tools/logo/README.md](../tools/logo/README.md).

Limits: the emblem is an automatic trace of an AI image, faithful but not hand-drawn by a designer. Dog-and-cat line
logos are common: check for similar marks before any trademark filing ([08-legal/TRADEMARKS.md](../08-legal/TRADEMARKS.md)).

## References — `references/`

| File | Role |
|---|---|
| [02_HOME_FINISH_REFERENCE.png](references/02_HOME_FINISH_REFERENCE.png) | Target for the header and home layout (top bar, search left / logo centered / icons right, menu row, hero composition, proportions). Colors, logo and claims not validated. |
| [01_WEBSITE_REFERENCE.jpg](references/01_WEBSITE_REFERENCE.jpg) | Layout reference only. Colors replaced (2026-11-27), "gallery" atmosphere replaced (2026-11-28), claims not validated. |

Do not edit these files.

## Images

- Excellent quality, natural compositions, bright real interiors, daylight, one breed per site image.
- Banners are images only: no text, buttons or logos inside (live Shopify text instead).
- Physical products shown must match approved supplier references; a mockup is never presented as a real photo.
- Frame rule: no gilded, carved, ornate or unconfirmed frame shown as available; sober frames in concepts only.
- Every image follows [VISUAL-CHARTER.md](VISUAL-CHARTER.md). Provisional images validate structure only and are never treated as
  approved.
