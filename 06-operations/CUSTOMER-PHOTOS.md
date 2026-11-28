# Customer photos

Status: rules **VALIDATED**; when the photo is uploaded (D1), storage provider and retention (D2) **PENDING**.
Sources: old `SITE-ARCHITECTURE.md` §3 and §5.2, `MASTER-SPECIFICATION.md` §19.

## Non-negotiable [VALIDATED]

- Customer photos go only to services the owner has authorized and that do not train on them; **never through
  Higgsfield**. Customer portraits use the chosen model's own paid API ([04-creation/TOOLS.md](../04-creation/TOOLS.md)).
- Never in Git, never in public Shopify Files, never sent to ad or analytics tools.
- Specific consent before any commercial reuse of a customer photo (catalogue, social media).
- Never promise absolute protection against screenshots.

## Four kinds of files, kept apart

| File | Rule |
|---|---|
| Customer photo | Private, secure, original quality kept |
| Public web image | Display only |
| Proof | Private, protected access |
| Final HD file | Sold or used for printing, private until delivery |

## Photo journey

**What is validated and does not change:**
- A Custom Creation cannot be ordered without a photo of the pet.
- Review shows that source photo next to the choices.
- No portrait is generated before payment.
- Storage is private. Customer photos never go to Git or to public Shopify Files.

**Open question: when the file leaves the customer's device.** This is decision **D1** (PENDING).

| | **Option B: private upload before payment** | **Option A: local preview, upload after payment** |
|---|---|---|
| When ordering | The file is checked and previewed in the browser (reduced copy for display only). The **original file** is uploaded unchanged to **private** storage. The cart receives only an opaque reference (`_nw_photo_ref`, hidden from the customer). | The file is checked and previewed in the browser only. Nothing is uploaded. |
| Review | Shows the local preview of the uploaded photo | Shows the local preview |
| After payment | Nothing more to do | The customer must send the photo again from the order status page or the confirmation email. This is a second action. |
| Order recovery | The order already holds the photo reference; creation can start | The order waits in `awaiting_input` until the photo arrives. Reminders follow (timing PENDING). |
| UX consequence | One upload, as in the validated journey | The journey changes after payment: risk of drop-off, more support. **Needs your agreement** because it adds a step to the validated flow. |
| Abandoned carts | Photos uploaded without an order must be deleted automatically (proposal: 7 days) | None stored |
| Requirements | Private storage + signed upload URL: an app (possible cost, processor review) or a small Proxavo service (hosting to build and run) | Nothing before payment; a private upload page after payment, which needs the same kind of storage |
| Recommendation | **Recommended**: one upload, no second action after payment | Fallback if no private storage is ready at launch |

**Rejected:** Shopify's native file field in the product form (a `properties[...]` file input). Uploaded files are served from Shopify's CDN at an unguessable but public URL. This will be confirmed on a test store before it is formally ruled out.

**In both options:**
- **Original quality is kept for the artwork.** The original file is stored exactly as received, at full resolution, with no browser resizing and no recompression. This is the file used for artistic production. The preview is a separate, reduced copy used only for display and never stored as the source.
- **Preview:** a reduced copy made in the browser from a temporary object URL, with orientation fixed. The preview is never a generated portrait.
- **Location data:** GPS and EXIF data are removed from any copy that leaves private storage (proofs, back-office previews). The original stays private. Removing metadata from the original itself without re-encoding is to be checked with the chosen storage (D2).
- **`_nw_photo_ref` is not a protection on its own.** It is an opaque identifier, neither a URL nor an access key. Protection comes from the storage:
  - private bucket, no public access;
  - access only from the authenticated back office;
  - short-lived signed URLs, generated per request and never written into the order, emails or the theme;
  - upload URLs valid for one file, one type and a limited size;
  - access log.
  Knowing the reference must never be enough to obtain the photo.
- **Provider and cost:** private storage before payment is the preferred direction. No provider and no cost is approved yet.
- **Checks at upload:** format (JPEG, PNG, and HEIC from iPhone, see "Mobile points" below), minimum resolution (value PENDING), and a maximum size. A clear message tells the customer if the photo is too small.
- **Replacing the photo:** the customer can replace it from a private link until creation starts.
- **Access:** only the order back office, after authentication. Never by public URL, never in emails as an attachment.
- **Retention:** PENDING (proposal: delete source photos N days after final delivery, and on request). Processors are listed in the privacy policy. This is decision D2.

## Mobile points to verify

- iPhone photos may arrive as **HEIC**: test Safari's JPEG conversion and preview support in other browsers.
- Large photos (5–12 MB) are resized in the browser for the preview only, to avoid memory problems on phones.
- Camera photos need their orientation fixed (EXIF).

## Decisions still needed

| # | Decision | Recommendation |
|---|---|---|
| D1 | When the photo leaves the device | B: private upload before payment |
| D2 | Storage provider, retention and deletion period, processor list | Delete N days after final delivery, and on request |
| D5 | Minimum photo resolution | Set with the art workflow ([04-creation/WORKFLOW.md](../04-creation/WORKFLOW.md)) |
