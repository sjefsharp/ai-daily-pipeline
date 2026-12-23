# Phase Clarification and Revision Policy — AI Daily Pipeline (#96)

## Purpose

Defines the AI Daily Pipeline project profile for phase clarification, fit-gap assessment, decisions, and controlled revision. Builds on the generic contract in `docs/architecture/clarification-fitgap-revision-contract.md` (#95) and aligns with #60 (technology-independent phase and handoff contracts) and #85 (Architecture model and human views).

Separates generic factory-meta coordination from project-specific profiles, decisions, and implementation. AI Daily-specific values (paths, owner mapping, constraints) live in this project profile, not in reusable skills.

## Applicability

Applies across all phases:
1. Motivation / strategic intent
2. Requirements (StrictDoc baseline)
3. Business/Application architecture (ArchiMate model)
4. Research / fit-gap
5. ADR decision
6. Post-decision impact review
7. Specifications / work packages

## Phase entry/exit checklists

Each phase defines explicit entry (DoR) and exit (DoD) criteria:

| Phase | Entry (DoR) | Exit (DoD) |
|-------|-------------|------------|
| Motivation/strategic intent | Approved Mission/Vision exist | Mission/Vision/Goals/Drivers/Principles documented |
| Requirements | Approved strategic objectives exist | StrictDoc UIDs present with acceptance criteria and verification methods |
| Business/Application architecture | Requirements baseline approved | ArchiMate elements/relationships have stable IDs and canonical docs |
| Research/fit-gap | Architecture decision needed | Candidate comparison preserves/loses analysis documented |
| ADR decision | Research complete | Owner approval recorded with date and rationale |
| Post-decision impact review | ADR approved | Affected downstream outputs identified |
| Specifications/work packages | Baseline approved | Port identity, revision, DoR/DoD recorded |

## Question classification

Classify each clarification question by impact, uncertainty, and authority:

| Class | Impact | Uncertainty | Authority | Action |
|-------|--------|-------------|-----------|--------|
| Routine | Low | Low | Delegated | Decide within delegated scope; record recommendation and rationale |
| Material | Medium | Medium | Delegated or owner | Decide within delegated scope; record in PR for review and reversal |
| Strategic | High | High | Owner only | Trigger `clarify`; block affected work until decision |
| Ambiguous | Any | High | Owner only | Trigger `clarify`; do not infer or manufacture intent |

## Clarification triggers

Trigger Hermes `clarify` (one question at a time, never batched) for:

- Material missing information that blocks progress
- Contradictory constraints between sources
- Unapproved scope or architecture decisions
- Questions requiring owner approval (credentials, production changes, schedule)

Never trigger `clarify` for:
- Routine low-risk details within delegated authority
- Information already available in repository documents
- Decisions already recorded in issue comments or canonical documents

If the human is unavailable, the tool times out, or cannot deliver:
1. Record the unanswered question, options, recommendation, affected work, and evidence in a comment on the relevant issue
2. Tag the configured owner once
3. Keep affected work blocked pending a decision
4. Continue independent work on unaffected items

An unanswered question or a preselected option is NOT approval.

## Dispositions

For each review finding or clarification question, record one disposition:

| Disposition | When to use | Effect |
|-------------|-------------|--------|
| Proceed | Finding resolved or not applicable | Continue work; record evidence |
| Revise | Finding requires bounded change | Fix, commit, push, re-trigger checks; add regression test |
| Decision-required | Finding requires owner approval | Trigger `clarify`; block affected work |
| Blocked | Finding requires unavailable resource or decision | Record exact blocker; stop affected work; continue independent work |

## Bounded rework and resume rules

When a bounded set needs revision:

1. Identify the affected baseline revision
2. Propose targeted changes only (not global rewrite)
3. Record producer, consumer, matching work-product ports
4. Record readiness (DoR) and completion (DoD) criteria
5. Record verification evidence and blockers
6. Resume from the last valid baseline after revision

Cap correction attempts at 2 per finding. Escalate on the third attempt.

## Interactive and unattended runs

**Interactive runs** (human present):
- Use `clarify` for material questions in real time
- Record decisions immediately in issue comments
- Proceed or block based on live decisions

**Unattended runs** (CI/automation):
- No `clarify` available; all questions must be pre-resolved
- Any unresolved question → `unverified`/`fail`, never `pass`
- Record blocked items with exact file:line references
- Continue independent work on unaffected items

## Alignment with #60 and #85

- **#60 (technology-independent phase and handoff contracts):** This profile uses the canonical phase-contract format from #69/#60. Port identities, revisions, DoR/DoD, gate results, and consumer receipts follow the canonical contract.
- **#85 (Architecture model and human views):** This profile references ArchiMate model elements and StrictDoc requirements from #85. No new ArchiMate element types or StrictDoc requirements are introduced; existing IDs are preserved.

## Decision rights

| Decision type | Authority | Escalation |
|---------------|-----------|------------|
| Routine technical choices | Delegated (agent) | Record in PR for review |
| Scope changes | Owner | Trigger `clarify` |
| Credentials/production | Owner | Trigger `clarify`; never bypass |
| Schedule/publication | Owner | Trigger `clarify`; never bypass |
| Architecture decisions | Owner (#109) | Trigger `clarify` |

## Verification evidence

- #69 canonical phase contracts accepted (baseline for programme-level integration)
- #95 clarification, fit-gap, revision contract (this profile's generic basis)
- #76 vendor validator (PR #127)
- #78 issue graph validation: 7/7 PASS
- #94 onboarding fixture tests: 8/8 PASS

## Diagram

```mermaid
flowchart LR
  A[Phase entry] --> B{DoR met?}
  B -->|No| C[Blocked; record blocker]
  B -->|Yes| D[Execute phase work]
  D --> E{DoD met?}
  E -->|No| F[Revise; bounded rework]
  E -->|Yes| G[Consumer receipt]
  G --> H{Approved?}
  H -->|No| I[Owner decision; clarify]
  H -->|Yes| J[Next phase]
  F --> D
  I --> D
```

## Verification

- Read #60, #69, #95, #85
- Inspect existing owning skills and project baseline
- Apply the phase checklist
- Call `clarify` for material questions; record actual tool outcomes
- Record scope, sources, and acceptance to any worker
- Reconcile human replies before closing
- Use `/learn` or `/refine` for verified reusable lessons; inspect the diff and run regression checks
- Report exact evidence or blockers; preserve unrelated work and approved decisions

## Maintenance

Review this policy at each phase transition. Update when:
- Phase gate criteria change
- New phases are added or removed
- Owner decision authority changes
- #60 or #85 are revised

Record all changes in the project change log with approver, date, and scope.
