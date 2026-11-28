# Store images — prompt book

Status: **PROPOSED** (2026-11-28). Sizes from [01-brand/VISUAL-CHARTER.md](../../01-brand/VISUAL-CHARTER.md). One breed per image (except the hero),
each image used in **one placement only**. Desktop and mobile are two separate compositions, never a crop.

**Common block (photographic):** *Realistic lifestyle photograph, bright real home interior, natural daylight,
warm white and light sage tones with touches of forest green and natural oak, soft shadows, calm and inviting,
shallow depth of field, high detail, no people's faces.* + universal rules ([README.md](README.md)).

Framed art shown on walls: *thin simple black or natural oak frame, no ornate or gold carved frame.* Product shots
(canvas, mug, cushion, phone case) wait for the validated supplier references: **BLOCKED** until then.

Leave a calm empty area where the live text will sit (stated per slot).

## Home

| Slot | Ratio / min size | Breed | Subject |
|---|---|---|---|
| HOME-HERO-D | 12:5 · 2880 × 1200 | Golden Retriever + Maine Coon | A Golden Retriever and a Maine Coon resting together on a linen sofa below two framed pet artworks on a warm white wall; calm empty area on the left third for text |
| HOME-HERO-M | 3:4 · 1300 × 1734 | Golden Retriever + Maine Coon | Same scene recomposed vertically: the two animals in the lower half, artworks above, calm empty area in the top third |
| HOME-CARD-CUSTOM | 4:5 · 2400 × 3000 | French Bulldog | A French Bulldog sitting proudly next to a framed portrait of itself leaning against a wall, bright hallway |
| HOME-CARD-ORIGINALS | 4:5 · 2400 × 3000 | Dachshund | A Dachshund walking past a gallery wall of several framed animal artworks in different styles, bright living room |

## Style examples — the same animal in four styles

First generate one **reference photo**: *a Border Collie with a white blaze and one half-white ear, sitting, three-
quarter view, plain light background, daylight.* Then make the four styles from it with the [DAY-1-TEST.md](DAY-1-TEST.md) style
prompts and the model chosen per style.

| Slot | Ratio / min size | Content |
|---|---|---|
| STYLE-HERITAGE-OIL | 4:3 · 2400 × 1800 | The Border Collie in Heritage Oil |
| STYLE-SOFT-WATERCOLOR | 4:3 · 2400 × 1800 | Same Border Collie in Soft Watercolor |
| STYLE-MODERN-MINIMAL | 4:3 · 2400 × 1800 | Same Border Collie in Modern Minimal |
| STYLE-ROYAL-REGALIA | 4:3 · 2400 × 1800 | Same Border Collie in Royal Regalia |

## Page banners (desktop 2:1 · 2880 × 1440, mobile 3:4 · 1300 × 1734)

| Slot | Breed | Subject (desktop; mobile = vertical recomposition, text area at top) |
|---|---|---|
| PAGE-CUSTOM | Australian Shepherd | A person's hands (no face) holding a phone with a pet photo next to a finished framed portrait of the same Australian Shepherd on a table |
| PAGE-ORIGINALS | Siamese | A Siamese cat sitting on a wooden bench in front of a calm wall of framed artworks |
| PAGE-BREED | Beagle + tabby cat | A Beagle and a brown tabby cat side by side looking at the viewer, sage wall |
| PAGE-HOW | Labrador (yellow) | A yellow Labrador watching a delivery box being opened on a bright kitchen floor, no logos on the box |
| PAGE-STORY | Ragdoll | A Ragdoll cat on a sunny windowsill next to a small sketchbook and plants; no "hand-painted" message implied |

## Breed portraits (round, Home "Explore by breed" and Shop by Breed) — 1:1 · 1600 × 1600

**Block:** *Close studio-style portrait, head and shoulders centred, plain light sage background, soft daylight.*

Dogs: Golden Retriever · French Bulldog · Labrador · German Shepherd · Beagle · Pug · Pembroke Welsh Corgi ·
Cavalier King Charles. Cats: Maine Coon · Ragdoll · domestic tabby · Persian · Siamese · British Shorthair ·
Siberian. (Breeds with the most Originals; others added when they have artworks. Slot code `BREED-<name>`.)

## To regenerate from the provisional set of 27/11

- [nekowoof-hero.jpg](../site-images/nekowoof-hero.jpg): faint mark bottom right, and below the 2880 px minimum → replaced by HOME-HERO-D / -M.
- [nekowoof-style-heritage-oil.jpg](../site-images/nekowoof-style-heritage-oil.jpg), [nekowoof-style-royal-regalia.jpg](../site-images/nekowoof-style-royal-regalia.jpg): ornate gold frames → replaced by the
  style examples above.
