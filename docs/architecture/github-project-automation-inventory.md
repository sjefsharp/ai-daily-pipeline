# GitHub Project and Repository Automation Inventory (#118)

Parent: #117. Follow-up to #58, #94, #95 and #108.

This is an evidence-only inventory. No repository, project, workflow or credential setting was changed during inventory. Every row records **observed** state with a timestamp, and distinguishes *configured*, *enabled* and *observed* behaviour.

Inventory timestamp: 2026-12-23 (UTC).

## 1. Repository

| Setting | Observed value | Notes |
|---|---|---|
| Default branch | `main` | |
| `has_issues` | `true` | |
| `allow_auto_merge` | `true` | Changed from `false` recorded in `github-workflow-governance.md`; per-PR auto-merge is still a separate per-PR action |
| `allow_merge_commit` / `allow_squash_merge` / `allow_rebase_merge` | all `true` | All merge methods permitted by the repository |
| Branch protection / ruleset | `main-protection` active | Required checks and thread resolution enforced server-side |

Evidence: `gh api repos/sjefsharp/ai-daily-pipeline --jq '{allow_auto_merge, allow_merge_commit, allow_squash_merge, allow_rebase_merge, default_branch, has_issues}'`.

Limitation: some repository settings (e.g. fine-grained branch/ruleset internals) are exposed via the REST/GraphQL API but not all are reflected in the Workflows UI; the UI remains the manual read-back path.

## 2. GitHub Actions workflows

| Workflow file | Workflow name (API) | State | Triggers |
|---|---|---|---|
| `.github/workflows/ci.yml` | `ci` | active | `pull_request`, `push` to main, `workflow_call` |
| `.github/workflows/pages.yml` | `Deploy ArchiMate views` | active | push to main (Pages deployment) |
| CodeQL (dynamic) | `CodeQL` | active | `pull_request`, push, schedule |

Recent runs observed: `ci` success, `Deploy ArchiMate views` success, `PR #152` success.

Limitation: there is no repository-hosted workflow that drives project item status or auto-close. Native project workflows (if any) live in the Project settings UI and are not exposed as repository Actions. The documented API surface does not expose project workflow toggles; manual UI read-back is the authority for those.

## 3. GitHub Project (number 1, `AI Daily Pipeline`, `PVT_kwHOAOPtN84Bwh0h`)

Fields:

| Field | Type | Options / notes |
|---|---|---|
| Title | TITLE | — |
| Assignees | ASSIGNEES | — |
| Status | SINGLE_SELECT | `Todo`, `In Progress`, `Review`, `Done` |
| Labels | LABELS | — |
| Linked pull requests | LINKED_PULL_REQUESTS | — |
| Milestone | MILESTONE | — |
| Repository | REPOSITORY | — |
| Reviewers | REVIEWERS | — |
| Parent issue | PARENT_ISSUE | — |
| Sub-issues progress | SUB_ISSUES_PROGRESS | — |
| Created / Updated / Closed | TIMESTAMP | — |

Item count observed: 30. Status distribution observed: **30 items, all `Done`**.

Drift finding: the board reports 30 items in `Done`, while 30 issues are `open` in the repository. Board status and issue state are not currently reconciled. This is the core reconciliation gap #123–#125 address; inventory only records it and changes nothing.

Limitation: `gh project item-list --format json` requires `--owner` when not interactive; the GraphQL `status` field is not a direct member of `ProjectV2Item`, so status must be read through `fieldValues`. Manual UI read-back remains the fallback.

## 4. Native workflows inventory (the events #118 must cover)

| Capability | Observed | Notes |
|---|---|---|
| Auto-add issues/items to project | Not enabled as a repository workflow; project auto-add is a Project UI setting | UI-only; no API read-back |
| Sub-issues | Supported natively; #117 has 0 sub-issues; #58/#63 use native parentage in text | Parent/child linkage is issue-native |
| Item added / item closed / reopened workflows | Not configured (no project automation observed) | UI-only toggles |
| PR linked / merged | PRs link via closing keywords or the Linked pull requests field | No automated status transition observed |
| Review events | Not automated to project status | Review state is a separate signal |
| Auto-close issue | Not configured | Auto-close is distinct from closing a PR |
| Archive | Not configured | Manual |
| Separate status sync | Off by default; not configured | Risk of bidirectional drift if enabled |

## 5. Plan limits and unknowns

- Plan-dependent project automation limits were not determinable from the available CLI/API surface; treated as unknown and not asserted.
- Workflow configuration visibility differs between the UI and the API; settings that the API cannot expose are recorded as "UI manual read-back" rather than inferred.

## 6. Backfill

Existing board items requiring explicit backfill/reconciliation: all 30 items currently show `Done` while their issues are open. Reconciliation is out of scope for this inventory issue and is tracked by #123–#125.

## 7. Evidence and manual read-back

- `gh api repos/sjefsharp/ai-daily-pipeline --jq '{allow_auto_merge, default_branch, has_issues}'`
- `gh api repos/sjefsharp/ai-daily-pipeline/actions/workflows --jq '.workflows[] | {name,state,path}'`
- `gh api graphql ... projectV2(number:1) { fields { ... } }` (field definitions)
- `gh api graphql ... projectV2(number:1) { items(first:100) { ... } }` (item count 100 cap)
- `gh project item-list 1 --owner sjefsharp --format json` (30 items, all Done)
- Manual: Project settings → Workflows (auto-add, sub-issues, item added/closed/reopened, auto-close, status sync) and Workflows UI for any settings the API does not expose.

No settings were changed. Any change requires the owner's authorization and is tracked by #119–#125.