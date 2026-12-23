# Decision record contract

Status: defined for issue #143 (decision governance series, parent #141).

## Purpose

Every decision must be traceable from discussion through authorized acceptance to the affected requirements, architecture, and work. A decision record is the single authoritative source for: what was decided, why, who approved it, what it affects, and when it should be reassessed.

## Decision record format

Every binding decision is a separate record with these fields:

| Field | Required | Meaning |
|---|---|---|
| `decision_id` | Yes | Stable identifier for the decision's life (e.g. `ADR-011`, `OWNER-001`). Links the issue graph and artifact DAG; never substitutes for an issue number. |
| `date` | Yes | Decision date, `YYYY-MM-DD`. |
| `status` | Yes | `proposed` / `accepted` / `rejected` / `superseded`. Status is explicit; never inferred. |
| `owner` | Yes | Role/account that owns the decision (e.g. `sjefsharp`). |
| `approver` | Yes | Role/account that gave explicit written approval. |
| `scope` | Yes | What is in or out of the decision. |
| `drivers` | Yes | Approved strategic drivers/requirements the decision serves. |
| `rationale` | Yes | Why this option was chosen, tied to drivers and evidence. |
| `constraints` | Yes | Constraints the decision must respect (hardware, boundary, schedule). |
| `alternatives` | Yes | Options considered and rejected, each with a reason. |
| `consequences` | Yes | Positive, negative/risky, and neutral consequences. |
| `residual risks` | Yes | Risks that remain after the decision. |
| `reversibility` | Yes | How and how easily the decision can be reversed. |
| `affected records` | Yes | ADRs, StrictDoc UIDs, ArchiMate IDs, canonical docs changed or consumed. |
| `affected issues` | Yes | Issues opened, closed, or superseded by the decision. |
| `reassessment` | Yes | When/why the decision should be revisited after a change. |
| `technology_scope` | Yes | In or out of the decision; no scope invention. |
| `approval` | Yes | Change-control reference and the issue-comment approval record link. |

## Statuses

- `proposed`: drafted, options compared, awaiting owner approval. Not binding.
- `accepted`: owner approved with explicit written issue-comment approval (approver, date, scope) and canonical document updated (`approved: yes` / change control). Binding.
- `rejected`: declined, with reason recorded.
- `superseded`: replaced by a later decision. The superseding record identifies the affected work and the required handoff.

Status is never inferred from a green CI run, a merge, or an absence of objection.

## Authority

- Proposer: any contributor or agent may draft a proposed decision and list alternatives.
- Approver: only the owner (`sjefsharp`) accepts a decision, recorded as explicit written approval in an issue comment with approver, date, and scope (AGENTS.md:L70-L70), and the canonical document is updated.
- Automated review (Codex, CI, scans): reports findings; does not approve or override.

## Superseding a decision

A superseding decision record must:
- Set `status: superseded` on the earlier record and link the superseding `decision_id`.
- Identify the affected work (issues, PRs, ADRs, canonical docs) and the required handoff to consumers.
- State the reassessment trigger for the new decision.

## Not every decision needs an ADR

Architecture decisions that change technology, scope, requirements, or the model go in `docs/architecture/adr/` as MADR/ADR records (see `template.md`).

Routine decisions that do not change scope or strategy (wording, docs clarification, non-behavioral cleanup) are recorded in the issue comment or PR review and do not need an ADR. The issue comment must still carry the approval evidence (approver, date, scope) when the decision is binding.

## Positive example — an ADR is required

ADR-011 (retire SPEM, adopt phase contracts): changes the normative workflow engine and migration boundary. It has `decision_id: ADR-011`, `status: accepted`, owner `sjefsharp`, approver `sjefsharp`, rationale, constraints, rejected options, consequences, affected records (phase contracts, #110 migration), affected issues (#108, #110), reassessment target, and an issue-comment approval record. Traceable from discussion → acceptance → affected requirements → implementation → CI.

## Negative example — no ADR needed

A wording fix to `docs/delivery-charter.md` that clarifies a stage name without changing scope, requirements, or the model: recorded in the issue/PR comment with approver, date, and scope; no ADR, no `decision_id` in `docs/architecture/adr/`. Treating it as an ADR would be scope invention.

## Where records live

- Architecture decisions: `docs/architecture/adr/ADR-<number>-<short-title>.md` (MADR template).
- Owner decisions: `docs/architecture/owner-decision-record-<slug>.md`.
- Routine decisions: the issue comment or PR review that carries the approval evidence.

**Single canonical location.** A decision is recorded in exactly one place. Do not duplicate the same decision across an issue comment, a PR review, and an ADR. Link from related issues/PRs to the canonical record instead.

## Validation

Run `python3 scripts/validate_decision_records.py <record-file>` to confirm a decision record satisfies the contract. It exits non-zero on any missing required field. The regression suite is `scripts/test_decision_records_validation.py`. Both are discovered by the CI `tests` job (all `scripts/test_*.py` run).
