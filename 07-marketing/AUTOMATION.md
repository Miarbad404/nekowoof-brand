# Automation (Grok bots)

Status: **FUTURE** (owner, 2026-11-28) — only after the store is live. No agent is created and no responsibility
is fixed without the owner's approval.

Constraints to keep when automating:
- official posting APIs only: Instagram Graph API (professional account), TikTok Content Posting API;
- a **human approval step before each post**;
- AI-content label on realistic AI images;
- no unverified claims (prices, delays, hand-painted); no pet photos without the owner's consent;
- no paid ads without owner approval;
- API keys in a secrets manager, never in Git or chat; least privilege; activity log of every post.

Deterministic tasks (scheduling, resizing, posting an approved item) are done by plain code; bots only help with
drafting captions and ideas, always reviewed.
