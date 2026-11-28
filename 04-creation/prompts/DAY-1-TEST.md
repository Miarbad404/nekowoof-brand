# Day 1 — comparison test

Goal: choose one model per Custom Creations style, on resemblance first, then art quality.
Status: **PROPOSED**.

## Set-up

- **5 pets**: photos of the owner's and friends' dogs and cats, with their owners' consent (never customer photos).
  Mix: at least 2 dogs, 2 cats, 1 mixed breed, one dark-coated animal (hardest to render).
- **3 models** (unlimited in the 7-day window): Nano Banana Pro, Seedream 5.0 Pro, GPT Image 2.6.
- **4 styles** below → 5 × 4 × 3 = **60 images**, 1 try each (a second try only if the first fails technically).
- Same photo, same prompt, same 4:5 ratio for every model.

## Style prompts (image + text)

Start each with: *"Use the attached photo as the only reference for this exact animal."*

**Heritage Oil**
> Classic oil painting portrait of this exact [dog/cat]. Keep its exact markings, coat colours, eye colour, ear
> shape and face proportions. Head-and-shoulders composition, three-quarter view, rich natural colours, soft
> directional window light, visible painterly brushstrokes, plain warm dark background with subtle texture.
> Timeless and detailed.

**Soft Watercolor**
> Delicate watercolour portrait of this exact [dog/cat]. Keep its exact markings, coat colours, eye colour, ear
> shape and face proportions. Loose transparent washes, soft edges fading into white paper, gentle pastel accents,
> fine details on the eyes and nose, light and airy, lots of white space around the animal.

**Modern Minimal**
> Modern minimal portrait of this exact [dog/cat]. Keep its recognizable markings, coat colours and face shape.
> Clean flat shapes, limited palette of 3–4 colours taken from the animal, smooth simple background in one muted
> colour, crisp edges, contemporary graphic style, calm and elegant.

**Royal Regalia**
> Regal portrait of this exact [dog/cat] dressed as an aristocrat: velvet cape with ermine collar, a gold chain or
> medal. Keep its exact face, markings, coat colours and eye colour. Classical old-master painting style, soft
> dramatic light, rich deep background with draped fabric. Dignified with a hint of humour.

## Scoring (0–5 each, filled by the owner, Claude totals)

| Pet | Style | Model | Resemblance (×2) | Art quality | Artifacts (5 = none) | Total |
|---|---|---|---|---|---|---|
| 1 | Heritage Oil | Nano Banana Pro | | | | |
| … | | | | | | |

Rules: a model with resemblance below 3 on any pet is out for that style. Ties → the faster model. The chosen model
per style goes into `../TOOLS.md`. Its own paid API will be used for real customer portraits.
