# Shopify safety — protecting the live store

Status: **VALIDATED** rules (moved from the old repository `docs/SHOPIFY-ISOLATION.md`, updated 2026-11-28).

Related: [THEME-LOG](THEME-LOG.md), [APPS](APPS.md), [decisions 03. Store](../00-management/DECISIONS.md#03-store).

Since 2026-11-27 all work happens on the **development store** `nekowoof-dev.myshopify.com`, where menus, pages
and collections may be edited directly (for example `main-menu`). The table below applies in full **whenever work
touches the live store `nekowoof.com`**, and nothing is published or changed there without the owner's explicit
approval. It also lists what stays store-wide on the dev store (apps, filters, files, notifications).

Theme code is per theme, but most store data is **store-wide**: whatever is created for the development
theme also exists for the published theme. This table lists every resource we will touch, its risk for
the live store and the rule we follow. Anything not listed here is asked for before being touched.

| Resource | Scope | Risk for the live store | Rule |
|---|---|---|---|
| Theme files, `settings_data.json`, templates | Per theme | None if the target is the dev theme | Configured in the editor of the draft theme only; if the CLI is ever used: `--theme $SHOPIFY_DEV_THEME_ID` (`.env.example`), never `--live` |
| Theme editor customizations | Per theme | None | Only in the unpublished draft theme (today: Dwell on `nekowoof-dev`) |
| Navigation menus | Store-wide | Live theme reads its own menu handles (`main-menu`, `footer`) | Create new menus with `nw-` handles (`nw-main-menu`, `nw-footer`); never edit `main-menu` / `footer` |
| Pages | Store-wide, reachable by URL | A visible page is reachable at `/pages/<handle>` even if not linked | Create as **hidden** (unpublished); `nw-` handle prefix; assign `page.nw-*` templates |
| Products | Store-wide | Active products appear in live search, collections and `/collections/all` | Create as **Draft** only; activation is a launch decision |
| Collections | Store-wide | Published collections are reachable at `/collections/<handle>` | Create **unpublished** from the Online Store channel until launch |
| Product templates (`template_suffix`) | Per product | Live theme falls back to its default template when the suffix does not exist | Allowed on draft products only |
| Metafield definitions (`nw` namespace) | Store-wide | None visible: the live theme does not read `nw.*` | Allowed; storefront access enabled only for fields the new theme needs |
| Metaobject definitions and entries | Store-wide | Entries with "web pages" capability get public URLs | Entries kept in **Draft** status; no web-page capability until launch |
| Search & Discovery filters | Store-wide | **Changes filters on the live store immediately** | Not touched before launch; filters prototyped in the dev theme only |
| Apps (e.g. Digital Downloads, Translate & Adapt) | Store-wide | Can inject code or emails on the live store | Installation = owner approval, after checking side effects |
| Translations / languages | Store-wide | Publishing a language exposes it on the live store | No language published before launch |
| Markets, currencies, shipping, taxes, payments | Store-wide | Direct commercial impact | Never touched (owner only) |
| URL redirects | Store-wide | Changes live URLs | Prepared as a CSV, imported at launch only |
| Files (Content → Files) | Store-wide, public CDN URLs | Uploaded files are publicly reachable by URL | Only final, approved, non-sensitive assets; never customer photos |
| Customer notifications (email templates) | Store-wide | Changes real customer emails | Not touched before launch |
| Discounts, gift cards | Store-wide | Usable on the live store | Not created |

## Verification before any store-wide change
1. Run `shopify theme list` and confirm the live theme ID and the dev theme ID.
2. State in the pull request which store-wide resources are created and in which status.
3. After the change, open the **live** storefront and confirm nothing changed (home, menu, `/collections/all`, search).

## Development store
The separate development store (chosen 2026-11-27) isolates data from the live store. At launch, themes and catalog
must be moved or rebuilt on the live store: plan this before importing the catalog ([00-management/ROADMAP.md](../00-management/ROADMAP.md)).
