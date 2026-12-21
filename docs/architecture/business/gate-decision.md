---
archimate_id: id-1f56a5f4-f11d-468e-ad51-e2e6bf630cc7
document_type: Element
type: BusinessObject
name: Gate Decision
status: approved
owner: sjefsharp
approved: yes
version: 0.1.0
effective_date: 2026-12-21
review_date: 2027-03-20
canonical_document: docs/architecture/business/gate-decision.md
derived_from:
  - docs/strategy/constraints/no-fabrication-or-unverified-pass.md
  - docs/strategy/constraints/no-scheduled-task-or-system-changes.md
related:
  - docs/architecture/business/review-and-approve-edition.md
  - docs/architecture/application/gate-record.md
---

# BusinessObject: Gate Decision

## Statement
The recorded decision on whether an edition or candidate passes the gate.

## Rationale
The object makes approval decisions explicit and auditable.

## Traceability
Derived from the canonical requirements, constraints, or strategic goals listed in `derived_from`. The model record links the element to its related elements and services. This document is the canonical description; it does not repeat model IDs.

## Approval
Status is `approved`; `approved: yes`. The element is derived from approved requirements, constraints, or strategic goals.

## Change control
Obtain authorization before changing approved intent. Record decision, approver, date, and rationale.
- 2026-12-21: Owner `sjefsharp` requested the Business and Application architecture model and its views. This element and its canonical document were added with that approval.

## Open questions
None.
