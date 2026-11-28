# NekoWoof Originals — catalogue plan

Status: **PROPOSED** (2026-11-28; moved from the old repository `docs/ORIGINALS-PLAN.md`). Volume: **option A VALIDATED** (owner, 2026-11-28: "Je valide l'option A").
Nothing here is published: collections that are not validated stay hidden on the store.

## Principles

- An Originals artwork is **created once**, checked by a person, kept as a **print master**, and sold many times.
  It is never regenerated per order: the customer receives exactly the artwork shown.
- One artwork belongs to **one collection** and one style. It is found in several places of the store through
  tags (collection, style, species, breed, supports), never by duplicating it.
- Inside a collection a breed appears **only once**. A breed may appear in other collections, always with a
  different image (different pose, colour or setting).
- Not every breed is in every collection, and empty categories are never published.
- An artwork is offered only on the supports that suit its composition **and** that a validated supplier makes.

## Collections

7 collections; *Through the Decades* has 6 sub-collections, so 12 groups.

| Group | Code | Planned artworks |
|---|---|---|
| The Royal Collection | ROY | 8 |
| The Heritage Collection | HER | 8 |
| The Watercolor Collection | WAT | 8 |
| The Modern Collection | MOD | 8 |
| The Playful Collection | PLA | 8 |
| The Forever Collection | FOR | 8 |
| Through the Decades — 1950s … 2000s | D50, D60, D70, D80, D90, D00 | 6 × 4 = 24 |
| **Total** | | **72** |

## Breed allocation (proposal)

Sources for popularity: AKC 2025 ranking (dogs) and CFA 2026 ranking (cats), plus domestic cats and a mixed-breed
dog. 36 breeds, 43 dog and 29 cat artworks.

| Group | Dogs | Cats |
|---|---|---|
| Royal | French Bulldog, Pug, Cavalier King Charles, Pembroke Welsh Corgi, Golden Retriever | Persian, Maine Coon, British Shorthair |
| Heritage | Labrador, German Shepherd, German Shorthaired Pointer, Beagle, Rottweiler, Bernese Mountain Dog | Siberian, domestic tabby |
| Watercolor | Golden Retriever, Poodle, Shih Tzu, Cavalier King Charles, Australian Shepherd | Ragdoll, Siamese, domestic calico |
| Modern | Dachshund, French Bulldog, Border Collie, Doberman, Siberian Husky | domestic black cat, Sphynx, Devon Rex |
| Playful | Pembroke Welsh Corgi, Beagle, Pug, Boston Terrier, Dachshund | domestic orange tabby, Exotic, domestic tuxedo |
| Forever | Labrador, Golden Retriever, German Shepherd, mixed-breed dog, Yorkshire Terrier | Ragdoll, Maine Coon, domestic tabby |
| 1950s | Poodle, Boston Terrier | Siamese, Persian |
| 1960s | Beagle, Cavalier King Charles | domestic black cat, Ragdoll |
| 1970s | Golden Retriever, German Shepherd | domestic orange tabby, Maine Coon |
| 1980s | Pug, French Bulldog | Sphynx, British Shorthair |
| 1990s | Labrador, Pembroke Welsh Corgi | domestic tabby, Exotic |
| 2000s | Chihuahua, Yorkshire Terrier | Devon Rex, Siberian |

Visibility per breed (what "Shop by Breed" shows): Golden Retriever 4; French Bulldog, Labrador, German Shepherd,
Beagle, Pug, Corgi, Cavalier, Maine Coon, Ragdoll, domestic tabby 3; Dachshund, Poodle, Boston Terrier, Yorkshire,
Persian, Siamese, British Shorthair, Exotic, Siberian, Sphynx, Devon Rex, black cat, orange tabby 2; the others 1.
The Bulldog (AKC no. 10) is not yet included.

## Volume options (option A VALIDATED 2026-11-28)

| Option | Content | Artworks |
|---|---|---|
| **A (VALIDATED)** | The 72 above + about 30 colour variants of the most popular breeds (e.g. Labrador black / yellow / chocolate, French Bulldog fawn / brindle / cream, Golden light / dark, Dachshund red / black-and-tan, German Shepherd classic / black, Maine Coon and tabby brown / grey, Ragdoll seal / blue point) | ~100 |
| B | Every breed 2–3 times in every group | 864–1,296 (months of work, not recommended) |
| C | Two colours per breed only in the 2–3 launch collections | in between |

Customers who do not find their pet's colour are sent to Custom Creations.

## Codes

| Item | Format | Example |
|---|---|---|
| Originals artwork | `NW-OR-<group>-<nnnn>` | `NW-OR-ROY-0003` |
| Product variant (Shopify SKU) | artwork code + support + size | `NW-OR-ROY-0003-CAN-16x20` |
| Custom Creations proof | `NW-CC-<order>-v<n>` | `NW-CC-1042-v2` |

## Files, registry and anti-duplicate checks

Files kept per artwork, registry fields and the checks made before each new artwork: [04-creation/REGISTRY.md](../04-creation/REGISTRY.md).
Production steps: [04-creation/WORKFLOW.md](../04-creation/WORKFLOW.md). Prompts: [04-creation/prompts/](../04-creation/prompts/README.md).

## Public previews

Store and social media show web versions only, never the master. Product pages state that images are web previews
and that prints are produced from the full-resolution file, show a real-size detail crop, and list print
specifications only once suppliers are validated. No "museum quality" claim unless verified.
