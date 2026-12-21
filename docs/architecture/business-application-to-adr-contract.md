# Business and Application to Architecture Decision Contract

Status: accepted. This contract is the boundary between the approved Business/Application layer and architecture research, decision-making, and ADRs. It does not approve technology or replace the StrictDoc baseline, ArchiMate model, canonical documents, or motivation/strategic layer.

## Purpose

Every architecture decision must cascade from one boundary to the next:

`Approved strategic intent` → `StrictDoc requirements/constraints` → `Business/Application model and canonical documents` → `Traceability matrix` → `Architecture research and ADR` → `Change control/implementation/CI` → `Verification and live check`

The contract prevents an ADR from inventing scope, silently moving a deferred item into the first slice, or making a decision that the model/motivation layer does not support.

## Authority and sources

Authoritative, in priority order:

1. Approved ArchiMate motivation/strategic elements and canonical strategy documents.
2. Owner-approved StrictDoc requirements/constraints, except `ADIQ-NFR-003`, which is proposed and blocked.
3. The ArchiMate Business/Application model, canonical element/relationship documents, views, and traceability matrix.
4. This contract and the ADR records.
5. Derived views, research notes, and generated reports.

A technology choice may not change approved requirements, strategic intent, or model content. If it does, route it through change control and update the source artifacts together.

## Scope statuses

Every ADR must declare exactly one primary scope status:

- `first-slice`: required by an approved in-scope requirement and compatible with the first-slice product set.
- `deferred`: approved but explicitly later phase (for example, the spoken edition under `ADIQ-FUNC-011`).
- `optional/future`: useful future/operational capability, not required for the first slice; may be designed but must not be delivered by the scheduled task.
- `operational/CI`: an internal delivery/validation capability that does not add a product or external publishing action.
- `out-of-scope`: recorded as rejected/not considered, with reason.

An ADR may contain more than one capability, but it must state the primary status and separate any deferred/optional parts. A deferred or optional item must not be described as first-slice, published, or delivered by the scheduled task.

## Required ADR boundary section

Every ADR must include a `## Boundary and traceability` section with these fields:

- `Scope status:` one of the statuses above.
- `Requirement refs:` StrictDoc UIDs, or `None/deferred` with the reason.
- `Model refs:` ArchiMate element/relationship IDs or canonical paths, or `Not modeled/deferred` with the reason.
- `Strategic refs:` Goal/Driver/Principle/Requirement/Constraint names or IDs.
- `Delivery boundary:` what is produced, where it is delivered, and whether the scheduled task is allowed to do it.
- `Publish boundary:` whether this ADR adds external publishing; it must be `none for the scheduled task` unless separately authorized.
- `Data boundary:` Git canonical/SQLite derived local/Neon optional/Supabase optional; local mode must not require hosted services.
- `Runner boundary:` GitHub-hosted runner primary; self-hosted runner only as an approved fallback/exception with isolation.
- `Key handling:` credentials stay in Hermes/`.env` and GitHub Actions secrets; no key values in the repository, logs, prompts, or generated artifacts.
- `Vendor-neutrality:` provider/model routing is operational, not editorial; story selection remains vendor-neutral and independent of tooling preference.
- `Confirmation:` how the boundary is checked, including link/coverage checks and any failover or negative test.

## Boundary rules

1. **No scope invention.** An ADR may introduce a technology only within its declared scope. If it needs a new requirement, strategic intent, or model element, that is a change-control item, not a silent ADR decision.
2. **No deferred delivery.** `ADIQ-FUNC-011` (spoken edition) is approved but deferred. It must not be delivered in the first slice. Audio may be designed and architected as a future/optional surface, but the first-slice product set remains the readable edition, daily index, and internal audit.
3. **No scheduled-task publishing.** `ADIQ-NFR-001` says the scheduled task shall not create new daily files or perform external publishing actions. Website/content and audio publication, if ever enabled, must be a separate, approved, manual or separately scheduled release step. CI may build/preview/verify; it must not publish autonomously.
4. **No hidden system changes.** `ADIQ-CON-001` prohibits autonomous changes to the scheduled task or other systems. Runner provisioning, homelab changes, hosting changes, and credential changes require approval, a snapshot/read-back where applicable, and audit.
5. **No fabrication or unverified pass.** Facts, sources, gate outcomes, and accessibility/file/action claims must be explicit. An LLM may assist drafting/judgment but is not the sole source of truth. Absence of an error is not PASS.
6. **Vendor-neutral editorial judgment.** Multi-provider AI routing (OpenRouter, NVIDIA NIM, OpenAI/GPT-6.2) is an operational capability. It must not create vendor quotas, forced themes, mandatory conclusions, or a default GitHub/Copilot/VS Code story center. Cross-vendor agent primitives get independent weight.
7. **No secrets in the repository.** Use existing Hermes/`.env` credentials and GitHub Actions secrets for CI. Do not commit `.env`, key files, tokens, or key values. Do not print secrets in issues, PRs, logs, prompts, or generated views. GitHub-hosted runners can access secrets through the workflow; they do not require keys to be written to the runner or repository.
8. **Runner reversal.** GitHub-hosted standard runners are the primary runner for public-repo CI/CD. A self-hosted homelab runner is an optional fallback/exception, not the default. If the GitHub-hosted runner can execute the job with secrets and the required tools, use it. Self-hosted use requires isolation, ephemeral execution, least privilege, and a hosted failback.
9. **Managed data is optional.** Git is canonical; SQLite is derived local; Neon/Supabase are optional managed paths. Local/CI validation must not require a hosted database. Backups, restore, pause/scale-to-zero, egress/storage limits, and exit paths must be recorded.
10. **Accessibility and audio independence.** The readable edition must remain independently readable. Audio must be separately authored, transcripted, and distributable; it must not be a verbatim read-aloud or a replacement for the text. Audio is deferred/future unless separately approved.

## ADR acceptance checklist

An ADR is acceptable only when:

- It has a clear status, date, decision-makers, context, drivers, options, outcome, consequences, and confirmation.
- It declares one primary scope status and separates deferred/optional parts.
- It links at least one requirement, model, or strategic source, or explicitly marks the item deferred/out-of-scope with a reason.
- It respects the publish boundary: no external publishing from the scheduled task unless separately authorized.
- It declares the runner and key-handling boundaries.
- It records rejected options, consequences, residual risks, and a confirmation path.
- It does not claim implementation, publication, or verification from generation or a green run alone.

## Cascading verification

Run and record:

- The strategic-model validator with strict checks and link/view checks.
- The ADR boundary check (link/checklist/scope-status checks).
- A diff/secret scan for key material and `.env`/secret files in tracked content.
- The relevant build/CI checks and a separate review.
- A live URL/feed/rollback check before any publication or verification claim.

A clean validator is not approval, and a green CI run is not implementation. The contract is satisfied only when the source artifacts, ADR, change record, CI, and verification agree.