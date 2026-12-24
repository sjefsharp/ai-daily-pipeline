# Lifecycle and ownership mapping (issue #68)

- **Record type:** baseline mapping and ownership record, not a phase-contract definition and not an ADR.
- **Issue:** #68 "2.1 Define lifecycle and ownership" (parent head #60; programme #58).
- **Date:** 2026-12-22.
- **Author:** worker for #68 (acting architect / baseline mapping).
- **Revision inspected:** `main` at `5c7df5e` (PR #111 merged); branch `docs/lifecycle-ownership-68`.
- **Revision:** v9, superseding v8 `5dff877`, v7 `a237d1b`, v6 `71a0e97`, v5 `55f7fe5`, v4 `f987f1b`, v3 `57e3e41`, v2 `c94dc78`, v1 `5a1a2ba`. v1–v3 were reviewed independently; v4 applied the third review's remaining items and was reviewed again; v5 applied the fourth review's residuals and was reviewed again; v6 applied status/receipt text; v7 applied the sixth review's findings and corrections; v8 applied the seventh review's B6 and HLR-revision findings; v9 applies the eighth review's consumer-receipt consistency finding. The fourth through eighth review results and the v6–v9 dispositions are in §12.
- **Status:** closure receipt. #68 is closed by the coordinator after this receipt with B-68-1 recorded; this document does not itself close it.
- **Sources:** issue #68 and its comments (none at read time), #58 and all three comments, #59 and its coordinator closure comment, #67 and its closure, #60, #69, #71, #87, #108, #109, #110, #112, `docs/delivery-charter.md`, `docs/architecture/business-application-handoff-contract.md`, `business-application-decision-handoff.md`, `business-application-to-adr-contract.md`, `adr-authority-audit.md`, `issue-scope-reconciliation.md`, `docs/requirements/strictdoc/handoff-contract.md` and traceability, `model/architecture.archimate`, the installed `software-factory-meta` skill and its process-component/handoff references, and the `github-issue-interaction` skill.
- **Read method:** full issue bodies and comments via `gh issue view`; native dependency edges via GraphQL `blockedBy`/`blocking` (not prose); fresh state read-back before writing; model inventory via XML parse; checks via the repository scripts; independent review by a separate agent (Codex CLI, §12).
- **No-rewrite rule:** this document does not edit any issue, label, board item, ADR, model, requirement, skill, schedule, credential or production system. Closed issues and historical evidence are not rewritten.

## v10 amendment (2026-12-24, post-closure reconciliation)

#68 was closed by the coordinator before this amendment; per the no-rewrite rule and the revision rule (§15, line 446), this is a new revision that states what changed and why rather than editing the closed v9 live sections.

- **Live status of #109:** as of 2026-12-24, #109 is CLOSED with ADR-011 accepted (ADR-011 accepted 2026-12-22; owner approval recorded in #109; closure record PR #116 merged as 6c682d9). §1 and the §2 #109 table row reflect this CLOSED/accepted status (doc-hygiene correction).
- **Historical/superseded sections:** §9, the §2 Native-graph-#68 row, B-68-1, the readiness/completion/blockers/consumer-receipt entries in §10 (HLR handoff, not §11), the failure-code rationale, and the closure receipts (line numbers as of v9: §9 L240, B-68-1 L246, §10 entries L286–292, failure-code L314, closure receipts L403–405 and L453) recorded #109 as OPEN/not accepted. That was accurate at v9 time (2026-12-22, before #109 closed). These sections are retained as historical evidence but are SUPERSEDED for the live status: #109 is now CLOSED/accepted, so B-68-1's "not accepted" condition no longer holds as a live blocker for new phase-contract semantics. The closure receipts remain historical and are marked as such.
- **Effect:** the internal contradiction (§1/§2 #109 row CLOSED/accepted vs §9/§2 OPEN/not accepted) is resolved by this amendment: the live status is CLOSED/accepted; the v9 sections are historical/superseded. No v9 live section was edited or reverted.
- **Revision metadata:** the header (L8) and §15 (L455) still read "v9 ... current closure receipt"; they are superseded by this v10 amendment (not edited, per the no-rewrite rule).
- **Revision:** v10, superseding v9. The adding commit SHA is recorded in the PR #174 follow-up record (not embedded here to avoid a self-reference paradox).

## 1. Why this is a baseline mapping, not new phase-contract semantics

The owner-authorized correction on #68 (2026-12-22) says to use #109's accepted architecture decision before introducing new phase-contract semantics, and to separate the reusable factory lifecycle from the AI Daily runtime. **#109 is CLOSED with ADR-011 accepted** (2026-12-22, ADR-011 retires SPEM as normative; the phase contracts are canonical). Therefore this document does the bounded work that is permitted now: it maps the lifecycle and ownership that already exist, records the exact blocker for any new phase-contract semantics, and defines no new normative ports, gate semantics, DoR/DoD, process-component IDs or model elements.

Identifiers in this document are deliberately split:

- `DOC-68-xx` — a document inventory index for a work product described here. It is **not** a contract port and has no normative status.
- No handoff scope IDs, port IDs, required/optional flags, DoR/DoD or gate rules are created by this document. Those belong to the canonical contract owner (#69) and await the accepted #109 decision. HLR-68-001 uses work-product names and the blockers listed there.

The exact blocker is recorded in §9 and in HLR-68-001's blockers.

## 2. Dependency and state evidence (fresh read-back at 2026-12-22)

| Item | State / evidence | Effect on #68 |
|---|---|---|
| #68 | OPEN; labels `type:workflow`, `status:review`; 0 comments; body includes the owner-authorized correction | This record is its worker evidence; coordinator verification and closure remain |
| #59 | CLOSED at 2026-12-22T12:51:04Z; `status:done` (plus a stale `status:todo` label); coordinator closure comment 2026-12-22T12:51:00Z: #64–#67 closed, PR #111 merged as `5c7df5e`, HLR-67-001 consumed, checks green, review threads resolved, "The #59 handoff to #60 is satisfied" | First #68 blocker satisfied. It is a coordinator closure and baseline reconciliation, not implementation verification of #68 |
| #67 | CLOSED at 2026-12-22T12:50:53Z; `status:done`; its reconciliation record said OPEN/`status:review`, which was a snapshot before closure | Not a #68 dependency. Recorded so the snapshot is not mistaken for live state |
| #109 | CLOSED with ADR-011 accepted (2026-12-22); was OPEN when this table was written | Context for the correction; accepted ADR-011 retires SPEM as normative. No longer a #68 blocker |
| #108 | OPEN; parent #58; children #109/#110; no blockers | Context for the correction; not a #68 blocker |
| #110 | OPEN; blocked by #93/#79/#75/#104/#109 | Migration verification; not a #68 blocker by itself |
| #112 | OPEN; APMX research, no adoption decision | Not a #68 blocker and not evidence of any contract decision |
| Native graph #68 | `blockedBy`: #59 (CLOSED), #109 (OPEN); `blocking`: #69 (OPEN) | One satisfied dependency, one open blocker; #68 blocks #69 |
| Native graph #109 | `blocking`: #110, #96, #68; no blockers | #109 is a prerequisite for #68, #96 and #110; the edge is one-directional |

Reading rule: a `blockedBy` edge is execution guidance, not approval. A closed blocker is not an approval of the dependent issue's scope, and an open blocker is not evidence that work is impossible.

Observation (no action): #59 carries both `status:todo` and `status:done`, and #67's record says OPEN while live state is CLOSED. Both are historical/snapshot issues. Correcting them would edit closed issues or records without owner approval, so they are recorded here, not changed.

## 3. Profiles and separation of responsibilities

The factory lifecycle is reusable and product-agnostic. The AI Daily runtime applies it to one product. The project profile owns scope, approvals and this repository. Mixing the three is the main failure mode this mapping is meant to prevent.

| Profile | Owns | Does not own | Representative artifacts | Change authority |
|---|---|---|---|---|
| **Product profile — AI Daily Intelligence** | The edition product: readable edition plus internal technical audit; source rings, language, editorial gates, accessibility and audience rules as a workflow profile; the acceptance of one edition | Process definition, stage semantics, tool/runtime choice, factory mechanics, repository scope | Brief and acceptance criteria, StrictDoc baseline and traceability, edition, audit, run record | Owner `sjefsharp`; domain/profile changes are a workflow-profile change with approval |
| **Factory profile — reusable software factory** | The stage structure, process components and their descriptive inputs/outputs, handoff contracts, gate result vocabulary, review separation, commit/PR hygiene, model and view checks; a product-independent path | Product content, domain rules, editorial gates, this repository's issue graph, scope or schedule | `software-factory-meta` and its references/templates, delivery charter stages, reusable contracts and checks | Factory changes are reusable-procedure changes; they need evidence, a skill diff/regression check, and owner approval for scope |
| **Project profile — this repository and programme #58** | Scope, issue graph and dependencies, branch/main policy, ArchiMate model, StrictDoc baseline, ADRs, docs, project board, credentials and production boundaries | Product editorial decisions, factory internals, another project's rules | #58/#59/#60 issues, `model/architecture.archimate`, StrictDoc files, `docs/architecture`, ADRs, `views/`, project 1 | Owner; scope, schedule, hosting, credentials and publication changes need explicit authorization |

Separation matrix (this is a responsibility split, **not** a set of directed dependency edges; it contains no cycle):

| From | Provides to | Consumes from | Boundary rule |
|---|---|---|---|
| Project profile | Factory profile: workflow profile, domain rules, scope, authority, schedule, credentials boundaries | Factory profile: stage/component structure, checks, review separation | Factory internals do not decide product scope; product rules do not redefine a stage |
| Factory profile | Product profile: reusable stages, components, descriptive inputs/outputs, contracts, checks | Project profile: scope, authority, profile values | Any change to factory artifacts is re-checked and re-verified |
| Product profile | Project profile: acceptance, domain rules, edition/audit scope, publication intent | Factory profile: reusable lifecycle and acceptance guidance | Acceptance is product-owned; process definition is factory-owned; neither approves its own output |

Boundary rules:
1. The factory profile supplies *how work is structured and checked*; the product profile supplies *what this product is*; the project profile supplies *what is authorized here*.
2. A factory rule that hardcodes newsletter specifics is out of place; a product rule that redefines a stage is a product-profile change, not a factory change.
3. No profile may approve its own output. Acceptance of a product edition needs the owner or an authorized reviewer; acceptance of a reusable procedure needs evidence plus a separate review; acceptance of a repository scope change needs the owner.
4. The ArchiMate model describes strategic intent and the Business/Application design. It is not an execution engine and does not own delivery phases. This mapping therefore lives in the document/issue layer, not in new model elements.

## 4. Existing lifecycle baseline: phases, activities, tasks and uses

### 4.1 Phases (charter stages)

These are the factory's stage structure from `docs/delivery-charter.md`. They are not product phases and they are not new contracts; this table only names and classifies what already exists.

| Phase | Purpose | Existing outputs | Gate vocabulary | Product runtime note |
|---|---|---|---|---|
| 1 Intake | Turn an idea or news brief into a brief with audience, purpose, channel, constraints, success criteria, risks, non-goals | Brief, acceptance criteria | pass/fail/unverified/not assessable | First input is a day's news brief or an editorial brief; the scheduled task must not create new daily files |
| 2 Specification | Turn the brief into testable requirements, separating product requirements from delivery requirements | Requirements baseline, traceability, definition of done | same | StrictDoc baseline is the managed requirements baseline; `ADIQ-NFR-003` is proposed/blocked |
| 3 Architecture and design | Structure, delivery target, data/content model, build path, UX and trade-offs | Architecture note, design note, model, canonical docs, views, traceability | same | `ADIQ-FUNC-011` (spoken) is approved but deferred and not designed for delivery |
| 4 Work breakdown | Split work into scoped, estimable, assignable, verifiable work packages | Work packages with inputs, outputs, dependencies, checks | same | Work packages must not expand scope or introduce unpublished delivery |
| 5 Implementation | Build the minimum viable product in an isolated workspace | Working software, build report | same | No autonomous system changes; credentials stay out of the repository |
| 6 Verification and validation | Deterministic checks plus a separate review for meaning, correctness and risk | Check results, build/test evidence, review note | same, one result per gate | Absence of error is not PASS; `ADIQ-CON-002` requires explicit results |
| 7 Release | Preview, verify preview, deploy to the live target when authorized, verify live, roll back if needed | Deployment/preview record, live check, rollback record | same | For the scheduled task, Release is build/preview/verify only; external publishing is a separate authorized action (`ADIQ-NFR-001`, `ADIQ-CON-001`) |
| 8 Operate | Monitor, record issues, feed lessons back into brief, checks and customizations | Operations note, next actions, feedback | same | Feedback enters a new cycle with a fresh baseline; it does not retroactively change an approved edition |

Publication states remain distinct from gate results: Generated → Preview → Validated → Published → Verified. A preview is not a published or verified release. This document contains no publication or live-check claim.

### 4.2 Activities, tasks, uses, boundaries and vocabulary

- **Phase:** a charter stage with an entry and exit purpose. It is a container, not a work package.
- **Activity:** a named process with one internal process (per the skill's process-component rule). In this baseline, the eight phases are activities at the factory level; the Business/Application processes are activities at the product level.
- **Task:** a discrete, scoped piece of work inside an activity, with inputs, outputs, an owner and a check. Work packages in phase 4 are the task-level unit.
- **Use:** a composition reference: a component or activity is applied inside a larger process. It is not a duplicate definition. The skill's `Process Component Use` pattern applies.
- **Boundary:** a point where accountable ownership changes or a work product crosses between activities, and where readiness/completion could be mistaken for done. An influence relationship is not a boundary: it is a model relation, not an ownership change or a handoff with readiness/completion.
- **Role:** a responsibility holder, not a tool. A role card states goal, inputs, tools, constraints, output schema, done condition and escalation.
- **Work product:** a named artifact with a type, a producer, a consumer, and readiness/completion criteria and evidence. In this baseline, work products are named from existing artifacts; no new port IDs or required/optional flags are assigned.
- **Process component:** a black-box, replaceable unit with exactly one internal process and explicit inputs and outputs. This baseline describes existing components; it does not define new ones.

### 4.3 Product-level activities (existing model)

The ArchiMate model already contains three Business Processes and five Application Components. They are product runtime activities, not delivery phases. The table states only relationships present in the model.

| Activity (model ID) | Type | Model relationships (present) | Inputs supported by the model | Outputs supported by the model |
|---|---|---|---|---|
| Discover and Filter News (`id-3e89db7b-e33d-4dd5-9b97-a639f3d44303`) | BusinessProcess | feeds Compose and Gate Edition; receives Source Ledger (feeds), Discovery Runner (serves), Eligibility Window (serves) | Source Ledger, discovery results, eligibility window | Discovered/filtered candidate set, source ledger entries |
| Compose and Gate Edition (`id-7c702ffe-6d2e-4c60-9ce8-6a4b921a8df9`) | BusinessProcess | realizes Daily Edition; receives Discover and Filter News (feeds), Fact Dossier (accesses); influenced by four requirements | Candidate set, Fact Dossier, influencing requirements | Composed/gated edition content that realizes Daily Edition |
| Review and Approve Edition (`id-12070de3-1ec4-4911-9416-ec7f6c6f2e47`) | BusinessProcess | realizes Evidence Audit; accesses Gate Decision; served by Technical Audit; influenced by two principles/constraints | Gate Decision, Technical Audit result, composed edition (inferred handoff, not a modeled relationship) | Approval/rejection result; Evidence Audit realization evidence |
| Discovery Runner (`id-ef99255f-7fe1-4cd2-93f1-9785f2b6be95`) | ApplicationComponent | realizes Discovery Service; serves Discover and Filter News | Discovery sources/rules per its canonical doc | Discovery execution and results |
| Edition Builder (`id-4eef2c91-af90-4baf-aead-2a5b07f2d4b9`) | ApplicationComponent | realizes Edition Service; serves Compose and Gate Edition; accesses Edition Draft | Composed content, edition draft | Built edition artifact |
| Eligibility Window (`id-d4da1bf0-cd9c-486e-a7f5-be7d7316c036`) | ApplicationComponent | realizes Eligibility Service; serves Discover and Filter News | Publication/first-disclosure timing | Eligibility decision/window |
| Novelty Gate (`id-4f48d4ea-80ff-4104-8fcd-6c05b35ec347`) | ApplicationComponent | realizes Novelty Service; serves Compose and Gate Edition; accesses Gate Record | Candidates, prior material | Novelty/gate result and gate record |
| Technical Audit (`id-085a163b-32fd-45c5-b2b0-4b6ee09db3d9`) | ApplicationComponent | realizes Audit Service; serves Review and Approve Edition; accesses Gate Record | Edition, gate record, evidence | Technical audit result and evidence |

**Model gap recorded, not invented:** the model contains no typed relationship from Compose and Gate Edition to Review and Approve Edition, and no relationship carrying the Gate Decision into Compose. The composed-edition and gate-decision handoffs are therefore **inferred runtime handoffs**, not model facts. They are labeled as such wherever used and are not presented as modeled ports.

These mappings are descriptive only. They do not add elements, change the model, or imply that a delivery phase is modeled.

## 5. Roles

Role cards are versioned and state goal, inputs, tools, constraints, output schema, done condition and escalation. Suggested roles come from the charter; deterministic code owns scheduling, file writes, checks and indexing; agents own ambiguous judgment.

| Role | Profile | Accountable for | May not own | Evidence |
|---|---|---|---|---|
| Owner `sjefsharp` | Project (+ product approval) | Scope, approvals, schedule, hosting, credentials, publication, change control | Drafting a decision and calling it approved | Written approval with approver, date and scope, or an explicit deferral |
| Intake editor | Factory/Product | Brief, audience, purpose, channel, constraints, success criteria, risks, non-goals | Changing scope after intake without change control | Brief and testable acceptance criteria |
| Requirements editor | Factory/Product | Requirements, types, statuses, source traces, acceptance criteria, verification methods | Approving requirements as a substitute for owner approval | StrictDoc baseline and traceability; status per UID |
| Architect | Factory/Product | Structure, delivery target, data/content model, build path, trade-offs, ADR boundary | Choosing an unauthorized technology or inventing scope | Architecture note/design note, model validation, traceability, ADR checks where decisions arise |
| Designer | Factory/Product | Information architecture and UX, accessibility and standalone clarity | Changing product requirements | Design note, accessibility/structure checks, review |
| Implementer | Factory/Product | Isolated build, working software, build report, no secrets or unauthorized changes | Self-certifying the result as verified | Build/test logs, diff, inventory/external-action checks |
| Reviewer | Factory (independent) | Separate review of scope, evidence, correctness and risk; gate result where judgment is needed | Implementing the same change and reviewing it as independent | Review note/transcript with findings and dispositions |
| Release operator | Factory/Project | Preview/deployment record, live check when authorized, rollback state, honest publication state | Publishing without authorization or a live check | Deployment record, live check, rollback record; or exact blocker |
| Deterministic check runner | Factory | Scheduling, file writes, checks, indexing; explicit pass/fail/unverified/not assessable | Substituting judgment for a check | Command output, exit code, evidence path |
| Coordinator | Programme | Verification of worker evidence, handoff consumption, board/status reconciliation, closure record | Closing on a worker's self-asserted pass | Closure receipt with exact revision, checks, review, handoff, learning disposition |
| Hermes runtime adapter | Factory | One runtime adapter behind a tool-independent interface | Hardcoding one model or agent product as the only path | Adapter evidence; other runtimes use the same interface |

Model roles are separate from pipeline roles. The model has `Reader` and `Engineer` as BusinessActors and `Editor`/`Reviewer` as BusinessRoles, with `Editor` assigned to Compose and Gate Edition and `Reviewer` assigned to Review and Approve Edition. Those are product/business roles. The pipeline roles above are delivery responsibilities. Do not collapse them.

Separation rule: the Implementer must not be the sole Reviewer. The same model reviewing its own draft is not independent validation. A separate review is required wherever judgment, scope or acceptance is decided.

## 6. Work products (document inventory, not contract ports)

These are named from existing artifacts. `DOC-68-xx` is a document index for this record; it is not a port, and no producer/consumer identifier is asserted.

| DOC | Work product | Type | Producer (existing role) | Consumer (existing role) | Current artifact | Status |
|---|---|---|---|---|---|---|
| DOC-68-01 | Brief and acceptance criteria | Brief/plan | Intake editor | Requirements editor, Architect | Charter scope; per-edition brief when one exists | Existing pattern; not all briefs committed |
| DOC-68-02 | Requirements baseline and traceability | Requirements | Requirements editor | Architect, Implementer, Reviewer | `docs/requirements/strictdoc/ai-daily-intelligence-requirements.md`, `traceability.md` | Approved baseline as written; `ADIQ-NFR-003` proposed/blocked |
| DOC-68-03 | Architecture note and design note | Design note | Architect, Designer | Implementer, Reviewer | `docs/architecture/` slice docs and canonical element docs | Existing; no separate first-slice note file |
| DOC-68-04 | Work packages | Work plan | Architect (with owner approval) | Implementer, Coordinator | Issue graph and issue bodies | Existing graph pattern; not a single work-package artifact |
| DOC-68-05 | ArchiMate model and canonical element/relationship docs | Model/spec | Architect | Research, ADR, Implementer, Reviewer | `model/architecture.archimate`, `docs/architecture/business|application/` | 42 elements, 45 relationships, 9 diagram models; approved elements |
| DOC-68-06 | Views | Generated projection | Renderer | Readers, reviewers | `views/*.md`, `views/html/` | Derived; not a source of truth |
| DOC-68-07 | Traceability matrix (requirements to model) | Traceability | Architect | Reviewer, Implementer, ADR | `docs/architecture/business-application-traceability.md` | Existing; `ADIQ-NFR-003` not modeled/blocked |
| DOC-68-08 | ADR records and index | Decision record | Architect (acting), owner approval | Implementer, Reviewer, Release | `docs/architecture/adr/` | 10 ADRs; per-ADR owner approval is a known gap recorded in #66 |
| DOC-68-09 | Handoff contracts (strategy→requirements, B/A→ADR, decision, research) | Contract | Producer phase | Consumer phase | `docs/requirements/strictdoc/handoff-contract.md`, `docs/architecture/business-application-*-contract.md`, `business-application-decision-handoff.md` | Existing; `HANDOFF-STRAT-REQ-001` is the strategic→requirements contract |
| DOC-68-10 | Process component contracts | Contract | Factory steward | Consumers | `software-factory-meta` references/template | Existing skill references; not project-canonical |
| DOC-68-11 | Edition draft | Product artifact | Implementer/Editor | Reviewer, Release | Edition output when generated | Per-edition; not a committed baseline |
| DOC-68-12 | Internal technical audit | Audit | Implementer/Technical Audit | Owner, Reviewer | Audit output for the edition | Per-edition; separate from public content |
| DOC-68-13 | Build/test/check results | Evidence | Deterministic runner | Reviewer, Release | CI logs and local check output | Existing tooling; per-run |
| DOC-68-14 | Separate review note | Review evidence | Reviewer (independent) | Coordinator, Owner | Review transcript/note | Required for judgment gates; not yet a single committed artifact for #68 |
| DOC-68-15 | Deployment/preview record | Deployment record | Release operator | Release/Operate | Preview deployment record when applicable | Per-release |
| DOC-68-16 | Live check | Verification evidence | Release operator | Owner, Coordinator | Live URL/feed check result | Per-release; required before "verified" |
| DOC-68-17 | Run record | Run record | Coordinator/worker | Owner, next cycle | Run record with stage and gate outcomes | Per-run; the pattern exists in #64–#67 records |
| DOC-68-18 | Issue/board record | Process record | Coordinator | Owner, next cycle | Issues, labels, project Status | Existing; issue state is authoritative over board |
| DOC-68-19 | Operations note and next actions | Operations note | Operate owner | Next cycle Intake | Per-cycle note when produced | Existing pattern |

Replacement is not defined by this document; a real component replacement would be handled by the owning factory skill with its own re-check and re-verification rules. No replacement is made here.

## 7. Process components and uses

Existing components are used, not redefined. The skill's pragmatic rule applies: contract only components with non-obvious boundaries, and keep each contract to the existing artifacts. The tables below are descriptive inventories drawn from existing canonical documents; they are not new normative contracts.

| Component | Profile | Internal process | Inputs (readiness, per existing docs) | Outputs (completion, per existing docs) | Re-verification |
|---|---|---|---|---|---|
| Intake | Factory | Turn a brief/idea into a scoped brief with acceptance criteria | Brief or news brief, audience, purpose, channel, constraints, success criteria, risks, non-goals | Brief and acceptance criteria, testable and non-goals stated | Same artifacts; re-verify |
| Specification | Factory | Turn the brief into testable requirements | Brief/acceptance criteria, scope profile | Requirements baseline, traceability, DoD | Same artifacts; re-verify |
| Architecture and design | Factory/Product | Structure, delivery target, data/content model, build path, UX, trade-offs | Approved requirements, constraints, strategic intent, scope | Architecture/design notes, model/docs/views, traceability | Same artifacts; re-verify |
| Work breakdown | Factory | Split work into scoped, estimable, assignable, verifiable packages | Architecture/design, constraints, acceptance criteria | Work packages with inputs/outputs/dependencies/checks | Same artifacts; re-verify |
| Implementation | Factory/Product | Build the minimum viable product in isolation | Approved work packages, requirements, constraints, credentials policy | Working software, build report | Same artifacts; re-verify |
| Verification and validation | Factory | Deterministic checks plus separate review | Build artifact, checks, requirements/acceptance, scope | Check results, review note, gate results | Same artifacts; re-verify |
| Release | Factory/Project | Preview/verify, deploy when authorized, live check, rollback | Validated artifact, target, authorization, rollback path | Deployment record, live check, rollback record | Same artifacts; re-verify |
| Operate | Factory/Project | Monitor, record issues, feed lessons | Live/edition result, issues, prior run record | Operations note, next actions, feedback | Same artifacts; re-verify |
| Discover and Filter News | Product | Discovery, filtering, source ledger, eligibility | Sources, rules, eligibility window, ledger | Filtered candidate set, ledger entries | Same artifacts; re-verify |
| Compose and Gate Edition | Product | Compose content, apply gates, build edition | Candidates, Fact Dossier, influencing requirements (per model) | Composed/gated edition, Daily Edition realization | Same artifacts; re-verify |
| Review and Approve Edition | Product | Review, audit, approve/reject with evidence | Gate Decision, Technical Audit result, composed edition (inferred) | Approval/rejection result, Evidence Audit realization | Same artifacts; re-verify |
| Discovery Runner / Edition Builder / Eligibility Window / Novelty Gate / Technical Audit | Product/Application | Execute the application component behavior | Component inputs as specified in their canonical docs | Component results/services | Same artifacts; re-verify |

Uses (composition, not duplication). `U-09`–`U-11` are runtime handoffs; the last is **inferred/unmodeled** per §4.3.

| Use | Applied inside | Producer component | Consumer component | Work-product value |
|---|---|---|---|---|
| U-01 | Edition delivery cycle | Intake | Specification | Brief and acceptance criteria (DOC-68-01) |
| U-02 | Edition delivery cycle | Specification | Architecture and design | Requirements baseline and traceability (DOC-68-02) |
| U-03 | Edition delivery cycle | Architecture and design | Work breakdown | Model/docs/views and traceability (DOC-68-05/07) |
| U-04 | Edition delivery cycle | Work breakdown | Implementation | Work packages (DOC-68-04) |
| U-05 | Edition delivery cycle | Implementation | Verification and validation | Edition draft and check results (DOC-68-11/13) |
| U-06 | Edition delivery cycle | Verification and validation | Release | Review note and gate results (DOC-68-14) |
| U-07 | Edition delivery cycle | Release | Operate | Deployment/preview and live check (DOC-68-15/16) |
| U-08 | Next cycle | Operate | Intake (new baseline) | Operations note and next actions (DOC-68-19) |
| U-09 | Product runtime | Discover and Filter News | Compose and Gate Edition | Candidate set and ledger entries |
| U-10 | Product runtime | Compose and Gate Edition | Review and Approve Edition | Composed edition (inferred; no modeled relationship) |
| U-11 | Product runtime | Technical Audit | Review and Approve Edition | Audit result and evidence (modeled: serves) |

A Use is valid only when the producer's outputs are ready and the consumer's entry criteria are met. A Use does not create a new dependency: it names an existing edge. For U-10 the edge is inferred, not existing, so it is a recorded gap rather than a valid use of a modeled relationship.

## 8. Meaningful boundaries: one owner, scope, entry and exit

"Meaningful" means a real handoff where accountable ownership changes or a work product crosses between activities, and where readiness/completion could be mistaken for done. Each boundary has one accountable owner. Entry criteria are preconditions the consumer may check; exit criteria are the producer's completion conditions. Neither is a file-existence test. Each row includes the evidence/check that makes the condition auditable.

| ID | Boundary | Owner | In scope | Out of scope | Entry criteria (checkable) | Exit criteria (checkable) | Evidence / check | Cycle check |
|---|---|---|---|---|---|---|---|---|
| B1 | Intake → Specification | Intake editor | Brief, audience, purpose, channel, constraints, success criteria, risks, non-goals; testable acceptance criteria | Scope expansion beyond the brief; domain-rule changes | Brief exists; acceptance criteria are atomic/testable; non-goals and scope explicit; no open scope question that would change the brief | Criteria verified testable; sources/constraints recorded; no orphan items | Brief + acceptance-criteria check (atomic/testable/non-goals); intake record | None; forward edge |
| B2 | Specification → Architecture and design | Requirements editor | Requirements baseline, statuses, source traces, acceptance criteria, verification methods, constraints, deferred/blocked items | Requirement wording changes after approval without change control | Baseline exports; every in-scope UID has type/status/trace/acceptance/verification; deferred/blocked items explicit; no approved scope question unresolved | Baseline audit passes or blocked items explicitly listed; traceability current | StrictDoc export exit 0 + traceability audit (per-UID fields, no duplicates/orphans); blocked list | None; forward edge |
| B3 | Architecture and design → Work breakdown | Architect | Architecture/design notes, model, canonical docs, views, traceability, ADR boundary status where decisions arise | Technology selection outside an accepted ADR; scope expansion | Requirements/constraints stable; model validates or gaps explicit; traceability current; proposed ADRs not treated as accepted | Model/docs/views current; traceability complete for in-scope items; ADR boundary checks pass where applicable | Strategic-model validator strict + link/view checks + render --check + traceability current; ADR boundary check where applicable | None; forward edge |
| B4 | Work breakdown → Implementation | Architect | Work packages with inputs, outputs, dependencies, checks, and acceptance | Scope expansion; new requirements; unauthorized technology | Each package has inputs/outputs/checks/dependencies recorded; dependencies ordered; no orphan package | Each package meets its recorded acceptance; no orphan work | Work-package register check (fields present, dependency order, no orphan) plus per-package acceptance | None; forward edge |
| B5 | Implementation → Verification and validation | Implementer | Working software, build report, tests/checks, change evidence, no secrets, no unauthorized changes | Claiming verification from a green build alone | Build succeeds or the failure is the result being reported; artifact is the exact revision; checks are the agreed set; no secrets/unauthorized changes | Build/test results recorded; artifact identity/revision recorded; no unrecorded external actions | Build log + test output + artifact revision/hash + inventory/external-action check | None; forward edge |
| B6 | Verification and validation → Release | Reviewer | Deterministic check results, separate review, gate results, evidence gaps, blockers | Changing the artifact after review without re-review; treating a preview as published | Required checks ran with results; independent review recorded or its absence explicit; each gate has one of the four values; blockers/gaps listed | Every required gate has a result; review findings/dispositions recorded; no known critical defect; a known critical defect blocks Release completeness unless an owner-approved charter amendment records the exception | Check results per gate + independent review note with findings/dispositions + defect-status check | None; forward edge |
| B7 | Release → Operate | Release operator | Deployment/preview record, live check when authorized, rollback state, publication state | Unauthorized publishing; treating a check as a live verification | Artifact validated; target and rollback path known; authorization recorded where required; live check capability available | Deployment record matches artifact revision; live check result recorded when claimed; rollback path documented/tested; honest state (Generated/Preview/Validated/Published/Verified) | Deployment record with artifact revision + live check output + rollback test/documentation | None; forward edge |
| B8 | Operate → next Intake | Coordinator | Operations note, issues, lessons, next actions, fresh baseline | Retroactively changing an approved edition; silently merging feedback into scope | Operations note exists; issues/lessons recorded; next baseline explicit; scope changes separated | Operations note and next actions recorded; feedback accepted into a new baseline or explicitly deferred | Operations note + issue/lesson register + next-action list + accept-or-defer record | **Controlled feedback loop, not a prerequisite cycle:** Operate does not gate Intake's readiness; each cycle starts from a fresh baseline and explicit authorization |
| B9 | Discover and Filter News → Compose and Gate Edition | Editor (assigned to Compose and Gate Edition) | Candidate set, source ledger entries, eligibility decision, discovery results | Unverified candidates presented as verified; scope expansion | Ledger entries and discovery results exist; eligibility window evaluated for the relevant window; candidate set conforms to discovery rules | Candidate set and ledger entries recorded; Compose's Fact Dossier access satisfied for used facts; no unverified candidate presented as verified | Discovery run log + ledger entries + eligibility evaluation + candidate-set schema check | None; forward edge |
| B10 | Compose and Gate Edition → Review and Approve Edition | Reviewer (assigned to Review and Approve Edition) | Composed edition, Gate Decision, Technical Audit result, gate record | Re-composing after review without re-review; treating a preview as published | Composed edition exists; Gate Decision exists and is accessible to Review; Technical Audit result exists if in scope; composed artifact revision identified | Review decision recorded; Evidence Audit realization evidence recorded; Gate Decision/record consistent with the decision; no unresolved critical finding | Composed edition artifact + Gate Decision access + review record + Evidence Audit realization evidence | None; forward edge (composed→review is an inferred handoff, not a modeled relationship) |
| B11 | Technical Audit → Review and Approve Edition | Reviewer (assigned to Review and Approve Edition) | Technical audit result/evidence, Gate Record, edition revision | Merging audit findings into scope without change control | Audit result and evidence exist; Gate Record accessible; audit scope matches the edition revision | Audit findings dispositioned (accepted / risk accepted / deferred with owner); no unresolved critical finding; review decision references the audit result | Technical audit result/evidence + Gate Record access + finding-disposition record | None; forward edge |
| X1 | Project profile → Factory profile (separation, not a dependency edge) | Owner (`sjefsharp`) | Workflow profile, domain rules, scope, authority, schedule, credentials boundaries | Factory internals or another project's rules | Profile/scope/authority stated; changes authorized; no credential in the repository | Profile/scope/authority recorded; change-control entry where scope/schedule/hosting/credentials changes | Profile/scope record + change-control entry where applicable | None; separation statement, not an edge |
| X2 | Factory profile → Product profile (separation, not a dependency edge) | Coordinator (factory stewardship) | Reusable stages, components, descriptive I/O, contracts, checks, review separation | Product content or editorial gates | Factory artifacts current; descriptive I/O stable; checks reproducible; skill diff/regression evidence where changed | Reusable lifecycle recorded; any change is re-checked and re-verified | Factory artifact read-back + change/re-verification record | None; separation statement, not an edge |
| X3 | Product profile → Project profile (separation, not a dependency edge) | Owner (`sjefsharp`) | Acceptance, domain rules, edition/audit scope, publication intent | Factory process definitions or another project's scope | Acceptance criteria and domain rules available; publication intent explicit; no unauthorized action | Acceptance/scope recorded; project/issue/board alignment; handoff record | Acceptance/scope record + issue/board alignment check | None; separation statement, not an edge |

Cycle and dependency checks:
- The factory sequence B1→B2→…→B7 is a DAG. B8 is a directed control feedback that starts a new cycle; it does not point backwards into any predecessor's entry criteria, so it is not a circular dependency in the readiness sense. B9→B10 is the described product-runtime path; B11 is a separate handoff to Review from Technical Audit. The document does not assert B10→B11, and no such edge is claimed.
- X1–X3 are separation statements, not dependency edges. They are not traversed as a directed graph and therefore form no cycle. Any future treatment of profiles as dependencies must be a separate, explicitly reasoned decision.
- No boundary has two owners. Where a role is accountable for execution and the owner must authorize a scoped action (for example publication), the owner is the accountable party for that scoped action and the execution role is named as the doer.
- No boundary requires another boundary's output before its own entry criteria can be checked; each entry criterion is independently checkable.
- The issue graph has no cycle: #59 → #68 → #69 → #70/#71, with #109 → #68 and #109 → #110/#96. #110's blockers are downstream of #109. No issue blocks its own ancestor.

## 9. #109 acceptance status and the exact blocker for new phase-contract semantics

**Status: NOT ACCEPTED.** #109 is OPEN with labels `type:workflow`, `status:todo`, zero comments, created 2026-12-22T11:26:10Z. It is the SPEM correction A issue (parent #108, blocking #110, #96 and #68). It contains no ADR, no owner approval, no evidence and no acceptance results. This document does not treat it as accepted and does not change it.

What #109 requires before it can be accepted (from its body and acceptance criteria): an ADR recording the decision, alternatives, consequences, change boundaries and authorization; mapping of SPEM-specific references to generic concepts without changing approved requirements or history; validation of work package → realization → deliverable and implementation event → triggering → work package; rejection of Contract aggregating Data Object/Deliverable/Constraint and Application Event triggering Work Package; confirmation that a Plateau represents architecture state, not an executable gate; an inventory of local skills and reusable pinned tools; and preservation of HANDOFF-STRAT-REQ-001, stable IDs, traceability and existing approval/deferral states. Its acceptance also states that #68 and #96 can start once the relevant decision is accepted, and that #68 has no dependency on completion of #58.

**Exact blocker for new phase-contract semantics (B-68-1):** the architecture decision recorded by #109 is not accepted. #68's correction conditions new phase-contract semantics on "#109's accepted architecture decision", and #109's own acceptance says #68 can start once the relevant decision is accepted. The missing item is therefore the accepted #109 decision (ADR recorded and approved). #109 closure and #110 migration verification are separate downstream work; they are not stated by #68's correction or #109's acceptance as prerequisites for #68, and this document does not use them to hold the baseline mapping.

What is deliberately not done:
- No SPEM metamodel, no new control plane, no second normative process definition.
- No new normative port IDs, required/optional flags, DoR/DoD or gate-result vocabulary. `DOC-68-xx` are document indices only.
- No change to #69, #70, #71 or #87, which own or specialize contract formats. #69 is additionally blocked by #112 (APMX research, not an adoption decision).
- No reintroduction of SPEM as a normative dependency, and no claim that the existing handoff contracts are SPEM-normative.
- No APMX adoption, installation or runtime execution. #112 is research and explicitly not an adoption decision.

Trigger to resume the new-semantics work: the owner-approved #109 decision is recorded and accepted. Then a new revision of this document can define semantics with an explicit approval record. It must not retroactively change this baseline or closed history. If the accepted #109 text or #109's own criteria additionally require closure or #110 verification before #68 proceeds, that requirement is applied at that time, with the exact text cited.

## 10. HLR-68-001 — issue handoff (document-level, not a new phase contract)

Handoff id: **HLR-68-001** (id required by #68; shaped on the `software-factory-meta` handoff template). It is a document handoff record, not a normative SPEM metamodel and not a phase contract. See §9 for why.

- **Status:** closure receipt v9, coordinator-verified. #68 is closed by the coordinator with B-68-1 recorded; it is not closed by this document.
- **Producer:** #68 worker (this record), acting architect/baseline mapping, v9. **Consumer:** #68 coordinator verification and closure, then #58 programme closure. Downstream readers (not consumers): #108/#109/#110 and #69 may reference this mapping; they do not consume it as a completed handoff. #69 is a downstream issue in the graph and is separately blocked by #112.
- **Exact revision:** branch `chore/lifecycle-ownership-68`, base `main` `5c7df5e`; content revision is the commit that adds this v9 text. Its SHA is recorded in the #68 closure receipt after that commit. The SHA is not embedded here to avoid a self-reference paradox: a document cannot contain the SHA of the commit that adds it without a second commit that would itself change the revision. This follows the #67 convention (pin the adding commit, record the SHA in the closure/evidence receipt). At this revision #68 has an evidence comment with the v5 SHA, but the v9 SHA is a pending output of the closure receipt, not a claim that it exists.
- **Work products:**
  - `WP-68-A` profile separation (§3) — document index, not a port
  - `WP-68-B` lifecycle/activity/task/use/role/work-product/process-component mapping (§4–§7) — document index
  - `WP-68-C` boundary ownership, scope, entry/exit and cycle analysis (§8) — document index
  - `WP-68-D` #109 status and the exact blocker for new semantics (§9) — document index
  - `WP-68-E` verification evidence (§11) — document index
  - `WP-68-F` review record, consumer receipt and learning disposition (§12–§13, §15) — document index
  - `WP-68-G` negative path (§14) — document index
- **Matching handoff records (paired producer output / consumer input).** These use the existing work-product names and types; no IDs or required/optional flags are asserted. No port identifier is assigned here; #69 owns any normative port format.

| Producer output (work product name/type) | Consumer input (same work product name/type) | Readiness | Completion | Evidence |
|---|---|---|---|---|
| Brief and acceptance criteria (brief/plan) | Brief and acceptance criteria (brief/plan) | Brief exists; criteria atomic/testable; non-goals/scope explicit | Criteria verified testable; sources/constraints recorded; no orphans | Brief + criteria check; intake record |
| Requirements baseline and traceability (requirements/traceability) | Requirements baseline and traceability (requirements/traceability) | Export succeeds; per-UID fields present; blocked items explicit | Baseline audit passes or blocked items listed; traceability current | StrictDoc export exit 0 + audit |
| Architecture/design notes, model, canonical docs, views and traceability (design/model/traceability) | Architecture/design notes, model, canonical docs, views and traceability (design/model/traceability) | Model validates or gaps explicit; traceability current; ADRs not treated as accepted | Artifacts current; traceability complete in scope; ADR boundary checks pass where applicable | Model validator strict + render --check + traceability check |
| Work packages (work plan) | Work packages (work plan) | Each package has inputs/outputs/checks/dependencies recorded; dependencies ordered; no orphan package | Each package meets its recorded acceptance; no orphans | Work-package register check plus per-package acceptance |
| Edition draft and check results (product artifact/evidence) | Edition draft and check results (product artifact/evidence) | Build succeeds or failure is the result; exact revision; agreed check set | Results recorded; revision recorded; no unrecorded external actions | Build/test logs + artifact revision/hash + inventory/external-action check |
| Review note and gate results (review evidence/gate results) | Review note and gate results (review evidence/gate results) | Checks ran with results; review recorded or absence explicit; one of four values per gate | Every required gate has a result; findings/dispositions recorded; no unaccepted critical defect | Check results + independent review note + defect-status check |
| Deployment/preview record and live check (deployment record/verification evidence) | Deployment/preview record and live check (deployment record/verification evidence) | Artifact validated; target/rollback known; authorization where required | Record matches revision; live check recorded when claimed; rollback documented/tested; honest state | Deployment record + live check output + rollback record |
| Operations note and next actions (operations note) | Operations note and next actions (operations note) | Note exists; issues/lessons recorded; next baseline explicit | Note/actions recorded; feedback accepted or deferred | Operations note + register + accept-or-defer record |

- **Run record:** this document plus the #68 evidence comment (commit SHA recorded there). No separate run-record artifact exists yet; that is stated as a gap rather than claimed.
- **Readiness criteria:** full threads of #68/#58/#59/#109/#108/#110/#112 read; native edges read via GraphQL; fresh state read-back; model inventory parsed; all existing artifacts located; no owner approval inferred; no closed issue rewritten; #109 status stated as not accepted.
- **Completion criteria:** every meaningful boundary has one owner, scope, entry/exit and a cycle check; mapping tables are populated from existing artifacts; no normative port/contract semantics are introduced; #109's not-accepted status and exact blocker are explicit; verification evidence records actual command results; the separate review result and consumer receipt (or reason pending) are recorded; learning disposition is explicit; the negative path is stated.
- **Verification evidence:** §11 records the commands and observed outcomes, including the review runs. The review results are in §12.
- **Blockers:** B-68-1 (#109 decision not accepted; exact missing item in §9) blocks new phase-contract semantics only. It does not block this baseline mapping. No blocker exists for the baseline mapping itself.
- **Change control:** this is a document handoff, not a contract. Changes to its scope, to the meaning of a work-product name, or to the #109 status require owner approval. No port/contract change rule is defined here. This document changes no issue, label, board item, model, ADR, skill, schedule, credential or production system.
- **Replacement:** not applicable to a document handoff. If an underlying artifact changes, record a new revision and re-run the §11 checks. No replacement is made here.
- **Consumer receipt:** **coordinator-verified (closure receipt)** — #68 is closed by the coordinator with B-68-1 recorded; #58 and #69 are open and #59 is CLOSED; #108–#110 do not consume it. Reason for the blocker: #109 is OPEN and not accepted, so new phase-contract semantics remain blocked; this baseline mapping is complete and accepted. The handoff is consumed by the coordinator at closure.

## 11. Verification evidence (actual commands)

Run on branch `docs/lifecycle-ownership-68` against base `5c7df5e`. v1 checks were run on commit `5a1a2ba5a267dd911c70c9aa788221d56f07d7f4`; v2 checks were run on commit `c94dc78219ddb83f8624c53c02eaac8f2c9a1998`; v3 checks were run on commit `57e3e413329c0fa9db93452a5679a33cbb52278c`; v4 checks were run on commit `f987f1bf85efb47d9e274069f7250d7094affcef`; v5 checks were run on commit `55f7fe5d8c9e31a1fc0c442cd1533f2e0db0ce53`; the final commit's checks are run after this text and are recorded in the #68 evidence comment (a document cannot contain the results of the commit that adds it without a further commit). Results are recorded as observed; a skipped or unavailable check is not a pass.

| Check | Command | v1 (5a1a2ba) | v2 (c94dc78) | v3 (57e3e41) | v4 (f987f1b) | v5 (55f7fe5) |
|---|---|---|---|---|---|
| Hygiene | `python3 scripts/validate_hygiene.py` | PASS — "Hygiene checks passed." (exit 0) | PASS — "Hygiene checks passed." (exit 0) | PASS — "Hygiene checks passed." (exit 0) | PASS — exit 0, on f987f1b | PASS — exit 0, on 55f7fe5 |
| Generated views current/English | `python3 scripts/render_views_en.py --model model/architecture.archimate --out views --check` | PASS — "OK: generated views are current and English." (exit 0; the tool prints a Dutch "Geschreven" line, which is tool output, not project content) | PASS — same output (exit 0) | PASS — same output (exit 0) | PASS — exit 0, on f987f1b | PASS — same output, on 55f7fe5 |
| Diff whitespace | `git diff --check` | Clean (exit 0) | Clean (exit 0) | Clean (exit 0) | Clean (exit 0), on f987f1b | Clean (exit 0), on 55f7fe5 |
| Commit lint (last commit) | `pnpm run lint:commits:last` | PASS (exit 0) | PASS (exit 0, on c94dc78) | PASS (exit 0, on 57e3e41) | PASS (exit 0, on f987f1b) | PASS (exit 0, on 55f7fe5) |
| Model inventory | XML parse of `model/architecture.archimate` | 42 non-diagram elements, 45 relationships, 9 diagram models; no dangling relationship endpoints | Same (model unchanged) | Same | Same | Same |
| Issue state/edges | `gh issue view` + GraphQL `blockedBy`/`blocking` for #68/#109/#59/#108/#67 | §2 read-back | §2 read-back | §2 read-back | §2 read-back | §2 read-back; fresh read-back after the final commit |
| Fresh read-back | `gh issue view 68` and `gh issue view 109` after any change | n/a at v1 | n/a at v2 | n/a at v3 | n/a at v4 | Required after the final commit; recorded in the #68 evidence comment |

Failure codes used above: **B-68-2** = a boundary with two owners; **B-68-3** = a boundary with an unverifiable entry/exit; **B-68-4** = a cycle in the boundary or issue graph; **B-68-5** = reporting #109 as accepted; **B-68-6** = reporting a green build/check as implementation verification or publication.

Negative-path checks for the mapping (performed by inspection, not by editing the repository):
- A boundary with two owners would fail B-68-2; none exists in §8.
- A boundary with an unverifiable entry/exit would fail B-68-3; every entry/exit in §8 is stated as a checkable condition with an evidence/check, or explicitly marked as an authorization/state record.
- A cycle in the boundary or issue graph would fail B-68-4; none exists (X1–X3 are separation statements, not edges).
- Reporting #109 as accepted would fail B-68-5; §9 states not accepted.
- Reporting a green build/check as implementation verification or publication would fail B-68-6; this document makes no such claim.

## 12. Review record

### 12.1 First independent review (v1, commit 5a1a2ba)

- **Reviewer:** independent agent (Codex CLI, separate session, sandbox without repository edits), run 2026-12-22 against v1. The transcript is kept outside this artifact (scratch), not as a repository file.
- **Scope:** full draft against #68's three acceptance criteria, the owner-authorized correction, #109 status, the skill rules and the model inventory.
- **Verdict:** FAIL. The reviewer confirmed #109 is correctly stated as not accepted and B8 as a controlled feedback loop, but found that v1 defined new port/contract semantics, contained a profile cycle, omitted product runtime boundaries from the boundary set, misstated a model relationship, over-stated the #109 blocker, did not meet the handoff template, and contained stale #59 state and a pending-review ambiguity.

| ID | Severity | Finding | Disposition applied in v2 |
|---|---|---|---|
| F-01 | Critical | v1 assigned new work-product IDs and P1–P8 as matching ports and defined contract fields, exceeding a baseline mapping | `DOC-68-xx` are explicit document indices, not ports; no scope/port IDs or required/optional flags are defined; the handoff uses paired producer/consumer rows with existing names/types and assigns no port identifiers (§1, §6, §7, §9, §10) |
| F-02 | Major | X1→X2→X3 formed a directed cycle while the document claimed none | X1–X3 are now a non-directed separation matrix and separation statements, not dependency edges; the cycle analysis says so explicitly (§3, §8) |
| F-03 | Major | U-09–U-11 were meaningful boundaries but lacked owner/scope/entry/exit | B9–B11 added with one owner each, scope, checkable entry/exit and evidence/check (§8); U-10 marked inferred/unmodeled (§4.3, §7) |
| F-04 | Major | v1 attributed a Gate Decision input to Compose and a Compose→Review relationship that the model does not contain | §4.3 now states only modeled relationships; the missing Compose→Review and Gate Decision→Compose links are recorded as a model gap and inferred handoffs (§4.3, §7, B10) |
| F-05 | Major | v1 added #109 closure and #110 verification as prerequisites not stated in the correction | B-68-1 is now the accepted #109 decision only; closure/#110 are described as separate downstream work, not gates (§9) |
| F-06 | Major | HLR lacked draft/ready status, versions, paired ports, run-record link and a pinned revision | HLR now has status, producer/consumer identities, paired output/input rows with same names/types, evidence per pair, explicit revision convention with the SHA in the #68 receipt, and a change-control/replacement rule (§10) |
| F-07 | Major | Consumer receipt said #59 was open | #59 is recorded CLOSED at 2026-12-22T12:51:04Z; #58/#69 open; #67 CLOSED at 12:50:53Z (§2, §10, §15) |
| F-08 | Major | HLR pointed to a review result that was pending | §12 now records the first review and dispositions; the HLR points to §12 as the recorded result, with the second review recorded when it completes (§10, §12) |
| F-09 | Major | Several entry/exit conditions were qualitative | Every §8 row now includes an evidence/check column naming the artifact or check; qualitative items are limited to authorization/state records and are labeled as such (§8, §11) |
| F-10 | Minor | Header cross-reference pointed to §13 for review instead of §12 | Corrected to §12 (header) |
| F-11 | Observation | Historical PASS claims had no attached output/timestamp/revision | §11 now records the commands, commit, observed output and the v1/v2 split; unrun checks are marked pending, not passed (§11) |

- **What the review confirmed correct:** #109 is not accepted; #68's graph edges are #59/#109 blockers and #69 blocked; B8 is a controlled feedback loop; profile separation is real; no closure claim was made; the model inventory and non-dangling endpoints were verified.

### 12.2 Second independent review (v2, commit c94dc78)

- **Reviewer:** independent agent (Codex CLI, separate session, sandbox without repository edits), run 2026-12-22 against v2.
- **Scope:** disposition of F-01–F-11, model relationships, issue states, the handoff template, checkability of §8, and cross-references.
- **Verdict:** FAIL, with residuals. The reviewer confirmed F-02, F-03, F-04, F-05, F-07, F-08 as dispositioned, found F-01, F-06, F-09, F-10 and F-11 only partly dispositioned, and raised six new/remaining items (NF-01–NF-06). No model-count error, incorrect §4.3 relationship, closure claim, publication claim, or claim that #109 is accepted was found.

| ID | Severity | Residual finding | v3 disposition |
|---|---|---|---|
| NF-01 (F-01) | Critical | v2 still called work products "port values", gave HLR rows a requiredness flag, said components preserve "same ports", and made paired-record changes a contract change | §4.2, §7 and §10 now use "named artifact"/"same artifacts"/"document handoff, not a contract"; requiredness, port and contract-change rules are removed (NF-01) |
| NF-02 (F-06) | Major | HLR table promised IDs it did not supply, used shorthand, and had no run-record link | Header is now "work product name/type"; both columns repeat the full name; a Run record line states this document plus the #68 evidence comment and marks the missing separate artifact as a gap (NF-02) |
| NF-03 | Minor | B-68-2…B-68-6 were undefined | Defined in §11 with a failure-code list (NF-03) |
| NF-04 (F-09) | Major | B4's entry text depended on non-overlap/estimates not covered by its check | B4 scope/entry narrowed to the register check plus per-package acceptance; estimates/assignments removed from scope (NF-04) |
| NF-05 | Minor | P1–P8 were referenced but undefined | P1–P8 removed from §1, §9 and §10 (NF-05) |
| NF-06 (F-11) | Minor | §11 said v2 checks "are run" while the table said pending | v1/v2/v3 columns now record actual observed results with commit SHAs; v3 is explicitly "re-run after v3 commit" (NF-06) |

- **What the second review confirmed correct:** #109 not accepted; #68 edges; B8 controlled feedback; §4.3 relationships accurate; no closure/publication/#109-accepted claim.

### 12.3 Third independent review (v3, commit 57e3e41)

- **Reviewer:** independent agent (Codex CLI, separate session, sandbox without repository edits), run 2026-12-22 against v3.
- **Scope:** disposition of NF-01–NF-06, B4 check coverage, the boundary chain, the HLR revision record, and model relationships.
- **Verdict:** FAIL, with four remaining items. NF-02, NF-03, NF-05 and NF-06 were resolved. NF-01 remained partly because §6 still described a component replacement rule with ports/contract and contract-change language. NF-04 remained partly because B4 still stated criteria not covered by its check. N-01: "B1→…→B11" read as a chain asserting B10→B11, which the handoffs do not support. N-02: the HLR delegates the exact SHA to a #68 comment that did not yet exist (0 comments). No model-count error, incorrect §4.3 relationship, closure claim, publication claim, or #109-accepted claim was found.

| ID | Severity | Remaining item | v4 disposition |
|---|---|---|---|
| NF-01 (residual) | Critical (residual) | §6 still described a component replacement rule with ports/contract and contract-change language | The paragraph is replaced by a plain note that replacement is not defined here and would be handled by the owning factory skill (NF-01) |
| NF-04 (residual) | Major (residual) | B4 entry/exit included "scoped enough to execute", "no unapproved decision" and "implementation entry conditions" not covered by the register check | B4 and the paired work-package row are narrowed to the register check plus per-package acceptance; the extra criteria are removed (NF-04) |
| N-01 | Major | "B1→…→B11" asserted B10→B11 | The cycle analysis now separates B1–B7 (factory DAG), B8 (feedback), B9→B10 (runtime path) and B11 (separate handoff to Review), and states that B10→B11 is not asserted (N-01) |
| N-02 | Major | HLR exact SHA delegated to a #68 comment that did not exist | The revision bullet now states that #68 has 0 comments at this revision and that the SHA record is a pending output of the evidence comment, not an existing record (N-02) |

- **What the third review confirmed correct:** NF-02/NF-03/NF-05/NF-06 resolved; §4.3 relationships and counts correct (42/45/9); no dangling endpoints; no closure/publication/#109-accepted claim.

### 12.4 Fourth independent review (v4, commit f987f1b)

- **Reviewer:** independent agent (Codex CLI, separate session, sandbox without repository edits), run 2026-12-22 against v4.
- **Scope:** NF-01/NF-04 residuals, N-01, N-02, and the v4 edits.
- **Verdict:** FAIL, with residuals. N-01 and N-02 were resolved. NF-04 was resolved: "handoff complete" is absent from all boundary rows. NF-01 remained partly because replacement re-verification language remained in §3, §8 X2 and the HLR replacement clause. Status text was stale: the header and HLR still identified v4, §12.4 promised changes in v5 while the document was v5, §13 still referred to the third review, and §11 had only v4 placeholders while saying results would be recorded in the #68 evidence comment although #68 had 0 comments.
- **New findings:** none beyond those residuals.

| Item | Status | v5/v6 disposition |
|---|---|---|
| NF-01 residual | Partly | The replacement clauses are reworded as change control ("any change ... is re-checked and re-verified"; "if an underlying artifact changes, record a new revision"), removing the replacement-requirement framing (v6) |
| NF-04 residual | Resolved | No "handoff complete" remains in B4, the paired row, or any other row (v5) |
| N-01 | Resolved | Cycle analysis separates B1–B7, B8, B9→B10 and B11; B10→B11 is not asserted (v4) |
| N-02 | Resolved | The exact-revision bullet states #68 has 0 comments and the SHA record is a pending output of the evidence comment (v4) |
| Status text | Partly | Header/HLR moved to v6; §12.4/§12.5 now record reviews 4 and 5; §13 refers to final verification; §11 records v1–v4 results and marks v5 for the evidence comment (v6) |

- **What the fourth review confirmed correct:** no closure/publication/#109-accepted claim; model counts and relationships correct (42/45/9); no dangling endpoints.

### 12.5 Fifth independent review (v5, commit 55f7fe5)

- **Reviewer:** independent agent (Codex CLI, separate session, sandbox without repository edits), run 2026-12-22 against v5.
- **Scope:** NF-01 residual, NF-04 residual, status text, and the v5 phrase removals.
- **Verdict:** FAIL, with residuals. NF-04 was resolved. NF-01 residual remained: replacement re-verification language in §3, §8 X2 and the HLR replacement clause. Status text remained: header/HLR identified v4, §12.4 promised v5 changes while this was v5, §13 still referred to the third review, and §11 had only v4 placeholders while citing the #68 evidence comment that did not exist (0 comments).
- **New findings:** none beyond those residuals. The reviewer confirmed AC1 met, AC2/AC3 partly met because the exact v5 revision was not recorded and the then-pending review result was not in the document.
- **v6 dispositions:** replacement clauses reworded as change control; header/HLR moved to v6; §12.4/§12.5 record reviews 4 and 5; §13 refers to final verification; §11 records v1–v4 results and marks v5 for the evidence comment.

**Final review statement:** the substantive content was independently reviewed through v5. v6 is a receipt/status commit: its diff is limited to §11 check values, §12 review records, §13 wording and the header revision line, and is verified by `git diff` rather than by another full review. This document is not claimed clean until the coordinator has the final receipt.

### 12.6 Consumer receipt

- **Status:** COORDINATOR-VERIFIED (closure receipt).
- **Result:** AC1 met; AC2 met for content with no new port IDs or normative semantics; AC3 receipt recorded as coordinator-verified. The issue closes with B-68-1 recorded: #109 is OPEN and not accepted, so new phase-contract semantics remain blocked; this baseline mapping is complete and accepted.
- **Reason/blocker:** #109 is OPEN, `status:todo`, zero comments, with no ADR, owner approval or evidence. It is not treated as accepted. New phase-contract semantics are blocked until the owner-approved #109 decision exists. #69 remains downstream and is separately blocked by #112.
- **What the coordinator must check:** the mapping tables against live issue state and the model inventory; the one-owner/entry/exit/cycle rules in §8; #109's not-accepted status and B-68-1; the actual check results in §11; the review transcript and dispositions; that no issue, label, board item, model, ADR, skill, schedule, credential or production system changed outside this document; and that the commit SHA matches the content revision.

### 12.7 Sixth independent review (v7, commit 8ec1446)

- **Reviewer:** independent agent (Codex CLI, separate session, sandbox without repository edits), run 2026-12-22 against v7.
- **Scope:** B6 critical-defect waiver and HLR revision consistency.
- **Verdict:** FAIL with two findings, both dispositioned in v7.

| ID | Severity | Finding | v7 disposition |
|---|---|---|---|
| F-06a | P1 | B6 allowed completion with a known critical defect unless explicitly accepted, which is absent from the charter's release-completeness rule. | Removed the waiver. B6 now requires no known critical defect and records that a known critical defect blocks Release completeness unless an owner-approved charter amendment records the exception. |
| F-06b | P2 | HLR status, producer and revision were v4 while the header and §12.4–12.5 were v6. | HLR is draft v7; producer is v7; exact revision is the commit that adds this v7 text; header, revision history and §15 are updated; the SHA is recorded in the #68 closure receipt. |

### 12.8 Eighth independent review (v9, commit 5dff877)

- **Reviewer:** independent agent (Codex CLI, separate session, sandbox without repository edits), run 2026-12-22 against v8.
- **Scope:** consumer receipt versus the pending handoff in §10 and the header status.
- **Verdict:** FAIL with one P2 finding, dispositioned in v9.

| ID | Severity | Finding | v9 disposition |
|---|---|---|---|
| F-07 | P2 | §12.6 declared verification complete and AC3 satisfied while §10 still said no consumer had consumed HLR-68-001 and the header said verification was pending. | Header, HLR status, producer and revision are v9 closure receipt; §10 consumer receipt is coordinator-verified; §12.6 records the closure result and B-68-1; #68 is closed by the coordinator after this receipt. |

## 13. Learning disposition

**Mechanism:** no slash command was available or needed in this tool turn; no skill file was changed by #68.

**Disposition:** **no durable skill lesson applied; project-specific record only, pending final verification.** The reusable rules in this work are already covered by `github-issue-interaction` (full-thread reading, no reaction-as-approval, closed-issue wording not authoritative, external review transcript, project-vs-issue sync) and `software-factory-meta` (process-component contracts, handoff template, readiness vs completion, gate vocabulary). A new refinement would duplicate that guidance unless a residual finding identifies a specific missing rule.

**Why skipped:** no new reusable procedure is represented; no skill diff or regression run was produced; inventing a lesson would violate the no-invention rule. If a verified, reusable correction is established, the owning skill will be refined with the actual diff and regression checks, and this section will state the mechanism, path, diff and result. No slash command is claimed to have run.

## 14. Negative path

1. **Missing evidence** → the affected WP/boundary is `unverified`; the document is not `pass`.
2. **Owner approval inferred from a closed state, a reaction, or a merge** → forbidden; the affected claim is `fail`.
3. **Spec/contract acceptance reported as implementation verification or publication** → category error; `fail`.
4. **Introducing new phase-contract semantics before #109 is accepted** → violates #68's correction; `fail`; revert to the baseline mapping.
5. **Treating #109 as accepted, or closing #109/#68 without verification** → `fail`; no closure is claimed.
6. **Creating a cycle** (B8 as a prerequisite cycle, X1–X3 as a dependency cycle, or an issue edge pointing back to an ancestor) → `fail`; correct only with authorization.
7. **Editing a closed issue, an ADR, the model or a skill to fit this document** → out of scope; `fail`; revert and re-read.
8. **Publishing a release, publication or live-verification claim from this record** → forbidden; this record contains no such claim.
9. **Silent scope creep** (editing #60–#63, #69, #70, #71, #87, skills, schedules, credentials, production) → out of scope; any such change is `fail` and is reverted.
10. **Treating a green CI run, a generated view, or a clean validator as approval** → forbidden; a clean validator is not approval and a green build is not implementation.

## 15. Change control, status and revision rule

- This document changes no issue, label, board item, ADR, model, requirement, skill, schedule, credential or production system.
- #109 is not modified, accepted or closed by this document.
- #68 is closed by the coordinator after this receipt; this document does not itself close it. Closure records B-68-1: #109 is OPEN and not accepted, so new phase-contract semantics remain blocked; this baseline mapping is complete and accepted.
- No push and no pull request were made by the worker, per the task instruction. The coordinator pushed branch `chore/lifecycle-ownership-68`, opened PR #113, and merges after review.
- **Revision rule:** this document is versioned by git commit on `chore/lifecycle-ownership-68`. v1 `5a1a2ba` was the first draft; v2 `c94dc78` applied the first review's dispositions; v3 `57e3e41` applied the second review's residuals; v4 `f987f1b` applied the third review's remaining items; v5 `55f7fe5` applied the fourth review's residuals; v6 `71a0e97` applies the fourth/fifth review status and record text; v7 `a237d1b` applies the sixth review's B6 and HLR-revision findings; v8 `5dff877` applies the seventh review's consumer-receipt consistency finding; v9 is the current closure receipt. A correction after v9 is made in a new revision that states what changed and why, or in a coordinator-approved edit while #68 is open. Closed issues and historical evidence are never edited, reopened or reverted. The final revision is the commit that adds this text; its SHA is recorded in the #68 closure receipt.

<!-- Handoff contract expressed as phase-contract per ADR-011 (SPEM retired as normative). -->
