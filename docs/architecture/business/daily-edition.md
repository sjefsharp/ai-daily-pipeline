---
archimate_id: id-6d5ae30a-5a73-47a8-8ec7-1d45064ebac0
document_type: Element
type: BusinessService
name: Daily Edition
status: approved
owner: sjefsharp
approved: yes
version: 0.1.0
effective_date: 2026-12-21
review_date: 2027-03-20
canonical_document: docs/architecture/business/daily-edition.md
derived_from:
  - docs/strategy/goals/publish-one-edition-per-scheduled-day.md
  - docs/strategy/drivers/reader-needs-accessibility-and-standalone-clarity.md
related:
  - docs/architecture/business/reader.md
  - docs/architecture/business/compose-and-gate-edition.md
  - docs/architecture/application/edition-service.md
---

# BusinessService: Daily Edition

## Statement
Publish one trustworthy Dutch edition per scheduled day.

## Rationale
The service is the observable business outcome for readers and the boundary for the edition pipeline.

## Traceability
Derived from the canonical requirements, constraints, or strategic goals listed in `derived_from`. The model record links the element to its related elements and services. This document is the canonical description; it does not repeat model IDs.

## Approval
Status is `approved`; `approved: yes`. The element is derived from approved requirements, constraints, or strategic goals.

## Change control
Obtain authorization before changing approved intent. Record decision, approver, date, and rationale.
- 2026-12-21: Owner `sjefsharp` requested the Business and Application architecture model and its views. This element and its canonical document were added with that approval.

## Open questions
None.
