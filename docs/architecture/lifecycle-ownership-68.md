# Lifecycle and ownership mapping (issue #68)

- **Record type:** baseline mapping and ownership record, not a phase-contract definition and not an ADR.
- **Issue:** #68 "2.1 Define lifecycle and ownership" (parent head #60; programme #58).
- **Date:** 2026-12-22.
- **Author:** worker for #68 (acting architect / baseline mapping).
- **Revision inspected:** `main` at `5c7df5e` (PR #111 merged); branch `docs/lifecycle-ownership-68`.
- **Status:** prepared for coordinator verification. #68 is OPEN and is not closed by this document.
- **Sources:** issue #68 and its comments (none at read time), #58 and all three comments, #59 and its coordinator closure comment, #60, #69, #71, #87, #108, #109, #110, #112, `docs/delivery-charter.md`, `docs/architecture/business-application-handoff-contract.md`, `business-application-decision-handoff.md`, `business-application-to-adr-contract.md`, `adr-authority-audit.md`, `issue-scope-reconciliation.md`, `docs/requirements/strictdoc/handoff-contract.md` and traceability, `model/architecture.archimate`, the installed `software-factory-meta` skill and its process-component/handoff references, and the `github-issue-interaction` skill.
- **Read method:** full issue bodies and comments via `gh issue view`; native dependency edges via GraphQL `blockedBy`/`blocking` (not prose); model inventory via XML parse; checks via the repository scripts; independent review by a separate agent (see §13).
- **No-rewrite rule:** this document does not edit any issue, label, board item, ADR, model, requirement, skill, schedule, credential or production system. Closed issues and historical evidence are not rewritten. C4–C6-style board refreshes are not needed here: no #68-related board status was changed.

## 1. Why this is a baseline mapping, not new phase-contract semantics

The owner-authorized correction on #68 (2026-12-22) says to use #109's accepted architecture decision before introducing new phase-contract semantics, and to separate the reusable factory lifecycle from the AI Daily runtime. **#109 is OPEN and is not accepted.** Therefore this document does the bounded work that is permitted now: it maps the lifecycle and ownership that already exist, records the exact blocker for any new phase-contract semantics, and defines no new ports, gate semantics, DoR/DoD, or model elements.

This is a deliberate negative result for the "new semantics" part of the work, not an omission. The exact blocker is recorded in §10 and in HLR-68-001's blockers.

## 2. Dependency and state evidence (read at 2026-12-22)

| Item | State / evidence | Effect on #68 |
|---|---|---|
| #68 | OPEN; labels `type:workflow`, `status:review`; 0 comments; body includes the owner-authorized correction | This record is its worker evidence; coordinator verification and closure remain |
| #59 | CLOSED; `status:done`; coordinator closure comment 2026-12-22T12:51:00Z: #64–#67 closed, PR #111 merged as `5c7df5e`, HLR-67-001 consumed, checks green, review threads resolved, "The #59 handoff to #60 is satisfied" | First #68 blocker satisfied. It is a coordinator closure and baseline reconciliation, not implementation verification of #68 |
| #109 | OPEN; `type:workflow`, `status:todo`; 0 comments; created 2026-12-22T11:26:10Z; no ADR, no owner approval, no evidence | **Second #68 blocker, not satisfied.** It is the SPEM correction ADR issue |
| #108 | OPEN; parent #58; children #109/#110; no blockers | Context for the correction; not a #68 blocker |
| #110 | OPEN; blocked by #93/#79/#75/#104/#109 | Migration verification; not a #68 blocker by itself |
| #112 | OPEN; APMX research, no adoption decision | Not a #68 blocker and not evidence of any contract decision |
| Native graph #68 | `blockedBy`: #59 (CLOSED), #109 (OPEN); `blocking`: #69 (OPEN) | One satisfied dependency, one open blocker; #68 blocks #69 |
| Native graph #109 | `blocking`: #110, #96, #68; no blockers | #109 is a prerequisite for #68, #96 and #110; the edge is one-directional |

Reading rule: a `blockedBy` edge is execution guidance, not approval. A closed blocker is not an approval of the dependent issue's scope, and an open blocker is not evidence that work is impossible.

## 3. Profiles and separation of responsibilities

The factory lifecycle is reusable and product-agnostic. The AI Daily runtime applies it to one product. The project profile owns scope, approvals and this repository. Mixing the three is the main failure mode this mapping is meant to prevent.

| Profile | Owns | Does not own | Representative artifacts | Change authority |
|---|---|---|---|---|
| **Product profile — AI Daily Intelligence** | The edition product: readable edition plus internal technical audit; source rings, language, editorial gates, accessibility and audience rules as a workflow profile; the acceptance of one edition | Process definition, stage semantics, tool/runtime choice, factory mechanics, repository scope | Brief and acceptance criteria, StrictDoc baseline and traceability, edition, audit, run record | Owner `sjefsharp`; domain/profile changes are a workflow-profile change with approval |
| **Factory profile — reusable software factory** | The stage structure, process components and their ports, handoff contracts, gate result vocabulary, review separation, commit/PR hygiene, model and view checks; a product-independent path | Product content, domain rules, editorial gates, this repository's issue graph, scope or schedule | `software-factory-meta` and its references/templates, delivery charter stages, reusable contracts and checks | Factory changes are reusable-procedure changes; they need evidence, a skill diff/regression check, and owner approval for scope |
| **Project profile — this repository and programme #58** | Scope, issue graph and dependencies, branch/main policy, ArchiMate model, StrictDoc baseline, ADRs, docs, project board, credentials and production boundaries | Product editorial decisions, factory internals, another project's rules | #58/#59/#60 issues, `model/architecture.archimate`, StrictDoc files, `docs/architecture`, ADRs, `views/`, project 1 | Owner; scope, schedule, hosting, credentials and publication changes need explicit authorization |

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

### 4.2 Activities, tasks and uses — vocabulary

- **Phase:** a charter stage with an entry and exit purpose. It is a container, not a work package.
- **Activity:** a named process with one internal process (per the skill's process-component rule). In this baseline, the eight phases are activities at the factory level; the Business/Application processes are activities at the product level.
- **Task:** a discrete, scoped piece of work inside an activity, with inputs, outputs, an owner and a check. Work packages in phase 4 are the task-level unit.
- **Use:** a composition reference: a component or activity is applied inside a larger process. It is not a duplicate definition. The skill's `Process Component Use` pattern applies.
- **Role:** a responsibility holder, not a tool. A role card states goal, inputs, tools, constraints, output schema, done condition and escalation.
- **Work product:** a port value: something with an ID, type, producer, consumer, readiness/completion criteria and evidence.
- **Process component:** a black-box, replaceable unit with exactly one internal process and explicit required/optional work-product ports.

### 4.3 Product-level activities (existing model)

The ArchiMate model already contains three Business Processes and five Application Components. They are product runtime activities, not delivery phases.

| Activity (model ID) | Type | Realizes / serves | Inputs (readiness) | Outputs (completion) |
|---|---|---|---|---|
| Discover and Filter News (`id-3e89db7b-e33d-4dd5-9b97-a639f3d44303`) | BusinessProcess | feeds Compose and Gate Edition; receives Source Ledger, Discovery Runner and Eligibility Window | Source Ledger, discovery run, eligibility window | Discovered/filtered candidate set, source ledger entries |
| Compose and Gate Edition (`id-7c702ffe-6d2e-4c60-9ce8-6a4b921a8df9`) | BusinessProcess | realizes Daily Edition; receives Discover and Filter News, Fact Dossier, Gate Decision, Novelty Gate, Edition Builder | candidate set, fact dossier, gate decision, edition draft | Composed/gated edition content |
| Review and Approve Edition (`id-12070de3-1ec4-4911-9416-ec7f6c6f2e47`) | BusinessProcess | realizes Evidence Audit; receives Compose and Gate Edition, Gate Decision, Technical Audit | composed edition, gate decision, technical audit | Approved/rejected edition result and evidence |
| Discovery Runner (`id-ef99255f-7fe1-4cd2-93f1-9785f2b6be95`) | ApplicationComponent | realizes Discovery Service; serves Discover and Filter News | discovery sources/rules | Discovery execution and results |
| Edition Builder (`id-4eef2c91-af90-4baf-aead-2a5b07f2d4b9`) | ApplicationComponent | realizes Edition Service; serves Compose and Gate Edition; accesses Edition Draft | composed content, edition draft | Built edition artifact |
| Eligibility Window (`id-d4da1bf0-cd9c-486e-a7f5-be7d7316c036`) | ApplicationComponent | realizes Eligibility Service; serves Discover and Filter News | publication/first-disclosure timing | Eligibility decision/window |
| Novelty Gate (`id-4f48d4ea-80ff-4104-8fcd-6c05b35ec347`) | ApplicationComponent | realizes Novelty Service; serves Compose and Gate Edition; accesses Gate Record | candidates, prior material | Novelty/gate result and gate record |
| Technical Audit (`id-085a163b-32fd-45c5-b2b0-4b6ee09db3d9`) | ApplicationComponent | realizes Audit Service; serves Review and Approve Edition; accesses Gate Record | edition, gate record, evidence | Technical audit result and evidence |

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

## 6. Work products (ports)

Work products are the handoff values. Existing artifacts are listed with their current location; none is newly created by this document.

| WP | Work product | Type | Producer | Consumer | Current artifact | Status |
|---|---|---|---|---|---|---|
| WP-68-01 | Brief and acceptance criteria | Brief/plan | Intake editor | Requirements editor, Architect | Charter scope; per-edition brief when one exists | Existing pattern; not all briefs committed |
| WP-68-02 | Requirements baseline and traceability | Requirements | Requirements editor | Architect, Implementer, Reviewer | `docs/requirements/strictdoc/ai-daily-intelligence-requirements.md`, `traceability.md` | Approved baseline as written; `ADIQ-NFR-003` proposed/blocked |
| WP-68-03 | Architecture note and design note | Design note | Architect, Designer | Implementer, Reviewer | `docs/architecture/` slice docs and canonical element docs | Existing; no separate first-slice note file |
| WP-68-04 | Work packages | Work plan | Architect (with owner approval) | Implementer, Coordinator | Issue graph and issue bodies | Existing graph pattern; not a single work-package artifact |
| WP-68-05 | ArchiMate model and canonical element/relationship docs | Model/spec | Architect | Research, ADR, Implementer, Reviewer | `model/architecture.archimate`, `docs/architecture/business|application/` | 42 elements, 45 relationships, 9 diagram models; approved elements |
| WP-68-06 | Views | Generated projection | Renderer | Readers, reviewers | `views/*.md`, `views/html/` | Derived; not a source of truth |
| WP-68-07 | Traceability matrix (requirements to model) | Traceability | Architect | Reviewer, Implementer, ADR | `docs/architecture/business-application-traceability.md` | Existing; `ADIQ-NFR-003` not modeled/blocked |
| WP-68-08 | ADR records and index | Decision record | Architect (acting), owner approval | Implementer, Reviewer, Release | `docs/architecture/adr/` | 10 ADRs; per-ADR owner approval is a known gap recorded in #66 |
| WP-68-09 | Handoff contracts (strategy→requirements, B/A→ADR, decision, research) | Contract | Producer phase | Consumer phase | `docs/requirements/strictdoc/handoff-contract.md`, `docs/architecture/business-application-*-contract.md`, `business-application-decision-handoff.md` | Existing; `HANDOFF-STRAT-REQ-001` is the strategic→requirements contract |
| WP-68-10 | Process component contracts | Contract | Factory steward | Consumers | `software-factory-meta` references/template | Existing skill references; not project-canonical |
| WP-68-11 | Edition draft | Product artifact | Implementer/Editor | Reviewer, Release | Edition output when generated | Per-edition; not a committed baseline |
| WP-68-12 | Internal technical audit | Audit | Implementer/Technical Audit | Owner, Reviewer | Audit output for the edition | Per-edition; separate from public content |
| WP-68-13 | Build/test/check results | Evidence | Deterministic runner | Reviewer, Release | CI logs and local check output | Existing tooling; per-run |
| WP-68-14 | Separate review note | Review evidence | Reviewer (independent) | Coordinator, Owner | Review transcript/note | Required for judgment gates; not yet a single committed artifact for #68 |
| WP-68-15 | Deployment/preview record | Deployment record | Release operator | Release/Operate | Preview deployment record when applicable | Per-release |
| WP-68-16 | Live check | Verification evidence | Release operator | Owner, Coordinator | Live URL/feed check result | Per-release; required before "verified" |
| WP-68-17 | Run record | Run record | Coordinator/worker | Owner, next cycle | Run record with stage and gate outcomes | Per-run; the pattern exists in #64–#67 records |
| WP-68-18 | Issue/board record | Process record | Coordinator | Owner, next cycle | Issues, labels, project Status | Existing; issue state is authoritative over board |
| WP-68-19 | Operations note and next actions | Operations note | Operate owner | Next cycle Intake | Per-cycle note when produced | Existing pattern |

Replacement rule: a replacement preserves the WP ID/type/ports, passes compatibility checks and is re-verified; changing a port, required/optional status, completion criterion or evidence rule is a contract change with owner approval. No such change is made in this document.

## 7. Process components and uses

Existing components are used, not redefined. The skill's pragmatic rule applies: contract only components with non-obvious boundaries, and keep each contract to the existing artifacts.

| Component | Profile | Internal process | Inputs (readiness) | Outputs (completion) | Replacement |
|---|---|---|---|---|---|
| Intake | Factory | Turn a brief/idea into a scoped brief with acceptance criteria | Brief or news brief, audience, purpose, channel, constraints, success criteria, risks, non-goals | Brief and acceptance criteria, testable and non-goals stated | Same ports; re-verify |
| Specification | Factory | Turn the brief into testable requirements | Brief/acceptance criteria, scope profile | Requirements baseline, traceability, DoD | Same ports; re-verify |
| Architecture and design | Factory/Product | Structure, delivery target, data/content model, build path, UX, trade-offs | Approved requirements, constraints, strategic intent, scope | Architecture/design notes, model/docs/views, traceability | Same ports; re-verify |
| Work breakdown | Factory | Split work into scoped, estimable, assignable, verifiable packages | Architecture/design, constraints, acceptance criteria | Work packages with inputs/outputs/dependencies/checks | Same ports; re-verify |
| Implementation | Factory/Product | Build the minimum viable product in isolation | Approved work packages, requirements, constraints, credentials policy | Working software, build report | Same ports; re-verify |
| Verification and validation | Factory | Deterministic checks plus separate review | Build artifact, checks, requirements/acceptance, scope | Check results, review note, gate results | Same ports; re-verify |
| Release | Factory/Project | Preview/verify, deploy when authorized, live check, rollback | Validated artifact, target, authorization, rollback path | Deployment record, live check, rollback record | Same ports; re-verify |
| Operate | Factory/Project | Monitor, record issues, feed lessons | Live/edition result, issues, prior run record | Operations note, next actions, feedback | Same ports; re-verify |
| Discover and Filter News | Product | Discovery, filtering, source ledger, eligibility | Sources, rules, eligibility window, ledger | Filtered candidate set, ledger entries | Same ports; re-verify |
| Compose and Gate Edition | Product | Compose content, apply gates, build edition | Candidates, fact dossier, gate decision, edition draft | Composed/gated edition, gate record | Same ports; re-verify |
| Review and Approve Edition | Product | Review, audit, approve/reject with evidence | Composed edition, gate decision, technical audit | Approval/rejection result, evidence | Same ports; re-verify |
| Discovery Runner / Edition Builder / Eligibility Window / Novelty Gate / Technical Audit | Product/Application | Execute the application component behavior | Component inputs as specified in their canonical docs | Component results/services | Same ports; re-verify |

Uses (composition, not duplication):

| Use | Applied inside | Producer component | Consumer component | Work-product port |
|---|---|---|---|---|
| U-01 | Edition delivery cycle | Intake | Specification | WP-68-01 |
| U-02 | Edition delivery cycle | Specification | Architecture and design | WP-68-02 |
| U-03 | Edition delivery cycle | Architecture and design | Work breakdown | WP-68-05, WP-68-07 |
| U-04 | Edition delivery cycle | Work breakdown | Implementation | WP-68-04 |
| U-05 | Edition delivery cycle | Implementation | Verification and validation | WP-68-11, WP-68-13 |
| U-06 | Edition delivery cycle | Verification and validation | Release | WP-68-14, gate results |
| U-07 | Edition delivery cycle | Release | Operate | WP-68-15, WP-68-16 |
| U-08 | Next cycle | Operate | Intake (new baseline) | WP-68-19 |
| U-09 | Product runtime | Discover and Filter News | Compose and Gate Edition | Candidate set/ledger |
| U-10 | Product runtime | Compose and Gate Edition | Review and Approve Edition | Composed edition/gate decision |
| U-11 | Product runtime | Technical Audit | Review and Approve Edition | Audit evidence |
| X-01 | Factory stage definitions | Project profile (workflow profile, scope, authority) | Factory profile | Profile/scope/authority |
| X-02 | Product delivery | Factory profile (stages, components, contracts, checks) | Product profile (this edition) | Reusable lifecycle/ports |
| X-03 | Project scope/acceptance | Product profile (acceptance, domain rules) | Project profile (scope, issue graph) | Acceptance/domain rules |

A Use is valid only when the producer's required outputs are ready and the consumer's entry criteria are met. A Use does not create a new dependency: it names an existing edge.

## 8. Meaningful boundaries: one owner, scope, entry and exit

"Meaningful" means a real handoff where work changes, a work product is consumed, or readiness/completion could be mistaken for done. Each boundary has one accountable owner. Entry criteria are preconditions the consumer may check; exit criteria are the producer's completion conditions. Neither is a file-existence test.

| ID | Boundary | Owner | In scope | Out of scope | Entry criteria (consumer may check) | Exit criteria (producer must evidence) | Gate / next step | Cycle check |
|---|---|---|---|---|---|---|---|---|
| B1 | Intake → Specification | Intake editor | Brief, audience, purpose, channel, constraints, success criteria, risks, non-goals; testable acceptance criteria | Scope expansion beyond the brief; domain-rule changes | Brief exists; acceptance criteria are testable and atomic; non-goals and scope are explicit; no open scope question that would change the brief | Acceptance criteria verified as testable; sources/constraints recorded; handoff WP-68-01 complete; no orphan items | pass/fail/unverified/not assessable → Specification | None; forward edge |
| B2 | Specification → Architecture and design | Requirements editor | Requirements baseline, statuses, source traces, acceptance criteria, verification methods, constraints, deferred/blocked items | Requirement wording changes after approval without change control | Baseline exported/auditable; every in-scope UID has type/status/trace/acceptance/verification; deferred/blocked items explicit; no approved scope question unresolved | Baseline audit passes or the blocked items are explicitly listed; traceability current; handoff WP-68-02 complete | → Architecture and design; blocked items stay blocked | None; forward edge |
| B3 | Architecture and design → Work breakdown | Architect | Architecture/design notes, model, canonical docs, views, traceability, ADR boundary status where decisions arise | Technology selection outside an accepted ADR; scope expansion | Requirements/constraints stable; model validates or its gaps are explicit; traceability current; proposed ADRs are not treated as accepted | Model/docs/views current; traceability complete for in-scope items; ADR boundary checks pass where applicable; handoff WP-68-05/07/08 complete | → Work breakdown | None; forward edge |
| B4 | Work breakdown → Implementation | Architect | Work packages with inputs, outputs, dependencies, checks, estimates/assignments, acceptance | Scope expansion; new requirements; unauthorized technology | Packages scoped and non-overlapping enough to execute; each has inputs/outputs/checks; dependencies ordered; no package requires an unapproved decision | Packages meet their acceptance; no orphan work; handoff WP-68-04 complete; implementation entry conditions met | → Implementation | None; forward edge |
| B5 | Implementation → Verification and validation | Implementer | Working software, build report, tests/checks, change evidence, no secrets, no unauthorized changes | Claiming verification from a green build alone | Build succeeds or the failure is the result being reported; artifact is the exact revision; checks are the agreed set; no secrets/unauthorized changes | Build/test results recorded; artifact identity and revision recorded; no unrecorded external actions; handoff WP-68-11/13 complete | → Verification and validation; a failing build is a fail result, not a silent pass | None; forward edge |
| B6 | Verification and validation → Release | Reviewer | Deterministic check results, separate review, gate results, evidence gaps, blockers | Changing the artifact after review without re-review; treating a preview as published | Required checks ran with results; independent review recorded or its absence is explicit; gate results are one of the four values; blockers/gaps listed | Every required gate has a result; review findings dispositions recorded; no known critical defect unless explicitly accepted; handoff WP-68-14 complete | → Release only when required gates permit; otherwise blocked/rework | None; forward edge |
| B7 | Release → Operate | Release operator | Deployment/preview record, live check when authorized, rollback state, publication state | Unauthorized publishing; treating a check as a live verification | Artifact validated; target and rollback path known; authorization recorded where required; live check capability available | Deployment record matches the artifact revision; live check result recorded when claimed; rollback path documented/tested; honest state (Generated/Preview/Validated/Published/Verified) | → Operate with the strongest supported state | None; forward edge |
| B8 | Operate → next Intake | Coordinator | Operations note, issues, lessons, next actions, fresh baseline | Retroactively changing an approved edition; silently merging feedback into scope | Operations note exists; issues/lessons recorded; next baseline is explicit; scope changes are separated | Operations note and next actions recorded; feedback either accepted into a new baseline or explicitly deferred; handoff WP-68-19 complete | → next Intake as a new cycle | **Controlled feedback loop, not a prerequisite cycle:** Operate does not gate Intake's readiness. Each cycle starts from a fresh baseline and explicit authorization. The loop is deliberate and directed, not a circular dependency |
| X1 | Project profile → Factory profile | Owner (`sjefsharp`) | Workflow profile, domain rules, scope, authority, schedule, credentials boundaries | Factory internals or another project's rules | Profile/scope/authority stated; changes authorized; no credential in the repository | Profile/scope/authority recorded; change-control entry where scope/schedule/hosting/credentials changes; handoff X-01 | Factory stage definitions | None; forward edge |
| X2 | Factory profile → Product profile | Coordinator (factory stewardship) | Reusable stages, components, ports, contracts, checks, review separation | Product content or editorial gates | Factory artifacts current; ports/contracts stable; checks reproducible; skill diff/regression evidence where changed | Reusable lifecycle/ports recorded; compatibility/re-verification where changed; handoff X-02 | Product delivery | None; forward edge |
| X3 | Product profile → Project profile | Owner (`sjefsharp`) | Acceptance, domain rules, edition/audit scope, publication intent | Factory process definitions or another project's scope | Acceptance criteria and domain rules available; publication intent explicit; no unauthorized action | Acceptance/scope recorded; project/issue/board alignment; handoff X-03 | Project scope and acceptance | None; forward edge |

Cycle and dependency checks:
- Definitional edges B1→B2→...→B7 are a DAG. B8 is a directed control feedback that starts a new cycle; it does not point backwards into any predecessor's entry criteria, so it is not a circular dependency in the readiness sense.
- No boundary has two owners. Where a role is accountable for execution and the owner must authorize a scoped action (for example publication), the owner is the accountable party for that scoped action and the execution role is named as the doer.
- No boundary requires another boundary's output before its own entry criteria can be checked; each entry criterion is independently checkable.
- The issue graph has no cycle: #59 → #68 → #69 → #70/#71, with #109 → #68 and #109 → #110/#96. #110's blockers are downstream of #109. No issue blocks its own ancestor.

## 9. #109 acceptance status and the exact blocker for new phase-contract semantics

**Status: NOT ACCEPTED.** #109 is OPEN with labels `type:workflow`, `status:todo`, zero comments, created 2026-12-22T11:26:10Z. It is the SPEM correction A issue (parent #108, children/blocking: #110, #96, #68). It contains no ADR, no owner approval, no evidence and no acceptance results. This document does not treat it as accepted and does not change it.

What #109 requires before it can be accepted (from its body and acceptance criteria): an ADR recording the decision, alternatives, consequences, change boundaries and authorization; mapping of SPEM-specific references to generic concepts without changing approved requirements or history; validation of work package → realization → deliverable and implementation event → triggering → work package; rejection of Contract aggregating Data Object/Deliverable/Constraint and Application Event triggering Work Package; confirmation that a Plateau represents architecture state, not an executable gate; an inventory of local skills and reusable pinned tools; and preservation of HANDOFF-STRAT-REQ-001, stable IDs, traceability and existing approval/deferral states. Its acceptance also states that #68 and #96 can start once the relevant decision is accepted, and that #68 has no dependency on completion of #58.

**Exact blocker for new phase-contract semantics (B-68-1):** the owner-approved ADR recorded by #109 does not exist and #109 is not accepted. #68's correction conditions new phase-contract semantics on "#109's accepted architecture decision". The missing decision/evidence is: an accepted ADR for the SPEM correction, closure of #109, and migration verification by #110. Until then, this document defines no new phase-contract semantics: no new ports, no new required/optional statuses, no new DoR/DoD, no new gate-result vocabulary, no new process-component IDs and no ArchiMate element/relationship additions.

What is deliberately not done:
- No SPEM metamodel, no new control plane, no second normative process definition.
- No change to #69, #70, #71 or #87, which own or specialize contract formats. #69 is additionally blocked by #112 (APMX research, not an adoption decision).
- No reintroduction of SPEM as a normative dependency, and no claim that the existing handoff contracts are SPEM-normative.
- No APMX adoption, installation or runtime execution. #112 is research and explicitly not an adoption decision.

Trigger to resume the new-semantics work: #109 accepted with its ADR recorded, #109 closed, #110 migration verification passed, and the owner approves any resulting change to #68's scope or to the canonical contract format. Then a new revision of this document can define semantics with an explicit approval record; it must not retroactively change this baseline or closed history.

## 10. HLR-68-001 — issue handoff (document-level, not a new phase contract)

Handoff id: **HLR-68-001** (id required by #68; shaped on the `software-factory-meta` handoff template). It is a document handoff record, not a normative SPEM metamodel and not a phase contract. See §9 for why.

- **Producer:** #68 worker (this record), acting architect/baseline mapping. Exact revision: branch `docs/lifecycle-ownership-68`, base `main` `5c7df5e`; content revision is the commit that adds this file; its SHA is recorded in the #68 evidence comment after that commit (the #67 convention: pin the adding commit, record the SHA in the closure/evidence receipt).
- **Consumer:** #68 coordinator verification and closure, then #58 programme closure. Downstream readers (not consumers): #108/#109/#110 and #69 may reference this mapping; they do not consume it as a completed handoff. #69 is a downstream issue in the graph and is separately blocked by #112.
- **Work products:**
  - `WP-68-A` profile separation (§3)
  - `WP-68-B` lifecycle/activity/task/use/role/work-product/process-component mapping (§4–§7)
  - `WP-68-C` boundary ownership, scope, entry/exit and cycle analysis (§8)
  - `WP-68-D` #109 status and the exact blocker for new semantics (§9)
  - `WP-68-E` verification evidence (§11)
  - `WP-68-F` review record, consumer receipt and learning disposition (§12–§13, §15)
  - `WP-68-G` negative path (§14)
- **Matching ports:**
  - **P1 scope:** issues #58, #59, #60, #68, #69, #71, #87, #108, #109, #110, #112; charter, existing contracts, model, skills. Out of scope: changing any of them; new phase-contract semantics; APMX adoption; implementation of the newsletter pipeline.
  - **P2 profiles:** product / factory / project responsibilities and boundary rules (§3).
  - **P3 lifecycle:** phases, activities, tasks, uses, roles, work products, components (§4–§7).
  - **P4 boundaries:** one owner, scope in/out, entry, exit, gate, cycle check per boundary (§8).
  - **P5 dependency/cycle:** native edges, DAG/feedback analysis, no cycles (§8, §9).
  - **P6 #109 status/blocker:** not accepted; exact missing decision/evidence; what is not done; resume trigger (§9).
  - **P7 handoff/ports:** producer/consumer, WP ids, readiness/completion, evidence, blockers, replacement rule (this section).
  - **P8 review/receipt/learning/negative path:** separate review result, consumer receipt or pending reason, learning disposition, failure cases (§12–§15).
- **Readiness criteria:** full threads of #68/#58/#59/#109/#108/#110/#112 read; native edges read via GraphQL; model inventory parsed; all existing artifacts located; no owner approval inferred; no closed issue rewritten; #109 status stated as not accepted.
- **Completion criteria:** every meaningful boundary has one owner, scope, entry/exit and a cycle check; all mapping tables are populated from existing artifacts; no new semantics are introduced; #109's not-accepted status and exact blocker are explicit; verification evidence records actual command results; the separate review result and consumer receipt (or reason pending) are recorded; learning disposition is explicit; the negative path is stated.
- **Verification evidence:** see §11 for the actual commands and outcomes at the time of writing. The independent review result is in §12.
- **Blockers:** B-68-1 (#109 not accepted; exact missing decision/evidence in §9) blocks new phase-contract semantics only. It does not block this baseline mapping. No blocker exists for the baseline mapping itself.
- **Change control:** any change to a port, required/optional status, completion criterion, evidence rule, #109 status, or scope is a contract change with owner approval. This document changes no issue, label, board item, model, ADR, skill, schedule, credential or production system.
- **Replacement:** preserve ports/contract, run compatibility checks and re-verify; a contract change is a major change with owner approval. No replacement is made here.
- **Consumer receipt:** **pending** — no consumer has consumed HLR-68-001. #68 is open for coordinator verification; #58/#59/#69 remain open; #108–#110 do not consume it. Reason: the coordinator has not verified, and the issue is not closed. The receipt becomes coordinator-verified only after the coordinator records the result in #68.

## 11. Verification evidence (actual commands)

Run on branch `docs/lifecycle-ownership-68` against base `5c7df5e`, before the review. Results are recorded as observed; a skipped or unavailable check is not a pass.

| Check | Command | Result |
|---|---|---|
| Hygiene | `python3 scripts/validate_hygiene.py` | PASS — "Hygiene checks passed." (exit 0) |
| Generated views current/English | `python3 scripts/render_views_en.py --model model/architecture.archimate --out views --check` | PASS — generated views are current and English (exit 0; the tool prints a Dutch "Geschreven" line, which is tool output, not project content) |
| Diff whitespace | `git diff --check` | To be recorded after the draft commit (must be clean) |
| Commit lint (last commit) | `pnpm run lint:commits:last` | To be recorded after the draft commit |
| Model inventory | XML parse of `model/architecture.archimate` | 42 non-diagram elements, 45 relationships, 9 diagram models; no relationship endpoints dangle in the inventory read |
| Issue state/edges | `gh issue view` and GraphQL `blockedBy`/`blocking` for #68/#109/#59/#108 | As recorded in §2; no cycle; #109 not accepted |
| Fresh read-back | `gh issue view 68` and `gh issue view 109` after any change | To be recorded after the final commit |

Negative-path checks for the mapping (performed by inspection, not by editing the repository):
- A boundary with two owners would fail B-68-2; none exists in §8.
- A boundary with an unverifiable entry/exit would fail B-68-3; every entry/exit in §8 is stated as a checkable condition or explicitly marked as an authorization/state record.
- A cycle in the issue graph would fail B-68-4; none exists.
- Reporting #109 as accepted would fail B-68-5; §9 states not accepted.
- Reporting a green build/check as implementation verification or publication would fail B-68-6; this document makes no such claim.

## 12. Review record

**Review status: PENDING FIRST REVIEW.** This revision (v1) is the review input. The independent review is by a different agent (Codex CLI, read-only sandbox, no edits), run against this draft with the issue, acceptance criteria, #109 status and the skill rules as context. The transcript is kept outside this artifact (scratch), not as a repository file. Findings, dispositions and the final verdict are recorded in the next revision; this document is not claimed clean until the coordinator has the final receipt.

## 13. Learning disposition

**Status: PENDING REVIEW / NO SKILL CHANGE YET.** This document makes no skill change. The mapping rules are covered by existing skills: `github-issue-interaction` (full-thread reading, no reaction-as-approval, closed-issue wording not authoritative, separate review transcript outside the artifact, project-vs-issue sync) and `software-factory-meta` (process-component contracts, handoff template, readiness vs completion, gate vocabulary). A new refinement would duplicate that guidance and is outside this issue's scope unless the review identifies a specific missing rule. Learning is recorded as skipped with this rationale, or refined if the review produces a verified, reusable correction; the mechanism and diff will be stated in the next revision. No slash command is claimed to have run.

## 14. Negative path

1. **Missing evidence** → the affected WP/boundary is `unverified`; the document is not `pass`.
2. **Owner approval inferred from a closed state, a reaction, or a merge** → forbidden; the affected claim is `fail`.
3. **Spec/contract acceptance reported as implementation verification or publication** → category error; `fail`.
4. **Introducing new phase-contract semantics before #109 is accepted** → violates #68's correction; `fail`; the document must be reverted to the baseline mapping.
5. **Treating #109 as accepted, or closing #109/#68 without verification** → `fail`; no closure is claimed.
6. **Creating a cycle** (B8 as a prerequisite cycle, or an issue edge pointing back to an ancestor) → `fail`; correct the edge/model only with authorization.
7. **Editing a closed issue, an ADR, the model or a skill to fit this document** → out of scope; `fail`; revert and re-read.
8. **Publishing a release, publication or live-verification claim from this record** → forbidden; this record contains no such claim.
9. **Silent scope creep** (editing #60–#63, #69, #70, #71, #87, skills, schedules, credentials, production) → out of scope; any such change is `fail` and is reverted.
10. **Treating a green CI run, a generated view, or a clean validator as approval** → forbidden; a clean validator is not approval and a green build is not implementation.

## 15. Consumer receipt

- **Status:** PENDING.
- **Reason:** #68 is open for coordinator verification; #58/#59/#69 are open; no consumer has read HLR-68-001; the coordinator has not recorded acceptance. The receipt becomes coordinator-verified only after the coordinator records the result in #68 and closes it (or records an exact blocker).
- **What the coordinator must check:** the mapping tables against live issue state and the model inventory; the one-owner/entry/exit/cycle rules in §8; #109's not-accepted status and the B-68-1 blocker; the actual check results in §11; the review transcript and dispositions; that no issue, label, board item, model, ADR, skill, schedule, credential or production system changed outside this document; and that the commit SHA matches the content revision.

## 16. Change control, status and revision rule

- This document changes no issue, label, board item, ADR, model, requirement, skill, schedule, credential or production system.
- #68 remains **OPEN** with `status:review`; it is not closed by this document. Closure is the coordinator's, after the separate review and this record's verification, or the coordinator records the exact blocker.
- #109 is not modified, accepted or closed by this document.
- No push and no pull request are made by this worker, per the task instruction. The commit is local on `docs/lifecycle-ownership-68`.
- **Revision rule:** this document is versioned by git commit on `docs/lifecycle-ownership-68`. A correction to a mapped fact after the final revision is made in a new revision that states what changed and why, or in a coordinator-approved edit while #68 is open. Closed issues and historical evidence are never edited, reopened or reverted. The final revision is the commit that adds the final text; its SHA is recorded in the #68 evidence comment.
