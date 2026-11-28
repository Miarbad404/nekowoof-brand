# Proof and approval

Status: approval rule **VALIDATED**; reminders **PROPOSED**; revisions and refunds **PENDING**.
Sources: old `MASTER-SPECIFICATION.md` §17, `SITE-ARCHITECTURE.md` §4, `DECISIONS.md` §4.

Related: [ORDER-FLOWS](ORDER-FLOWS.md), [CUSTOMER-PHOTOS](CUSTOMER-PHOTOS.md), [APPROVAL-GATE](../05-suppliers/APPROVAL-GATE.md) (supplier side), [POLICIES](../08-legal/POLICIES.md), [decisions 06. Operations](../00-management/DECISIONS.md#06-operations).

## Rules [VALIDATED]

- No custom physical portrait goes to production, and no final HD file is delivered, before the customer's
  **explicit** approval. No implicit or timed approval; payment or photo upload is never approval.
- The proof is a low-resolution, watermarked file (`NW-CC-<order>-v<n>`), distinct from the HD file sold.
- Approval is stored with the exact proof version; a new version needs a new approval.
- No artificial delays to look handmade.

## Customer side

1. Email: "Your proof is ready" with a **signed private link** (launch); later inside the customer account (app).
2. Private proof page: the proof, the chosen options, buttons **Approve Artwork** and **Request a Revision**
   (with a comment field).
3. Confirmation email after approval; production or delivery follows.

## Open points

| Point | Status |
|---|---|
| Reminders when the customer does not answer | PROPOSED: 48 hours and 5 days |
| What happens after the last reminder | PENDING |
| Number of free revisions | PENDING |
| Cancellation and refund before production | PENDING |
| Proof turnaround wording | PENDING (no promise until decided) |
