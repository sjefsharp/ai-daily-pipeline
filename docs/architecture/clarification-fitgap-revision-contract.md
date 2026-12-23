# Phase-Based Clarification, Fit-Gap, and Controlled Revision (#95)

## Purpose

Defines a reusable, issue-driven process for early clarification, fit-gap assessment, decisions, and targeted revision in the software factory. Separates generic factory-meta coordination from project-specific profiles, decisions, and implementation.

Applies across phases: motivation/strategic intent → requirements → Business/Application architecture → research/fit-gap → ADR decision → post-decision impact review → specifications/work packages.

## Phase coverage checks

Each phase has explicit coverage checks and escalation criteria:

| Phase | Coverage check | Escalation criterion |
|-------|---------------|---------------------|
| Motivation / strategic intent | Approved Mission/Vision/Goals/Drivers/Principles exist | Missing approved intent → block, do not infer |
| Requirements | StrictDoc UIDs present with acceptance criteria and verification methods | Missing UID or criterion → block |
| Business/Application architecture | ArchiMate elements/relationships have stable IDs and canonical docs | Missing document → block |
| Research / fit-gap | Candidate comparison preserves/loses analysis documented | No reproducible fixture → unverified |
| ADR decision | Owner approval recorded with date and rationale | No approval → do not proceed |
| Post-decision impact review | Affected downstream outputs identified | Unassessed downstream → block |
| Specifications / work packages | Port identity, revision, DoR/DoD recorded | Missing port → blocked, not silent match |

## Clarification policy

For each phase, check relevant element and requirement categories. Record each as:
- **Applicable**: check passes, proceed
- **Missing**: gap identified, record and block if material
- **Unknown**: cannot determine yet, record question and rationale
- **Not applicable**: explicitly excluded, record reason

Ask the human for material ambiguities, conflicting constraints, scope, and approval decisions using Hermes `clarify` (one question at a time). Never batch clarification questions. Resolve routine low-risk details within delegated authority. Never manufacture intent or silently defer a blocking question.

If the human is unavailable, the tool times out, is skipped, or cannot deliver:
- Record the unanswered question, options, recommendation, affected work, and evidence in a comment on the relevant issue
- Tag the configured owner once
- Keep affected work blocked pending a decision
- Continue independent work

An unanswered question or a preselected option is NOT approval.

## Fit-gap assessment

Before each decision:
1. Identify candidate options
2. For each option, document what it preserves and loses (reproducible fixture)
3. Record fit (matches requirements) and gap (does not match)
4. Gap requires: owner decision, targeted revalidation, or explicit deferral
5. No selection by name alone; evidence-based selection required

## Impact review after decision

After each approved decision:
1. Identify all downstream outputs affected
2. Record affected handoffs, ports, revisions
3. Trigger targeted revalidation where needed
4. Record disposition: proceed / revise bounded set / request owner decision / block

## Revision contract

When a bounded set needs revision:
1. Identify the affected baseline revision
2. Propose targeted changes only (not global rewrite)
3. Record producer, consumer, matching work-product ports
4. Record readiness (DoR) and completion (DoD) criteria
5. Record verification evidence and blockers
6. Resume from the last valid baseline after revision

## Risk-based decisions

Assess likelihood the proposed choice is wrong or causes harm, and impact if it does.

For low-risk, reversible choices within delegated scope:
- Record the chosen recommendation and rationale
- Make the decision visible in the PR for review and reversal
- A recommended answer is never a human approval

For material, irreversible, unauthorized, or unresolved high-risk choices:
- Ask the authorized person
- Block only affected work
- Escalate uncertainty about threshold or authority
- Keep independent work moving

## Closure reconciliation

Before declaring an issue done:
1. Reread issue comments and linked decisions
2. Identify new human replies
3. Reconcile them with the current revision
4. Resolve or explicitly retain each open question
5. Revalidate affected work and handoffs
6. Record who decided, when, evidence, and resume point
7. Close only when required decisions and acceptance evidence are satisfied

## Generic vs project-specific separation

- Generic contracts (this document): phase clarification, fit-gap, revision, risk-based decisions
- Project-specific values: workflow profile owned by the decider (AI Daily profile lives outside the core skill)
- Do not hardcode AI Daily paths, provider choices, or project numbers in reusable skills

## Verification evidence

- #69 canonical phase contracts accepted (baseline for programme-level integration)
- #76 vendor validator (PR #127, review pending)
- #78 issue graph validation: 7/7 PASS (no cycles, valid parents, ADR boundary labels, gate vocabulary)
- #94 onboarding fixture tests: 8/8 PASS (clarify for missing identity, existing resource reuse, authorization gates)

## Diagram

```mermaid
flowchart LR
  A[Intake / Motivation] --> B[Requirements]
  B --> C[Business/Application architecture]
  C --> D[Research / fit-gap]
  D --> E[ADR decision]
  E --> F[Post-decision impact review]
  F --> G[Specifications / work packages]
  
  B -.->|clarify| H[Human decision]
  D -.->|fit-gap| H
  E -.->|owner approval| H
  
  H -.->|revision| C
  F -.->|targeted revalidation| B
```
