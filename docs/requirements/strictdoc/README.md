# StrictDoc requirements baseline

Status: owner-approved baseline, approved by `sjefsharp` on 2026-12-21 as written except `ADIQ-NFR-003`, which is proposed and blocked pending an approved charter exception or amendment. Approved ArchiMate elements remain the strategic source of truth. The 14-section operational contract draft is not approved strategic intent and is not used as a source.

## Scope

- In scope: requirements derived from the approved motivation model and canonical strategy documents, bounded by the phase-contract handoff contract.
- First slice: readable edition, daily index, and internal audit. The spoken narrative is deferred to a later phase.
- Resolved decisions: Dutch-only now; catch-up not counted as scheduled; quarterly review plus event-driven change control; canonical ledger at `docs/research/discovery-ledger.md` with `INACCESSIBLE` reserved distinct from `CHECKED_NONE`; first strategic objectives are the three Goals; spoken remains deferred. Quiet days record the charter conflict and are not ready until an approved charter exception or amendment; see `decisions.md`.
- Open for later design/implementation: the approved charter exception or amendment needed for quiet days, the internal mechanics of the approved catch-up behavior, the exact source-ledger export format, and any future bilingual or catch-up expansion. These are implementation details or required approvals, not unresolved scope questions.
- Out of scope: runtime, hosting, architecture, or scope choices; Astro/Hermes build/deploy/transfer; autonomous changes to the scheduled task or other systems; fabrication or unverified passes.

## Files

- `ai-daily-intelligence-requirements.md` — StrictDoc source with UID, Status, and Statement. Heading text supplies Title; do not repeat `Title` as a metadata field.
- `traceability.md` — technology-independent matrix with Type, source trace, rationale, acceptance criteria, verification method, status, relations, and scope notes.
- `handoff-contract.md` — phase-contract handoff from the strategic model to this baseline (ADR-011 retires SPEM as normative).
- `decisions.md` — owner-approved decisions for language, catch-up, review cadence, ledger location, quiet days, objectives, spoken deferral, and scope control.
- `output/html/` — generated StrictDoc HTML. Derived artifact; do not edit by hand.

## Export and verify

From this directory:

```bash
uvx --from strictdoc==0.33.1 strictdoc export .
```

Then audit:

- Every UID has a statement and status; no duplicate UIDs.
- Every requirement has a source trace, Type, acceptance criteria, verification method, and scope/relation note in `traceability.md`.
- Every approved ArchiMate Requirement/Constraint is represented or explicitly marked deferred/out of scope.
- Every derived requirement traces to an approved element or an approved decision.
- The handoff contract is ready or blocked with an exact reason.

A successful export is not approval. Mark unresolved ambiguity, missing traceability, or failed audit as `unverified`/blocked; do not infer `pass` from the absence of an error.

## Approval and change control

The owner must approve any change to a port, status, source trace, acceptance criterion, scope, or deferred status. Record approver, date, rationale, and change-control entry. Preserve the portable contract and source traces when replacing or upgrading StrictDoc.