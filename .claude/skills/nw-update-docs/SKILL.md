---
name: nw-update-docs
description: Record a NekoWoof decision or significant change and update every document it affects ("je valide", "on décide", "on change", "mets à jour la doc"). Classifies the information (idea, proposal, validated decision), finds the impacted notes with the impact map, updates them proportionately, and chooses category A or B.
---

# Update the knowledge after a decision or change

1. Nature: idea (daily note only) · proposal (PROPOSED) · decision validated by the owner's explicit words
   (VALIDATED — date (owner), quote his words) · fact (update the note that owns it). Never upgrade a status yourself.
2. Size: minor (typo, one fact) → edit one note. Significant → steps 3–6.
3. Impacted notes — impact map (search the vault for the term too: `grep -rn "<term>" --include=*.md .`):
   - brand, colors, fonts, logo → [01-brand/](../../../01-brand/README.md) (VISUAL-IDENTITY, tokens.css), [03-store/THEME-LOG.md](../../../03-store/THEME-LOG.md), prompts in
     [04-creation/prompts/](../../../04-creation/prompts/README.md)
   - products, styles, collections, volume → [02-offer/](../../../02-offer/README.md), [04-creation/prompts/ORIGINALS.md](../../../04-creation/prompts/ORIGINALS.md), [03-store/PAGES/](../../../03-store/README.md)
   - store, menu, theme, apps → [03-store/](../../../03-store/README.md), [00-management/ROADMAP.md](../../../00-management/ROADMAP.md)
   - tools, AI models, production → [04-creation/](../../../04-creation/README.md) (TOOLS, WORKFLOW, REGISTRY)
   - suppliers, prices → [05-suppliers/](../../../05-suppliers/README.md), [02-offer/OFFER.md](../../../02-offer/OFFER.md) (category B)
   - orders, proofs, photos, delivery → [06-operations/](../../../06-operations/README.md)
   - social, campaigns → [07-marketing/](../../../07-marketing/README.md)
   - legal, claims, policies → [08-legal/](../../../08-legal/README.md) (category B)
   - working method, rules → [CLAUDE.md](../../../CLAUDE.md) (category B), [00-management/memory/MEMORY.md](../../../00-management/memory/MEMORY.md)
4. Update the owning note first, then the linked notes; remove what became false from active notes (history stays in
   Git); a replaced decision is removed from DECISIONS (its section rule).
5. [DECISIONS.md](../../../00-management/DECISIONS.md): add the entry at the top of its area. ROADMAP: update next actions if priorities moved.
6. Run `python3 tools/check-docs.py`; then category A (direct) or B (branch + pull request) as in [CLAUDE.md](../../../CLAUDE.md#two-categories-of-changes-owner-2026-11-28).
7. Tell the owner in French which notes changed and whether a pull request waits for him.
