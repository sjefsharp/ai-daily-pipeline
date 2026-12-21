---
archimate_id: id-d4da1bf0-cd9c-486e-a7f5-be7d7316c036
document_type: Element
type: ApplicationComponent
name: Eligibility Window
status: approved
owner: sjefsharp
approved: yes
version: 0.1.0
effective_date: 2026-12-21
review_date: 2027-03-20
canonical_document: docs/architecture/application/eligibility-window.md
derived_from:
  - docs/strategy/requirements/fixed-edition-time-and-eligibility-window.md
related:
  - docs/architecture/business/discover-and-filter-news.md
  - docs/architecture/application/eligibility-service.md
---

# ApplicationComponent: Eligibility Window

## Statement
Converts the fixed local window to timezone-aware instants with DST handling.

## Rationale
The component is the explicit implementation of the fixed-time and eligibility-window requirement.

## Traceability
Derived from the canonical requirements, constraints, or strategic goals listed in `derived_from`. The model record links the element to its related elements and services. This document is the canonical description; it does not repeat model IDs.

## Approval
Status is `approved`; `approved: yes`. The element is derived from approved requirements, constraints, or strategic goals.

## Change control
Obtain authorization before changing approved intent. Record decision, approver, date, and rationale.
- 2026-12-21: Owner `sjefsharp` requested the Business and Application architecture model and its views. This element and its canonical document were added with that approval.

## Open questions
None.
