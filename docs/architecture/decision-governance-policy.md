# Decision governance policy

Status: defined for issue #142 (decision governance series, parent #141).

## Purpose

Decide where deliberation lives, who has authority to decide, and what makes a decision binding — so discussions do not fragment the record and a selected answer is never mistaken for approval.

## Decision surfaces

| Surface | Use for | Persists as |
|---|---|---|
| GitHub Discussion (when enabled) | Open-ended Q&A, ideas, announcements, RFC-style deliberation | Thread + selected answer |
| Issue comment | Work scoping, decisions tied to a task or issue lifecycle | Issue thread + closure record |
| PR review comment | The how of a specific change | PR timeline + review thread |
| Direct owner clarification | Ambiguity that needs one human answer | Answer in the issue/PR/commit context |

Rules of thumb:
- Discussions are conversation without a work queue; issues are work with a lifecycle that finishes.
- Hash out design in an issue before a PR for non-trivial work; the PR then reviews the change, not the design.
- A decision that produces a change needs an issue; a decision that produces a rule needs documentation.
- An answer buried in a thread is not documentation — promote it into `docs/` or an ADR and link it.

## Authority

| Role | Can | Cannot |
|---|---|---|
| Owner (`sjefsharp`) | Approve decisions, change strategic intent or boundaries, authorize live policy or credential changes | — |
| Contributor / agent | Propose, ask clarifying questions, comment, run verification | Approve strategic intent, change approved requirements, self-approve own PR |
| Automated review (Codex, SonarCloud, CI) | Report findings and pass/fail | Approve or override owner decisions |

**Issue-comment approval record (AGENTS.md:L70-L70).** Every binding decision must also be recorded as explicit written approval in an issue comment with approver, date, and scope, and the canonical document must be updated (`approved: yes` / change control). A PR or ADR decision record links to that evidence; it does not replace it. A decision accepted only in a PR or ADR, without the issue-comment approval record, is not binding.

Only the owner's explicit written approval in the issue/PR/ADR record makes a decision accepted. A maintainer or agent comment is evidence, not approval.

## Selected answer is not approval

A GitHub "selected answer" (Discussion mark-answer, poll choice, or agreed reply) is a signal that an answer was chosen for the thread. It is **not** an acceptance record for a decision that has consequences.

Acceptance requires all of:
1. A decision record with `decision_id`, date, status `accepted`, owner, approver, scope.
2. Rationale and the alternatives rejected.
3. Residual risks and reversibility stated.
4. For high-risk decisions, explicit written owner approval named in the record.

## Risk-based escalation

| Risk | Typical changes | Required evidence before acceptance |
|---|---|---|
| Low | Wording, docs clarification, non-behavioral cleanup | Rationale in issue/ADR comment; owner approver |
| Medium | Behavior change in pipeline/CI, new tool or dependency within existing scope | Rationale, alternatives, residual risks, owner approver, test evidence |
| High | Scope change, architecture model change, new dependency, live policy/credential change, delivery surface change | ADR with full record, change-control request, explicit owner approval, validation before and after |

**Overlapping categories.** When a change matches more than one row (for example, a new dependency fits both "new tool or dependency within existing scope" at Medium and unqualified "new dependency" at High), the highest matching risk level applies. Qualify which dependencies belong to each category; never follow a lower row while omitting the higher row's evidence.

Escalate up one risk level when reversibility is low or blast radius is wide.

## GitHub Discussions disabled

This repository has Discussions disabled. The policy still applies:

- Use issue comments and PR reviews as the default surfaces.
- Record decisions in the canonical decision-record locations (`docs/` ADRs or owner decision records), never only in a thread.
- When a discussion would normally be promoted, create the issue/doc and link the discussion-equivalent context.
- Verification for disabled Discussions is simulated: assert the policy text and the fallback behavior, and record `unverified` for any live Discussions path rather than claiming it works.

## Decision record contract

Every binding decision record contains:

- `decision_id`, `date`, `status` (`proposed`/`accepted`/`rejected`/`superseded`), `owner`, `approver`, `scope`
- `drivers`, `requirements`, and model/doc IDs it changes or consumes
- `alternatives`, `rationale`, `consequences`, `residual risks`, `reversibility`
- `technology_scope` (in or out of the record) and `approval`
- For high-risk: change-control reference and before/after validation evidence

Record types: ADR (`docs/architecture/adr/`), owner decision record (`owner-decision-record-*.md`), or PR/owner decision note. Each is a separate record; one decision is not recorded in three places.

## Promotion and closure

- Discussion-equivalent conversation that produces work: create the issue/doc, link the source, then close the source only when the work is merged and closure is recorded.
- A decision record is closed/superseded only with a superseding record or an explicit owner decision to retire it.
- The PR body itself must close linked issues with a recognized closing keyword (`Closes`/`Fixes`/`Resolves` + issue number); a bare issue number in `Issues:` is allowed only for non-closing references, per the repo hygiene validator.
- A clean validator or green CI is not approval. A passing check after a decision does not make it accepted; the record does.

## Testing and verification

- Assert the policy text and the surface matrix exist in the repo.
- Assert the selected-answer-is-not-approval rule is stated.
- Assert the disabled-Discussions fallback path is documented and marked `unverified` for live use.
- Run `python3 scripts/validate_decision_governance.py` locally and in CI; it exits non-zero if any contract section is missing.
- CI discovers it via `scripts/test_decision_governance_validation.py` under the `tests` job (all `scripts/test_*.py` run).
- Run the existing hygiene/risk validators to confirm no contract regressions.
