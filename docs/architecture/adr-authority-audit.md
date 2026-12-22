# ADR authority and runner-boundary audit (issue #66)

- Status: audit record. This is not an ADR and does not change any ADR status.
- Date: 2026-12-22
- Author: worker for issue #66 (acting architect)
- Revision inspected: `main` at `f9b889a`; branch `docs/adr-authority-runner-audit-66`
- Parent / programme: issue #59 / programme #58
- Protocol applied: #58 coordinator and closure protocol. The issue is left open; this is evidence for coordinator verification, not a closure.
- Sources: `docs/architecture/adr/adr-001` through `adr-010`, `docs/architecture/adr/README.md`, `docs/architecture/business-application-to-adr-contract.md`, `scripts/validate_hygiene.py`, issues #53/#54, PRs #54/#56, and the git history at `f9b889a`.

## 1. Scope and method

- Read all ten ADR front matters and `## Boundary and traceability` sections, including ADR-001/002 authority and date fields and ADR-008 runner wording.
- Read the ADR index status rule, the Business/Application to ADR contract, the MADR template, and the hygiene validator's ADR checks.
- Read PR #53 (closed, owner comment), PR #54 (merged, owner merge), and PR #56 (merged, owner merge), including bodies, reviews, merge commits, and merge times.
- Traced ADR-008 from its first revision to its current revision with `git log`/`git diff`.
- Ran the repository checks: hygiene, `render_views_en.py --check`, `git diff --check`, and `lint:commits:last`.
- Ran negative-path checks in a detached worktree so the working tree was not modified.
- Recorded a separate review pass and the consumer receipt status (section 10).

No ADR, ADR index entry, status, schedule, credential, CI file, or unrelated file was changed. The only intended change is this new audit document.

## 2. Authority model in the repository

- ADR index status rule: use `proposed` before owner approval **or explicit acting-architect authority**, then `accepted` when the decision is made. This means an accepted ADR can rest on acting-architect authority without a separate owner approval.
- Business/Application to ADR contract: ADR records are below approved strategic intent, requirements, the model, and the traceability matrix. The contract is not an approval, and a clean validator or green CI run is not approval.
- MADR/ADR template: carries `Status`, `Date`, `Decision-makers`, `Consulted`, and `Informed`. It has no approval-record, review-event, or change-control field.
- Hygiene validator: checks that every ADR has the eleven boundary labels, that ADR-010 marks audio deferred and not delivered in the first slice, and that ADR-008 contains `GitHub-hosted standard runners are the primary` plus `fallback`. It does not parse `Status`, `Decision-makers`, `Consulted`, or require approval evidence.
- Consequence: `accepted` is structurally valid, but an owner-review claim in the front matter is not machine-checked and cannot be distinguished from an acting-architect-only authority by CI.

## 3. ADR authority table

Authority is recorded as asserted unless a separate artefact proves it. "Owner evidence" means a written approval, review event, or change-control entry naming the ADR; a merge is an owner action on the delivery, not per-ADR content approval.

| ADR | Status / date | Decision-maker / authority asserted | Owner approval route and evidence | Runner boundary | Supersession | Evidence, confirmation, gap |
|---|---|---|---|---|---|---|
| ADR-001 Language and runtime | accepted / 2026-12-21 | Acting architect (agent) on behalf of owner `sjefsharp`; owner `sjefsharp` consulted for review | No per-ADR approval or review event. Owner merged PR #54 (`d9a3738`, 2026-12-21T21:40:17Z) and commented on #53 that it was implemented and merged; PR #56 body says the contract/validator do not approve ADRs | GitHub-hosted standard runners primary; self-hosted homelab only as approved ephemeral fallback/exception | No supersession. v1 `ceec294` (#52), revised `d9a3738` (#54), boundary `dbe52f4` (#56) | Front matter and boundary section present; hygiene pass; `git diff --check` clean. Gap: owner-review claim is asserted, not evidenced; acting-architect authority is the stated basis |
| ADR-002 Orchestration, scheduling, and time | accepted / 2026-12-21 | Same acting-architect/owner-review assertion | Same as ADR-001: owner merge of PR #54 and #53 comment; no per-ADR approval. ADR-002 was updated in PR #56 for the deferred audio/no-publishing boundary, which PR #56 says does not approve ADRs | GitHub-hosted primary; self-hosted homelab only as approved ephemeral fallback/exception | No supersession. v1 `ceec294`, revised `d9a3738`, boundary/deferred-audio update `dbe52f4` | Front matter and boundary section present; hygiene pass. Gap: owner-review claim unevidenced; date is the ADR date, not an approval timestamp |
| ADR-003 Content, evidence, and index storage | accepted / 2026-12-21 | Same acting-architect/owner-review assertion | Same as ADR-001: owner merge of PR #54 and #53 comment; no per-ADR approval | GitHub-hosted standard runners primary; self-hosted homelab only as approved ephemeral fallback/exception for CI jobs | No supersession. v1 `ceec294`, revised `d9a3738`, boundary `dbe52f4` | Front matter and boundary section present; hygiene pass. Gap: owner-review claim unevidenced |
| ADR-004 Static delivery, hosting, website content, and audio distribution | accepted / 2026-12-21 | Same acting-architect/owner-review assertion | Same as ADR-001: owner merge of PR #54 and #53 comment; no per-ADR approval. PR #56 added the deferred audio/no-publishing boundary without claiming ADR approval | GitHub-hosted standard runners primary; self-hosted homelab only as approved ephemeral fallback/exception | No supersession. v1 `ceec294`, revised `d9a3738`, boundary `dbe52f4` | Front matter and boundary section present; hygiene pass. Gap: owner-review claim unevidenced |
| ADR-005 Inference engine and model pinning | accepted / 2026-12-21 | Same acting-architect/owner-review assertion | Same as ADR-001: owner merge of PR #54 and #53 comment; no per-ADR approval | GitHub-hosted standard runners primary; self-hosted homelab only as approved ephemeral fallback/exception for optional heavy jobs | No supersession. v1 `ceec294`, revised `d9a3738`, boundary `dbe52f4` | Front matter and boundary section present; hygiene pass. Gap: owner-review claim unevidenced |
| ADR-006 CI, validation, and dependency security | accepted / 2026-12-21 | Same acting-architect/owner-review assertion | Same as ADR-001: owner merge of PR #54 and #53 comment; no per-ADR approval. PR #56 added the boundary section | GitHub-hosted standard runners primary; self-hosted homelab only as approved ephemeral fallback/exception | No supersession. v1 `ceec294`, revised `d9a3738`, boundary `dbe52f4` | Front matter and boundary section present; hygiene pass. Gap: owner-review claim unevidenced |
| ADR-007 Multi-provider LLM orchestration and reasoning effort | accepted / 2026-12-21 | Same acting-architect/owner-review assertion | No per-ADR approval. Owner merged PR #54 (`d9a3738`) which added ADR-007, and PR #56 (`dbe52f4`) which added its boundary. PR #56 body explicitly says ADRs 007-010 remain `proposed` pending owner review, contradicting the committed front matter | GitHub-hosted standard runners primary; self-hosted homelab only as approved ephemeral fallback/exception for optional heavy jobs | Added in `d9a3738` (#54); boundary in `dbe52f4` (#56). No supersession | Front matter and boundary section present; hygiene pass. Contradictions: PR #56 body says proposed, front matter says accepted; owner-review evidence absent |
| ADR-008 GitHub-hosted runner primary, self-hosted runner fallback, and CI/CD orchestration | accepted / 2026-12-21 | Same acting-architect/owner-review assertion | No per-ADR approval. Owner merged PR #54 (`d9a3738`, v1 hosted-default with optional self-hosted and a self-hosted-style title) and PR #56 (`dbe52f4`, v2 clarification/tightening to hosted-primary/fallback-only). PR #56 body says the change is a reversal but that the contract/validator do not approve ADRs | GitHub-hosted primary; self-hosted homelab only as approved ephemeral fallback/exception | **v1 `062ac12`/`d9a3738` hosted-default with optional self-hosted (title "Self-hosted runner..."); v2 `81a21f6`/`dbe52f4` clarification/tightening to hosted-primary/fallback-only (title "GitHub-hosted runner primary..."). No in-file revision or supersedes note.** | Front matter and boundary section present; hygiene pass (requires the hosted-primary phrase and `fallback`). Gaps: no in-file revision history; index title and PR #54 summary are stale; PR #56 calls the change a reversal when v1 was already hosted-default; owner-review claim unevidenced |
| ADR-009 Managed data platform: Neon vs Supabase | accepted / 2026-12-21 | Same acting-architect/owner-review assertion | No per-ADR approval. Owner merged PR #54 (`d9a3738`) which added ADR-009, and PR #56 (`dbe52f4`) which added its boundary. PR #56 body says ADRs 007-010 remain proposed pending owner review | GitHub-hosted standard runners primary; self-hosted homelab only as approved ephemeral fallback/exception for CI jobs | Added in `d9a3738` (#54); boundary in `dbe52f4` (#56). No supersession | Front matter and boundary section present; hygiene pass. Contradictions: PR #56 body says proposed, front matter says accepted; owner-review evidence absent |
| ADR-010 Audio newsletter and multi-surface delivery | accepted / 2026-12-21 | Same acting-architect/owner-review assertion | No per-ADR approval. Owner merged PR #54 (`d9a3738`) which added ADR-010, and PR #56 (`dbe52f4`) which added its boundary. PR #56 body says ADRs 007-010 remain proposed pending owner review | GitHub-hosted standard runners primary; self-hosted homelab only as approved ephemeral fallback/exception for optional audio jobs | Added in `d9a3738` (#54); boundary/deferred-audio update in `dbe52f4` (#56). No supersession | Front matter and boundary section present; hygiene pass (deferral and no-first-slice-audio checks). Contradictions: PR #56 body says proposed, front matter says accepted; owner-review evidence absent |

Summary of the table: 10/10 ADRs are `accepted` with an acting-architect authority assertion; 0/10 have an independent per-ADR owner approval or review record; 10/10 contain the required boundary section and pass the current hygiene checks. The owner-review clause is therefore an unevidenced assertion, not an evidenced approval.

## 4. ADR-008 runner model: clarification, not a decision reversal

### 4.1 Current decision

ADR-008 (at `f9b889a`) is titled "GitHub-hosted runner primary, self-hosted runner fallback, and CI/CD orchestration". Its decision is: GitHub Actions orchestrates jobs; GitHub-hosted standard runners are the primary runner for public-repo CI/CD; an optional ephemeral self-hosted homelab runner is a fallback/exception only when a job cannot run on GitHub-hosted runners; it is provisioned/started/renewed/retired by homelab automation; and it is never reached by a GitHub-hosted workflow without an approved network/VPN path. The boundary section says `Scope status: operational/CI` and `Runner boundary: GitHub-hosted primary; self-hosted homelab only as approved ephemeral fallback/exception`.

### 4.1a Reversal assessment

The first committed version (v1, `062ac12`/`d9a3738`) already records GitHub-hosted standard runners as the default for public validation, with an optional ephemeral self-hosted runner provisioned by homelab automation. It does not record a self-hosted-primary decision. v2 (`81a21f6`/`dbe52f4`) changes the emphasis and tightens the fallback conditions: hosted primary, self-hosted only as a fallback/exception when a job cannot run on GitHub-hosted. The no-hosted-workflow-to-offline-homelab constraint was already in v1's rejected options; v2 promoted it into the selected decision. The v1→v2 change is therefore a clarification/tightening plus a title change, not a reversal from self-hosted-first to hosted-primary. PR #56's body calls it a "reversal"; that wording overstates the committed v1 decision. The apparent reversal comes from the old "Self-hosted runner..." title, the stale index entry, and the stale PR #54 summary.

### 4.2 Version history

| Version | Commit(s) | PR / time | Title | Decision summary | Evidence |
|---|---|---|---|---|---|
| v1 | `062ac12` (branch), `d9a3738` (merge) | PR #54, merged 2026-12-21T21:40:17Z by `sjefsharp` | "Self-hosted runner, homelab automation, and CI/CD orchestration" | GitHub-hosted standard runners are the **default for public validation**; an optional ephemeral self-hosted homelab runner is provisioned/started/renewed/retired by homelab automation, not by a hosted workflow reaching into an offline machine. This is not a self-hosted-primary decision | PR #54 body lists "ADR-008: Self-hosted runner/homelab lifecycle, ephemeral runners, least privilege, hosted failback"; file at `d9a3738` |
| v2 | `81a21f6` (branch), `dbe52f4` (merge) | PR #56, merged 2026-12-21T22:07:42Z by `sjefsharp` | "GitHub-hosted runner primary, self-hosted runner fallback, and CI/CD orchestration" | GitHub-hosted standard runners are the **primary runner** for public-repo CI/CD; self-hosted homelab is an optional ephemeral fallback/exception only when a job cannot run on GitHub-hosted, and is never reached by a hosted workflow without an approved network/VPN path. This tightens the v1 fallback conditions and renames the ADR; it does not reverse a self-hosted-first decision | PR #56 body: "Reverses the runner model to GitHub-hosted standard runners primary..." (the word "reversal" overstates the committed v1, which was already hosted-default); diff `062ac12`→`81a21f6` |

**Change classification:** clarification/tightening, not a decision reversal. v1 already made GitHub-hosted the default; v2 made "primary" explicit, limited self-hosted to jobs that cannot run on GitHub-hosted, and promoted the existing v1 rejected-option network/VPN constraint into the selected decision. The title change from "Self-hosted runner..." to "GitHub-hosted runner primary..." is what makes the change look like a reversal.

The change is documentation-only. PR #56 states: "Documentation-only change. No runtime, schedule, hosting account, credential, or CI behavior changes." The owner merged both PRs, but neither PR body records per-ADR approval; PR #56 explicitly says the contract and validator do not approve ADRs.

### 4.3 Cross-ADR consistency

All ten ADRs now state GitHub-hosted runners as primary and self-hosted as an approved fallback/exception (ADR-001, 002, 003, 004, 005, 006, 007, 008, 009, 010). PR #56 also clarified runner wording in ADR-002 and ADR-006: ADR-002 moved from "hosted first / self-hosted only for heavy jobs" to "hosted primary / self-hosted fallback only when a job cannot run on GitHub-hosted with the required secrets; jobs that can run there with secrets must use GitHub-hosted"; ADR-006 moved from "standard runners / optional self-hosted" to "hosted primary / self-hosted fallback/exception". ADR-008 is the only ADR whose runner title changed. In ADR-002, ADR-006, and ADR-008, the decision position was already hosted-default in v1 and hosted-primary in v2; this was clarification, not reversal. The other ADRs consistently describe the hosted-primary model. ADR-009's runner boundary is narrower ("for CI jobs") but not contradictory.

### 4.4 Supersession gap

- ADR-008 itself contains no revision history, `supersedes`, `superseded by`, or version field. The v1→v2 change exists only in git and PR #56.
- The v1→v2 change is a clarification/tightening, not a reversal: v1 was already hosted-default. The "reversal" label in PR #56 and the old title create the appearance of a reversal that the decision text does not support.
- PR #56 also clarified runner wording in ADR-002 and ADR-006 (hosted primary, restricted fallback); those changes are likewise clarification, not reversal, and have no in-file revision notes.
- The ADR index entry is stale: it links ADR-008 as "Self-hosted runner, homelab automation, and CI/CD orchestration", while the file title is "GitHub-hosted runner primary, self-hosted runner fallback, and CI/CD orchestration".
- PR #54's body still describes ADR-008 as "Self-hosted runner/homelab lifecycle...". That is a merged historical summary and was not edited. PR #56's "reverses the runner model" wording is likewise stronger than the committed v1 text.

These are recorded, not silently changed. Correcting the index title and adding an ADR-008 revision note that classifies v1 as hosted-default/optional self-hosted and v2 as clarification/tightening are owner-approved documentation amendments, not part of this audit.

### 4.5 Confirmation and negative path

The current ADR-008 passes the hygiene check for the hosted-primary phrase and the fallback word. A detached-worktree negative test replaces the hosted-primary phrase with a self-hosted-primary phrase and expects the hygiene validator to fail (section 8, N1). That confirms the check catches the regression direction.

## 5. Findings

| ID | Severity | Finding | Evidence | Impact | Proposed action (not applied) |
|---|---|---|---|---|---|
| F1 | Medium-high | All ten ADRs assert `Consulted: Owner sjefsharp (review)` and authority "on behalf of owner", but no per-ADR approval, review event, or change-control entry exists. PR #56 explicitly says ADRs 007-010 remain `proposed` pending owner review, while their committed front matter says `accepted`. | Front matter of ADR-001..010; `git show d9a3738:.../adr-007...` (accepted); `gh pr view 56` body; `gh pr view 54` reviews (only Codex, no owner review event); issue #53 owner comment (implementation/merge acknowledgement) | Status can rest on acting-architect authority, but the owner-review claim is unsupported; PR #56's "proposed" statement contradicts the record and creates traceability ambiguity | Owner ratifies the authority basis in #66 with approver, date, and scope, or decides on a front-matter/change-control amendment. Do not change statuses unilaterally |
| F2 | Medium | ADR-008's v1→v2 change is a clarification/tightening, not a reversal: v1 already recorded GitHub-hosted as default with optional self-hosted. The ADR has no revision/supersession note, and the index title plus PR #54/#56 summaries are stale or mislabeled ("reversal") | `git show d9a3738:.../adr-008...` (v1 hosted-default); `git diff 062ac12 81a21f6`; PR #56 body; index line | A reader could infer a self-hosted-first decision that never existed; the central "reversal" narrative is mislabeled. Revision history still exists only in git/PR | Owner-approved ADR-008 revision-history note classifying v1 (hosted-default/optional self-hosted) and v2 (clarification/tightening), plus index/PR reference corrections. Do not change status or decision text without owner decision |
| F3 | Medium | The hygiene validator checks ADR boundary structure, ADR-010 deferral, and the ADR-008 hosted-primary phrase, but not `Status`, `Decision-makers`, `Consulted`, or approval evidence. An ADR can be `accepted` with no approval evidence and still pass. | `scripts/validate_hygiene.py` ADR block; current ADR front matter; N3 | CI cannot catch authority/acceptance gaps; the audit finding is not enforced | Add a change-control/manifest check or authority-field check (owner decision). Do not change the validator as part of this issue without owner approval |
| F4 | Low | ADR-001/002 (and ADR-001..006) were already `accepted` at `ceec294` (#52), before the owner's expanded brief in #53/#54. All dates are 2026-12-21, which is the ADR date, not an approval or review date. | `git show ceec294:.../adr-001...` and `adr-002...` (accepted); `git log -- docs/architecture/adr/adr-001...` | Timeline ambiguity: the ADR date does not prove when owner review or acting-architect authority occurred | Record approval/review timestamps in a change-control entry if the owner wants a dated authority trail. No ADR edit needed for the audit |
| F5 | Low | PR #54's summary describes ADR-008 as self-hosted lifecycle, while both committed versions record GitHub-hosted default/primary. The PR is merged and the summary is historical. | PR #54 body; ADR-008 at `d9a3738` (v1 hosted-default) vs `dbe52f4` (v2 hosted-primary) | Reader confusion if the PR summary is used as current truth | Leave merged history intact; use this audit and the ADR index/ADR title as current. Optional annotation in #66 |

## 6. Acceptance criteria assessment

| Acceptance criterion | Result | Evidence | Remaining gap / plan |
|---|---|---|---|
| Each ADR has evidenced authority or an explicit unresolved decision and confirmation plan | Partial: 10/10 have an asserted authority basis and a confirmation path; 0/10 have independent owner approval evidence. The unresolved decision is F1, with a confirmation plan (owner ratification comment in #66 naming approver, date, scope, or an owner-approved amendment) | Section 3 table; section 4; git/PR evidence | Owner decision required. Issue remains open. Do not claim evidenced owner approval where only acting-architect authority is asserted |
| Record producer, consumer, matching work-product ports and exact revision, readiness/completion criteria, verification evidence and blockers | Met for this worker: section 7 defines H1-H4 with producer/consumer, ports, revision (`f9b889a` plus PR merge commits), readiness/completion, evidence, and blockers | Section 7; section 9 | H3 consumer receipt is pending coordinator verification (issue left open per #58) |
| Separate review confirms scope and evidence; record its result and consumer receipt or reason pending | Partial: a worker review pass and, if available, a separate code review are recorded; the coordinator's independent receipt is pending | Section 10 | Independent reviewer receipt pending; reason recorded. Do not treat a same-worker pass as independent validation |

## 7. SPEM handoff (producer to consumer)

Ports are the named fields a consumer must read. Readiness means the producer's inputs are present; completion means the consumer's acceptance checks pass. Evidence is the artefact that proves completion. A blocker is a missing port or decision, not a reason to infer pass.

| ID | Producer | Consumer | Matching work-product ports (input -> output) | Exact revision | Readiness | Completion | Verification evidence | Blockers |
|---|---|---|---|---|---|---|---|---|
| H1 | ADR authors / repository front matter | This audit, section 3 | Input: `Status`, `Date`, `Decision-makers`, `Consulted`, `Scope status`, `Runner boundary`, `## Boundary and traceability` -> Output: one row per ADR with status, authority, owner route, runner boundary, supersession, evidence/gap | `f9b889a`; ADR-001..010 at that revision | 10/10 ADRs have a header and all eleven boundary labels (hygiene) | 10/10 rows mapped; 0/10 independent owner-approval rows; unresolved F1 recorded | `python3 scripts/validate_hygiene.py` pass; `git show` per ADR; `git diff --check` clean | No approval-record port exists in the ADR schema; owner ratification or amendment decision required |
| H2 | GitHub PR #54 / PR #56 merge metadata | This audit, sections 4-5 | Input: `state`, `mergedBy`, `mergeCommit.oid`, `mergedAt`, body claims, reviews -> Output: v1/v2 runner-boundary version table, clarification-vs-reversal assessment, contradiction list, findings | PR #54 merge `d9a3738` @ 2026-12-21T21:40:17Z; PR #56 merge `dbe52f4` @ 2026-12-21T22:07:42Z | Both PRs `MERGED`, `mergedBy` `sjefsharp`; bodies read | 2/2 merge facts read; v1/v2 ADR-008 rows extracted; F1/F2/F5 contradictions listed | `gh pr view 54/56 --json ...` outputs; `git diff 062ac12 81a21f6` | PR bodies are stale/inconsistent; no owner review event on either PR |
| H3 | This worker (issue #66) | Coordinator (issue #59 / programme #58) and issue #66 | Input: this document, commit SHA, check results, review result, handoff IDs -> Output: consumer acknowledgement that scope/evidence are accepted or a list of findings to resolve | Commit SHA after this audit is committed (reported in the final summary; `f9b889a` before the first audit commit) | Checks green; review history recorded in section 10 (worker mischaracterization and two codex P2 findings, all corrected) | Worker completion: paths, SHA, checks, review result, handoff, learning disposition. Consumer completion: coordinator receipt and any F1/F2 decision | Fresh read-back: `git status`, `git show --stat`, re-run hygiene/render/diff | Independent reviewer receipt pending; owner decisions F1/F2 pending; issue intentionally left open |
| H4 | Repository hygiene validator / B/A-to-ADR contract | This audit, sections 2 and 9, and recommendations | Input: ADR boundary labels, ADR-008 runner phrase, ADR-010 deferral, exit code -> Output: pass/fail per ADR and a recommendation for an authority check | `f9b889a`; `scripts/validate_hygiene.py` | Validator runs and exits 0 on current HEAD | 10/10 ADRs pass structural boundary checks; negative tests N1/N2 fail as expected; N3 shows the authority gap is unenforced | Validator output; detached-worktree negative-test output | No status/authority check; adding one is an owner-approved change |

Consumer receipt: **pending**. The issue is deliberately left open per the #58 protocol. The coordinator must verify the commit, checks, review result, and F1/F2 decisions before any closure. No consumer receipt is claimed.

## 8. Negative-path checks

Run in a detached worktree so the working tree was not modified. Expected results are stated with each check.

| ID | Negative path | Expected | Actual |
|---|---|---|---|
| N1 | In the worktree, change ADR-008's hosted-primary sentence to a self-hosted-primary sentence, then run `python3 scripts/validate_hygiene.py` | Validator must fail on the missing/incorrect hosted-primary phrase | **FAIL as expected**: `Hygiene checks failed: - ADR-008 does not state that GitHub-hosted runners are the primary runner.` exit 1 |
| N2 | In the worktree, remove `## Boundary and traceability` from ADR-010, then run the validator | Validator must fail on the missing boundary section | **FAIL as expected**: `Hygiene checks failed: - adr-010-audio-newsletter-multisurface.md is missing the Boundary and traceability section.` exit 1 |
| N3 | Run the validator on current HEAD with ADR-008 `accepted` but no approval record | Validator should pass; this demonstrates the authority gap is unenforced | **PASS**: `Hygiene checks passed.` exit 0 |
| N4 | `git diff --check` and a tracked-file secret scan (`.env`/secret files plus token patterns) | Clean/no matches | `git diff --check` clean exit 0; tracked `.env`/secret/credential files: none; token-pattern matches: none |
| N5 | Reverse the runner direction in the audit reasoning: if ADR-008 said self-hosted primary, the audit must flag it as a reversal, not a fallback. But the actual v1 was hosted-default, so v2 is a clarification, not a reversal | Audit distinguishes a true reversal from a clarification; current text is hosted-default/primary | Current ADR-008 v1 text is hosted-default with optional self-hosted; v2 is clarification/tightening, not a reversal. N1 proves the validator catches a true runner-direction regression |

## 9. Checks and results

| Check | Command | Result |
|---|---|---|
| Hygiene | `python3 scripts/validate_hygiene.py` | `Hygiene checks passed.` exit 0 |
| Generated views | `python3 scripts/render_views_en.py --model model/architecture.archimate --out views --check` | `OK: generated views are current and English.` exit 0; temporary render output outside the working tree, no diff |
| Whitespace/diff | `git diff --check` | clean, exit 0 |
| Commit conventions | `pnpm run lint:commits:last` | exit 0 |
| Working tree before changes | `git status --short` | clean on `main` at `f9b889a` |
| Fresh read-back after commit | `git status --short`, `git show --stat`, `git show <sha>:docs/architecture/adr-authority-audit.md`, re-run hygiene/render/diff | Run after commit; the SHA is reported in the final coordinator summary. Expected: clean status, this file in the stat, content readable, checks green |

No schedule, credential, hosting account, CI behavior, or production system was changed.

## 10. Separate review

- Review pass 1 (worker, independent criteria): checked scope (issue #66 Work/Sources/Acceptance), ADR coverage (all ten), authority evidence (front matter, git, PR metadata), runner model (v1/v2), supersession (index/title, in-file gap), and check results. Result: the worker pass initially mischaracterized ADR-008 v1 as "self-hosted-first"; the committed v1 text is hosted-default. That was a factual error, corrected after review. F1-F5 are evidence gaps or stale summaries, not incorrect facts after correction.
- Review pass 2 (codex review of commit `205f5ac`): P2 finding that v1 was already hosted-default, not self-hosted-first. Corrected in commit `1485970`.
- Review pass 3 (codex review of commit `1485970`): two P2 findings — (a) the no-hosted-workflow-to-offline-homelab/network/VPN constraint was already in v1's rejected options, so v2 promoted it rather than adding it; (b) PR #56 also clarified runner wording in ADR-002 and ADR-006, so ADR-008 was not the only ADR with runner wording changes (only its title changed). Both corrected in the current commit.
- Review pass 4 (codex re-review of commit `79eb24e`): clean; the reviewer confirmed the ADR-002 secrets-boundary clarification matches ADR-002 and reported no findings.
- Independence: a same-worker pass is not independent validation. The coordinator or another reviewer must provide the separate receipt.
- Consumer receipt: pending. Reason: issue #66 is left open per the #58 coordinator/closure protocol; the coordinator verifies evidence and resolves review findings before closure.
- If the separate reviewer finds a scope or evidence problem, it is recorded here as a finding and the affected section is corrected before any closure claim.

## 11. Learning disposition

No skill was created or changed. The issue is left open, so learning is deferred to coordinator closure per #58. The reusable lesson is project-specific: ADR front-matter authority assertions are not enforced by the hygiene validator, so an `accepted` status can lack an approval trail. That belongs in a repository change-control/hygiene decision (F3), not in a generic skill. A second lesson: ADR titles and merged PR summaries can misstate the decision body (ADR-008 v1 was hosted-default despite a self-hosted-style title), so an audit should quote the decision text rather than titles or summaries. No `/learn` or `/refine` command was available or run in this tool turn; no skill diff was produced. If the coordinator wants a durable procedure, the candidate is an ADR authority/evidence audit procedure, but it should not be created without owner direction and a tested diff.

## 12. Recommended owner decisions (not applied)

- D1: Ratify the ADR authority basis in #66 with approver, date, and scope, or decide on an owner-approved amendment to the front matter/change-control record. This resolves F1 and the AC1 gap.
- D2: Add an ADR-008 revision-history note (v1 hosted-default with optional self-hosted at `062ac12`/`d9a3738`; v2 clarification/tightening to hosted-primary/fallback-only at `81a21f6`/`dbe52f4`) and correct the ADR index title. This resolves F2 without changing the decision or status.
- D3: Decide whether to add a hygiene/change-control check for status/authority/approval evidence (F3). Do not change the validator as part of this issue without owner approval.
- D4: Leave merged PR #54/#56 summaries as historical; use this audit and the current ADR/index text for current truth (F5). If an annotation is wanted, record it in #66 rather than rewriting merged history.

## 13. Coordinator closure receipt

Coordinator: `sjefsharp` (coordinator for programme #58)
Receipt date: 2026-12-22
Closure: issue #66 closed with evidence. The audit records explicit unresolved owner decisions F1-F4; it does not claim per-ADR owner approval that does not exist.

Verification:
- Merged `chore/programme-58-records` contains this record and the #64/#65 records.
- `python3 scripts/validate_hygiene.py`: PASS.
- `python3 scripts/render_views_en.py --model model/architecture.archimate --out views --check`: PASS.
- `git diff --check`: clean.
- `pnpm run lint:commits:last`: PASS.
- Independent review: Codex review rounds corrected v1/v2 runner facts, ADR-002 secrets boundary, and cross-ADR runner scope; final review was clean. Worker and Codex passes are recorded in §10; the coordinator consumes the handoff here.

Acceptance and handoff:
- Acceptance evidence: §1–§12. AC1 is partial but satisfies the issue's allowance for an explicit unresolved decision and confirmation plan: 10/10 ADRs have asserted authority and a confirmation path; 0/10 have independent per-ADR owner approval evidence. AC2 met (H1-H4 ports/readiness/completion/evidence/blockers). AC3 pass with consumer receipt coordinator-verified 2026-12-22.
- Handoff H1-H4: producers ADR authors/PR metadata/worker/hygiene validator; consumers this audit, the coordinator, and the repository hygiene/contract. Coordinator consumed the handoff and verified matching ports, exact revisions, blockers, negative paths, and review records. Consumer receipt: coordinator-verified 2026-12-22.
- Learning disposition: no skill change. Durable lessons recorded here. No `/learn` or `/refine` was needed for closure.
- Pending owner decisions: D1 ratify ADR authority or amend; D2 add ADR-008 revision history and correct the index title; D3 decide on an authority/change-control hygiene check; D4 leave merged PR summaries historical. These remain recorded; the closure does not resolve them.

Issue closure: #66 closed 2026-12-22 with `status:done` after this receipt.
