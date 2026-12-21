---
archimate_id: id-2cf4ace2-8518-4fe1-a70d-3454473bfab9
document_type: Element
type: DataObject
name: Gate Record
status: approved
owner: sjefsharp
approved: yes
version: 0.1.0
effective_date: 2026-12-21
review_date: 2027-03-20
canonical_document: docs/architecture/application/gate-record.md
derived_from:
  - docs/strategy/constraints/no-fabrication-or-unverified-pass.md
  - docs/strategy/constraints/no-scheduled-task-or-system-changes.md
related:
  - docs/architecture/application/novelty-gate.md
  - docs/architecture/application/technical-audit.md
  - docs/architecture/business/gate-decision.md
---

# DataObject: Gate Record

## Statement
The machine-readable gate decision and audit record.

## Rationale
The data object makes gate decisions and audit evidence explicit.

## Traceability
Derived from the canonical requirements, constraints, or strategic goals listed in `derived_from`. The model record links the element to its related elements and services. This document is the canonical description; it does not repeat model IDs.

## Approval
Status is `approved`; `approved: yes`. The element is derived from approved requirements, constraints, or strategic goals.

## Change control
Obtain authorization before changing approved intent. Record decision, approver, date, and rationale.
- 2026-12-21: Owner `sjefsharp` requested the Business and Application architecture model and its views. This element and its canonical document were added with that approval.

## Open questions
None.
