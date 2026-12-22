# GitHub Workflow Governance (#117)

## Purpose

Make GitHub repository, issue, pull request, and Projects workflows part of repeatable factory initiation. Hermes builds the reusable procedure and applies it to AI Daily Pipeline with verified evidence.

## Repository settings (observed)

| Setting | Observed value | Desired policy | Authorization required |
|---------|---------------|----------------|----------------------|
| `allow_auto_merge` | `false` | Permit auto-merge for eligible PRs using merge method allowed by effective branch rules | Yes (repository setting) |

Verification: `gh api repos/sjefsharp/ai-daily-pipeline --jq '.allow_auto_merge'` → `false`

## Three separate controls (auto-merge policy)

Per #117 acceptance criteria, treat these as three separate controls:

1. **Repository permission** (`allow_auto_merge`): Repository-level setting that permits auto-merge at all. Currently `false`. Enabling it alone does not enroll every PR.

2. **Per-PR auto-merge** (`gh pr merge --auto`): Must be explicitly enabled per PR after the PR is open and checks are running. GitHub does NOT auto-merge automatically when checks are green. This is documented in `software-factory-meta` v0.33.20 and `commit-and-pull-request` v0.8.12.

3. **Project status automation**: Project "Pull request merged" and "Item closed" workflows. These do NOT perform the merge; they only update project item status. Issue acceptance and parent closure are separately gated.

## Native issue/PR/project transitions

Documented transitions:
- Issue: Todo → In Progress → Review → Done (project Status field)
- PR: Open → Review (review threads) → Merge (auto-merge or immediate) → Closed
- Project item: Todo → In Progress → Review → Done (synced with issue Status)

Verification read-back after each transition:
- `gh issue view <N> --json state,labels`
- `gh pr view <N> --json state,mergeStateStatus,reviewDecision,mergedAt`
- `gh project item-list` with Status field value

## Reusable factory initiation

The owning procedure (`software-factory-meta`) invokes:
1. `guided-repository-setup` (Step 1)
2. `secure-repo-hygiene` (Step 2, including commitlint gate)
3. `github-ruleset` (Step 3)
4. `github-project-board` (Step 4)
5. `github` / `github-issue-interaction` (Step 5)

All generic procedures are portable; AI Daily settings live in a project profile. No AI Daily identifiers hardcoded in reusable skills.

## Project workflow configuration

Configure and verify:
- Project "Pull request merged" → updates PR item to Done
- Project "Item closed" → updates closed issue item to Done

These workflows do not perform the merge. Issue acceptance and parent closure remain separately gated.

## Auto-merge verification protocol

Before requesting `gh pr merge --auto <N>`:

1. Verify PR head commit
2. Verify accepted scope (all acceptance criteria met)
3. Verify required decisions (owner approval where required)
4. Verify review threads all resolved (`isResolved: true`)
5. Verify effective rules (required status checks present and passing)
6. Enable auto-merge: `gh pr merge <N> --squash --auto`
7. Monitor until `MERGED` with `mergedAt`
8. Reconcile linked issues and Project items after merge

States recorded separately: requested, merged, blocked, verified.

## Blocker

Repository-level `allow_auto_merge=false` prevents per-PR auto-merge from being enabled. Changing this setting requires owner authorization. Documented here; not changed without approval.

## Evidence

- `gh api repos/sjefsharp/ai-daily-pipeline --jq '.allow_auto_merge'` → `false`
- `software-factory-meta` v0.33.20: auto-merge clarification + remote-write guard
- `commit-and-pull-request` v0.8.12: auto-merge per-PR requirement documented

## Diagram

```mermaid
flowchart LR
  A[Repository setting: allow_auto_merge=false] --> B[Per-PR: gh pr merge --auto]
  B --> C[PR merged with mergedAt]
  C --> D[Project: Pull request merged → Done]
  E[Issue closed] --> F[Project: Item closed → Done]
  C --> G[Linked issues reconciled]
  G --> F
  style A fill:#f96,stroke:#333
```
