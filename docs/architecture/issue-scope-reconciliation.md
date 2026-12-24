# Issue scope and repository status reconciliation

- **Record type:** audit / reconciliation, not a decision and not an approval.
- **Issue:** #67 "1.4 Reconcile issue scope and repository status" (parent #59, programme #58).
- **Date:** 2026-12-22.
- **Base:** `main` at `9b08ce3` (PR #107 merged). Branch `docs/issue-scope-reconciliation-67`.
- **Sources read:** issue #67 and its body (including the owner-authorized correction of 2026-12-22), #58 and all three of its comments, #59, #64, #65, #66, #23, #39, #42–#48, #53, PR #54, #108, #109, #110, `README.md`, `docs/delivery-charter.md`, `docs/requirements/strictdoc/{decisions,traceability,handoff-contract}.md`, and the project board (project 1, 94 items).
- **Read method:** full bodies and comments via `gh issue view`; native parent/dependency edges via GraphQL `blockedBy`/`blocking`/`parent` (not prose); board status via `gh project item-list` and field metadata via `gh project field-list`.
- **Status of this record:** prepared for coordinator verification. #67 is not closed and no issue, label, scope, schedule, credential or production system was changed by this document.

## 1. Reconciliation mapping

Scope classes: **M** = modelling, **R** = research, **A** = ADR/decision record, **P** = programme/head, **REQ** = requirements deliverable, **AUD** = audit/decision reconciliation, **SPEC** = specification/authority record, **IMPL** = implementation, **VER** = verification, **PR** = pull request (not an issue).

| # | Title | State | Parent / children | Labels | Closure / verification evidence | Spec approval vs implementation verification | Scope |
|---|-------|-------|-------------------|--------|---------------------------------|-------------------------------------------|-------|
| 23 | Requirements: StrictDoc baseline approved | CLOSED | — ; children #24–#39 | `status:done`, `type:requirement` | Owner comment 2026-12-21T17:06:13Z: "approved the baseline as written"; PR #40 merged 17:47:17Z (per #64 evidence). No implementation artifact. | **Spec approval only.** Approves the document as written, which records `ADIQ-NFR-003` as `proposed`/blocked. Not approval of the quiet-day scenario and not implementation verification. | REQ / head |
| 39 | ADIQ-NFR-003: Quiet-day and catch-up handling | CLOSED | parent #23 ; no children | `status:done`, `type:requirement` | Closed 2026-12-21T17:00:25Z with **0 comments**. Body claims "Approved as part of the StrictDoc requirements baseline" and "no longer unverified" plus a "scenario test". No comment, test result or export supports that. | **Approval claim unbacked.** The requirement's text is a specification; the closure asserts implementation verification that was not performed or recorded. `DQ-005` is "approved for conflict recording; implementation blocked". | REQ / sub-issue |
| 42 | Business and Application Architecture modeling and handoff | CLOSED | — ; children #43–#48 | `step`, `type:workflow`, `status:done` | PR #49 and #51 merged; #43–#46 Done; owner comment 2026-12-21T21:26:16Z: "#43–#48 are complete; the parent is closed." | Modelling and handoff contract only. #42 explicitly excludes ADR-making and technology selection, so it is neither spec approval of ADRs nor implementation verification. | M / head |
| 43 | Model Business and Application elements and relationships | CLOSED | parent #42 ; blocks #44, #45 | `step`, `type:workflow`, `status:done` | Closed 18:51:49Z; model/validator evidence carried by #42/#46 and PR #49. | Modelling artifact; no spec approval and no runtime verification. | M |
| 44 | Create canonical documents and views | CLOSED | parent #42 ; blockedBy #43 ; blocks #46 | same | Closed 18:51:56Z; canonical docs + generated views per #42/#46. | Modelling artifact plus generated views (derived, not approval). | M |
| 45 | Create traceability matrix and handoff contract | CLOSED | parent #42 ; blockedBy #43 ; blocks #46 | same | Closed 18:51:56Z; produces the Business/Application handoff contract (`docs/architecture/business-application-handoff-contract.md`) and the traceability matrix (`docs/architecture/business-application-traceability.md`). The earlier ID `HANDOFF-STRAT-REQ-001` belongs to `docs/requirements/strictdoc/handoff-contract.md` and the strategic-model-to-requirements handoff, not this architecture slice. | **Specification artifact.** A contract is authored, not approved by implementation; its acceptance is completeness/review, not execution. | M / SPEC (handoff) |
| 46 | Update validator, skills, and CI/render localization; commit and open PR | CLOSED | parent #42 ; blockedBy #44, #45 ; blocks #47 | same | Closed 18:51:59Z; PR #49/#51 include validator, skills and localization changes. | **Implementation of tooling**, not of the edition; no product implementation verification. | IMPL |
| 47 | Architecture research and options analysis | CLOSED | parent #42 ; blockedBy #46 ; blocks #48 | same | Closed 21:24:00Z; research log and ADR template in PR #51; owner comment: "This research issue is Done; #48 owns the ADR decisions." | **Research.** Produces options/evidence, not a decision and not implementation verification. | R |
| 48 | Architecture decision records (ADRs) | CLOSED | parent #42 ; blockedBy #47 | same | Closed 21:26:15Z; six ADRs merged in PR #52 (`ceec2949`); owner comment: "accepted by the acting architect at the owner's request; owner review remains required for implementation and irreversible changes." | **ADR acceptance by the acting architect**, not owner ratification and not implementation verification. Owner review remains outstanding for implementation/irreversible changes. | A |
| 53 | Revisit architecture decisions with multi-provider AI, managed data, website, and audio scope | CLOSED | — ; no children | `step`, `type:workflow`, `status:done` | PR #54 merged as `d9a3738`; owner comment 21:40:29Z: "Implemented in PR #54… Merged." All 10 ADRs revised or added. | **Research + ADR revision.** Spec acceptance of revised ADRs by the acting architect; no implementation verification of the pipeline. | R + A |
| 54 | ✨ docs: revisit architecture decisions… (PR) | MERGED (PR, not an issue) | n/a; not on project 1 (all 94 board items are Issues) | none (PR) | PR merged `d9a3738`; Codex review completed and SonarCloud quality gate passed (PR #54 comments). | Delivery PR for #53's ADR revision. PR review/CI is **implementation/quality verification of a diff**, not spec approval and not publication. | PR / delivery |
| 58 | 📋 AI Daily Pipeline — process conformance and delivery improvement programme | OPEN | — ; children #59–#63, #85, #108 | `step`, `status:todo` | Three owner comments: closure protocol 07:10:07Z, execution started 07:46:49Z, coordinator correction 11:32:29Z. No closure; not all children closed. | Programme head. No spec approval and no implementation verification claimed. | P |
| 59 | 1. Reconcile product baseline and decision authority | OPEN | parent #58 ; children #64–#67 ; blocks #68, #60 | `step`, `status:todo` | No comments. Three children closed with coordinator receipts (#64–#66); #67 open. Head remains open by design. | Baseline reconciliation head; carries #64's decision record and #65/#66's spec/audit findings. No implementation verification. | P (1.x) |
| 64 | 1.1 Quiet-day decision and acceptance conflict | CLOSED | parent #59 ; blocks #67 | `type:workflow`, `status:done` | Worker evidence 08:57:07Z + coordinator closure 11:32:54Z; PR #107 `9b08ce3`; record `nfr-003-conflict-reconciliation.md`; `HLR-64-001`; independent review Review 7 PASS. | Decision reconciliation and conflict-recording spec. Quiet-day design/verification: **not assessable** (no approved exception/amendment). | AUD |
| 65 | 1.2 Reconcile release and scheduling authority | CLOSED | parent #59 ; blocks #67 | `type:workflow`, `status:done` | Worker evidence 08:20:04Z + coordinator closure 11:33:00Z; `release-and-scheduling-authority.md`; `HLR-65-001`; codex review PASS after corrections; AC-1/2/3 pass; consumer receipt coordinator-verified. | **Specification/authority record.** Not an executable release; release remains separately authorized. | SPEC |
| 66 | 1.3 Audit ADR authority and runner reversal | CLOSED | parent #59 ; blocks #67 | `type:workflow`, `status:done` | Worker evidence 08:04:18Z + coordinator closure 11:33:05Z; `adr-authority-audit.md`; codex rounds 1–4; AC1 met only via an explicit unresolved decision (F1) plus a confirmation plan; F1–F4 remain pending owner decisions. | **ADR authority audit.** No per-ADR owner approval exists; the audit explicitly declines to claim it. No implementation verification. | AUD / A review |
| 67 | 1.4 Reconcile issue scope and repository status | OPEN | parent #59 ; blockedBy #64, #65, #66 ; no children | `type:workflow`, `status:review` | This record; owner-authorized correction appended 2026-12-22. No closure; separate review pending. | **Audit of scope/status.** No implementation verification; this document does not approve any artifact. | AUD |
| 108 | Architecture correction — Retire SPEM and adopt executable phase contracts | OPEN | parent #58 ; no blockers ; children #109, #110 | `type:workflow`, `status:todo` | Owner-authorized correction 2026-12-22 (body). No work evidence yet; created 11:25:54Z. | **Architecture decision scope** (ADR to be recorded in #109). Not implementation verification; #108 must not be blocked by #58. | A / correction |
| 109 | CLOSED with ADR-011 accepted (2026-12-22); was OPEN when this table was written | parent #108 ; blocks #110, #96, #68 (historically) | `type:workflow`, `status:done` (closed) | ADR-011 accepted 2026-12-22. No migration evidence yet (that is #110). | **ADR/architecture decision record — accepted.** Approval is separate from migration verification in #110. | A |
| 110 | SPEM correction B — Verify migration completeness and retire SPEM | OPEN | parent #108 ; blockedBy #93, #79, #75, #104, #109 | `type:workflow`, `status:todo` | Created 11:26:26Z; no evidence yet. | **Verification** (implementation-verification class) of the migration; cannot pass before #109's ADR is accepted and its blockers close. | VER |

### Evidence notes that a one-line table would hide

- **#39 vs #23.** #39 closed six minutes before the owner's 17:06:13Z approval comment, and its body predates that approval. Even with the approval, the approval is of the baseline *as written*, which marks NFR-003 `proposed`/blocked. The closure's "no longer unverified" and "scenario test" are not supported by any comment, test output or export.
- **#66 AC1.** The acceptance criterion was "Each ADR has evidenced authority **or** an explicit unresolved decision and confirmation plan." The coordinator recorded AC1 as partial with F1 explicit and a plan. That satisfies the written criterion without asserting nonexistent per-ADR approval; the closure is defensible, but the residual owner decisions (F1–F4) are real and open.
- **#53 vs #54.** These are one work item and one delivery pull request, not duplicate issues. #54 is not on project 1; every board item is an Issue. The board count of 94 matches the 94 issues.
- **#108–#110.** A separate correction track under #58, not part of #67's deliverable. See §5.

### 1.1 Acceptance criteria mapping

The issue body as read contains three checkboxes; the execution brief adds two. All five are mapped.

| ID | Criterion (as written) | Where satisfied | Evidence | Status |
|----|------------------------|-----------------|----------|--------|
| AC1 | A reconciled mapping separates modeling, research and ADRs and distinguishes specification approval from implementation verification. | §1 mapping table (scope column: M/R/A/P/REQ/AUD/SPEC/IMPL/VER/PR); §2 claim table | 20 mapped rows; §2 separates spec acceptance from implementation verification and assigns `not assessable` where no implementation evidence exists | Document content complete; coordinator confirmation pending |
| AC2 | Record producer, consumer, matching work-product ports and exact revision, readiness/completion criteria, verification evidence and blockers. | §7 `HLR-67-001` | Producer/consumer; `WP-67-A`–`WP-67-E`; ports P1–P6; readiness/completion; verification evidence; blockers; negative path; content revision pinned to the adding commit with SHA in the #67 closure receipt; receipt pending | Document content complete; receipt pending |
| AC3 | Separate review confirms scope and evidence; record its result and consumer receipt or reason pending. | §9 | Independent review transcripts kept outside this artifact; §9.1–§9.3 results and dispositions; receipt pending with reason | Review results recorded through R3; receipt pending by design |
| AC4 | Proposed corrections name owners and dates; no rewrite without approval. | §4 | C1–C7 with owner/date and type; C1–C3 are proposals, C7 is a no-action finding, C4–C6 are completed board refreshes; no closed issue edited or reopened | Complete |
| AC5 | Closure evidence links each affected issue or record. | §1, §3, §6 | Every row cites its evidence; #20, #23, #39, #42–#48, #53, PR #54, #58, #59, #64–#67, #108–#110 are linked; board before/after and read-back recorded | Complete |

## 2. Specification approval versus implementation verification

These are different states and must not be substituted for one another.

| Claim | Where it appears | What it actually establishes | What it does **not** establish | Gate result |
|-------|------------------|------------------------------|--------------------------------|-------------|
| Owner approved the requirements baseline "as written" | #23 comment, 2026-12-21T17:06:13Z | The document text is accepted as the baseline, including `ADIQ-NFR-003` recorded as `proposed`/blocked. | That the quiet-day scenario was designed, tested or verified; that NFR-003 is implemented. | Spec approval: **pass**. Implementation verification: **not assessable**. |
| "Approved as part of the StrictDoc requirements baseline on 2026-12-21" + "no longer unverified" + "scenario test" | #39 body | Nothing verifiable: the line predates the approval and no test artifact exists. | Approval of NFR-003 as implemented; a passing scenario test; removal of any unverified status. | **fail** as a verification claim; the underlying requirement text remains as recorded. |
| ADRs "accepted by the acting architect at the owner's request" | #48 comment; #53/#54 | ADR records are accepted by the acting architect for decision-making, with owner review still required for implementation/irreversible changes. | Owner ratification of every ADR; implementation; runtime behavior. | Spec acceptance: **pass** (acting-architect authority, as recorded). Owner ratification: **unverified** — owner ratification of every ADR remains outstanding. Implementation verification: **not assessable**. |
| "AC-1/2/3 pass" for the release/scheduling authority record | #65 | The document meets its written acceptance criteria (boundary table, requirement audit, traceability). | That a release happened, that scheduling changed, or that CI published. | Spec acceptance: **pass**. Release assessment: **not assessable** — release authorization and performance are outside this record. |
| AC1 partial with F1 explicit + confirmation plan | #66 | The written criterion is satisfied by an explicit unresolved decision and a plan. | Per-ADR owner approval; closure of F1–F4. | Spec acceptance: **pass** (as written). Residual owner decisions: **unverified** — F1–F4 remain open. |
| ADR decision recorded (#109) | #109 scope | A decision record exists and is approved by the owner/acting architect per the ADR. | Migration completeness. | **satisfied** — ADR-011 accepted 2026-12-22 (CLOSED). Migration verification: **not assessable** until #110 and its blockers close. |
| Migration verified and SPEM retired (#110) | #110 scope | Independent verification of active references, replacements and graph health. | Anything before #109 and its blockers close. | **not assessable** until migration evidence exists. |

**Rule applied here:** a document acceptance result is never reported as implementation verification, and a spec approval is never reported as a publication or live check. Publication states remain Generated → Preview → Validated → Published → Verified; Preview is a non-live pre-release step and is not a published or verified release. Spec approval is a change-control state, not a publication state.

## 3. Supersession and closure evidence

- **#39 conflict (historic, preserved).** #39's approval/verification lines overstate the record. `DQ-005` is approved for conflict recording only; `ADIQ-NFR-003` is `proposed` and blocked. The correction is proposed in #64 and is **not applied**: #39 remains closed and unedited. Owner decision is required (see §4).
- **#47/#48 dependency prose.** Both bodies say "Blocked by #46". Native edges confirm #46 → #47 → #48, so the prose is accurate and no correction is needed.
- **#43–#46 dependency prose.** Prose matches native edges (#43 → #44/#45 → #46). No correction.
- **#53/#54.** Same work item and delivery PR; #54 is a PR, not an issue, and is absent from project 1. No duplicate issue exists.
- **#64–#66.** Each has a worker evidence comment, a coordinator closure comment, and PR #107 (`9b08ce3`) carrying the record. Their acceptance results differ deliberately: #64 conflict-recording PASS with quiet-day NOT_ASSESSABLE; #65 AC-1/2/3 PASS with no release claim; #66 AC1 pass-by-explicit-decision with F1–F4 open. These are recorded, not equalized.
- **#67.** No comments, no sub-issues, blocked only by #64–#66. It is a leaf audit under #59 and must not be closed by its worker.

## 4. Proposed corrections (no rewrite without approval)

C1–C3 are **proposals only**; C7 is a no-action finding, not a proposal; C4–C6 are completed project-field refreshes (board Status only, not issue edits) with observed before/after values and a read-back in §6. No closed issue was edited or reopened, and no owner-approved body edit exists. "Comment" means a new issue comment that preserves history; "owner-approved edit" means a body/status change only after written approval naming approver, date and scope.

| ID | Target | Proposed correction | Type | Owner / date | Status |
|----|--------|---------------------|------|--------------|--------|
| C1 | #39 | Replace "Approved as part of the StrictDoc requirements baseline on 2026-12-21" and "no longer unverified" with wording that records NFR-003 as `proposed`/blocked per `DQ-005`, and marks the scenario test as not performed. Keep the conflict-recording work. | **Comment only** (recommended option A); an owner-approved body edit is option B | `sjefsharp` / proposed 2026-12-22 by #64; decision pending | Proposed, not applied |
| C2 | #54 PR description | The merged PR summary describes ADR-008 as a self-hosted lifecycle decision, which overstates the clarification/tightening. | **No edit** (historical merged PR); record the nuance here and in the audit | `sjefsharp` / 2026-12-22 | Recorded, no action. Evidence pointer: ADR-008 title/header ("GitHub-hosted runner primary, self-hosted runner fallback") and #66 findings F2/F5; the owner's context question framed a possible reversal, but the record is hosted-primary with optional self-hosted fallback. |
| C3 | #58 title | 📋 prefix on the programme head vs numeric prefixes on its children. | **No edit** (cosmetic; history preserved) | — | No action |
| C4 | Project 1, #20 | Item has no Status although the issue is CLOSED with `status:done`. Set board Status to Done. | Project field refresh (not an issue edit) | `sjefsharp` / 2026-12-22 | **Applied** — blank → Done; read-back in §6 |
| C5 | Project 1, #108–#110 | Items have no Status although their issues are OPEN with `status:todo`. Set board Status to Todo. | Project field refresh | `sjefsharp` / 2026-12-22 | **Applied** — blank → Todo for each; read-back in §6 |
| C6 | Project 1, #67 | Board says In Progress while the label is `status:review` and the acceptance requires separate review. Set board Status to Review to match the label and the pending review; the coordinator moves it to Done on closure. | Project field refresh | `sjefsharp` / 2026-12-22 | **Applied** — In Progress → Review; read-back in §6 |
| C7 | #47/#48 and #43–#46 | None: prose dependency claims match native edges. | — | — | No action (no-action finding, not a proposal) |

No correction in this table changes an approved fact, a closed issue's state, or historical evidence.

## 5. #108–#110: separate correction track

Yes — #108–#110 are a **separate track**, not part of #67's deliverable and not a dependency of it.

- **#108** is a child of #58 (the programme head) and has no blockers; it is the correction head for retiring SPEM as a normative dependency and adopting executable phase contracts. Its scope explicitly preserves #64–#66 and PR #107.
- **#109** is the ADR/migration-boundaries child of #108; it is CLOSED with ADR-011 accepted (2026-12-22) and historically blocks #110, #96 and #68. **#110** is the independent verification/retirement child of #108 and is blocked by #93, #79, #75, #104 and (historically) #109.
- **Relationship to #67:** #67's owner-authorized correction tells the worker to "check historical supersession and closure evidence, including #39 conflict and the new correction #108" and to "see #108 and the updated #58 coordinator protocol". That makes #108 a **reference to read**, not a blocker. #67 is blocked only by #64–#66, and #108 is blocked by nothing. Neither blocks the other.
- **Why separate:** the SPEM retirement changes normative process dependencies, contracts and installed skills; #67 only audits the issue graph and records evidence. Running them together would let an unverified migration gate an audit, and would let an audit close a migration.
- **Audit status:** #108 and #110 are open, `status:todo`, with no work evidence yet; #109 is CLOSED with ADR-011 accepted (2026-12-22). They are outside #67's acceptance criteria except as references. If #109's ADR later changes a contract that #67 records, this document gets a new revision stating the change; closed issues and historical evidence are not edited retroactively (see the §11 revision rule).

## 6. Native graph and project status audit

### Native parentage (verified via GraphQL, not prose)

| Issue | Parent | Children / blocks | Notes |
|-------|--------|-------------------|-------|
| #58 | — | #59, #60, #61, #62, #63, #85, #108 | Programme head; no parent. |
| #59 | #58 | #64, #65, #66, #67; blocks #68, #60 | Head 1.x correct. |
| #64 | #59 | blocks #67 | Correct. |
| #65 | #59 | blocks #67 | Correct. |
| #66 | #59 | blocks #67 | Correct. |
| #67 | #59 | blockedBy #64, #65, #66 | Matches its Dependencies line. |
| #23 | — | #24–#39 | Requirements head. |
| #39 | #23 | — | Correct. |
| #42 | — | #43–#48 | Modelling head. |
| #43 | #42 | blocks #44, #45 | Correct. |
| #44 | #42 | blockedBy #43; blocks #46 | Correct. |
| #45 | #42 | blockedBy #43; blocks #46 | Correct. |
| #46 | #42 | blockedBy #44, #45; blocks #47 | Correct. |
| #47 | #42 | blockedBy #46; blocks #48 | Correct. |
| #48 | #42 | blockedBy #47 | Correct. |
| #20 | #13 | — | Closed; board Status blank (sync gap). |
| #108 | #58 | children #109, #110; no blockers | Correct; not blocked by #58. |
| #109 | #108 | blocks #110, #96, #68 | Correct per #58 correction. |
| #110 | #108 | blockedBy #93, #79, #75, #104, #109 | Correct per #110 and the #58 correction. |

Other edges checked and consistent with the #58 correction: #68 blockedBy #59 and #109 and blocking #69; #69 blocking #70, #71, #95 and #102; #75 blockedBy #73/#74 and blocking #110; #79 blockedBy #76–#78 and blocking #103/#110; #93 blockedBy #70/#92 and blocking #110; #104 blockedBy #103 and blocking #110.

**Findings:** no missing target edge from the #58 correction; no cycle; #108 is not blocked by its parent; no blanket global blocker; #67's blockers are exactly its stated dependencies. Historical #43–#48 prose matches native edges. Native graph shows **seven** children of #58 (#59–#63, #85, #108). #58's 07:46:49Z inventory (five heads #59–#63 and 21 leaves #64–#84) predates #85 (created 07:56:53Z) and #108 (11:25:54Z); it is a stale inventory, not a graph error. Recorded, not edited.

### Project 1 board

94 items, 94 issues, all of type Issue; PR #54 is not an item.

Before refresh (read at 2026-12-22 before any edit): 44 Done, 43 Todo, 3 In Progress, 4 blank. The four blanks were #20 (CLOSED) and #108/#110 (OPEN with `status:todo`); #109 was OPEN then and is CLOSED with ADR-011 accepted (2026-12-22) since.

| Item | Issue state | Label | Status before | Status after |
|------|-------------|-------|---------------|--------------|
| #20 | CLOSED | `status:done` | blank | Done |
| #108 | OPEN | `status:todo` | blank | Todo |
| #109 | OPEN | `status:todo` | blank | Todo |
| #110 | OPEN | `status:todo` | blank | Todo |
| #67 | OPEN | `status:review` | In Progress | Review |

**After refresh** (fresh `gh project item-list` read-back): 45 Done, 46 Todo, 2 In Progress, 1 Review, 0 blank. Each of the five values above was re-read individually and matched; no blank remains.

- #20: closed with `status:done` but no board Status — a sync gap, now Done.
- #108–#110: open with `status:todo` but no board Status — a sync gap at the 2026-12-22 board snapshot, now Todo. Note: #109 was OPEN with `status:todo` in this snapshot; it is CLOSED with ADR-011 accepted (2026-12-22) since, so this bullet's "open" is historical for #109.
- #67: board In Progress vs label `status:review` and a pending separate review — now Review; the coordinator moves it to Done on closure.

Refresh applied via `gh project item-edit` with Status field `PVTSSF_lAHOAOPtN84Bwh0hzhuduAk` (Todo `386bc842`, In Progress `eccfa672`, Review `fb76c9e9`, Done `402d6922`). Board Status is a view; issue state remains authoritative. A successful `item-edit` is not proof — the individual read-back is above.

## 7. SPEM handoff HLR-67-001

- **Producer:** #67 worker (this record). Exact revision: branch `docs/issue-scope-reconciliation-67`, base `9b08ce3`, content revision: the commit that adds this file; its SHA is recorded in the #67 closure receipt (comment of 2026-12-22) after that commit.
- **Consumer:** #67 coordinator closure, then #58 programme closure. Downstream readers (not consumers): #108–#110 graph verification and #59's baseline reconciliation, which may reference this handoff but do not consume it.
- **Work products:** `WP-67-A` reconciliation mapping (§1); `WP-67-B` correction register (§4); `WP-67-C` graph/board audit (§6); `WP-67-D` spec-approval vs implementation-verification analysis (§2); `WP-67-E` review and receipt record (§9).
- **Matching ports:**
  - **P1 scope** — issues/audits in scope: #23, #39, #42–#48, #53, PR #54, #58, #59, #64–#67, #108–#110. Out of scope: #60–#63, #68–#107, and all implementation work.
  - **P2 state/evidence** — issue state, labels, closure/verification evidence per row; `pass`/`fail`/`unverified`/`not assessable` only.
  - **P3 graph** — native parent and blockedBy/blocking edges as verified by GraphQL, plus board status values.
  - **P4 classification** — modelling / research / ADR / programme / requirements / audit / spec / implementation / verification / PR, and spec approval vs implementation verification.
  - **P5 correction governance** — proposed correction ID, owner, date, comment vs owner-approved edit, applied/not applied.
  - **P6 board refresh** — item number, before/after Status, field/option IDs, read-back result.
- **Readiness criteria:** full threads of every in-scope issue read; native edges read via GraphQL; board read back; no owner approval inferred; no closed issue rewritten.
- **Completion criteria:** every acceptance criterion of #67 has an evidence row; every proposed correction names owner/date and type; every affected issue/record is linked; the separate review result and consumer receipt (or reason pending) are recorded; the negative path is stated.
- **Verification evidence (outcomes):** `scripts/validate_hygiene.py` pass; `render_views_en.py --check` OK (generated views current and English); `git diff --check` clean; `pnpm run lint:commits:last` pass; board read-back matched all five refreshed items with 0 blank; fresh `gh issue view`/GraphQL reads confirmed the parent/dependency edges and the mapping rows. Independent review transcript kept outside this artifact.
- **Blockers:** none for this audit. Remaining owner decisions are not blockers to #67: C1 (#39 correction wording), F1–F4 (#66 ADR authority), and the #109 ADR approval. They are recorded, not gating.
- **Negative path:** if any row lacks evidence, the row is `unverified`, never `pass`; if a correction were applied without owner approval, the audit fails and stops; if a closed issue were reopened or edited to force consistency, that is a fail; if a spec approval were reported as implementation verification, that is a category fail; if the board refresh set a closed item to Todo or an open item to Done, that is a fail and is reverted with evidence.
- **Consumer receipt:** **pending** — no consumer has consumed HLR-67-001. #58 and #59 remain open; #108–#110 do not consume it. Reason: #67 is not closed and the coordinator has not verified.

## 8. Learning disposition

- **Mechanism:** no slash command was available/needed in this tool turn; no skill file was changed by #67.
- **Disposition:** **no durable skill lesson applied; project-specific record only.** The audit's reusable rules are already covered by `github-issue-interaction` (full-thread reading, no reaction-as-approval, closed-issue wording not authoritative, external review transcript, project-vs-issue sync). A new refinement would duplicate that guidance and would sit outside this audit's scope.
- **Candidate for coordinator decision at closure:** refresh the project-status section with the specific rule "a closed issue with a blank project Status is a sync gap; set Done and re-read; an open issue with a blank Status and `status:todo` is set to Todo." This is evidenced by C4–C6 but is project-specific enough that applying it now is not warranted.
- **Why skipped:** no new reusable procedure is represented; no skill diff or regression run was produced; inventing a lesson would violate the no-invention rule.

## 9. Review record and consumer receipt

### 9.1 Separate review — draft v1 (before the board refresh and before this record)

- **Reviewer:** independent review by a different agent/model (Codex CLI, `gpt-6-luna`, read-only sandbox), run 2026-12-22 against the draft before the board refresh and before this record existed.
- **Method:** the full draft was supplied as the review input; the reviewer used no tools or network. The transcript is kept outside this artifact (session scratch), not as a repository file.
- **Verdict:** **UNVERIFIED** — the draft asserted an applied board refresh and a §9.1 result that did not yet exist, and it did not enumerate or map the acceptance criteria.
- **Findings and dispositions:**

| # | Severity | Finding | Disposition |
|---|----------|---------|-------------|
| 1 | Major | §§6–7, §9 and C4–C6 claimed an applied board refresh and a §9 read-back that contained no results; status totals lacked before/after labels. | Accepted: the refresh was actually executed; a before/after table and after totals were added in §6; C4–C6 marked Applied; each value re-read individually. |
| 2 | Major | §7/§9 referenced a non-existent "§9.1"; no review result was recorded. | Accepted: this §9.1 records the result and dispositions; the reference is now valid. |
| 3 | Major | The claim that every acceptance criterion has an evidence row was not supported by a criterion-by-criterion mapping. | Accepted: §1.1 Acceptance criteria mapping added (AC1–AC5). |
| 4 | Moderate | "Every row is a proposal" conflicted with C4–C6 being applied; §11 said no board status changed. | Accepted: §4 intro separates proposals from completed refreshes; §11 states the refreshes were applied via `gh project item-edit` and recorded in §6. |
| 5 | Moderate | §5 and §11 stated different revision rules. | Accepted: a single revision rule was added to §11; §5 now points to it. |
| 6 | Minor | C2's ADR-008 characterization had no supporting wording or evidence pointer. | Accepted: evidence pointer added (ADR-008 title/header; #66 F2/F5). |

- **What the review confirmed as correct:** consistent separation of specification acceptance from implementation verification; the #39 conflict preserved; #53 distinguished from PR #54; #108–#110 recorded as a separate track; consumer receipt pending; no release, publication or production claim.

### 9.2 Confirming pass (revision R1 → R2)

- **Run:** independent review of the document after the §9.1 dispositions, same reviewer, read-only, no tools or network.
- **Verdict on R1:** **FAIL** — three findings and one ambiguity:
  - Major: §9.2 still said the result was "recorded below" with no result present; AC3 unsatisfied.
  - Moderate: §7 identified the producer only by branch/base, not an immutable revision, and its verification evidence had no outcomes; AC2 unsatisfied.
  - Minor: §9.1 pointed to an unnumbered "§1.1" heading.
  - Ambiguity: §7 named #108–#110 as downstream "users" while §5/§9 said they do not consume the handoff.
- **Dispositions in R2:** all four fixed — §9.2 now records this pass; §7 gives an immutable content blob plus check outcomes; the heading is numbered 1.1; §7 distinguishes consumers from downstream readers.
- **Final pass:** a third independent pass reviews R2. Its result is recorded in the commit that follows this text and referenced from #67 at closure; this document is not claimed clean until that commit exists.

### 9.3 Final pass (R2 → R3)

- **Run:** independent review of R2, same reviewer, read-only, no tools or network.
- **Verdict on R2:** **FAIL** — two majors and one minor:
  - Major (AC2): the exact content revision was still deferred to closure; the handoff must identify the immutable revision or its closure receipt.
  - Major (AC3): the review of R2 was not recorded; the AC3 status had to be updated.
  - Minor (C7): C7 was grouped with proposals although it is a no-action finding.
- **Dispositions in R3:** §7/§11 now pin the content revision to the commit that adds this file and point to the #67 closure receipt for its SHA; §9.3 records this pass; AC2/AC3 statuses are updated; C7 is removed from the proposal grouping.
- **Status:** R3 is the revision that carries this record. Its own commit SHA is the revision pin and is referenced from the #67 closure receipt; this document is not claimed clean beyond the findings recorded here until the coordinator confirms that receipt.

### Consumer receipt

- **Status:** **pending**.
- **Reason:** #67 is open for coordinator verification; #58/#59 are open; no consumer has read HLR-67-001. The receipt becomes coordinator-verified only after the coordinator records the result in #67 and closes it (or records an exact blocker).
- **What the coordinator must check:** the mapping rows against live issue state; the correction register against the no-rewrite rule; the graph/board read-back; the review transcript; and that no issue, label, scope, schedule, credential or production system changed outside this document.

## 10. Negative path

1. **Missing evidence** → the affected row is `unverified`; the audit is not `pass`.
2. **Approval inferred from a reaction or from a closed state** → forbidden; the row is `fail` for that claim.
3. **Spec approval reported as implementation verification** → category error; the audit is `fail`.
4. **Rewriting a closed issue without owner approval** → forbidden; if attempted, the audit is `fail` and the change is reverted.
5. **Board refresh that inverts state** (closed→Todo, open→Done) → `fail`; revert and re-read.
6. **Treating #108 as blocking #67, or #67 as blocking #108** → false dependency; `fail`, edge corrected only with authorization.
7. **Publishing a release or verification claim from this record** → forbidden; this record contains no release, publication or live-check claim.
8. **Silent scope creep** (editing #60–#63, #68–#107, skills, schedules, credentials) → out of scope; any such change is `fail` and reverted.

## 11. Change control and status

- This document changes no issue, label, scope, schedule, credential or production system. C4–C6 board Status refreshes were applied through `gh project item-edit` and are recorded in §6, not by editing any issue.
- #67 remains **OPEN** with `status:review` and `blockedBy` #64, #65, #66. Closure is the coordinator's, after the separate review and this record's verification.
- **Revision rule (single).** This document is versioned by git commit on `docs/issue-scope-reconciliation-67`. A correction to a mapped fact after this record is finalized is made in a new revision that states what changed and why, or in a coordinator-approved edit while #67 is open. Closed issues and historical evidence are never edited, reopened or reverted. §5's "new revision" is this rule, not an exception.
- Revision: the commit that adds this file; its SHA is recorded in the #67 closure receipt (comment of 2026-12-22) after that commit; base `9b08ce3`.