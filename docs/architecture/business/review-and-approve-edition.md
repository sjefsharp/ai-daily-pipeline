---
archimate_id: id-12070de3-1ec4-4911-9416-ec7f6c6f2e47
document_type: Element
type: BusinessProcess
name: Review and Approve Edition
status: approved
owner: sjefsharp
approved: yes
version: 0.1.0
effective_date: 2026-12-21
review_date: 2027-03-20
canonical_document: docs/architecture/business/review-and-approve-edition.md
derived_from:
  - docs/strategy/constraints/no-fabrication-or-unverified-pass.md
  - docs/strategy/constraints/no-scheduled-task-or-system-changes.md
  - docs/strategy/principles/accessible-and-honest-statuses.md
related:
  - docs/architecture/business/evidence-audit.md
  - docs/architecture/business/gate-decision.md
  - docs/architecture/application/technical-audit.md
---

# BusinessProcess: Review and Approve Edition

## Statement
Review the edition and evidence, approve it, and record the gate decision.

## Rationale
The review process makes the approval and honest-status constraints operational.

## Traceability
Derived from the canonical requirements, constraints, or strategic goals listed in `derived_from`. The model record links the element to its related elements and services. This document is the canonical description; it does not repeat model IDs.

## Approval
Status is `approved`; `approved: yes`. The element is derived from approved requirements, constraints, or strategic goals.

## Change control
Obtain authorization before changing approved intent. Record decision, approver, date, and rationale.
- 2026-12-21: Owner `sjefsharp` requested the Business and Application architecture model and its views. This element and its canonical document were added with that approval.

## Open questions
None.
