---
archimate_id: id-4f48d4ea-80ff-4104-8fcd-6c05b35ec347
document_type: Element
type: ApplicationComponent
name: Novelty Gate
status: approved
owner: sjefsharp
approved: yes
version: 0.1.0
effective_date: 2026-12-21
review_date: 2027-03-20
canonical_document: docs/architecture/application/novelty-gate.md
derived_from:
  - docs/strategy/requirements/novelty-gate-before-publication.md
  - docs/strategy/constraints/no-fabrication-or-unverified-pass.md
related:
  - docs/architecture/business/compose-and-gate-edition.md
  - docs/architecture/application/novelty-service.md
  - docs/architecture/application/gate-record.md
---

# ApplicationComponent: Novelty Gate

## Statement
Applies the final per-story temporal novelty gate and rejects old articles mislabeled NEW.

## Rationale
The component is the explicit implementation of the final novelty gate.

## Traceability
Derived from the canonical requirements, constraints, or strategic goals listed in `derived_from`. The model record links the element to its related elements and services. This document is the canonical description; it does not repeat model IDs.

## Approval
Status is `approved`; `approved: yes`. The element is derived from approved requirements, constraints, or strategic goals.

## Change control
Obtain authorization before changing approved intent. Record decision, approver, date, and rationale.
- 2026-12-21: Owner `sjefsharp` requested the Business and Application architecture model and its views. This element and its canonical document were added with that approval.

## Open questions
None.
