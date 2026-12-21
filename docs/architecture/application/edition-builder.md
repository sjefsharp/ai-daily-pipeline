---
archimate_id: id-4eef2c91-af90-4baf-aead-2a5b07f2d4b9
document_type: Element
type: ApplicationComponent
name: Edition Builder
status: approved
owner: sjefsharp
approved: yes
version: 0.1.0
effective_date: 2026-12-21
review_date: 2027-03-20
canonical_document: docs/architecture/application/edition-builder.md
derived_from:
  - docs/strategy/goals/publish-one-edition-per-scheduled-day.md
  - docs/strategy/requirements/three-products-only.md
related:
  - docs/architecture/business/compose-and-gate-edition.md
  - docs/architecture/application/edition-service.md
  - docs/architecture/application/edition-draft.md
---

# ApplicationComponent: Edition Builder

## Statement
Builds the edition draft and enforces the three-products scope.

## Rationale
The component implements composition and product-scope limits.

## Traceability
Derived from the canonical requirements, constraints, or strategic goals listed in `derived_from`. The model record links the element to its related elements and services. This document is the canonical description; it does not repeat model IDs.

## Approval
Status is `approved`; `approved: yes`. The element is derived from approved requirements, constraints, or strategic goals.

## Change control
Obtain authorization before changing approved intent. Record decision, approver, date, and rationale.
- 2026-12-21: Owner `sjefsharp` requested the Business and Application architecture model and its views. This element and its canonical document were added with that approval.

## Open questions
None.
