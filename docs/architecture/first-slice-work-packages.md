# First-slice work packages — AI Daily Intelligence

## Source and status

- Issue: #80 "5.1 Specify first-slice work packages" — parent head #63 "5. Demonstrate the first edition and authorized delivery path", programme #58.
- Dependencies: #61 CLOSED (`status:done`, evidence recorded in #61 comments) and #62 CLOSED (acceptance (a) evidenced, (c) separate review PASS; (b) producer/consumer agreement owner-accepted with consumer receipt pending downstream). Per #58 inventory, #80 depends on #61/#62; both closed → #80 unblocked at dependency level. #62's pending consumer receipt is recorded as visible, not as a blocker for #80.
- Architecture correction: owner authorized 2026-12-22 (#108/#109 accepted ADR-011). Uses accepted upstream phase contracts (canonical phase contracts #69, B/A handoff, B/A-to-ADR contract), not SPEM. First-slice work kept scoped; spoken and quiet-day behavior deferred.
- Contract format: `docs/architecture/canonical-phase-contract.md` (#69) — ports, `port_id`, `port_ref`, readiness (DoR), completion (DoD), verification, gate results `pass`/`fail`/`unverified`/`not assessable`.
- Gate result values: exactly one per gate; `pass` is not inferred from absence of error. Packages below are specifications; artifact revisions/digests are `TBR` (to be recorded at handoff) because the produced artifacts do not exist yet. No revision or digest is fabricated.
- Language: English only (user-facing text and documents). The readable edition product itself is Dutch; this specification is in English.

## Deferred behavior (explicit, not first-slice scope)

- `ADIQ-FUNC-011` spoken edition — approved, deferred to a later phase (DQ-007). Not created, scheduled, or simulated in the first slice. The first slice delivers the readable edition, daily index, and internal audit only.
- `ADIQ-NFR-003` quiet-day / catch-up — proposed and blocked pending an approved charter exception or amendment (DQ-005). Not ready for downstream design or verification. Not treated as ready; dependent work requiring it remains blocked.
- No catch-up edition in the first slice (DQ-002).

---

## Package WP-SD — Source discovery

**ID**: `WP-SD`
**Title**: Source discovery — Ring 1/2/3 discovery, source inventory, discovery ledger
**Status**: specified (not implemented)

### Producer / consumer
- **Producer**: discovery implementation (Discovery Runner / Discovery Service per `docs/architecture/application/discovery-runner.md`, `docs/architecture/application/discovery-service.md`)
- **Consumer**: dossier package (`WP-DO`), via the fact dossier; editorial ranking (out of scope for first slice, consumes the ledger)

### Requirements mapped
- `ADIQ-FUNC-004` (approved): broad Ring 1/2/3 discovery before editorial ranking, including mandatory GitHub Next monitoring and release monitoring for coding agents.
- `ADIQ-FUNC-005` (approved): persist source inventory and discovery ledger with per-source and per-check status; `CHECKED_NONE` only after a real attempted check; distinguish inaccessible access from no news; do not claim coverage without evidence.
- `ADIQ-FUNC-010` (approved): vendor-neutral news judgment before tooling preference; do not start story selection from GitHub/Copilot/VS Code by default; cross-vendor agent primitives independent weight.

### Scope
- In scope: Ring 1/2/3 discovery execution; per-source/per-check ledger records; `CHECKED_NONE` after real check; `INACCESSIBLE` after real attempted check when the Library/external path is inaccessible; vendor-neutral source treatment.
- Out of scope: editorial ranking, story selection for the edition, quiet-day catch-up behavior (`ADIQ-NFR-003`, blocked), spoken edition (`ADIQ-FUNC-011`, deferred), external publishing.

### Ports (work-product ports)
| Port | port_id | path | required | digest |
|---|---|---|---|---|
| needs: strategic source-coverage assessment | WP-SD-N1 | `docs/strategy/assessments/source-coverage-and-discovery-ledger-gap.md` | true | TBR |
| needs: source ledger canonical location (DQ-004) | WP-SD-N2 | `docs/architecture/business/source-ledger.md` | true | TBR |
| needs: ADR-003 storage boundary | WP-SD-N3 | `docs/architecture/adr/adr-003-content-evidence-index-storage.md` | true | TBR |
| produces: source inventory & discovery ledger | WP-SD-P1 | `docs/research/discovery-ledger.md` (canonical Markdown per DQ-004) | true | TBR |
| produces: per-source/check status export | WP-SD-P2 | machine-readable export derived from the ledger | false | TBR |

Ports matched by exact path + digest, not name or mtime (#69 §3.3). `port_id` unique within contract.

### Dependencies
- Upstream: none within first slice (discovery is the intake edge).
- Consumed by: `WP-DO` (dossier), editorial ranking (later phase).
- Canonical references: `docs/strategy/assessments/source-coverage-and-discovery-ledger-gap.md`, `docs/architecture/business/source-ledger.md`, `docs/architecture/adr/adr-003-content-evidence-index-storage.md`.

### Readiness (DoR)
- Source-coverage assessment resolved and approved; source-ledger canonical path and `CHECKED_NONE`/`INACCESSIBLE` semantics from DQ-004 understood; ADR-003 storage boundary (Git canonical, derived SQLite optional) accepted; no unauthorized input.

### Completion (DoD)
- Ledger exists with one canonical record per source/check; per-source and per-check status present; `CHECKED_NONE` only after a real attempted check (evidence of the attempt recorded); inaccessible access recorded as `INACCESSIBLE`, distinct from no news; no coverage claimed without evidence; vendor-neutral treatment evident; negative path: removing a real-attempt evidence field makes the ledger fail audit or unverified.

### Verification
- Checks: `strictdoc export .` not applicable (ledger is Markdown register); ledger schema audit (one record per source/check, status vocabulary from DQ-004); negative-path test (record without check-attempt evidence → audit fail/unverified); accessibility of source links spot-checked.
- Edge cases: source inaccessible after real attempt → `INACCESSIBLE` (not `CHECKED_NONE`, not "no news"); source checked with no qualifying results → `CHECKED_NONE`; discovery finds nothing on a quiet day → ledger records `CHECKED_NONE`/`INACCESSIBLE` as applicable, no edition forced (quiet-day handling is `ADIQ-NFR-003`, blocked).
- Acceptance tests: ledger parses; every source has status; status values limited to the DQ-004 vocabulary; at least one real check attempt evidenced per source before `CHECKED_NONE`.

### Gate result
`unverified` — specification only; artifact `docs/research/discovery-ledger.md` does not exist; no check executed against real data. Dependent work requiring WP-SD outputs is blocked until gate is `pass` and consumer receipt recorded.

### Blockers / deferrals
- `ADIQ-NFR-003` quiet-day/catch-up blocked (charter exception pending) — downstream scope item, not a WP-SD handoff blocker; dependent work requiring quiet-day behavior is separately blocked.
- Persistent versioned source inventory location open question recorded in the source-coverage assessment (DQ-004 resolves: `docs/research/discovery-ledger.md`).

---

## Package WP-DO — Dossier

**ID**: `WP-DO`
**Title**: Dossier — fact dossier with inspectable evidence
**Status**: specified (not implemented)

### Producer / consumer
- **Producer**: dossier implementation (fact dossier per `docs/architecture/business/fact-dossier.md`)
- **Consumer**: readable Dutch edition package (`WP-RE`), via the fact dossier input to compose-and-gate

### Requirements mapped
- `ADIQ-FUNC-007` (approved): preserve a separate technical publication and research audit with inspectable source URLs, timestamps, versions, limitations, maturity, uncertainty; keep technical publication and research audit separate, inspectable, traceable to approved strategic intent.
- `ADIQ-CON-002` (approved): never invent successful searches, sources, accessibility, files, or actions; record explicit PASS/FAIL/UNVERIFIED/NOT_ASSESSABLE.
- `ADIQ-FUNC-004`/`ADIQ-FUNC-005` consumed via ledger outputs from `WP-SD`.

### Scope
- In scope: fact dossier assembly from discovery ledger outputs; per-claim source URLs, timestamps, versions; limitations/maturity/uncertainty recorded per claim; separation from the readable edition (dossier is not the edition).
- Out of scope: readable edition composition (WP-RE), internal audit (WP-AU), spoken edition (`ADIQ-FUNC-011`, deferred), quiet-day catch-up (`ADIQ-NFR-003`, blocked).

### Ports
| Port | port_id | path | required | digest |
|---|---|---|---|---|
| needs: discovery ledger | WP-DO-N1 | `docs/research/discovery-ledger.md` (WP-SD-P1) | true | TBR |
| needs: ADR-003 evidence boundary | WP-DO-N2 | `docs/architecture/adr/adr-003-content-evidence-index-storage.md` | true | TBR |
| produces: fact dossier | WP-DO-P1 | `docs/research/fact-dossier.md` (canonical) | true | TBR |
| produces: dossier evidence index | WP-DO-P2 | derived index of dossier claims to sources | false | TBR |

`WP-DO-N1` port_ref: `WP-SD#WP-SD-P1` (cross-contract match by path + digest).

### Dependencies
- Upstream: `WP-SD` (discovery ledger) — required input; must be `pass` with consumer receipt before `WP-DO` admission.
- Consumed by: `WP-RE` (readable edition composes from the dossier).

### Readiness (DoR)
- `WP-SD` gate `pass` and consumer receipt recorded; ledger path resolves; ADR-003 evidence boundary accepted; no fabricated/unverified input.

### Completion (DoD)
- Fact dossier exists; every claim carries source URL, timestamp, version, limitations, maturity, uncertainty; dossier separate from edition and audit; no invented sources/searches/files/actions; negative path: a claim with missing source URL fails dossier audit or unverified.

### Verification
- Checks: dossier audit (every claim → source trace); no-fabrication negative test (invented source → fail/unverified); separation check (dossier not duplicated into edition text); ADR-003 boundary check (Git canonical, no hosted DB required locally).
- Edge cases: source became inaccessible after ledger check → dossier flags limitation/uncertainty rather than inventing content; no qualifying news → dossier records empty with reason, does not fabricate.
- Acceptance tests: every dossier claim has source URL + timestamp; no claim lacks a traceable source unless a reason is recorded; dossier and edition are distinct files.

### Gate result
`unverified` — specification only; dossier artifact does not exist; blocked on `WP-SD` gate `pass` + receipt.

### Blockers / deferrals
- Blocked until `WP-SD` produces a `pass` ledger with consumer receipt (input port `WP-DO-N1` not satisfied otherwise).
- `ADIQ-FUNC-011` spoken edition deferred — dossier is not used to generate spoken output in the first slice.

---

## Package WP-RE — Readable Dutch edition

**ID**: `WP-RE`
**Title**: Readable Dutch edition — composition, novelty gate, accessibility
**Status**: specified (not implemented)

### Producer / consumer
- **Producer**: edition implementation (Edition Builder / Edition Service per `docs/architecture/application/edition-builder.md`, `docs/architecture/application/edition-service.md`)
- **Consumer**: index package (`WP-IDX`) and internal audit package (`WP-AU`); readers (delivery surface, out of scope to publish autonomously)

### Requirements mapped
- `ADIQ-FUNC-001` (approved): one trustworthy Dutch edition per scheduled day at fixed 05:00 Europe/Amsterdam; window not shifted when a run starts late.
- `ADIQ-FUNC-002` (approved): eligibility window `[previous scheduled day 05:00, edition day 05:00)` Europe/Amsterdam, timezone-aware, DST handled; publication/first-disclosure time used, not event age.
- `ADIQ-FUNC-003` (approved): final per-story temporal novelty gate before publication; reject old articles mislabeled NEW unless a distinct qualifying in-window fact independently verified; significant unverified candidates reported in the technical audit.
- `ADIQ-FUNC-006` (approved): exactly the three UTF-8 Markdown products + daily index.md; first slice delivers readable edition, daily index, internal audit; spoken narrative deferred; file names, relative links, root index preserved.
- `ADIQ-FUNC-009` (approved): readable edition independently readable, visually structured, plain Dutch, ADHD-friendly, technical depth preserved, claim-level source links, no vendor quotas/forced themes/mandatory images/mandatory conclusions/padding.
- `ADIQ-FUNC-010` (approved): vendor-neutral news judgment.
- `ADIQ-NFR-001` (approved): self-contained runnable UTF-8 Markdown; scheduled task does not create new daily files or perform external publishing actions.
- `ADIQ-CON-001` (approved): no autonomous schedule/system changes; preserves 05:00 schedule, enabled state, notification/email settings.

### Scope
- In scope: edition composition from fact dossier; novelty gate; eligibility window; plain-Dutch readable output with claim-level source links; gate record; fixed 05:00 schedule preserved.
- Out of scope: spoken narrative (`ADIQ-FUNC-011`, deferred); external publishing (scheduled task must not publish; separate approved/manual step); quiet-day catch-up (`ADIQ-NFR-003`, blocked); changing the schedule (CON-001).

### Ports
| Port | port_id | path | required | digest |
|---|---|---|---|---|
| needs: fact dossier | WP-RE-N1 | `docs/research/fact-dossier.md` (WP-DO-P1) | true | TBR |
| needs: eligibility window spec | WP-RE-N2 | `docs/architecture/application/eligibility-window.md` | true | TBR |
| needs: novelty gate spec | WP-RE-N3 | `docs/architecture/application/novelty-gate.md` | true | TBR |
| needs: edition design | WP-RE-N4 | `docs/architecture/business/daily-edition.md` | true | TBR |
| produces: readable edition (UTF-8 Markdown) | WP-RE-P1 | edition Markdown (file name per ADR-003/FUNC-006 preservation) | true | TBR |
| produces: edition gate record | WP-RE-P2 | `docs/research/edition-gate-record.md` | true | TBR |
| produces: edition draft | WP-RE-P3 | `docs/research/edition-draft.md` | false | TBR |

`WP-RE-N1` port_ref: `WP-DO#WP-DO-P1`.

### Dependencies
- Upstream: `WP-DO` (fact dossier) required; `WP-DO` gate `pass` + receipt before admission.
- Related (reference, not input): eligibility window, novelty gate, daily-edition docs.
- Consumed by: `WP-IDX` (daily index), `WP-AU` (internal audit audits the edition).

### Readiness (DoR)
- `WP-DO` gate `pass` and receipt recorded; dossier path resolves; eligibility-window and novelty-gate specs resolved; schedule preserved (no autonomous change); no fabricated input.

### Completion (DoD)
- Readable edition exists as UTF-8 Markdown, independently readable, plain Dutch, ADHD-friendly, claim-level source links, technical depth preserved, no vendor quotas/forced themes/mandatory images/mandatory conclusions/padding; novelty gate applied per story; eligibility window `[05:00 prev, 05:00 edition)` Europe/Amsterdam DST-correct; gate record produced with exactly one gate result (PASS/FAIL/UNVERIFIED/NOT_ASSESSABLE); file names, relative links, root index preserved; scheduled task creates no new daily files and performs no external publishing.

### Verification
- Checks: edition-structure check (UTF-8 Markdown, source links present); novelty-gate check (no old article mislabeled NEW without independent verification); eligibility-window check (DST-correct instants); accessibility/standalone-clarity check (plain Dutch, structured); no-fabrication check (every claim traceable); gate-result cardinality check (exactly one result per gate); negative path: remove a source link → edition audit fails or unverified; old article labeled NEW without verification → fail.
- Edge cases: significant unverified candidate → reported in technical audit (WP-AU), not silently published; run starts late → window not shifted; no qualifying news → edition not forced (quiet-day `ADIQ-NFR-003` blocked).
- Acceptance tests: edition parses as UTF-8 Markdown; every claim has a source link; novelty gate rejects mislabeled NEW; gate record present with one valid gate result.

### Gate result
`unverified` — specification only; edition artifact does not exist; blocked on `WP-DO` gate `pass` + receipt.

### Blockers / deferrals
- Blocked until `WP-DO` produces `pass` dossier with receipt (input `WP-RE-N1`).
- `ADIQ-FUNC-011` spoken edition deferred — not produced by WP-RE.
- `ADIQ-NFR-003` quiet-day/catch-up blocked — not a WP-RE output; dependent quiet-day work separately blocked.

---

## Package WP-IDX — Index

**ID**: `WP-IDX`
**Title**: Daily index — index.md for full product state
**Status**: specified (not implemented)

### Producer / consumer
- **Producer**: index implementation (builds `index.md` from edition outputs)
- **Consumer**: internal audit (`WP-AU` audits index integrity), readers/delivery surface (out of scope to publish autonomously)

### Requirements mapped
- `ADIQ-FUNC-006` (approved): daily `index.md` for the full product state; first slice delivers readable edition, daily index, internal audit; file names, relative links, existing root index preserved.
- `ADIQ-NFR-002` (approved): preserve existing indexes, thesaurus, architecture-principles register, seven-day regression, Q1-Q10 checks, event-omission checks, Book Delta, change control; do not bypass them.
- `ADIQ-CON-002` (approved): no fabrication/unverified pass.

### Scope
- In scope: daily `index.md` reflecting the full product state (readable edition + internal audit for first slice); preservation of file names, relative links, root index; integration with preserved indexes/registers/checks.
- Out of scope: spoken index (spoken edition deferred `ADIQ-FUNC-011`); external publishing; new daily files beyond index.md (NF-001); schedule changes.

### Ports
| Port | port_id | path | required | digest |
|---|---|---|---|---|
| needs: readable edition | WP-IDX-N1 | edition Markdown (WP-RE-P1) | true | TBR |
| needs: internal audit | WP-IDX-N2 | internal audit output (WP-AU-P1) | false | TBR |
| needs: existing root index | WP-IDX-N3 | existing root index path (preserved per FUNC-006) | true | TBR |
| produces: daily index.md | WP-IDX-P1 | `index.md` (daily index, full product state) | true | TBR |
| produces: index integrity record | WP-IDX-P2 | index link/integrity check output | true | TBR |

`WP-IDX-N1` port_ref: `WP-RE#WP-RE-P1`; `WP-IDX-N2` port_ref: `WP-AU#WP-AU-P1`.

### Dependencies
- Upstream: `WP-RE` (readable edition) required input; `WP-AU` internal audit consumed after index production (audit link recorded post-WP-AU completion). `WP-RE` gate `pass` + receipt before admission.
- Related: preserved indexes/thesaurus/register/checks (NF-002) referenced, not produced.

### Readiness (DoR)
- `WP-RE` gate `pass` + receipt recorded; edition and existing root index paths resolve. (`WP-AU` internal audit is consumed after index production, not a WP-IDX admission gate.)

### Completion (DoD)
- `index.md` exists for the full product state; file names, relative links, root index preserved; index links resolve (link-integrity); preserved indexes/registers/checks not bypassed; index integrity record produced; no fabricated index entries; negative path: a dangling index link fails link-integrity or unverified.

### Verification
- Checks: link-integrity check on `index.md` (all relative links resolve); index-content check (index reflects edition + audit); NF-002 preservation check (existing indexes/thesaurus/register/seven-day regression/Q1-Q10/event-omission/Book Delta/change control intact); no-fabrication check (index entries trace to real products); negative path: remove the edition file → index check fails/unverified (stale index not permitted).
- Edge cases: edition absent → index does not fabricate entries; index marked unverified/stale rather than pass.
- Acceptance tests: `index.md` present; every index link resolves; index reflects the actual edition + audit; preserved checks intact.

### Gate result
`unverified` — specification only; index artifact does not exist; blocked on `WP-RE` gate `pass` + receipt. WP-AU audit link recorded after WP-AU completes.

### Blockers / deferrals
- Blocked until `WP-RE` produces `pass` with receipts (input `WP-IDX-N1`). `WP-AU` internal audit consumed after index production, not a WP-IDX blocker.
- Spoken index deferred with spoken edition (`ADIQ-FUNC-011`).

---

## Package WP-AU — Internal audit

**ID**: `WP-AU`
**Title**: Internal audit — technical publication and research audit
**Status**: specified (not implemented)

### Producer / consumer
- **Producer**: audit implementation (Technical Audit / Audit Service per `docs/architecture/application/technical-audit.md`, `docs/architecture/application/audit-service.md`)
- **Consumer**: readers/engineers (inspectable evidence), `WP-IDX` (audit is an input to the index), release gate (audit evidence feeds release decision)

### Requirements mapped
- `ADIQ-FUNC-007` (approved): separate technical publication and research audit with inspectable source URLs, timestamps, versions, limitations, maturity, uncertainty; separate, inspectable, traceable to approved strategic intent.
- `ADIQ-FUNC-008` (approved): exactly one gate result of PASS/FAIL/UNVERIFIED/NOT_ASSESSABLE per gate; no infer pass from absence of error; critical known unresolved omission/factual distortion blocks a claim of completed publication, blockade explained separately.
- `ADIQ-NFR-002` (approved): preserve indexes, thesaurus, architecture-principles register, seven-day regression, Q1-Q10 checks, event-omission checks, Book Delta, change control; do not bypass.
- `ADIQ-CON-002` (approved): no fabrication/unverified pass.

### Scope
- In scope: technical publication + research audit separate from the readable edition; inspectable source URLs/timestamps/versions/limitations/maturity/uncertainty; gate results with cardinality; preservation of NF-002 registers/checks; audit of edition, dossier, ledger, index.
- Out of scope: spoken-audit (spoken deferred `ADIQ-FUNC-011`); external publishing; autonomous schedule changes.

### Ports
| Port | port_id | path | required | digest |
|---|---|---|---|---|
| needs: discovery ledger | WP-AU-N1 | `docs/research/discovery-ledger.md` (WP-SD-P1) | true | TBR |
| needs: fact dossier | WP-AU-N2 | `docs/research/fact-dossier.md` (WP-DO-P1) | true | TBR |
| needs: readable edition | WP-AU-N3 | edition Markdown (WP-RE-P1) | true | TBR |
| needs: edition gate record | WP-AU-N4 | `docs/research/edition-gate-record.md` (WP-RE-P2) | true | TBR |
| needs: daily index | WP-AU-N5 | `index.md` (WP-IDX-P1) | true | TBR |
| produces: internal technical audit | WP-AU-P1 | `docs/research/internal-audit.md` | true | TBR |
| produces: research audit | WP-AU-P2 | `docs/research/research-audit.md` (separate from technical audit) | true | TBR |
| produces: gate-result summary | WP-AU-P3 | per-gate PASS/FAIL/UNVERIFIED/NOT_ASSESSABLE summary | true | TBR |

`WP-AU-N1..N5` port_refs to `WP-SD#WP-SD-P1`, `WP-DO#WP-DO-P1`, `WP-RE#WP-RE-P1/P2`, `WP-IDX#WP-IDX-P1`.

### Dependencies
- Upstream: `WP-SD`, `WP-DO`, `WP-RE`, `WP-IDX` — all required inputs; all gates `pass` + receipts before audit admission (audit consumes all first-slice outputs).
- Consumed by: `WP-IDX` (audit is index output referenced after WP-IDX production — circular dependency at the document level is broken because WP-IDX's `WP-IDX-N2` consumes WP-AU's output only after WP-AU completes, see dependency note below), release gate.

### Dependency note (WP-AU ↔ WP-IDX)
WP-IDX lists WP-AU-P1 (internal audit) as a non-blocking (optional) input, and WP-AU lists WP-IDX-P1 (daily index) as a required input. This is a document-level cross-reference, not an execution cycle: WP-AU audits the *contents* produced by WP-IDX's run record, and WP-IDX links to the audit as a product. Execution order: WP-SD → WP-DO → WP-RE → WP-IDX (index built from edition) → WP-AU (audits edition+dossier+ledger+index). WP-IDX's audit link is recorded after WP-AU completes. No cycle blocks first-slice execution; the link-integrity check confirms both artifacts exist and reference each other by digest.

### Readiness (DoR)
- All upstream gates `pass` with consumer receipts recorded; all input paths resolve; audit separate from edition; no fabricated input.

### Completion (DoD)
- Technical audit and research audit exist as separate files; every claim carries source URL/timestamp/version/limitations/maturity/uncertainty; audits traceable to approved strategic intent; exactly one gate result per gate (PASS/FAIL/UNVERIFIED/NOT_ASSESSABLE); critical known unresolved omission/factual distortion blocks a publication claim with the blockade explained separately; no infer-pass-from-absence-of-error; NF-002 registers/checks preserved and not bypassed; no fabricated sources/files/actions; negative path: remove a source trace → audit fails or unverified.

### Verification
- Checks: audit-separation check (technical ≠ research audit files); source-trace audit (every claim → source); gate-cardinality check (exactly one result per gate); no-fabrication check; NF-002 preservation check (registers/checks intact); link-integrity check (audit source links resolve); negative path: remove source trace/acceptance criterion → audit fails/unverified (per HANDOFF-STRAT-REQ-001 negative path).
- Edge cases: significant unverified candidate from novelty gate reported in research audit; factual distortion blocks publication claim with separate blockade explanation; missing source → unverified, not pass.
- Acceptance tests: both audit files present and separate; every claim traceable; one valid gate result per gate; NF-002 checks intact; no fabricated entries.

### Gate result
`unverified` — specification only; audit artifacts do not exist; blocked on all upstream gates `pass` + receipts.

### Blockers / deferrals
- Blocked until `WP-SD`, `WP-DO`, `WP-RE`, `WP-IDX` all produce `pass` with receipts (inputs `WP-AU-N1..N5`).
- `ADIQ-FUNC-011` spoken edition deferred — no spoken audit in first slice.
- `ADIQ-NFR-003` quiet-day blocked — audit does not reconcile quiet-day conflict until charter exception approved.

---

## Cross-package producer → consumer phase-contract handoff

| Handoff | Producer | Consumer | Contract | Needs port → Produces port | Readiness (DoR) | Completion (DoD) | Evidence | Gate | Consumer receipt | Revision (commit / blob sha256) |
|---|---|---|---|---|---|---|---|---|---|---|
| H1 | WP-SD | WP-DO | WP-SD contract | WP-SD-N1..N3 → WP-SD-P1/P2 | ledger + statuses present | ledger pass, `CHECKED_NONE` only after real check | ledger, per-source status | unverified (TBR) | pending — downstream | 3a642ef / ed5eca2e |
| H2 | WP-DO | WP-RE | WP-DO contract | WP-DO-N1..N2 → WP-DO-P1/P2 | WP-SD pass+receipt; dossier traceable | dossier pass, every claim sourced | dossier, evidence index | unverified (TBR) | pending — downstream | 3a642ef / ed5eca2e |
| H3 | WP-RE | WP-IDX + WP-AU | WP-RE contract | WP-RE-N1..N4 → WP-RE-P1/P2/P3 | WP-DO pass+receipt; edition readable | edition pass, novelty gate applied, one gate result | edition, gate record | unverified (TBR) | pending — downstream | 3a642ef / ed5eca2e |
| H4 | WP-IDX | WP-AU + readers | WP-IDX contract | WP-IDX-N1..N3 → WP-IDX-P1/P2 | WP-RE pass+receipt; index links resolve | index pass, link-integrity OK | index.md, integrity record | unverified (TBR) | pending — downstream | 3a642ef / ed5eca2e |
| H5 | WP-AU | release gate + readers | WP-AU contract | WP-AU-N1..N5 → WP-AU-P1/P2/P3 | all upstream pass+receipts | audit pass, one result per gate, NF-002 preserved | technical audit, research audit, gate summary | unverified (TBR) | pending — downstream | 3a642ef / ed5eca2e |

`revision_contract` = git commit SHA of the commit that adds this document, recorded with the blob sha256 below. `output_digest` per produce = TBR until the artifact exists. No digest is fabricated. A handoff is admitted only when all required needs ports carry `source_digest` and the producer gate is `pass`; completion requires `output_digest` for every required produce and a recorded `consumer_receipt`. Until the receipt exists, the gate is `unverified` for receipt and dependent work requiring it is blocked (#69 §3.9).

### Exact revision of this contract
`revision_contract`: git commit SHA of the commit that adds `docs/architecture/first-slice-work-packages.md` (recorded in the issue #80 handoff comment after commit, together with the sha256 of the committed blob). The revision consumed by this table is commit `3a642efd9cbc0aadb5443578bcfc6ed8a64d468d` with blob sha256 `ed5eca2ef2debe0b0c01918b20db253da777ef3e69d83cbd10cb7bdb14554ea7`; this commit supersedes it (cycle break + revision recorded) and the new SHA is recorded in the issue #80 comment and PR body after commit. This document is the contract artifact; its identity is the committed blob at that SHA. `revision_artifact`: n/a. Produced-artifact digests (`output_digest` per produce port) remain TBR until each artifact exists; none are fabricated.

---

## Separate review

**Separate review required.** The author of this specification is the same model that would review it; per the delivery charter and #69 §3.7, same-model self-review is not independent validation, and a reviewer must not review their own draft. A separate reviewer (different identity/runtime) must confirm: scope (one work package per bounded scope, no bundling; spoken and quiet-day deferred correctly), requirements mapping (UIDs correct, ADIQ-FUNC-011/ADIQ-NFR-003 deferred/blocked), port matching (exact path + digest, port_ref cross-contract links valid), readiness/completion criteria, gate results (none falsely marked pass; all `unverified` justified), blockers visible, and that all referenced canonical paths resolve. Review result to be recorded in issue #80 (reviewer, date, scope, result) before dependent work proceeds. This item itself is not a substitute for that review.

## Consumer receipt

**Consumer receipt pending.** No consumer is designated for these first-slice packages in the current issue thread; downstream consumers (WP-DO, WP-RE, WP-IDX, WP-AU, release gate) are specified but have not issued receipts. Per #62's recorded status, producer/consumer agreement on ports/revisions/gate evidence was owner-accepted with consumer receipt pending downstream. Receipt ID/digest to be recorded at handoff; until recorded, each gate is `unverified` for receipt and dependent work requiring it is blocked.

## Deterministic checks run

No dedicated validation script exists for this work-package specification artifact type (there is no schema/validator for `docs/architecture/*` work-package docs). The following deterministic checks were run against the repository:

1. `git diff --check` on the new document: **pass** (no whitespace/error markers introduced).
2. Reference-resolution check: every canonical path referenced in this document resolves where it should. 26 references resolve: 16 canonical paths exist; 7 are legitimate future output artifacts that do not exist yet (`discovery-ledger.md`, `fact-dossier.md`, `edition-gate-record.md`, `edition-draft.md`, `index.md`, `internal-audit.md`, `research-audit.md`); plus 1 glob and 2 bare filenames (not paths — 23 path-like references in total). No future artifact is claimed to exist yet. **pass**.
3. Commit-message conformity (gitmoji + Conventional Commits per commitlint): to be validated on commit via `pnpm run lint:commits:last` / commitlint hook.

Not run (no applicable tool / artifact not implemented): `strictdoc export .` (ledger/dossier/audit are Markdown registers, not StrictDoc sources; the StrictDoc baseline `ai-daily-intelligence-requirements.md` is unchanged by this doc), `archi validate` / `validate_strategic_model.py` (this document does not change the ArchiMate model or strategy docs), `render_views_en.py --check` (no views generated). These remain applicable when the packages are implemented.

## Learning disposition

**Skipped — no durable lesson.** This is a project-specific documentation/architecture artifact (bounded work packages + phase contracts for issue #80). It does not create, patch, or delete any Hermes skill, and introduces no new reusable procedure with an actual diff/check result. There is no runtime execution to derive a lesson from, and claiming `/learn` or `/refine` without evidence would violate the no-invention/no-self-approval rules. No skill management mechanism ran. Reason recorded: project-specific record only; no verified reusable procedure exists in this pass.

---

## Acceptance criteria status (issue #80)

| # | Acceptance criterion | Status |
|---|---|---|
| 1 | Each package has inputs, outputs, dependencies, scope and verification; blocked requirements remain visible | pass — WP-SD/WP-DO/WP-RE/WP-IDX/WP-AU each specify inputs, outputs, dependencies, scope, verification; ADIQ-NFR-003 and ADIQ-FUNC-011 blockers/deferrals visible |
| 2 | Record producer, consumer, matching work-product ports, exact revision, readiness/completion criteria, verification evidence, blockers | pass — ports with port_id/path/required/digest, DoR/DoD, verification, blockers recorded; exact revision (revision_contract) recorded (commit 3a642efd9cbc0aadb5443578bcfc6ed8a64d468d / blob sha256 ed5eca2ef2debe0b0c01918b20db253da777ef3e69d83cbd10cb7bdb14554ea7); this commit supersedes it; artifact digests TBR honestly |
| 3 | Separate review confirms scope and evidence; record its result and consumer receipt or reason pending | unverified — separate review required (not self-performed); consumer receipt pending (reason recorded: no consumer designated; #62 downstream receipt pending) |
