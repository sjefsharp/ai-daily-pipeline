# Delivery and release handoffs

Status: proposed for review. This document defines interfaces only. It does not approve a release, schedule change, credential change, production change, or external publication. Owner: `sjefsharp`.

## Purpose

Define the delivery and release handoff interfaces for the first-slice pipeline stages: specification, implementation, review, release, and operate. It makes the boundary between internal deterministic work and external publication explicit, including commit versus push versus PR ports and public/internal separation.

The edition is the product. A website, audio feed, or other channel is a delivery surface, not the product. A different publication or product is a new project, not another edition.

## Scope

In scope:
- Stages 2–8 of `docs/delivery-charter.md`: specification, architecture and design, work breakdown, implementation, verification and validation, release, operate.
- Producer/consumer ports for each interface.
- Commit/push/PR port semantics.
- Public/content versus internal/audit separation.
- Readiness and completion criteria per interface.
- Deterministic checks, separate review, gate results, blockers, waivers/deferrals, and change control.

Out of scope:
- Technology, vendor, runtime, hosting account, or delivery-platform selection.
- Approving a schedule, release, credential, production, or external-publication change.
- A native mobile app or full operational contract.
- The spoken narrative (deferred).

## Architecture correction

This handoff reuses the canonical phase-contract record from issue #69: `docs/architecture/canonical-phase-contract.md` (DoR/DoD, stable IDs, inputs/outputs, exact revisions, evidence, approval, blockers, gate results `pass`/`fail`/`unverified`/`not assessable`). It does not introduce a second contract metamodel or new ArchiMate element type. If it would change contract semantics, it waits for owner-approved ADR #109 before changing semantics; otherwise it is a draft boundary artifact only.

## Stages and interfaces

| Stage | Producer | Consumer | Primary output |
|---|---|---|---|
| Specification | requirements editor / architect / designer | implementer | brief, requirements, architecture note, design note, work packages |
| Implementation | implementer | reviewer | isolated workspace build, edition artifacts, build report, test results |
| Review | reviewer | release operator | separate review note, gate results record, verdict |
| Release | release operator | operations / CI owner | deployment record, live check result, rollback record |
| Operate | operations / CI owner | next run / issue tracker | operations note, next actions, lessons |

Each interface carries work-product ports below. A port is required unless marked optional; optional ports may be deferred only with an authorized waiver/deferral and never waive required checks, approval, or receipt.

### Commit, push, and PR ports

- `commit`: local provenance and change identity. It is not publication, not a release, and not an approval gate.
- `push`: sharing a branch/ref to the repository remote. It is not merge to `main`, not publication, and not a live check.
- `pull request`: review and gated merge to `main`. It is the place where hygiene, render, diff, commit conventions, CodeQL, SonarCloud, and separate review run before merge. A green check is not PASS by itself; absence of an error is not PASS.

Only an authorized release may deploy validated artifacts to a live target. CI may build, preview, and verify; it must not publish autonomously.

### Public/internal separation

- Public/content: the readable edition and index intended for publication. External publication requires an authorized release step and live verification.
- Internal/audit: the internal technical audit, run records, evidence, and review notes. These may remain in the repository and CI; they are not publication.

## Ports and criteria per interface

### Specification → Implementation

| Port | Required/optional | Rules |
|---|---|---|
| editorial brief | Required | Source of truth for scope; audience, purpose, channel, constraints, success criteria, risks, non-goals. |
| requirements | Required | Testable requirements and definition of done from `docs/requirements/strictdoc/`. |
| architecture note | Required | Delivery target, data/content model, build path, trade-offs. |
| design note | Required | Information architecture and user experience. |
| work packages | Required | Inputs, outputs, dependencies, checks; each scoped and estimable. |

Readiness: all source paths and UIDs resolve; deferred/blocked requirements explicit with reason; no requirement claims approval without owner approval.
Completion: implementer acknowledges receipt of all required ports and exact revisions; no orphan work packages.

### Implementation → Review

| Port | Required/optional | Rules |
|---|---|---|
| build report | Required | Isolated workspace build outcome, exact revision, artifacts. |
| test results | Required | Deterministic check outputs; exit codes explicit. |
| edition artifacts | Required | Readable edition and index; no unverified claims. |
| internal technical audit | Required | First-slice internal technical audit for the edition; separate from public content; contains traceable sources, limitations, uncertainty, and unresolved items per `ADIQ-FUNC-007`. |

Readiness: required ports present; required checks ran; results are explicit (`pass`/`fail`/`unverified`/`not assessable`).
Completion: separate review record exists; gate verdict recorded; no missing required port.

### Review → Release

| Port | Required/optional | Rules |
|---|---|---|
| separate review note | Required | Independent review result and scope; same-model self-review is not independent validation. |
| gate results record | Required | One gate result per gate: `pass`/`fail`/`unverified`/`not assessable`. |
| verdict | Required | Release go/no-go with rationale; a critical known defect or unverifiable live URL blocks release. |
| consumer receipt status | Required | Consumer ID and status: actual consumer receipt if acknowledged, or an explicit pending reason if the consumer has not yet consumed the handoff. Pending reason is status information only; it is not release approval and not a substitute for the receipt at completion. |

Readiness: review result pass; no unresolved finding; required approvals recorded.
Completion: review verdict and consumer receipt status are recorded; deployment record and live check are Release → Operate evidence, not prerequisites for completing Review → Release.

### Release → Operate

| Port | Required/optional | Rules |
|---|---|---|
| deployment record | Required | Actor, authorization reference, before/after revision, live URL check. |
| live check result | Required | HTTP status, content or hash, timestamp, checker, revision. |
| rollback record | Required if rollback used | Before/after revision, authorization, post-rollback live check. |
| operations note | Required | Issues observed, next actions, lessons fed back. |

Readiness: release was authorized; preview verified; live target available.
Completion: live check confirms published result; rollback path tested; issue record updated.

## Readiness and completion

A handoff is ready when:
- every required port exists and resolves by path and digest;
- required checks ran and results are explicit;
- independent review where required is complete;
- human approval where required is recorded;
- no unresolved blocker affects this handoff.

A handoff is complete when:
- required outputs are produced and digest-verified;
- the consumer receipt is recorded; a pending reason is status information only for an open handoff awaiting the consumer, not a substitute for receipt at completion;
- dependent work requiring this handoff is blocked until the consumer receipt exists.

A missing required output or check at completion is `unverified`/`fail`, not PASS. An optional absent port must be declared and cannot be treated as required.

## Verification

Run through `terminal`:
- `python3 scripts/validate_hygiene.py`
- `python3 scripts/render_views_en.py --model model/architecture.archimate --out views --check`
- `git diff --check`
- `pnpm run lint:commits:last` after commit
- `git status --short` and `git diff --stat` — only intended files, no schedule/credential/production change

Separate review:
- a read-only review by a separate reviewer or agent against the delivery charter, release-and-scheduling authority, ADR contract, requirements baseline, and this document;
- result recorded as `pass`, `fail`, `unverified`, or `not assessable`;
- same-model self-review is not independent validation.

Negative path:
- treat `ADIQ-NFR-003` as approved or ready → handoff `blocked`/`fail`;
- claim a later publication state without earlier evidence → `unverified`/`fail`;
- CI or scheduled task publishes to live without separate authorization → `blocked`/`fail`;
- required port, check, review, approval, or receipt missing → `unverified`/`fail`.

## Change control

Changing a port, required/optional status, completion criterion, evidence rule, approved requirement status, or publication boundary requires owner approval and re-verification. Record decision, approver, date, scope, and rationale. A generated document or green check is not approval.

## SPEM handoff: HLR-71-001

Producer: issue #71 worker, delivery and release handoffs, version 1.0.
Consumer: release operator and implementation engineer, with CI owner, for charter stage 6 Verification and validation and stage 7 Release, version 1.0.
Status: proposed for review; consumer receipt pending until a consumer uses or declines the handoff.

### Producer output
| Work product | Type | Required/optional | Completion criteria | Verification method | Evidence | Run record |
|---|---|---|---|---|---|---|
| `docs/architecture/delivery-release-handoff.md` | Delivery/release interface specification | Required | Sections complete; ports map to charter stages; gate vocabulary exact; no unauthorized release/schedule/credential/production claim | Deterministic checks plus separate review | Commit SHA, check outputs, review verdict, issue #71 comment | This document and issue #71 comment |
| Consumer input record | Traceability record | Required | Consumer receives same port IDs/types; may rely on readiness criteria; may not treat pending receipt as release approval | Separate review; fresh read-back | This document's consumer input section | This document |

### Consumer input
The consumer receives the same work-product IDs and types. It may rely on stage boundaries, commit/push/PR semantics, public/internal separation, exact revisions, and gate evidence. It must not publish, change the schedule or credentials, or claim Verified without a live check.

### Interface and dependencies
Consumer may rely on: five publication states from the charter, release-and-scheduling authority boundary table, port definitions, exact revision, negative path.
Producer must not change: approved requirements/strategic intent, schedule, credentials, production systems, publication boundary. Producer must not publish, must not close issue #71, and must not treat a green check or generated document as approval.

Blockers: external publication, schedule changes, credential changes, and production changes require separate owner authorization; unresolved review finding is a blocker.

### Verification
Deterministic checks above plus separate review. Handoff is `ready for consumer receipt` only when review result is pass and checks pass.

## Learning disposition

No durable reusable procedure was produced; this is project-specific delivery-boundary drafting. No skill change, `/learn`, or `/refine` was invoked. Reason: no verified runtime procedure, diff, regression, or reusable separation from existing skills exists in this static draft; claiming one would violate no-invention/no-self-approval rules.

## References

- `docs/delivery-charter.md`
- `docs/architecture/release-and-scheduling-authority.md`
- `docs/architecture/business-application-to-adr-contract.md`
- `docs/architecture/canonical-phase-contract.md`
- `docs/requirements/strictdoc/ai-daily-intelligence-requirements.md`
- `docs/requirements/strictdoc/decisions.md`
