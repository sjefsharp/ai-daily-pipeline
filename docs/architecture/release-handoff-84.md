# Release Handoff — Issue #84 (5.5 Prepare Separately Authorized Release and Recovery)

Status: proposed for review. This document records release authority, target, rollback evidence, ports, exact revision, readiness/completion criteria, verification evidence, and blockers. It does not approve a release, schedule change, credential change, production change, or external publication. Owner: sjefsharp.

Handoff id: HLR-84-001

Producer: issue #84 worker, release preparation
Consumer: release operator and operations / CI owner
Version: 1.0
Status: proposed for review; consumer receipt pending until a consumer uses or declines the handoff; release blocked pending owner authorization

## Release authority

- Owner authorization reference: none yet (pending owner decision)
- Release may not proceed without explicit owner authorization (approver, date, and scope recorded)
- Scheduled generation at the fixed 05:00 Europe/Amsterdam boundary may generate the approved existing product set but must not publish externally (ADIQ-NFR-001)
- CI or GitHub-hosted validation may build, preview, and verify, but must not publish to live (ADR-006, ADR-008)
- External publication: only here, via a separate authorized release step; never autonomous from CI or the scheduled task

## Target

- Preview target: charter stage 7 pre-release step; required unless an owner-recorded waiver replaces it; if no preview target exists, live release is blocked unless the owner records that waiver
- Live target: deployed only by an authorized release after validation and review
- Rollback path: restore the previous version or a documented rollback path; record before/after revision; verify live post-rollback; rollback record required if rollback is used

## Publication states (strongest term the evidence supports)

Generated → Preview → Validated → Published → Verified. A later state is never substituted for an earlier one without the required evidence. Verified requires a live check confirming the published result (HTTP status, content or hash, timestamp, checker, revision).

## Ports and criteria per interface

| Port | Required/optional | Rules |
|---|---|---|
| separate review note | Required | Independent review result and scope; same-model self-review is not independent validation |
| gate results record | Required | One gate result per gate: pass/fail/unverified/not assessable; absence of error is not pass |
| verdict | Required | Release go/no-go with rationale; a critical known defect or unverifiable live URL blocks release |
| consumer receipt status | Required | Consumer ID and status: actual receipt if acknowledged, or explicit pending reason if not yet consumed; pending reason is status information only, not release approval |
| deployment record | Required | Actor, authorization reference, before/after revision, live URL check |
| live check result | Required | HTTP status, content or hash, timestamp, checker, revision |
| rollback record | Required if rollback used | Before/after revision, authorization, post-rollback live check |
| operations note | Required | Issues observed, next actions, lessons fed back |

Readiness: release authorized; preview verified; live target available; all required ports present and resolve by path and digest; independent review pass; no unresolved finding; human approval recorded.
Completion: live check confirms published result; rollback path tested; issue record updated; consumer receipt recorded (pending reason is status information only for an open handoff awaiting the consumer, not a substitute for receipt at completion).

## Exact revision

`revision_contract`: git commit SHA of the commit that adds this document, recorded in the issue #84 comment after commit, together with the blob sha256 of the committed blob. A commit cannot contain its own SHA; revision is TBR until commit.

## Readiness and completion criteria

Readiness criteria the consumer may rely on: producer commit exists; hygiene/render/diff/commit checks pass; separate review result is pass with no unresolved finding; consumer has recorded a receipt or a pending reason.

Completion criteria: every required work product meets its criteria; optional outputs produced or explicitly waived with reason; no orphan artifacts; consumer receipt or pending reason recorded; issue remains open for coordinator verification.

## Verification evidence

- `python3 scripts/validate_hygiene.py` — exit 0
- `python3 scripts/render_views_profile.py --check` — exit 0 (`render_views_en.py --check` reports pre-existing extra committed views from base a7e66d4; not introduced by this PR, not ignorable here)
- `git diff --check` — no whitespace errors
- `pnpm run lint:commits:last` after commit — exit 0 for the producer commit
- `git status --short` and `git diff --stat` — only intended files; no schedule, credential, or production change

## Blockers

- External publication, schedule changes, credential changes, and production changes require separate owner authorization; CI must not publish autonomously
- Unresolved review finding is a blocker
- `ADIQ-NFR-003` remains blocked pending an approved charter exception or amendment; not ready for design or verification
- If authorization is absent, release is marked blocked and validated artifacts are retained (no external publication claim)

## Separate review

Delegated (charter stage 6 Gates and evidence; separate review policy in canonical-phase-contract issue #69); same-model self-review is not independent validation. Result recorded below as pass/fail/unverified/not assessable; reviewer, date, and scope recorded on issue #84 before dependent work proceeds.

## Consumer receipt

Consumer receipt: pending. Reason: no consumer has consumed this artifact yet; the first consumer is the release runbook or CI owner when the runner slice is implemented. This is a documentation and authority record, not an executable release. No external publication occurs until separate owner authorization.

## Negative path

If any of the following occurs, the handoff is blocked/fail, the consumer must not start or release, and issue #84 stays open with the exact missing decision or evidence:
- `ADIQ-NFR-003` treated as approved or ready for design or verification
- CI or the scheduled task publishes to live without separate authorization
- A later publication state claimed without earlier evidence
- A required work product missing, a required check skipped, or separate review finds a scope or evidence gap

## References

- `docs/delivery-charter.md` (stages 7–8: release, operate)
- `docs/architecture/release-and-scheduling-authority.md`
- `docs/architecture/delivery-release-handoff.md`
- `docs/architecture/canonical-phase-contract.md`
- `docs/architecture/business-application-to-adr-contract.md`
- `docs/requirements/strictdoc/ai-daily-intelligence-requirements.md`
- `docs/requirements/strictdoc/decisions.md`
