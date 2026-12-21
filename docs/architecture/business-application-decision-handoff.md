# Architecture decision-making handoff

Status: prepared for the next phase. This document records the handoff, not architecture decisions. No decision is approved by this document.

## Goal
Give the next architecture decision-making phase a single handoff package from the approved Business/Application model, canonical documents, views, traceability matrix, and handoff contract.

## Inputs
- Approved ArchiMate model `model/architecture.archimate` (42 elements, 45 relationships, 9 views as of 2026-12-21).
- Canonical documents under `docs/architecture/business/` and `docs/architecture/application/`.
- Generated views under `views/` (`business-layer.md`, `application-layer.md`, `business-application-requirements-realization.md`).
- Traceability matrix: `docs/architecture/business-application-traceability.md`.
- Handoff contract: `docs/requirements/strictdoc/handoff-contract.md`.
- Business/Application handoff guidance: `docs/architecture/business-application-handoff-contract.md`.
- Business/Application to ADR contract: `docs/architecture/business-application-to-adr-contract.md`.

## Decision record contract
Every architecture decision must be a separate record with:
- `decision_id`, `date`, `status` (proposed/accepted/rejected/superseded), `owner`, `approver`, `scope`.
- `drivers`, `requirements`, and model IDs it changes or consumes.
- `alternatives`, `rationale`, `consequences`, `residual risks`, and `reversibility`.
- `technology_scope` (in or out of the current decision record) and `approval`.

Decision-making and technology research/selection are in scope for the current phase, but the owner controls the phase boundary. Decision records must remain proposed/blocked until owner approval, and research must precede selection. The Business/Application to ADR contract defines the scope statuses, boundary sections, and cascading checks for ADRs that may be accepted or proposed.

## Readiness
The handoff is ready when:
- All source IDs, document paths, and traceability rows resolve.
- The model, views, and handoff contract are current.
- Proposed, blocked, and deferred requirements are explicitly labeled.
- No decision is recorded as accepted without owner approval.

## Completion
The handoff is complete when the owner has reviewed the package and either recorded decision records or issued an explicit change-control request. A clean validator is not approval.

## Boundaries
This handoff does not:
- Select a technology, vendor, runtime, hosting account, or delivery platform.
- Change approved requirements or strategic intent.
- Treat a draft decision as approved.

## Next step
Owner review and decision records first; then the technology research and selection issue.