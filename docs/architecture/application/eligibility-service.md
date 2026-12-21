---
archimate_id: id-cd0bcb62-8fdf-42d9-820e-0ab35c19d735
document_type: Element
type: ApplicationService
name: Eligibility Service
status: approved
owner: sjefsharp
approved: yes
version: 0.1.0
effective_date: 2026-12-21
review_date: 2027-03-20
canonical_document: docs/architecture/application/eligibility-service.md
derived_from:
  - docs/strategy/requirements/fixed-edition-time-and-eligibility-window.md
related:
  - docs/architecture/application/eligibility-window.md
  - docs/architecture/business/discover-and-filter-news.md
---

# ApplicationService: Eligibility Service

## Statement
Provides timezone-aware eligibility-window evaluation.

## Rationale
The service exposes the fixed-window logic and keeps DST handling explicit.

## Traceability
Derived from the canonical requirements, constraints, or strategic goals listed in `derived_from`. The model record links the element to its related elements and services. This document is the canonical description; it does not repeat model IDs.

## Approval
Status is `approved`; `approved: yes`. The element is derived from approved requirements, constraints, or strategic goals.

## Change control
Obtain authorization before changing approved intent. Record decision, approver, date, and rationale.
- 2026-12-21: Owner `sjefsharp` requested the Business and Application architecture model and its views. This element and its canonical document were added with that approval.

## Open questions
None.
