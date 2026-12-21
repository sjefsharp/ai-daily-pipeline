---
archimate_id: id-1b11f653-20f1-49d6-9829-dc1b8ee35a1e
document_type: Element
type: BusinessRole
name: Reviewer
status: approved
owner: sjefsharp
approved: yes
version: 0.1.0
effective_date: 2026-12-21
review_date: 2027-03-20
canonical_document: docs/architecture/business/reviewer.md
derived_from:
  - docs/strategy/constraints/no-fabrication-or-unverified-pass.md
  - docs/strategy/goals/publish-one-edition-per-scheduled-day.md
related:
  - docs/architecture/business/review-and-approve-edition.md
---

# BusinessRole: Reviewer

## Statement
The Reviewer checks the edition and the evidence record before approval.

## Rationale
The separate reviewer role makes the fabrication and unverified-pass constraint explicit and supports the evidence audit.

## Traceability
Derived from the canonical requirements, constraints, or strategic goals listed in `derived_from`. The model record links the element to its related elements and services. This document is the canonical description; it does not repeat model IDs.

## Approval
Status is `approved`; `approved: yes`. The element is derived from approved requirements, constraints, or strategic goals.

## Change control
Obtain authorization before changing approved intent. Record decision, approver, date, and rationale.
- 2026-12-21: Owner `sjefsharp` requested the Business and Application architecture model and its views. This element and its canonical document were added with that approval.

## Open questions
None.
