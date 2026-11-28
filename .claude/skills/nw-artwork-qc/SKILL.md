---
name: nw-artwork-qc
description: Check and register NekoWoof artworks during production ("contrôle cette œuvre", "QC", "inscris au registre", Originals, site images). Applies the review of 04-creation/WORKFLOW.md, the brand and visual-charter rules, the duplicate checks of 04-creation/REGISTRY.md, and prepares the registry row for the owner's approval.
---

# Artwork quality check and registry

Procedure (source of truth): [04-creation/WORKFLOW.md](../../../04-creation/WORKFLOW.md) step 2 "Review" and [04-creation/REGISTRY.md](../../../04-creation/REGISTRY.md). Prompts:
[04-creation/prompts/](../../../04-creation/prompts/README.md). Brand rules: [01-brand/VISUAL-CHARTER.md](../../../01-brand/VISUAL-CHARTER.md), [01-brand/VISUAL-IDENTITY.md](../../../01-brand/VISUAL-IDENTITY.md).

For each image the owner gives (look at it with the Read tool):
1. Breed correct (shape, coat, ears, tail, colours); anatomy right (paws, eyes, teeth, legs).
2. No text, letters, signature, watermark or logo; no ornate or gilded frame; nothing from real brands or known
   characters.
3. Fits its collection's mood (group block in [prompts/ORIGINALS.md](../../../04-creation/prompts/ORIGINALS.md), breeds per group in [02-offer/ORIGINALS-PLAN.md](../../../02-offer/ORIGINALS-PLAN.md)) or its site-image slot ([prompts/SITE-IMAGES.md](../../../04-creation/prompts/SITE-IMAGES.md), [site-images registry](../../../04-creation/site-images/README.md)).
4. Duplicates: same breed already in the same group → refuse; same breed + colour + pose elsewhere → flag; same file
   → compare SHA-256 (`python3 -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" <file>`).
5. Verdict per image: OK / to regenerate (with the reason and a corrected prompt line).
6. For OK images, prepare the registry row (columns of [REGISTRY.md](../../../04-creation/REGISTRY.md)) with status DRAFT; it becomes APPROVED only
   with the owner's explicit approval.
7. Note lessons (prompt changes that worked) in today's daily note; propose prompt-book updates as PROPOSED.
Never store print masters or customer photos in the vault.
