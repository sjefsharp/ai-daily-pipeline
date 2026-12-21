---
archimate_id: id-7698e282-bd8f-4dba-a1d2-71c2425cd540
document_type: Element
type: ApplicationService
name: Edition Service
status: approved
owner: sjefsharp
approved: yes
version: 0.1.0
effective_date: 2026-12-21
review_date: 2027-03-20
canonical_document: docs/architecture/application/edition-service.md
derived_from:
  - docs/strategy/goals/publish-one-edition-per-scheduled-day.md
  - docs/strategy/requirements/three-products-only.md
related:
  - docs/architecture/application/edition-builder.md
  - docs/architecture/business/daily-edition.md
---

# ApplicationService: Edition Service

## Statement
Provides edition composition and product-scope services.

## Rationale
The service exposes edition composition and keeps the three-products limit explicit.

## Traceability
Derived from the canonical requirements, constraints, or strategic goals listed in `derived_from`. The model record links the element to its related elements and services. This document is the canonical description; it does not repeat model IDs.

## Approval
Status is `approved`; `approved: yes`. The element is derived from approved requirements, constraints, or strategic goals.

## Change control
Obtain authorization before changing approved intent. Record decision, approver, date, and rationale.
- 2026-12-21: Owner `sjefsharp` requested the Business and Application architecture model and its views. This element and its canonical document were added with that approval.

## Open questions
None.
