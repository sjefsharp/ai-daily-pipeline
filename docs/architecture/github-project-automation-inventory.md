# GitHub Project and Repository Automation Inventory (#118)

Parent: #117. Follow-up to #58, #94, #95 and #108.

This is an evidence-only inventory. No repository, project, workflow or credential setting was changed during inventory. Every row records **observed** state with a timestamp, and distinguishes *configured*, *enabled* and *observed* behaviour. Settings that the supported API/CLI cannot expose are recorded as **unknown — manual UI read-back required**, never as "disabled".

Inventory timestamp: 2026-12-23 (UTC).

> Review response: the earlier draft reported "30 items, all Done" from a default `gh project item-list` page limit (30). With `--limit 100` the board actually holds 100 items. This revision records per-item correspondence instead of relying on aggregate counts, per the review on line 79, and distinguishes unverified toggles from disabled workflows per the review on line 65.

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

Item count: **100 items** (requires `--limit 100`; the CLI default page size is 30, which is what produced the erroneous "30 items, all Done" in the first draft). Status distribution observed: **70 Done, 2 In Progress, 27 Todo, 1 Review**.

### Correspondence with open issues (per-item, not aggregate)

- Open issues in the repository: **39**.
- Open issues present on the board: **28** — 26 `Todo`, 2 `In Progress`.
- Open issues marked `Done` in the project: **0**. No open issue is prematurely completed, so no correctly completed item would be reset by reconciliation.
- Open issues missing from the board: **11** — these are the backfill set (see §6).

This per-item mapping is what establishes correspondence; aggregate counts alone do not (an equal count does not prove that the same items are involved).

Limitation: the 70 `Done` items were not individually reconciled to closed issues in this inventory; that inverse check is a follow-up and does not affect the finding that no open issue is marked `Done`. `gh project item-list --format json` requires `--owner` and `--limit` when not interactive; the GraphQL `status` field is not a direct member of `ProjectV2Item`, so status is read through `fieldValues`.

## 4. Native project workflow toggles — unverified vs disabled

The following project-level automation toggles are **not observable through the documented GitHub API/CLI surface** used here. Their state is therefore **unknown — manual UI read-back required**, not "disabled". An enabled workflow that has not yet processed a relevant event would produce the same "no automation observed" signal, so the two must not be conflated.

| Capability | Observed via API/CLI | Status |
|---|---|---|
| Auto-add issues/items to project | Not exposed by API/CLI | Unknown — manual UI read-back required |
| Sub-issues | Native issue feature; #117 has 0 sub-issues | Feature exists; whether configured is a UI setting |
| Item added / item closed / reopened workflows | Not exposed by API/CLI | Unknown — manual UI read-back required |
| PR linked / merged | PRs link via closing keywords or the Linked pull requests field | Observed linkage; no automated status transition observed (does not prove a workflow is disabled) |
| Review events | Review state is a separate signal | No automated transition observed (unverified) |
| Auto-close issue | Not exposed by API/CLI | Unknown — manual UI read-back required |
| Archive | Not exposed by API/CLI | Unknown — manual UI read-back required |
| Separate status sync | Not exposed by API/CLI | Unknown — manual UI read-back required; risk of bidirectional drift if enabled |

No categorical "Not configured"/"disabled" claim is made for any row whose toggles the API cannot read. The correct state for each is *unknown until manual UI read-back*.

## 5. Plan limits and unknowns

- Plan-dependent project automation limits were not determinable from the available CLI/API surface; treated as unknown and not asserted.
- Workflow configuration visibility differs between the UI and the API; settings the API cannot expose are recorded as *unknown — manual UI read-back* rather than inferred or asserted as disabled.

## 6. Backfill

Per-item correspondence (§3) establishes the backfill set explicitly rather than from aggregate counts:

- Open issues missing from the board: **11**. These require explicit backfill (add the items and set Status), tracked by #123–#125.
- Open issues already on the board and not `Done`: 28 (26 `Todo`, 2 `In Progress`). These are correctly represented and should not be reset.
- No open issue is marked `Done`; no correctly completed item needs resetting.

## 7. Evidence and manual read-back

- `gh api repos/sjefsharp/ai-daily-pipeline --jq '{allow_auto_merge, default_branch, has_issues}'`
- `gh api repos/sjefsharp/ai-daily-pipeline/actions/workflows --jq '.workflows[] | {name,state,path}'`
- `gh api graphql ... projectV2(number:1) { fields { ... } }` (field definitions)
- `gh api graphql ... projectV2(number:1) { items(first:100) { ... } }` (item count 100; content issue numbers)
- `gh project item-list 1 --owner sjefsharp --limit 100 --format json` (100 items; status distribution 70/2/27/1)
- Per-item correspondence: map each open issue to its project item status via the item content/state above.
- Manual: Project settings → Workflows (auto-add, sub-issues, item added/closed/reopened, auto-close, status sync) and Workflows UI for every toggle the API cannot expose — the authority for the §4 unknown states.

No settings were changed. Any change requires the owner's authorization and is tracked by #119–#125.
