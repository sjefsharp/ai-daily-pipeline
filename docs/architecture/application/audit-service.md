---
archimate_id: id-6d5069c8-4bac-4b75-8bd6-a58661aaf35c
document_type: Element
type: ApplicationService
name: Audit Service
status: approved
owner: sjefsharp
approved: yes
version: 0.1.0
effective_date: 2026-12-21
review_date: 2027-03-20
canonical_document: docs/architecture/application/audit-service.md
derived_from:
  - docs/strategy/constraints/no-scheduled-task-or-system-changes.md
  - docs/strategy/drivers/evidence-and-traceability-required.md
related:
  - docs/architecture/application/technical-audit.md
  - docs/architecture/business/evidence-audit.md
---

# ApplicationService: Audit Service

## Statement
Provides audit and evidence-traceability services.

## Rationale
The service exposes the technical audit and keeps the separate research record clear.

## Traceability
Derived from the canonical requirements, constraints, or strategic goals listed in `derived_from`. The model record links the element to its related elements and services. This document is the canonical description; it does not repeat model IDs.

## Approval
Status is `approved`; `approved: yes`. The element is derived from approved requirements, constraints, or strategic goals.

## Change control
Obtain authorization before changing approved intent. Record decision, approver, date, and rationale.
- 2026-12-21: Owner `sjefsharp` requested the Business and Application architecture model and its views. This element and its canonical document were added with that approval.

## Open questions
None.
