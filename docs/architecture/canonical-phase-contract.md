# Canonical phase contracts and matching work-product ports

## Issue and status
- Issue: #69 "2.2 Define canonical phase contracts and matching work-product ports" — parent head #60, programme #58; dependencies #68 (CLOSED) and #112 (CLOSED, static research evidence) both satisfied.
- Status: owner decision recorded 2026-12-22 — not adopted now; existing validation remains canonical; future thin adapter pilot only with separate authorization. #69 remains OPEN until PR #114 is merged and closure is recorded; this document is evidence, not a closure record.
- Decision source: issue #69 comment `7962348619` by `sjefsharp` on 2026-12-22.
- Source evidence: issue #112 research artifact at `/home/sjefsharp/.hermes/cache/scratch/apmx-research-112.md` (sha256 `ee10221c6d42c1742812ea09b0f04c11bc6701423e8223ca47caaf512e8bbc0a`, 537 lines / 94,782 bytes per issue context; read-only, outside the repository, uncommitted). APMX pins from #112: source `33f1a5e92e40ecae81aafcd697bbd7127731f811` ≡ v0.8.0 release `fae2067a0dc6ff07beda714015ff9e648f41ce63` for `src/` and `tests/`; docs pin `3b52dff220ee61fe391d81407ce0fc1511ab6d3b`; APMX v0.8.0.
- Repository baseline: `main` = `932cf7460d367e94849f460f50b94df8ddc14c50`, working tree clean at branch point. Changes live only on branch `chore/canonical-phase-contracts-69`, PR #114 open; decision recorded; merge pending.
- Dependency scope: static research dependency #112 is satisfied; adapter decision recorded 2026-12-22 (not adopted now; future pilot optional). #69 finalizes only the canonical format decision; existing contracts remain canonical.
- Owner boundary: APMX is NOT adopted and NOT authorized for installation, runtime PoC, new dependency, or repo changes on main. A future thin adapter pilot requires separate authorization. The decision is recorded in the owner decision record (`docs/architecture/owner-decision-record-apmx-adapter.md`).

## 1. Purpose
Define one canonical, technology-independent phase-contract format with matching work-product ports, reusable across phases and publications. The record covers required/optional ports, stable contract and port IDs, producer and consumer, exact contract and artifact revisions/digests, readiness (DoR) and completion (DoD), verification rules and results, independent review, human approval where required, consumer receipt, provenance, and authorized waiver/deferral with expiry and rationale. Reusable contract concepts are separated from project-specific extensions. APMX fields are mapped only where supported by #112 evidence; loss and extensions are documented without introducing a second normative metamodel.

## 2. Gate result values
Every handoff carries exactly one gate result: `pass`, `fail`, `unverified`, or `not assessable`. Do not infer `pass` from the absence of an error.

- `pass` requires the approved gate: all required ports present and current, required evidence complete, independent review where required, human approval where required, consumer receipt at handoff, no unresolved blocker, no unauthorized waiver. Only the approved gate permits dependent execution.
- `fail`: a required port, evidence, review, approval, receipt, or revision is missing, stale, unauthorized, or rejected.
- `unverified`: evidence could not be confirmed (e.g. no live check, no runtime result, authorization pending).
- `not assessable`: the property exists but no evidence applies yet (e.g. proposed model additions not applied).

Parse/plan/COMPLETE/command exit 0 is not PASS. APMX exit codes 20 (REJECTED), 21 (UNPROVEN), 22 (HALTED), 23 (receipt-export failure after COMPLETE) must not silently permit dependent work; missing receipt or definition mismatch is blocked/unverified, never PASS (#112 §4.2, §14.4).

**Blocker scope.** A blocker blocks this handoff only when it affects a required port, required evidence, required review/approval, the consumer receipt, or the exact revision for this handoff. A downstream scope item that is blocked for a different consumer or a later stage is a recorded blocker/deferral, not a blocker for this handoff; dependent work that requires that item is separately blocked. This prevents an unrelated blocked item from making an otherwise complete handoff fail, and prevents a downstream blocked item from being used to proceed.

**Check results versus gate.** Each `verification_results` entry is a check outcome. The handoff gate is the aggregate: `pass` only when every required port/check/review/approval/receipt is satisfied and no blocker affects this handoff; `fail` when a required item is missing, stale, unauthorized or rejected; `unverified` when a required item cannot be confirmed; `not assessable` only when the property is not yet applicable. Optional checks or deferred items do not block if the contract declares them optional and no unauthorized waiver/deferral applies. Missing verification for a required check is `unverified`/`fail`, not PASS. The gate aggregate is defined once in §2; per-check results use the same vocabulary.

## 3. Canonical contract record (single authoritative record)
The record is flat and technology-independent. It references ArchiMate element/relationship IDs, StrictDoc UIDs, and APMX fields; it does not duplicate them and it is not a second contract metamodel. One normative owner per property (#112 §5.1).

### 3.1 Identity
| Field | Required/optional | Owner | Revision/digest | Notes |
|---|---|---|---|---|
| `contract_id` | Required | Contract record authority | Record revision | Stable for the contract's life. Links the issue graph and artifact DAG but never substitutes for an issue number (#112 §6.3). |
| `contract_type` | Required | Contract record authority | — | Phase handoff type, e.g. strategy→requirements, requirements→architecture, architecture→ADR, build→review, review→release. |
| `version` | Required | Contract record authority | Semantic | Bump on any port, scope, approval, or DoR/DoD change. |
| `status` | Required | Contract record authority | — | `proposed` / `approved` / `blocked` / `superseded`. Status is explicit; never inferred. |

### 3.2 Parties
| Field | Required/optional | Owner | Notes |
|---|---|---|---|
| `producer` | Required | Contract owner | Exact producer identity; the party that owns outputs and verification. |
| `consumer` | Required | Contract owner | Exact consumer identity; the party that accepts the handoff and issues the receipt. |

### 3.3 Ports — needs / produces (work-product ports)
| Field | Required/optional | Owner | Revision/digest | Rules |
|---|---|---|---|---|
| `ports.needs` | Required (default none) | Contract owner | Exact relative paths + source digest | Every need must exist as a regular input or be produced by an admitted predecessor. No globs, no duplicates or case collisions, no `.git`/`.apm`/package directories (#112 §4.1). |
| `ports.produces` | Required | Contract owner | Exact relative paths + output digest | Required. Every produce unique and non-overlapping with other produces; no overlap with inputs/contracts except the revision-qualified contract-artifact exception below; size and file limits per tooling (APMX: each output ≤ 4 MiB, total ≤ 16 MiB, ≤ 16 files). |

Ports are matched between consumer needs and producer produces by exact path and digest, not by name or mtime (#112 §6.1 exact-byte lineage).

The `ports` object itself is mandatory; `needs` may be empty (default none); each listed need carries `required: true|false`; optional needs are not required for `pass`, but their absence must be declared and cannot be treated as required. `produces` must contain at least one required produce; optional produces may be deferred only with an authorized waiver/deferral and never waive required ports, checks, approval or receipt. A handoff cannot have only optional produces.

Per-port fields and stable identity: every `ports.needs` and `ports.produces` entry is a port object with:

| Field | Required/optional | Rules |
|---|---|---|
| `port_id` | Required | Stable string unique within the contract; never inferred from path, name or mtime; used for consumer matching and later revocation/change tracking. |
| `port_ref` | Optional, default `null` | Cross-contract reference `<contract_id>#<port_id>` or explicit mapping; never inferred from equal `port_id` alone. |
| `path` | Required | Repository-relative regular-file path; no globs, duplicates or case collisions. Present needs must resolve at admission; planned produces need not exist until completion. |
| `required` | Required | `true` or `false` for every port; optional needs may be absent only when declared; optional produces need waiver/deferral. |
| `absent` | Optional, default `false` | `true` only for an explicitly absent optional need; requires `absent_reason`; no digest. A required need with `absent: true` is invalid/blocked. |
| `absent_reason` | Required when `absent: true` | Free-text reason; absence is declared, never silent. |
| `source_digest` / `output_digest` | Conditional | `source_digest` required for present needs at admission; optional absent needs omit it and use `absent`/`absent_reason`. `output_digest` required for produces at completion; planned outputs may omit it before completion; a missing required output digest at completion is `unverified`/`fail`, never PASS. Baseline/stale rules in §3.4 apply; path replacement changes identity. |

Matching is by `port_id` when both sides carry it; a record without a `port_id` is invalid/blocked, not silently matched by path. `port_id` is contract-local; for cross-contract links use `port_ref` (or an explicit mapping table), and equal `port_id` alone does not establish identity. A cross-contract match must verify the referenced port's path and digest. A missing required port is `blocked`/`unverified`; an optional absent port must be declared and cannot be treated as required.

Admission vs completion: admission checks present needs, optional-absent declarations, and port IDs; it does not require future outputs to exist or produce digests. Completion checks required produces, output digests, and declarations. A new output may be planned at admission; its digest is required when the handoff reaches completion. A missing required output at completion is `unverified`/`fail`, not PASS.

Exception for contract artifacts: an approved handoff may list a contract artifact as both input and output only when it records the prior and new revisions and the consumer receipt checks both; otherwise overlap with inputs/contracts is prohibited. This exception is limited to contract artifacts, not arbitrary outputs.

### 3.4 Revision identity
| Field | Required/optional | Notes |
|---|---|---|
| `revision_contract` | Required | sha256 of the canonical contract record bytes; exact-byte identity at admission and handoff. |
| `revision_artifact` | Required | sha256 of produced artifact bytes; baseline inventory = sorted `(path, sha256, size, mode)` digest; artifact inventory = sorted per-file sha256/size (#112 §6.1). |
| `revision_baseline` | Required where a baseline exists | Project/baseline digest; stale baseline → blocked/unverified, never pass. |

Path timestamp drift does not change identity; path replacement does (#112 §6.1). Stale or changed source after baseline is `plan_changed`/`record_changed`/`artifact_changed` and refuses admission (#112 §4.2).

Non-self-referential contract digest: `revision_contract` is the sha256 of the canonical JSON record with the `revision_contract` field excluded, keys sorted, fixed separators, UTF-8, and no trailing whitespace. The digest is computed over the normalized record without that field; the field is a pointer to record identity, not part of the hashed bytes. If an external envelope is used, it contains the digest and the hash of the record with the envelope field excluded.

### 3.5 Readiness (DoR) and completion (DoD)
| Field | Required/optional | Notes |
|---|---|---|
| `DoR` | Required | Readiness checklist: all required inputs present, statuses and approvals current, no missing/unauthorized inputs. Missing or unauthorized → blocked. |
| `DoD` | Required | Completion criteria: all required checks PASS, evidence complete, independent review where required. Breakdown of a check → UNPROVEN/FAIL, not PASS. |

DoR/DoD are contract-record fields, not re-stated in ArchiMate; model IDs are linked to contract records (#69 architecture correction; #112 §5.3).

### 3.6 Verification rules and results
| Field | Required/optional | Notes |
|---|---|---|
| `verification` | Required | Rule names with input/output/expected/result/negative; exit code, time, output, evidence; check commands and definition digest. |
| `verification_results` | Required at completion | One gate result per check: `pass`/`fail`/`unverified`/`not assessable`. |

Negative paths must fail explicitly (e.g. remove a required source trace → audit fails or is unverified; existing HANDOFF-STRAT-REQ-001 negative path).

Check results are per-check; the handoff gate is the aggregate defined in §2. A required check that is `unverified` or `fail` blocks `pass`; optional checks may be deferred with a reason and do not block if the contract declares them optional. Missing verification for a required check is `unverified`/`fail`, not PASS.

### 3.7 Independent review
| Field | Required/optional | Notes |
|---|---|---|
| `independent_review` | Required where the contract says so | Separate reviewer, not self-approval; review record with date, scope, result. Same-model self-review is not independent validation (charter §Agent customizations). |

### 3.8 Human approval
| Field | Required/optional | Notes |
|---|---|---|
| `human_approval` | Required where scope/security/irreversible | Approval ID, date, approver, scope, rationale. Unauthorized or missing → blocked/fail; no silent approval. |

### 3.9 Consumer receipt (required at handoff)
| Field | Required/optional | Notes |
|---|---|---|
| `consumer_receipt` | Required at handoff | Producer ID, consumer ID, ports (needs/produces), exact revisions/digests, readiness/completion statement, evidence IDs, verification results, independent review, human approval where required, blockers, waiver/deferral, receipt ID/digest, consumer acknowledgment. |
| Receipt integrity | — | Missing/23/definition-mismatch/incomplete-evidence → blocked/unverified, never PASS (#112 §4.2, §14.4). Local receipts are unsigned and content-bound only; authentication requires `require_signed` + allowed signer + online audit (#112 §7.1). |
| Receipt content scope | Required | This definition is the required receipt content; until a receipt with this content exists, any handoff gate is unverified for receipt and dependent work requiring it is blocked |

### 3.10 Waiver and deferral
| Field | Required/optional | Notes |
|---|---|---|
| `waiver_deferral` | Conditional | Waiver ID, expiry, rationale, authority; owner only. Only optional outputs/implementation details may be waived. Required ports, checks, approval, security, and receipt presence are never waivable. Expired or unauthorized waivers → fail/blocked (#112 §5.5). |
| `deferred` | Conditional | Recorded with reason and next action; deferral is not PASS (e.g. ADIQ-FUNC-011 spoken edition deferred; ADIQ-NFR-003 proposed/blocked). |

### 3.11 Blockers
| Field | Required/optional | Notes |
|---|---|---|
| `blockers` | Required if any | Blocker ID, exact missing decision or evidence, next action. A handoff is ready only when required ports/evidence/approvals are present and no unauthorized waiver or blocker remains. |

## 4. APMX comparison (evidence from #112, static only)
APMX v0.8.0 is compared as evidence; it is not adopted, installed, or executed here (#112 §0, §1). Mapping is supported only by static source/docs evidence at the pinned revision.

| Canonical field | APMX v0.8.0 equivalent | Evidence | Required/optional in canonical record |
|---|---|---|---|
| `ports.needs` | `needs` | `frontend.py:153`; scalar/list ≤16 fixed relative paths; duplicates/case collisions rejected | Required (default none) |
| `ports.produces` | `produces` | `frontend.py:167`; required; 1–16 paths; no overlaps/nested paths | Required |
| `verification` | `verify` | `frontend.py:189`; 1–8 checks; `sh -c`, max 180 s; exit 0 pass, 1 reject, otherwise UNPROVEN 21 | Required |
| imports capability | `imports` | `frontend.py:205`; ≤256 installed APM names; hooks/MCP/LSP/agent/model rejected | Optional |
| repair budget | `budget` | `frontend.py:124`; `max_attempts` 1–16, `max_seconds` >0 ≤86400; no cost cap | Optional |
| — | `run` | Refused: UNPROVEN 21 `unsupported_control` | Not expressible; refusal documented |
| — | `sandbox` | Refused: UNPROVEN 21 `unsupported_control` | Not expressible; refusal documented |
| any other key | — | Rejected: HALTED 22 `Unknown contract field: <key>` | Closed allowlist; extensions documented as loss |
| revision identity | source/definition/line/artifact digests | `models.py` `FileEntry`/`Artifact`/`ArtifactSet`; `workspace.py`; receipt-format.mdx | Mapped exactly where used |
| exit codes | 0/20/21/22/23 | `records.py:53-63`, `models.py:10-16`; dependent-work rule per code | Governs `pass`/`fail`/`unverified` |

**Loss and extensions (documented, not a second metamodel):** issue graph (parent/blockedBy/consumes), approval authority, consumer receipt, waiver/deferral with expiry, DoR/DoD semantics, gate values `pass`/`fail`/`unverified`/`not assessable`, Hermes orchestration, and CI signer policy are not APMX v0.8.0 fields. Forcing them into APMX would lose semantics or require refused keys (`run`, `sandbox`, unknown keys). Conclusion (#112 FG-01, §10): APMX can express a subset of the canonical contract; it cannot be the contract metamodel. Existing contracts remain canonical; APMX, if later piloted, is an optional static plan/check/replay/audit evidence runner behind the canonical record.

## 5. Reconciliation of existing handoffs
Existing handoffs are reconciled to the canonical record without invalidating IDs, without duplicating StrictDoc requirements or ArchiMate semantics, and without new ArchiMate element types or invented relations (#109: no new model element type; current model 42 elements / 45 relationships; motivation 18 elements / 9 relationships).

B-68-1 remains an architecture blocker: #109's architecture decision is not recorded/approved. This document may be drafted as a proposal; finalizing or consuming new phase-contract semantics requires #109 approval. The APMX adapter decision does not resolve B-68-1 and is not an architecture approval.

| Existing handoff | ID | Ports preserved | Canonical mapping | Action |
|---|---|---|---|---|
| Strategic model → StrictDoc baseline | `HANDOFF-STRAT-REQ-001` | needs: `docs/strategy/*`, model motivation slice; produces: `ai-daily-intelligence-requirements.md`, `traceability.md` | §3 identity/ports/verification; owner `sjefsharp`, approved 2026-12-21 | Carry as-is; ADIQ-NFR-003 carried as blocker (proposed/blocked); ADIQ-FUNC-011 as deferred |
| Business/Application model → architecture decision-making | `docs/architecture/business-application-handoff-contract.md` | model, canonical docs, views, traceability matrix as outputs | producer/consumer/readiness/completion map to §3 | Reconcile field names; IDs unchanged |
| Decision record contract | `docs/architecture/business-application-decision-handoff.md` | `decision_id`, `date`, `status`, `owner`, `approver`, `scope` | `human_approval` + `independent_review` mapping | Keep decision record format; add consumer receipt requirement |
| Business/Application → ADR contract | `docs/architecture/business-application-to-adr-contract.md` | scope statuses (`first-slice`, `deferred`, `optional/future`, `operational/CI`, `out-of-scope`) + boundary section | `verification` rules + `blockers` + `deferred` | Keep; scope statuses remain a separate field/extension, not contract status vocabulary; contract status remains `proposed`/`approved`/`blocked`/`superseded` |

Rules observed: no IDs invalidated; no StrictDoc UID duplicated; no ArchiMate relationship added (proposed Work Package/Deliverable/Contract additions remain proposed only, #112 §5.4, not applied); generated views are derived artifacts, not sources of truth; links from model IDs to contract records only (#69 architecture correction).

## 6. Demonstration

### 6.1 Compatible representative handoff — `HANDOFF-STRAT-REQ-001` as a canonical record
This is the existing approved handoff from the ArchiMate motivation/strategy model to the StrictDoc requirements baseline, restated as one canonical record. No IDs or approvals are changed. This is a schematic structure example, not a complete handoff record; exact paths, digests, receipts and revision values must be supplied before admission, and dependent work is not permitted from this example alone.

Needs inventory (no globs): `docs/strategy/mission.md`; `docs/strategy/vision.md`; `docs/strategy/goals/readable-and-spoken-independence.md`; `docs/strategy/goals/make-ai-developments-understandable.md`; `docs/strategy/goals/publish-one-edition-per-scheduled-day.md`; `docs/strategy/drivers/reader-needs-accessibility-and-standalone-clarity.md`; `docs/strategy/drivers/publication-timing-governs-news-eligibility.md`; `docs/strategy/drivers/evidence-and-traceability-required.md`; `docs/strategy/principles/vendor-neutral-news-judgment.md`; `docs/strategy/principles/evidence-before-claims.md`; `docs/strategy/principles/accessible-and-honest-statuses.md`; `docs/strategy/requirements/three-products-only.md`; `docs/strategy/requirements/novelty-gate-before-publication.md`; `docs/strategy/requirements/fixed-edition-time-and-eligibility-window.md`; `docs/strategy/constraints/no-scheduled-task-or-system-changes.md`; `docs/strategy/constraints/no-fabrication-or-unverified-pass.md`; `docs/strategy/outcomes/readers-understand-and-use-ai.md`; `docs/strategy/outcomes/engineers-can-inspect-evidence.md`; `docs/strategy/assessments/source-coverage-and-discovery-ledger-gap.md`; `docs/strategy/assessments/operational-contract-draft-status.md`; `docs/strategy/relationships/principle-vendor-neutral-judgment-influences-goal-understandable.md`; `docs/strategy/relationships/principle-evidence-before-claims-influences-requirement-novelty-gate.md`; `docs/strategy/relationships/principle-accessible-honest-statuses-bounds-constraint-no-system-changes.md`; `docs/strategy/relationships/principle-accessible-honest-statuses-bounds-constraint-no-fabrication.md`; `docs/strategy/relationships/goal-publish-one-edition-shapes-requirement-three-products.md`; `docs/strategy/relationships/driver-reader-needs-accessibility-influences-goal-readable-spoken.md`; `docs/strategy/relationships/driver-publication-timing-influences-goal-publish-one-edition.md`; `docs/strategy/relationships/driver-publication-timing-determines-requirement-fixed-edition-time.md`; `docs/strategy/relationships/driver-evidence-and-traceability-influences-goal-understandable.md`; plus `model/architecture.archimate` motivation slice.

| Field | Value |
|---|---|
| `contract_id` | `HANDOFF-STRAT-REQ-001` |
| `contract_type` | strategy→requirements phase handoff |
| `version` / `status` | `1` / `proposed` (baseline owner-approved 2026-12-21; canonical consumer receipt pending — the baseline approval is not the handoff receipt gate) |
| `producer` | ArchiMate motivation/strategy model (`model/architecture.archimate`) + canonical `docs/strategy` documents; 18 motivation elements (3 Goals, 3 Drivers, 2 Assessments, 3 Principles, 2 Outcomes, 3 Requirements, 2 Constraints), 9 relationships, approved Mission/Vision |
| `consumer` | StrictDoc requirements baseline `docs/requirements/strictdoc/ai-daily-intelligence-requirements.md` + `docs/requirements/strictdoc/traceability.md` |
| `ports.needs` | explicit needs inventory in §6.1 (no globs); `model/architecture.archimate` motivation slice — each by path + source digest |
| `ports.produces` | `docs/requirements/strictdoc/ai-daily-intelligence-requirements.md`; `docs/requirements/strictdoc/traceability.md` — each unique, non-overlapping, by path + output digest |
| `revision_contract` / `revision_artifact` | sha256 of record; sha256 of produced StrictDoc sources (schematic; exact values to be supplied at handoff; exact-byte, not mtime) |
| `DoR` | all source IDs/documents resolve; approved elements not relabeled/reworded; operational contract draft not treated as approved intent; all baseline requirements approved as written except `ADIQ-NFR-003`, which is a downstream blocked scope item, not a required input to this handoff |
| `DoD` | every UID has Type, source trace, rationale, acceptance criteria, verification method, status, scope note; no duplicate UIDs; no orphan/ambiguous statements; `strictdoc export .` exits 0; model audit passes |
| `verification` | `strictdoc export .` exit 0; source-trace audit; model audit; negative path: remove a required source trace/acceptance criterion → audit fails or unverified |
| `independent_review` | separate review of baseline at approval (2026-12-21) |
| `human_approval` | owner `sjefsharp`, 2026-12-21, scope StrictDoc baseline as written except `ADIQ-NFR-003` |
| `consumer_receipt` | pending: the existing decision record records owner approval, not a consumer receipt; receipt ID/digest to be recorded at handoff. Until recorded, the gate is `unverified` for receipt |
| `waiver_deferral` | `ADIQ-NFR-003` blocked (not waived); `ADIQ-FUNC-011` deferred (spoken edition, decisions.md DQ-007) — not design/verification input, not PASS |
| `blockers` | `ADIQ-NFR-003`: downstream blocked scope item, not a handoff blocker; dependent work requiring it is blocked. No blocker affects this handoff's required ports, evidence, approval or receipt |
| Gate result | `unverified` (single gate result: missing consumer receipt). Required ports, evidence, approval and baseline checks are pass-compatible, but are not the gate result. Dependent work requiring the receipt is not permitted until it is recorded. Once recorded, re-evaluate; `ADIQ-NFR-003` remains downstream blocked and does not block this handoff |
| Review note | No `pass` is implied while the consumer receipt is pending; dependent work requiring this handoff is blocked until receipt evidence exists |

### 6.2 Rejection case — `PC-REJ-001` (quiet-day catch-up relying on a blocked item)
A proposed handoff that would quietly deliver a catch-up/quiet-day edition by treating `ADIQ-NFR-003` (proposed/blocked) as approved.

| Field | Value | Defect |
|---|---|---|
| `contract_id` | `PC-REJ-001` | — |
| `contract_type` / `status` | implementation handoff / `proposed` (unapproved) | no approval |
| `producer` / `consumer` | declared; no approval record | missing human approval |
| `ports.needs` | none declared | blocked/missing inputs not declared |
| `ports.produces` | `quiet-day-edition.md` | not an approved output; no consumer; no output digest |
| `revision_*` | none recorded; source changed after baseline | stale revision; `plan_changed`/`record_changed` refusal |
| `DoR` / `DoD` | relies on `ADIQ-NFR-003` as if approved; catch-up counted as scheduled edition | blocked item treated as ready; violates decisions.md DQ-002/DQ-005 |
| `verification` | none | no check results; broken check = UNPROVEN/FAIL |
| `independent_review` | none | self-assertion only; not independent |
| `human_approval` | none | unauthorized/missing → blocked/fail |
| `consumer_receipt` | none | missing receipt → blocked/unverified, never PASS |
| `waiver_deferral` | `ADIQ-NFR-003` used without charter exception | unauthorized waiver → fail/blocked |
| Gate result | `fail` (missing approval, stale revision, blocked-item-ready; missing receipt/independent review are unverified check outcomes; dependent execution not permitted) |

**APMX parallel rejections (#112 §4.1, §4.2):** a contract with an unknown key → `HALTED 22` `Unknown contract field: <key>`; `run` or `sandbox` → `UNPROVEN 21` `unsupported_control`; missing required `produces` → `HALTED 22`. None of these is PASS, and none permits dependent work (#112 §14.4: exit 0 is not final PASS; 21/22/23 → blocked/unverified).

## 7. Owner decision record — APMX adapter vs continued existing validation
Full decision record: `docs/architecture/owner-decision-record-apmx-adapter.md` (standalone; owner decision recorded 2026-12-22). Summary:

- **Recorded position (#112 §1, not an adoption decision):** keep existing canonical phase contracts, ArchiMate model, StrictDoc baseline, validators, and CI as the default. Treat APMX v0.8.0 as a promising but incomplete contract/evidence runner prototype. If a pilot is later authorized: thin, replaceable adapter/profile behind the canonical record; optional static plan/check/replay/audit evidence only; existing contract validator remains the semantic gate; pin APMX `33f1a5e` / v0.8.0 `fae2067`; isolated read-only disposable fixture outside the repository; no model calls, no paid usage, no upstream contact, no repository mutation; existing CI trust anchor and independent reviewer retained; APMX `COMPLETE/0`, `VALID/0`, or check exit 0 is not final handoff PASS.
- **Exact blocker:** APMX adoption is not approved; no installation, runtime PoC, new dependency, or repo changes on main; a future pilot requires separate authorization. This does not resolve B-68-1: finalizing/consuming new phase-contract semantics still requires #109 approval. #69 may close after PR #114 merge/verification; no runtime PASS or adoption is claimed.
- **Unresolved gaps recorded:** no native Hermes adapter (registry: Copilot/OpenCode/replay; Codex refused); no isolation or spend certification (`isolation: unavailable`, `spend_cap: unavailable`); harness/model recorded, not enforced; upstream #30 (package identity in receipts) and #39 (harness/model policy) open; #60 (APM 1.0.0 backend) open; repo CI has no attestation job and no `factories.signers`; unsigned local receipts are content-bound, not authenticated; B-68-1 remains separate and pending #109.

## 8. Checks performed (static, read-only)
- Read #69, #68 (closed), #112 body and research artifact; existing handoffs `HANDOFF-STRAT-REQ-001`, business-application-handoff-contract, business-application-decision-handoff, business-application-to-adr-contract; delivery charter; AGENTS.md; gitmoji/Conventional Commits hygiene (`scripts/validate_hygiene.py`, `commitlint.config.mjs`, CI).
- Branch `chore/canonical-phase-contracts-69` created from `main` 932cf74; `main` unmodified; branch pushed to PR #114; no merge or #69 closure yet.
- No install, no runtime PoC, no APMX execution, no new dependency, no repo changes on main. All runtime/APMX results in #112 remain `planned/not run` or `unverified`; none are reported as PASS.

## 9. Separate review
Per the delivery charter, the same model reviewing its own draft is not independent validation. Codex initially reviewed `f0d9190` through `3da6df7` and returned PASS against all eight review conditions. Subsequent review-thread fixes (`f8ac661`, `9dd4cbd`, `729e44e`, `ca6aae5`) were reviewed fresh; Codex reviewed `ca6aae5` and reported no major issues. All review threads are resolved. The #69 consumer receipt remains pending owner sign-off and coordinator verification; results recorded here.

## 10. Learning disposition
No `/learn` or `/refine` was invoked; no skill file was created, patched, or deleted; no skill diff or regression was produced; no skill management mechanism ran. Reason: this is a project-specific record. No new verified reusable procedure with actual diff/check results exists in this static pass — there was no runtime execution to derive a lesson from, and claiming a slash command or inventing a lesson would violate the no-invention/no-self-approval rules (#69 execution prompt; AGENTS.md). A candidate `/refine` to `software-factory-meta` for the "COMPLETE/0 vs plan/0 vs final PASS" and "artifact DAG vs issue DAG" distinctions (#112 §6.3) is noted for coordinator decision but is not applied without a verified runtime procedure, diff, regression, and separate review.
