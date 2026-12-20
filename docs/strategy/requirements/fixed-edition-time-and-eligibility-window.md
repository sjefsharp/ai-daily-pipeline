---
archimate_id: id-0275ca7a-b648-4846-b154-50b61ae56ad6
document_type: Element
type: Requirement
name: Fixed edition time and eligibility window
status: approved
owner: sjefsharp
approved: yes
version: 0.1.0
effective_date: 2026-12-20
review_date: 2027-03-20
canonical_document: docs/strategy/requirements/fixed-edition-time-and-eligibility-window.md
derived_from:
  - docs/strategy/mission.md
  - docs/strategy/vision.md
  - docs/strategy/goals/publish-one-edition-per-scheduled-day.md
  - docs/strategy/drivers/publication-timing-governs-news-eligibility.md
related: []
---

# Requirement: Fixed edition time and eligibility window

## Statement

Fixed reference time of 05:00 Europe/Amsterdam; half-open local interval [previous scheduled day 05:00, edition day 05:00), converted to timezone-aware instants with DST handled correctly.

## Rationale

Do not shift the window because a run starts late, a search takes longer, or an index is updated.

## Traceability

Derived from Goal “Publish one edition per scheduled day” and Driver “Publication timing governs news eligibility”, which trace to Mission/Vision.

## Approval

Status is `approved`; `approved: yes`. Approved strategic intent.

## Change control

Obtain authorization before changing approved intent. Record decision, approver, date, and rationale.
- 2026-12-20: Owner `sjefsharp` approved Mission/Vision and derived strategic elements via issue #19 comment “I approve.” Recorded `approved: yes` here; element IDs, relationship endpoints/types, and model content unchanged.

## Open questions

None.
