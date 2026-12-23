# Reusable Onboarding Profile (#120)

Parent: #117. Follow-up to #58, #94, #95 and #108.

Defines the reusable onboarding profile that `software-factory-meta` uses to invoke the workflow-governance and project-board procedures at repository/project initiation. Generic procedure lives in the skills; this profile holds AI Daily identifiers and any live policy.

## Purpose

Make GitHub repository/project workflows part of repeatable factory initiation: load the owning procedures, record an inventory, propose the transition table and mapping, and verify clean onboarding with entry/exit evidence and failure recovery.

## Invocation and order

1. Before Step 1: load `github-project-workflow-governance`. Inventory repository settings, Actions workflows, project fields/items, and native toggles (record toggles the API cannot expose as *unknown — manual UI read-back required*, not disabled). Propose the portable transition table and the AI Daily mapping in the profile.
2. Step 4 (project): load `github-project-board`. The workflow-governance procedure supplies the lifecycle/status policy and automation defaults (auto-close and bidirectional sync OFF by default).
3. Keep IDs, owners, policy decisions and status mappings in the project profile — not hardcoded in the skills.

## Entry evidence

- Inventory read-back recorded (settings, workflows, project fields/items, toggle unknowns).
- Project profile present with IDs, owners, policy, status mapping.
- Required skills available (`github-project-workflow-governance`, `github-project-board`).

## Exit evidence

- Transition table + AI Daily mapping recorded in the profile.
- Backfill set known (per-item correspondence, not aggregate counts).
- Idempotent rerun verified (running onboarding twice yields the same state).
- Failure recovery defined and exercised for missing permissions, existing board, and partial setup.

## Automation defaults (safeguards)

- Auto-close from board status and bidirectional status sync: OFF by default.
- Project status-automation workflows update item status only; they do not merge or close issues. Issue acceptance and parent closure remain separately gated.
- A board move must not bypass acceptance or approval gates; issue/PR state and acceptance evidence win.

## Verification (idempotence, permissions, existing board, partial setup)

- Idempotent rerun: a second onboarding run does not duplicate items or change statuses unexpectedly.
- Missing permissions: recorded as a blocker with the exact error; affected work paused, independent work continues.
- Existing board: reused, not recreated; items reconciled by content/issue identity (per-item, not aggregate).
- Partial setup: missing pieces recorded as blocked/unverified with the exact gap; not treated as complete.
- Live vs simulated evidence distinguished; no invented API/report settings.

## Failure recovery

- Re-run inventory on the failure point; record the exact blocker (file/setting/error) and stop affected advancement. Do not use admin bypass or ruleset bypass.

## Acceptance

- [ ] Skill/procedure changes define entry/exit evidence and failure recovery (done in `software-factory-meta` v0.40.0).
- [ ] Idempotent rerun, missing permissions, existing board and partial setup verified.
- [ ] /learn or /refine captures verified reusable lessons (done: workflow-governance v0.2.0, software-factory-meta v0.39.0/v0.40.0).
- [ ] Project-specific settings and decision authority remain explicit in the profile.
