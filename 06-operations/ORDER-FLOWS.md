# Order flows

Status: rules **VALIDATED**; Custom ordering method and automation **PENDING**. Sources: old `SITE-ARCHITECTURE.md`
§4, `MASTER-SPECIFICATION.md` §8, §18. Approval details: [PROOF-AND-APPROVAL.md](PROOF-AND-APPROVAL.md).

Related: [CUSTOMER-PHOTOS](CUSTOMER-PHOTOS.md), [DIGITAL-DELIVERY](DIGITAL-DELIVERY.md), [Custom Creations page](../03-store/PAGES/CUSTOM-CREATIONS.md), [decisions 06. Operations](../00-management/DECISIONS.md#06-operations).

## How a Custom Creations order is placed — PENDING (decision D3)

The 6-step Atelier configurator was abandoned with the custom theme (2026-11-27). Options:
1. native product options + photo sent after purchase;
2. a personalization app (cost and privacy to check, [03-store/APPS.md](../03-store/APPS.md));
3. a small custom block (needs owner approval for custom code).
Decided once the theme and supplier offers are known. What the order must collect: [02-offer/OFFER.md](../02-offer/OFFER.md).

## After payment

```mermaid
flowchart TD
  P[Paid order] --> T{Line type}
  T -->|Originals · Digital| OD[Automatic download] --> DD[digital_delivered]
  T -->|Originals · Physical| OP[Sent to POD once the integration is tested and approved] --> SH[shipped]
  T -->|Custom · any format| W{Photo usable?}
  W -->|no| AI[awaiting_input · reminders] --> W
  W -->|yes| IP[artwork_in_progress] --> QR[quality_review] --> AA[awaiting_approval · proof sent]
  AA -->|revision requested| RR[revision_requested] --> IP
  AA -->|explicit approval| AP[approved · locked: who, when, proof version]
  AP -->|Digital part| CD[HD file delivered privately] --> DD2[digital_delivered]
  AP -->|Physical part| RF[ready_for_production] --> SU[submitted to POD] --> SH2[shipped]
```

| Track | Delivery | Trigger |
|---|---|---|
| Originals, Digital Only | Automatic download | Payment |
| Originals, Physical | POD production and shipping | Payment, once the POD integration is tested and approved |
| Originals, Physical + Digital | Both, independently | Payment |
| Custom, Digital Only | HD file through a private link | **Approval** |
| Custom, Physical | POD production and shipping | **Approval** |
| Custom, Physical + Digital | Both | **Approval** |

## Statuses

Paid · Awaiting Photo / Input · Artwork in Progress · Quality Review · Awaiting Customer Approval · Revision
Requested · Approved · Ready for Production · In Production · Shipped · Digital Delivered · Exception · Cancelled.
Stored in order metafields (e.g. `nekowoof.custom_state`) and an activity log. **Manual with a checklist at
launch**, automated later (plain code, not AI agents, for these deterministic steps).

## Guards against early production [VALIDATED]

1. **No automatic routing**: Custom physical products are never connected to a POD app's automatic import. The POD
   order is created only from the approved file.
2. **Fulfillment hold** on Custom lines when the order arrives; released only by the `approved` state.
3. **Approval record**: an explicit customer action storing order, line, proof version, date and time.
4. **Mixed carts**: Originals lines fulfilled normally, Custom lines held; split shipping if needed (cost PENDING).
5. **No duplicates**: one release per line, idempotent (no double production or notification).

Supplier-side rules and test cases T01–T10: [05-suppliers/APPROVAL-GATE.md](../05-suppliers/APPROVAL-GATE.md).

## Back office capabilities (target)

Link photo and choices to the order · keep versions · quality control · send proof, receive approval · prepare print
files · choose the supplier · track production and delivery · notifications on status changes. Native Shopify
covers orders, holds, metafields, notifications and the order status page; private photos and proofs, the approval
page, versioning and supplier routing need an app or a small service (approach PENDING).
