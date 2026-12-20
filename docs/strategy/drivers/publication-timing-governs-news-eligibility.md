---
archimate_id: id-ba89af7f-c35c-4a34-8ac2-e7a15b08a334
document_type: Element
type: Driver
name: Publication timing governs news eligibility
status: approved
owner: sjefsharp
approved: yes
version: 0.1.0
effective_date: 2026-12-20
review_date: 2027-03-20
canonical_document: docs/strategy/drivers/publication-timing-governs-news-eligibility.md
derived_from:
  - docs/strategy/mission.md
  - docs/strategy/vision.md
related:
  - docs/strategy/relationships/driver-publication-timing-influences-goal-publish-one-edition.md
---

# Driver: Publication timing governs news eligibility

## Statement

The controlling date is when material information was first published or publicly disclosed, not when the underlying event took place.

## Rationale

The eligibility window is the half-open local interval [previous scheduled day 05:00, edition day 05:00), converted to timezone-aware instants with DST handled correctly. Do not shift the window because a run starts late.

## Traceability

Derived from Mission and Vision. Influences Goal “Publish one edition per scheduled day”.

## Approval

Status is `approved`; `approved: yes`. Approved strategic intent.

## Change control

Obtain authorization before changing approved intent. Record decision, approver, date, and rationale.
- 2026-12-20: Owner `sjefsharp` approved Mission/Vision and derived strategic elements via issue #19 comment “I approve.” Recorded `approved: yes` here; element IDs, relationship endpoints/types, and model content unchanged.

## Open questions

None.
