---
archimate_id: id-ef99255f-7fe1-4cd2-93f1-9785f2b6be95
document_type: Element
type: ApplicationComponent
name: Discovery Runner
status: approved
owner: sjefsharp
approved: yes
version: 0.1.0
effective_date: 2026-12-21
review_date: 2027-03-20
canonical_document: docs/architecture/application/discovery-runner.md
derived_from:
  - docs/strategy/requirements/fixed-edition-time-and-eligibility-window.md
  - docs/strategy/requirements/novelty-gate-before-publication.md
related:
  - docs/architecture/business/discover-and-filter-news.md
  - docs/architecture/application/discovery-service.md
---

# ApplicationComponent: Discovery Runner

## Statement
Runs discovery inside the scheduled eligibility window.

## Rationale
The component realizes the discovery service and keeps discovery timing explicit.

## Traceability
Derived from the canonical requirements, constraints, or strategic goals listed in `derived_from`. The model record links the element to its related elements and services. This document is the canonical description; it does not repeat model IDs.

## Approval
Status is `approved`; `approved: yes`. The element is derived from approved requirements, constraints, or strategic goals.

## Change control
Obtain authorization before changing approved intent. Record decision, approver, date, and rationale.
- 2026-12-21: Owner `sjefsharp` requested the Business and Application architecture model and its views. This element and its canonical document were added with that approval.

## Open questions
None.
