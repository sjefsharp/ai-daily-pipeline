# Issue ↔ PR Lifecycle and Status Policy (#119)

Parent: #117. Follow-up to #58, #94, #95 and #108.

Defines a portable issue↔pull-request lifecycle and status mapping, plus the AI Daily mapping. It is the reference that #120 (skill integration), #121 (safe PR linking/closure), #122 (automation/permissions) and #123 (profile application) build on. Generic policy stays here; AI Daily identifiers and any live policy changes stay in the project profile.

## 1. Portable status model

Four project Status values, reused by issues and project items:

| Status | Meaning |
|---|---|
| `Todo` | Not started (new issue or backlog item) |
| `In Progress` | Active work (branch/PR in progress) |
| `Review` | Ready for review or awaiting a decision |
| `Done` | Accepted and closed |

## 2. Transition table (event → owning action → target status)

| From → To | Owning event/action | Notes |
|---|---|---|
| (none) → Todo | Issue/PR creation; project item add | New work starts Todo |
| Todo → In Progress | Work begins (branch, plan, active task) | Board move only; does not change issue state by itself |
| In Progress → Review | PR opened/marked ready, or work handed for review | Ready-for-review signal |
| Review → Done | Independent acceptance + merge/issue closure | Requires acceptance, not just review approval |
| Any → Todo (reopen) | Reopen of closed issue/item | Returns to backlog |
| Any → Done (close/merge) | Issue closed; PR merged (squash/merge) | Closing keyword or explicit close; merge into default branch |
| PR Open → Closed (abandoned) | Abandoned PR (no merge) | Issue stays open unless explicitly closed |
| Issue with multiple PRs | Each PR links to the issue; one merge does not close if other work pending | Parent/child and multi-PR rules below |

## 3. References vs closing keywords (merge into default branch)

- A **reference** (`#123`, or a non-closing mention) does not close an issue. It is used for partial work, related work, or non-default branches.
- A **closing keyword** (`Closes` / `Fixes` / `Resolves`, optional colon) takes effect only when the PR merges **into the default branch** (`main`). On a non-default branch it does not close.
- The PR body must therefore state which issues it closes only for completed scope on the default branch. Partial work uses a plain reference.

Validator (`scripts/validate_hygiene.py`): a `Closes:` field must contain a recognized keyword adjacent to each issue reference; a bare `#N` without a keyword fails.

## 4. Parent and child gating

- A parent issue is closed only after **its own acceptance** and **all child issues** are complete (accepted or explicitly deferred by the owner). No closure on review approval alone.
- Closing a child does not close the parent.
- Partial/blocked work remains open with the blocker recorded; parent closure requires every child resolved or owner-approved deferral.

## 5. Approval evidence

- `Review → Done` requires independent acceptance (reviewer approval or owner acceptance where the policy requires it), not merely a green check or a submitted review.
- Required approving reviews and thread resolution are governed by the branch ruleset; the policy respects them. Auto-merge, where enabled, still requires all required checks terminal-green and threads resolved before it merges.

## 6. Automation defaults and safeguards

- **Auto-close from board status and bidirectional status sync are OFF by default.** A board move must not bypass acceptance or approval gates.
- Enabling them requires explicit owner authorization with safeguards, and only after the event→action mapping is verified.
- Project status-automation workflows (e.g. "PR merged" / "Item closed") update item status; they do **not** perform the merge or close the issue. Issue acceptance and parent closure remain separately gated.
- Toggles the API cannot expose are recorded as **unknown — manual UI read-back required**, not disabled (see #118 §4).

## 7. AI Daily mapping (profile values, not generic policy)

| Issue/PR state | AI Daily project Status | Notes |
|---|---|---|
| New issue | Todo | |
| Active work | In Progress | |
| PR ready / awaiting review | Review | |
| Accepted and closed | Done | After merge + close verified |
| Abandoned PR (no merge) | stays open (In Progress/Review until decided) | Issue not closed |
| Parent with open children | not Done | Children first |

AI Daily specifics (owner, decision authority, any live policy) live in the project profile; this table is the generic mapping.

## 8. Conflict resolution and recovery

- If a project move and an issue/PR transition disagree, the **issue/PR state and acceptance evidence win**; the board is reconciled to it. Record the reconciliation.
- Reopened issue or cancelled/rejected auto-merge: re-evaluate; do not treat as Done.
- Missing permissions or stale state: record the exact blocker and stop affected advancement; continue independent work.

## 9. Verification

- Deterministic fixtures: wrong base (closing keyword on non-default branch does not close), unrelated issue reference, partial work (reference not close), premature parent closure (blocked), abandoned PR (issue stays open), multiple PRs (one merge does not close if others pending).
- Verify no auto-close on board movement and no bidirectional sync by default; verify parent requires child completion.
- Evidence: tests + authorized integration/dry run; live vs simulated distinguished. Record revision, checks and acceptance.
