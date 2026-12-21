# Requirements decisions

Owner: `sjefsharp`  
Approval date: 2026-12-21  
Scope: StrictDoc baseline `docs/requirements/strictdoc/`, approved as written with the decisions below.  
Operating rule: keep one production bus — one schedule, one fact dossier, one requirements baseline, and one review cadence. No separate event bus or extra product surface.

## Decisions

### DQ-001 — Language

Recommendation: Dutch-only for the first slice. Keep the source text and structured dossier language-neutral enough that a later bilingual edition can be authored separately. Do not add a second language product, per-item translation, or mixed-language UI now.

Status: approved.

### DQ-002 — Catch-up editions

Recommendation: catch-up editions are not counted as scheduled daily editions. If separately authorized later, a catch-up must be explicitly labeled, must not change the 05:00 schedule or enabled/notification settings, and must not retroactively publish material that was not eligible. No catch-up in the first slice.

Status: approved.

### DQ-003 — Review cadence

Recommendation: quarterly strategic review, with the next review on 2027-03-20, plus event-driven change control when approved scope, strategic intent, or a critical gate changes. Between reviews, use the normal step/verification gates; do not create a separate continuous review process.

Status: approved.

### DQ-004 — Source inventory and discovery ledger location

Recommendation: canonical source inventory/discovery ledger in `docs/research/discovery-ledger.md`, with one canonical record per source/check and human review of significant changes. If the existing external Library path is inaccessible, record `CHECKED_NONE` or an explicit inaccessible status after a real attempted check; do not claim coverage. A machine-readable export may be generated from the same record, but the Markdown ledger remains canonical.

Status: approved.

### DQ-005 — Quiet days and catch-up behavior

Recommendation: a scheduled quiet day still produces the scheduled edition with an explicit `NO_QUALIFYING_NEWS`/quiet-day status; it must not fabricate, invent, or substitute stale content. Catch-up behavior follows DQ-002. The pipeline must handle these cases with explicit gates and honest gaps.

Status: approved.

### DQ-006 — First strategic objectives

Recommendation: use the three approved Goals as the first strategic objectives: scheduled daily edition, understandable without losing depth, and independent readable/spoken editions. Do not add new strategic objectives for the first slice. Requirements derive from the Goals, Drivers, Principles, Outcomes, existing Requirements/Constraints, and the approved source-coverage assessment.

Status: approved.

### DQ-007 — Spoken edition deferral

Recommendation: keep the spoken narrative deferred to a later phase. The first slice delivers the readable edition, daily index, and internal audit. Do not create, schedule, or simulate spoken output in the first slice.

Status: approved.

### DQ-008 — Bus approach / scope control

Recommendation: keep the first slice on one production bus: one schedule, one fact dossier, one readable edition plus index and internal audit, one requirements baseline, and one review cadence. Do not add an event bus, separate publication service, extra language product, or extra product surface in this slice. Any expansion is a separate approved change with a new handoff contract.

Status: approved.

## Change control

Any change to a status, source trace, acceptance criterion, scope, deferral, or these decisions requires owner approval, a change-control record with approver/date/rationale, and re-run of the handoff/StrictDoc audit.