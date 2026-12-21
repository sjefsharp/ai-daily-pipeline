# Handoff contract: strategic model -> StrictDoc requirements baseline

Handoff id: HANDOFF-STRAT-REQ-001  
Producer: ArchiMate motivation/strategy model and canonical `docs/strategy` documents (mission, vision, goals, drivers, principles, requirements, constraints, outcomes, assessments, relationships).  
Consumer: StrictDoc requirements baseline `docs/requirements/strictdoc/ai-daily-intelligence-requirements.md` plus `traceability.md`.  
Status: approved by owner `sjefsharp` on 2026-12-21 as written except `ADIQ-NFR-003`, which is proposed and blocked pending an approved charter exception or amendment; scope decisions are in `decisions.md`.

## Producer output

- Work product: approved ArchiMate motivation elements and canonical documents; 18 motivation elements (3 Goals, 3 Drivers, 2 Assessments, 3 Principles, 2 Outcomes, 3 Requirements, 2 Constraints), 9 relationships, and approved Mission/Vision.
- Required/optional: required for source traceability, type, status, and scope.
- Completion criteria: all source IDs/documents resolve; approved elements are not relabeled or reworded; the operational contract draft is not treated as approved intent; all baseline requirements are approved as written except `ADIQ-NFR-003`, which remains proposed and blocked pending the charter exception/amendment.
- Verification method: `archi validate`, the deterministic strategic-model validator, model/view consistency, and a source-trace audit.
- Evidence: validator output, view/model read-back, and the traceability matrix.
- Run record: this handoff contract and the step/requirements record.

## Consumer input

- Work product: the same ArchiMate IDs and canonical documents; approved Mission/Vision and the decisions in `decisions.md`.
- Required/optional: required for every requirement source trace; optional for implementation details that do not change approved scope.
- Readiness criteria: the consumer may rely on approved IDs, types, relationships, and canonical document paths; it may not rely on the proposed operational contract as approved intent.
- Source/trace: model IDs, canonical documents, assessments, relationships, and the handoff contract.

## Interface and dependencies

- The consumer may rely on: approved element IDs/types, relationship endpoints/types, canonical document paths, and the distinction between approved strategic elements and approved derived requirements.
- The producer must not change: approved strategic intent, element IDs, relationship endpoints/types, or canonical documents without authorization and change control.
- Assumptions: the model is current and validated; views are derived artifacts; the StrictDoc source, matrix, and decisions are the managed requirements baseline.
- Blockers: missing/ambiguous source ID, unapproved operational contract used as strategic intent, or a change that would alter approved scope.
- Change control: any change to a port, status, source trace, acceptance criterion, or scope is a contract change with owner approval.

## Verification

- Deterministic check: `strictdoc export .` in the baseline directory exits 0 and produces the expected HTML tree.
- Source-trace audit: every UID has a Type, source trace, rationale, acceptance criteria, verification method, status, and scope/relation note; no duplicate UIDs; no orphan/ambiguous statements.
- Model audit: every approved ArchiMate Requirement/Constraint is represented or explicitly marked deferred/out of scope; every derived requirement traces to an approved element or an approved decision.
- Negative path: remove a required source trace or acceptance criterion; the baseline must fail the audit or be marked unverified.
- Generated HTML is derived and is not an approval record.

## Completion and replacement

- Completion: every required port/field has readiness/completion/evidence; optional outputs are produced or explicitly waived; no orphan artifacts; the handoff is ready or blocked with an exact reason.
- Replacement: preserve ports/contract, run compatibility checks, and re-verify; changing the source trace, status, or scope is a major change with owner approval.