# ADR-008: GitHub-hosted runner primary, self-hosted runner fallback, and CI/CD orchestration

- Status: accepted
- Date: 2026-12-21
- Decision-makers: Acting architect (agent) on behalf of owner `sjefsharp`
- Consulted: Owner `sjefsharp` (review)
- Informed: Repository readers
- Type: Technology / infrastructure
- Tags: GitHub-hosted runner, self-hosted runner, homelab, Proxmox, systemd, Ansible, Kubernetes, ARC, GitHub Actions, CI/CD, ephemeral runner, secrets

## Context and Problem Statement

GitHub Actions should orchestrate the pipeline, website/content build, validation, and later audio build. GitHub-hosted standard runners are free for public repositories and are the default for validation. The owner asks whether a self-hosted homelab runner can be reversed in favor of a GitHub-hosted runner, with a fallback path for NVIDIA/OpenRouter/OpenAI keys and a final alternative. A self-hosted runner on a homelab may be needed only for heavy jobs, persistent local services, network placement, or a case GitHub-hosted runners cannot cover. The runner lifecycle must not create an insecure persistent runner or a hidden schedule. The owner requires that keys remain in this environment and are not saved to the GitHub repository. GitHub-hosted runners can access repository secrets through the workflow without writing key values to the runner, logs, or repository.

## Decision Drivers

- ADIQ-NFR-001: self-contained runnable output; CI/CD must work from a clean checkout and fail closed.
- ADIQ-NFR-002: preserve checks, registers, regression, and change control.
- ADIQ-CON-001: no autonomous schedule/system changes; no hidden automation; any runner provisioning/system change must be approved and audited.
- Free/open source or free to use; supported runner/runtime; fit the current machine/homelab; keep the machine usable for development.
- Runner security: ephemeral workspaces, least privilege, no untrusted code on a persistent runner, secrets isolation, and a hosted fallback.
- Key handling: no key values in the repository, logs, prompts, or generated artifacts; existing credentials in Hermes/`.env` and GitHub Actions secrets only.
- CI/CD orchestration should be explicit and reviewable: dispatch, job, gate, artifact, verification, and rollback.

## Considered Options

- GitHub-hosted standard runners only.
- GitHub-hosted primary, with an optional ephemeral self-hosted homelab runner as fallback for heavy/placement-sensitive jobs.
- Self-hosted runners only.
- A GitHub-hosted workflow that provisions/starts a homelab runner by reaching the homelab directly.
- Kubernetes Actions Runner Controller (ARC) on a homelab Kubernetes cluster, or equivalent managed runner pool.
- External CI/CD service.

## Decision Outcome

Chosen option: "GitHub Actions orchestrates jobs; GitHub-hosted standard runners are the primary runner for public-repo CI/CD; an optional ephemeral self-hosted homelab runner is a fallback/exception only when a job cannot be run on GitHub-hosted runners, is provisioned/started/renewed/retired by homelab automation (Ansible/Proxmox hook/systemd/cron, or ARC/Kubernetes if the homelab uses Kubernetes), and is never reached by a GitHub-hosted workflow without an approved network/VPN path," because it keeps the default simple, free, and repository-native, uses GitHub-hosted runners for the normal AI/API/CI jobs, and preserves a controlled self-hosted fallback only when justified.

Rejected options: self-hosted-only runners because they add maintenance and single-point failure; a GitHub-hosted workflow that provisions/starts a runner on an offline homelab because it cannot reach the machine without an approved network/VPN path; a persistent self-hosted runner running untrusted code because it creates a supply-chain/exposure risk; external CI because it adds cost/integration; ARC/Kubernetes only when the homelab actually uses Kubernetes, not as a default complexity.

### Runner lifecycle and isolation (fallback only)

- Default: GitHub-hosted standard runners. Jobs use repository/org/environment secrets; key values are not written to the runner, workspace, logs, or repository.
- Fallback/exception: homelab automation creates a dedicated runner host/user/VM/container or ARC namespace, registers the runner with a short-lived/least-privilege token, and configures labels/ephemeral mode.
- Start/renew/retire: homelab systemd/cron/Ansible/Proxmox hook or ARC manages process and lease lifecycle. GitHub Actions dispatches jobs; it does not need to reach an offline homelab.
- Ephemeral: one job per runner/lease where possible; clean workspace; no persistent cache/state across untrusted jobs; audit logs.
- Least privilege: dedicated runner user, no host root by default, network egress allowlist where possible, secrets only in GitHub/Hermes secret stores, no personal credentials on the runner.
- Security: pin actions to full SHAs; require review for self-hosted runner changes; separate public-validation and private-heavy jobs; test failback to GitHub-hosted; monitor runner health and disk/network.
- Confirmation: an ephemeral self-hosted job runs, cleans up, and fails over to GitHub-hosted when the runner is unavailable. If the job can run on GitHub-hosted with secrets, it must use GitHub-hosted.

### Consequences

- Good: default hosted CI remains free/simple and repository-native; normal API/CI jobs use GitHub-hosted runners; a self-hosted fallback is available only when necessary; ephemeral runners reduce persistent state; a hosted fallback prevents a single point of failure; keys stay in secret stores and outside the repository.
- Bad/risky: homelab maintenance, power/network/storage, security patching, runner token/secret management, VPN/network reach, Kubernetes complexity, and the risk of an unintended persistent runner or schedule. These are fallback costs, not the default.
- Neutral: the machine must remain usable for development; self-hosted jobs must be limited to approved work; website/audio builds may use GitHub-hosted by default and self-hosted only as an approved fallback.

### Confirmation

Run an end-to-end test: dispatch a normal job to GitHub-hosted with secrets, confirm no key value appears in logs/workspace/repository; then test the optional self-hosted fallback only if needed, confirm ephemeral cleanup, secret isolation, and failback to GitHub-hosted. Test runner health/renew/retire if used. Verify no schedule or autonomous publishing was added; validate website/audio build checks. A pass means the job, secret isolation, cleanup, failback, and change control all hold.

## Boundary and traceability

- Scope status: `operational/CI`; GitHub-hosted runner primary, self-hosted runner `optional/future` fallback/exception.
- Requirement refs: ADIQ-NFR-001, ADIQ-NFR-002, ADIQ-CON-001.
- Model refs: `Technical Audit`, `Audit Service`, `Evidence Audit`, and the no-scheduled-task/no-fabrication influences in `docs/architecture/application/` and `docs/architecture/business/`; full IDs are in the traceability matrix.
- Strategic refs: Goal “Publish one edition per scheduled day”; Driver “Publication timing governs news eligibility”; Principle “Evidence before claims”; Constraint “No scheduled task or system changes”; Constraint “No fabrication or unverified pass”.
- Delivery boundary: CI/CD and build/preview/verification only; no product publication by the scheduled task.
- Publish boundary: `none for the scheduled task`; any external publication must be a separate approved/manual step.
- Data boundary: no new canonical data; CI reads the repository/derived artifacts only.
- Runner boundary: GitHub-hosted primary; self-hosted homelab only as approved ephemeral fallback/exception.
- Key handling: existing Hermes/`.env` and GitHub Actions secrets only; no key values in repository, logs, prompts, or generated artifacts.
- Vendor-neutrality: runner selection is operational, not editorial; story selection remains vendor-neutral.
- Confirmation: normal GitHub-hosted job with secrets; optional self-hosted fallback test, cleanup, failback; secret scan; no autonomous publish.

## Pros and Cons of the Options

### GitHub-hosted primary + optional ephemeral homelab fallback

| Pros | Cons |
|---|---|
| Simple default; free public runners; normal jobs use hosted runners; fallback only when needed | Optional runner maintenance/security if the fallback is ever used; more automation surfaces if justified |

### Self-hosted only

| Pros | Cons |
|---|---|
| Control/resource fit | Maintenance/cost; less standard; single-point failure; security surface; not the default |

### GitHub-hosted workflow provisions runner

| Pros | Cons |
|---|---|
| One platform boundary | Cannot reach an offline homelab without approved network/VPN; risk of hidden automation |

### ARC/Kubernetes only when needed

| Pros | Cons |
|---|---|
| Fits an existing Kubernetes homelab; scaling/concurrency | Extra complexity; not justified for a first slice |

### External CI/CD

| Pros | Cons |
|---|---|
| Specialized features | Cost/integration; less repo-native; schedule/change risk |

## More Information

Research log: `docs/architecture/adr/research-log.md`. See `.github/workflows/ci.yml`, the PR loop procedure in `commit-and-pull-request`, and the Business/Application to ADR contract. Related ADRs: ADR-002 (orchestration/time), ADR-006 (CI/validation/security), ADR-007 (multi-provider/reasoning effort).