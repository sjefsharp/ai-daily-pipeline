# Release and scheduling authority

Status: proposed for review. This document is an authority and acceptance record; it does not approve a release, a schedule change, a credential change, or a production change.

Owner: `sjefsharp`

Producer: issue #65 worker (release and scheduling authority reconciliation)

Date: 2026-12-22

Baseline revision: `f9b889a6cffdb972c990dc427d0f44219b2f635e` (main, PR #57)

Document revision: content revision `5e37ca4808b2183830cd71f55b03bcfbec308956` on branch `chore/release-scheduling-authority-65`. This commit is the review-record commit. Prior content revision: `25f827219f3cbb00a8e97d3148df90ae67b1974c`.

## Purpose

This document separates three activities that are easy to conflate:

1. Scheduled generation: the fixed 05:00 Europe/Amsterdam run that produces the approved daily product set.
2. Release: an explicit, authorized action that puts a validated artifact on the live target.
3. Live verification: a separate check that reads the live result after publication.

The boundary comes from the delivery charter, the Business/Application to ADR contract, ADR-002, ADR-006, ADR-008, and the StrictDoc requirements baseline. Where sources conflict, this record states the conflict rather than resolving it silently. The known conflict is the charter's first-milestone requirement that an edition contain at least two items versus the quiet-day case recorded in `ADIQ-NFR-003`, which is proposed and blocked.

Authority order: approved ArchiMate strategic intent, then the owner-approved StrictDoc baseline except `ADIQ-NFR-003` (proposed and blocked), then the ArchiMate model and canonical documents, then the ADR contract and ADRs, then derived views.

## Publication states

The charter defines five states. Use the strongest term the evidence supports. Do not use a later term as a substitute for an earlier one.

| State | Charter definition | Evidence required | What it does not prove | May advance to |
|---|---|---|---|---|
| Generated | The artifact exists. No check or publication claim is implied. | Run record, artifact path and revision, file inventory. | Any check passed; any publication. | Validated, if checks ran; Preview, if a non-live target exists. Never directly Published or Verified. |
| Preview | A non-live publication target used before release. It is not a published or verified release. | Preview URL, build or deployment record, checks run against the preview. | Published live; verified live. | Validated if checks pass; Published only through a separate authorized release. |
| Validated | The applicable checks passed. Publication is not implied. | Check names and results, commit or revision, review note when judgment is involved. | Publication. | Published only by an authorized release; otherwise remains Validated. |
| Published | The artifact is available at the live target. | Deployment record with actor, authorization reference, before and after revision, and a live URL check. | Fully verified unless a live check confirms the result. | Verified after a live check, or rollback. |
| Verified | A live check confirmed the published result. | Live URL or feed check with HTTP status, content or hash, timestamp, checker, and revision. | Future stability; a later incident changes the record. | Terminal for this claim. A new incident starts a new record. |

A gate result is exactly one of `pass`, `fail`, `unverified`, or `not assessable`. Absence of an error is not a pass. A critical known defect, or a live URL that could not be verified, blocks a claim that the release is complete. Noncritical limitations are disclosed, not hidden.

## Boundary table

| Path or state | May do | Must not do | External publication | Live verification | Authorization and evidence |
|---|---|---|---|---|---|
| Scheduled generation at the fixed 05:00 Europe/Amsterdam boundary | Run the fixed schedule; generate the approved existing three UTF-8 Markdown products and `index.md` for the full product state; record run, stage, and gate outcomes; inventory files. | Create new daily file types or extra daily artifacts beyond the approved product set; publish externally; change the schedule, enabled state, or notification/email settings; fabricate content or gate results; claim Published or Verified. | None. | None by itself. A separate live check is required. | `ADIQ-NFR-001`, `ADIQ-FUNC-006`, `ADIQ-CON-001`. The schedule remains as configured. Any future task change needs a full snapshot, change only authorized fields, read back, and report discrepancies. |
| CI or GitHub-hosted validation | Clean checkout; build; deterministic checks for build, structure, links, accessibility basics, hygiene, and commit conventions; preview build or deployment to a non-live preview as part of the release path; produce evidence and artifacts. | Publish to live; use the scheduled generation as a substitute for release; change schedules or systems; print secrets; run untrusted code on a persistent self-hosted runner. | None to live. Preview only as part of the release path; if no preview target exists, the release is blocked without a recorded waiver. | CI may check a preview URL. That is preview verification, not live verification. | `ADIQ-NFR-001`, `ADIQ-NFR-002`, `ADIQ-CON-001`, `ADIQ-CON-002`; ADR-006 and ADR-008. GitHub-hosted runners are primary. |
| Authorized release | Deploy to preview, verify the preview, then deploy the validated artifact to the live target unless a written owner waiver replaces the preview step; record the deployment; keep the previous version and a tested rollback path. | Release without validation and review; let the scheduled task or CI publish autonomously; skip authorization; hide changes. | Yes, only here. | Release record plus a separate live check. | Explicit owner authorization, manual or separately scheduled, with approver, date, and scope. Release runbook and deployment record. |
| Live verification | Read the live URL or feed after publication; record HTTP status, content or hash, timestamp, and revision; check rollback when needed. | Infer verification from generation, CI, or deploy success; claim Verified without a live check; change production without authorization. | No. | This is the check. | The release record for context. Read-only check; no production change. |
| Rollback | Restore the previous version or a documented rollback path; record before and after; verify live. | Roll back without authorization; leave the rollback unrecorded; claim Verified before the post-rollback check. | Yes, it restores the live target. | Required after rollback. | Separate incident or rollback authorization and runbook. |

`ADIQ-NFR-001` says the scheduled task shall not create new daily files or perform external publishing actions. The ADR contract adds that CI may build, preview, and verify, but must not publish autonomously, and that website, content, and audio publication require a separate approved manual or separately scheduled release step.

Interpretation status: the scheduled-generation row is active only for the reading that combines `ADIQ-NFR-001` with `ADIQ-FUNC-006`. `ADIQ-FUNC-006` requires exactly the existing three daily UTF-8 Markdown products and `index.md` for the full product state. On that reading, the scheduled task may generate the approved existing product set but must not create new daily file types or extra daily artifacts. A stricter reading, under which "no new daily files" means no file creation at all, is not approved. It conflicts with `ADIQ-FUNC-001` and `ADIQ-FUNC-006`, so it is blocked pending owner clarification. The row must not be cited as proof that file creation is prohibited in every case.

Preview is a required pre-release step for a live release under charter stage 7. It may be waived only by a written owner waiver that records the reason and scope. If no preview target exists, a live release is blocked unless the owner records that waiver. A waiver does not make live release autonomous and does not replace the live verification.

## Requirement references

Every reference below was checked against the source at the stated revision. `ADIQ-NFR-001` is approved. `ADIQ-NFR-003` is proposed and blocked, not approved, and is not ready for design or verification.

| UID | Status in source | Source and location | What it requires | Boundary consequence | Ready for design or verification |
|---|---|---|---|---|---|
| `ADIQ-NFR-001` | Approved | `docs/requirements/strictdoc/ai-daily-intelligence-requirements.md`, lines 71-75 | The repository stays self-contained and runnable by different tool-using models under rate limits or limited context; the edition stays usable as UTF-8 Markdown; the scheduled task shall not create new daily files or perform external publishing actions. | Scheduled task may generate the approved existing product set only; no external publication; CI may build, preview, and verify, but not publish to live. | Yes, for the boundary as written. |
| `ADIQ-NFR-002` | Approved | Same source, lines 77-81 | Preserve indexes, thesaurus, architecture-principles register, seven-day regression, Q1-Q10 checks, event-omission checks, Book Delta, and change control; do not bypass them. | Release, rollback, and checks must preserve these; no shortcut or skipped gate. | Yes. |
| `ADIQ-CON-001` | Approved | Same source, lines 83-87 | No autonomous changes to the scheduled task or other systems; preserve the 05:00 schedule, enabled state, and notification/email settings; before any authorized future task change, snapshot the full current automation configuration, change only authorized fields, and read back and report discrepancies. | Release, rollback, and any schedule change need separate authorization and a snapshot/read-back. | Yes. |
| `ADIQ-CON-002` | Approved | Same source, lines 89-93 | Never invent successful searches, sources, accessibility, files, or actions; do not mark a gate passed merely because it is listed; record explicit PASS, FAIL, UNVERIFIED, or NOT_ASSESSABLE results. | Every state and gate claim needs evidence. Absence of an error is not a pass. | Yes. |
| `ADIQ-FUNC-001` | Approved | Same source, lines 7-11 | Produce one trustworthy Dutch edition per scheduled day at the fixed 05:00 Europe/Amsterdam reference time, without shifting the window when a run starts late. | Scheduled generation is the producer of the edition. It does not authorize publication. | Yes. |
| `ADIQ-FUNC-006` | Approved | Same source, lines 35-39 | Generate exactly the existing three daily UTF-8 Markdown products and `index.md` for the full product state; the first slice delivers the readable edition, daily index, and internal audit; the spoken narrative is deferred; preserve file names, relative links, and the existing root index. | Defines the "new daily files" boundary: the existing product set only; no new file types. | Yes. |
| `ADIQ-FUNC-008` | Approved | Same source, lines 47-51 | Record exactly one gate result per gate; do not infer pass from the absence of an error; a critical known unresolved omission or factual distortion blocks a claim of completed publication while explaining the blockade separately. | Gate results must be explicit; a blockade is recorded, not hidden. | Yes. |
| `ADIQ-FUNC-011` | Approved, deferred | Same source, lines 65-69 | The spoken edition stands alone for listeners who cannot reread, view illustrations, or click links; it is deferred to a later phase and shall not be delivered in the first slice. | Audio is not first-slice delivery or scheduled-task publishing; at most optional/future. | Deferred, not first slice. |
| `ADIQ-NFR-003` | Proposed, blocked | Same source, lines 95-99 | Record the conflict between a scheduled quiet day and the charter's first-milestone requirement that the edition contain at least two items; do not fabricate, invent, or substitute stale content; do not use the quiet-day scenario as ready for design or verification until an approved charter exception or amendment reconciles the two contracts; catch-up editions, if separately authorized later, must be labeled, must not count toward the scheduled daily total, and must not change the schedule. | Not approved. It must not be used as ready for design or verification. Quiet-day and catch-up are not release paths. | No. Blocked pending an approved charter exception or amendment. |

### Reference audit

| Document | References found | Verdict |
|---|---|---|
| `docs/architecture/business-application-to-adr-contract.md` | Line 18: `ADIQ-NFR-003` proposed and blocked. Line 57: `ADIQ-NFR-001` no new daily files or external publishing. | Correct. No edit needed. |
| `docs/architecture/adr/adr-008-self-hosted-runner-homelab-cicd.md` | Lines 17 and 63: `ADIQ-NFR-001`, `ADIQ-NFR-002`, `ADIQ-CON-001`. | All exist and match the baseline. No edit needed. |
| `docs/architecture/adr/adr-002-orchestration-and-time.md` | Lines 20 and 52: `ADIQ-FUNC-001`, `ADIQ-FUNC-002`, `ADIQ-NFR-001`, `ADIQ-CON-001`. | All exist and match the baseline. No edit needed. |
| `docs/architecture/adr/adr-006-ci-validation-and-dependency-security.md` | Lines 18 and 51: `ADIQ-NFR-001`, `ADIQ-NFR-002`, `ADIQ-CON-001`, `ADIQ-CON-002`. | All exist and match the baseline. No edit needed. |
| `docs/architecture/business-application-traceability.md` | Lines 27 and 31: `ADIQ-NFR-001` approved; `ADIQ-NFR-003` proposed and blocked. | Correct. No edit needed. |
| `docs/requirements/strictdoc/decisions.md` | `DQ-005` records the quiet-day conflict and the blocked status. | Correct. No edit needed. |

No document in the checked sources cites `ADIQ-NFR-003` as approved or ready. The correction required by issue #65 is therefore in the new document's citation discipline and in this audit, not in a rewrite of an existing source.

## Key, runner, and data boundaries

- Key handling: credentials stay in Hermes/`.env` and GitHub Actions secrets. No key values in the repository, logs, prompts, generated artifacts, issues, or PRs. GitHub-hosted runners can use secrets through the workflow; they do not need keys written to the runner or repository. A self-hosted fallback uses isolation, ephemeral execution, least privilege, and secrets only in GitHub or Hermes stores.
- Runner boundary: GitHub-hosted standard runners are primary. A self-hosted homelab runner is an approved fallback/exception only when a job cannot run on GitHub-hosted with secrets. It requires isolation, ephemeral execution, least privilege, a hosted failback, and a separate approval for runner provisioning or homelab changes. A GitHub-hosted workflow must not provision or start a runner on an offline homelab without an approved network or VPN path.
- Data boundary: Git is canonical; SQLite is derived local; Neon and Supabase are optional managed paths. Local and CI validation must not require a hosted database. The scheduled task creates no new canonical data. Backups, restore, pause or scale-to-zero, egress and storage limits, and exit paths are recorded wherever managed data is used.

## Traceable acceptance criteria

| AC | Criterion | Source | Evidence and check | Status |
|---|---|---|---|---|
| AC-1 | A boundary table and traceable acceptance criteria agree across the charter and the ADR contract. | Charter publication states, lines 79-87; ADR contract required boundary fields, lines 37-58, and boundary rules 3-5, lines 53-63. | This document's state table and boundary table; reference audit; separate review; deterministic checks. | Pass after review and checks. |
| AC-2 | Record producer, consumer, matching work-product ports, exact revision, readiness and completion criteria, verification evidence, and blockers. | Issue #65 acceptance criteria; ADR contract boundary section, lines 37-58; software-factory handoff contract. | Handoff record below; revision block; source SHAs; check outputs; review record. | Pass after review and checks. |
| AC-3 | Separate review confirms scope and evidence; record its result and consumer receipt or reason pending. | Issue #65 acceptance criteria; ADR contract cascading verification, lines 78-88; ADR acceptance checklist, lines 66-76. | Separate reviewer record; consumer receipt or pending reason; fresh read-back. | Pass when the review result and receipt or pending reason are recorded. |

### Supporting checks

| Check | Command or method | Expected result |
|---|---|---|
| Repository hygiene | `python3 scripts/validate_hygiene.py` | Exit 0; all ADR boundary fields, ADR-010 deferral, and ADR-008 runner rules pass. |
| Generated views current and English | `python3 scripts/render_views_en.py --model model/architecture.archimate --out views --check` | Exit 0; no stale or Dutch output. |
| Whitespace and diff integrity | `git diff --check` | No whitespace errors. |
| Commit conventions | `pnpm run lint:commits:last` after commit | Exit 0 for the producer commit. |
| Change scope | `git status --short` and `git diff --stat` | Only the intended new document and any related index or changelog entry. No schedule, credential, or production change. |
| Fresh read-back | Re-read the committed file and issue #65 | Content and evidence agree with this record; issue remains open. |

## Handoff

Handoff id: `HLR-65-001`

This handoff is expressed as a phase-contract handoff per ADR-011 (SPEM retired as normative; historical records preserved).

Producer: issue #65 worker, release and scheduling authority reconciliation, version 1.0

Consumer: release operator and implementation engineer, with the CI owner, for charter stage 7 Release and stage 6 Verification and validation, version 1.0

Status: ready for consumer receipt. Review 2 passed with no unresolved finding and the checks pass. The issue is not closed. Consumer receipt is pending until a consumer uses or declines the handoff.

### Producer output

| Work product | Type | Required or optional | Completion criteria | Verification method | Evidence | Run record |
|---|---|---|---|---|---|---|
| `WP-65-A` `docs/architecture/release-and-scheduling-authority.md` | Boundary and acceptance specification | Required | AC-1, AC-2, and AC-3 pass; every source path and UID resolves; no state or requirement claim exceeds its evidence. | Deterministic checks plus separate review. | Commit SHA, check outputs, review verdict, issue #65 evidence comment. | This document and the issue #65 comment. |
| `WP-65-B` Requirement reference audit | Traceability record | Required | Every UID status matches the baseline; `ADIQ-NFR-003` is proposed and blocked; no unapproved UID is used as ready. | Source diff and grep review; separate review. | This document's reference audit; source revisions. | This document. |
| `WP-65-C` Review record and consumer receipt status | Review and receipt record | Required | Reviewer name, date, scope, and result are recorded; consumer receipt or the reason it is pending is recorded. | Separate review; fresh read-back. | Review record below; issue #65 comment. | This document and the issue #65 comment. |

### Consumer input

The consumer receives the same work-product IDs and types. It may rely on the state definitions, path authority, requirement statuses, exact revision, and evidence and blocker rules in this document. It must not treat `ADIQ-NFR-003` as approved, upgrade a publication state without the required evidence, or publish without separate authorization.

Readiness criteria the consumer may rely on: the producer commit exists; hygiene, render, diff, and commit checks pass; the separate review result is pass with no unresolved finding; the reference audit shows no unapproved UID used as ready; and the consumer has recorded a receipt or a pending reason.

Source and trace: this document, `docs/delivery-charter.md`, `docs/architecture/business-application-to-adr-contract.md`, ADR-002, ADR-006, ADR-008, `docs/requirements/strictdoc/ai-daily-intelligence-requirements.md`, and `docs/requirements/strictdoc/decisions.md`.

### Interface and dependencies

The consumer may rely on: the five publication states; the path authority for scheduled generation, CI, authorized release, live verification, and rollback; the requirement statuses; the exact revision; and the negative path.

The producer must not change: approved requirements or strategic intent; the schedule; credentials; production systems; or the publication boundary. The producer must not publish, must not close issue #65, and must not treat a green check or a generated document as approval.

Assumptions: no scheduled runner or release implementation exists in this repository slice yet. This document is an authority and acceptance specification. Its first consumer is the release runbook or CI job contract when the runner slice is implemented.

Blockers: `ADIQ-NFR-003` remains blocked pending an approved charter exception or amendment. External publication, schedule changes, credential changes, and production changes require separate owner authorization. Any unresolved review finding is a blocker.

Change control: changing a port, its required or optional status, a completion criterion, an evidence rule, or an approved requirement status requires owner approval and re-verification. Resolving `ADIQ-NFR-003` requires a charter exception or amendment and the change-control record it needs.

### Verification

- Deterministic check: `python3 scripts/validate_hygiene.py`; `python3 scripts/render_views_en.py --model model/architecture.archimate --out views --check`; `git diff --check`; `pnpm run lint:commits:last` after commit; `git status --short` and `git diff --stat`.
- Separate review: a read-only review by a separate reviewer or agent against the charter, ADR contract, ADRs, requirements baseline, and decisions; result recorded below.
- Result: pass, fail, `unverified`, or `not assessable`. This handoff is `ready for consumer receipt` only when the review result is pass and the checks pass. Otherwise it is `blocked` or `unverified`, and the consumer must not start.

### Completion and replacement

Completion: every required work product meets its criteria; optional outputs are produced or explicitly waived with a reason; no orphan artifacts; the consumer receipt or pending reason is recorded; and the issue remains open for coordinator verification.

Replacement: preserve the ports and contract; run compatibility checks; re-verify. Changing a port, required or optional status, completion criterion, or evidence rule is a contract change and a major change requiring owner approval.

### Negative path

If any of the following occurs, the handoff is `blocked` or `fail`, the consumer must not start or release, and issue #65 stays open with the exact missing decision or evidence:

- `ADIQ-NFR-003` is treated as approved or ready for design or verification.
- `ADIQ-NFR-001` is read as prohibiting all scheduled file generation, which conflicts with `ADIQ-FUNC-001` and `ADIQ-FUNC-006`, without an owner clarification.
- CI or the scheduled task publishes to live without separate authorization.
- A later publication state is claimed without the earlier evidence.
- A required work product is missing, a required check is skipped, or the separate review finds a scope or evidence gap.

Negative-path test: remove the review record or mark `ADIQ-NFR-003` approved. The handoff must become `unverified` or `blocked`, and the consumer must not proceed. This test is recorded here as a designed rejection, not as a claim that a production path was executed.

## Review and consumer receipt

Review 1: codex independent review of content revision `25f8272`, dated 2026-12-22. Verdict: fail.

1. Major — line 46 made CI preview conditional on a preview target existing, which left an exception beyond the written owner waiver required by lines 47 and 55 and the charter's preview requirement. Correction: preview is mandatory for a live release; a written owner waiver is the only exception; if no preview target exists, the release is blocked without a recorded waiver.
2. Major — the header did not record the exact content commit SHA. Correction: content revision `25f827219f3cbb00a8e97d3148df90ae67b1974c` is recorded in the header; this section and the status below are review metadata added in a later commit.
3. Major — the review, receipt, and learning fields were placeholders. Correction: this section records review 1; review 2 and the final status are added after the corrections are committed.
4. Major — the handoff status "draft pending separate review" did not reflect the concluded fail result. Correction: the status is `blocked pending correction and re-review` until review 2 passes.

Review 2: codex independent review of commit `5e37ca4808b2183830cd71f55b03bcfbec308956`, dated 2026-12-22. Verdict: pass. One nit: the reviewer's `pnpm run lint:commits:last` installed dev dependencies under the pre-existing untracked `node_modules` directory; no tracked files changed, and it is not a document finding. The four prior findings are resolved. The document correctly leaves Review 2 pending and the handoff blocked at the reviewed HEAD until this result is recorded.

Consumer: release operator and implementation engineer, with the CI owner.

Consumer receipt: pending. Reason: no consumer has consumed this artifact yet. The first consumer is the release runbook or CI owner when the runner slice is implemented. This is a documentation and authority record, not an executable release.

If the final review result is not pass, the document returns to the producer for correction. No consumer receipt is issued, and issue #65 remains open.

## Learning disposition

Durable lesson: when a requirement says "no new daily files" while another requires daily generation, reconcile both against the approved product set and record the interpretation. Check each UID's status before citing it; a proposed or blocked UID is not approved for design or verification. This issue produced both lessons and applied them in the reference audit, the boundary table, and the negative path.

Mechanism: no skill change. The lesson is project-specific to the release and scheduling boundary and to the `ADIQ-NFR-001`/`ADIQ-FUNC-006` reconciliation. A generic skill update would duplicate existing guidance in `strategic-architecture-motivation` and `software-factory-meta`. No skill diff was produced. The durable lesson is recorded here for the coordinator's learning disposition.

## 11. Coordinator closure receipt

Coordinator: `sjefsharp` (coordinator for programme #58)
Receipt date: 2026-12-22
Closure: issue #65 closed with evidence; the release remains unperformed and no publication claim is made.

Verification:
- Merged `chore/programme-58-records` contains this record and the #64/#66 records.
- `python3 scripts/validate_hygiene.py`: PASS.
- `python3 scripts/render_views_en.py --model model/architecture.archimate --out views --check`: PASS.
- `git diff --check`: clean.
- `pnpm run lint:commits:last`: PASS.
- Independent review: Codex Review 2 PASS with no unresolved finding (one reviewer-side `node_modules` nit, not a document finding).

Acceptance and handoff:
- Acceptance evidence: §1–§10; AC-1/2/3 pass; AC-3's consumer receipt is recorded here as coordinator-consumed 2026-12-22, with the pending reason preserved for any later actual release-runbook or CI-owner use.
- Handoff `HLR-65-001`: producer issue #65 worker; consumer release operator/implementation engineer/CI owner, with the CI owner. Coordinator consumed the handoff and verified the states, boundary table, requirement references, readiness/completion, blockers, and negative path. Consumer receipt: coordinator-verified 2026-12-22.
- Learning disposition: no skill change; durable lessons recorded here. No project-specific skill update was produced.
- Pending owner decisions: none for closure. Release, schedule, credential, production, and external-publication actions remain separately authorized; `ADIQ-NFR-003` remains blocked.

Issue closure: #65 closed 2026-12-22 with `status:done` after this receipt.
