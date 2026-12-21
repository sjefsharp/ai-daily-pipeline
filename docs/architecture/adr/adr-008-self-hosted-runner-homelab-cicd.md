# ADR-008: Self-hosted runner, homelab automation, and CI/CD orchestration

- Status: accepted
- Date: 2026-12-21
- Decision-makers: Acting architect (agent) on behalf of owner `sjefsharp`
- Consulted: Owner `sjefsharp` (review)
- Informed: Repository readers
- Type: Technology / infrastructure
- Tags: self-hosted runner, homelab, Proxmox, systemd, Ansible, Kubernetes, ARC, GitHub Actions, CI/CD, ephemeral runner

## Context and Problem Statement

GitHub Actions should orchestrate the pipeline, website/content build, validation, and later audio build. GitHub-hosted standard runners are free for public repositories and are the default for validation. A self-hosted runner on a homelab may be needed for heavy jobs, persistent local services, network placement, or a runner that GitHub-hosted runners cannot reach. The owner asks for automation that can start a self-hosted runner on a homelab, for example with a homelab container/runtime or a Kubernetes-style platform. The automation must not create an insecure persistent runner or a hidden schedule. The runner lifecycle (provision/register/start/renew/retire) should be owned by homelab automation, while GitHub Actions dispatches jobs. The owner mentions "Kodex" or a similar runtime; the ADR uses a container/Kubernetes-style option where the homelab actually supports it, and records the exact host/platform as a confirmation item.

## Decision Drivers

- ADIQ-NFR-001: self-contained runnable output; CI/CD must work from a clean checkout and fail closed.
- ADIQ-NFR-002: preserve checks, registers, regression, and change control.
- ADIQ-CON-001: no autonomous schedule/system changes; no hidden automation; any runner provisioning/system change must be approved and audited.
- Free/open source or free to use; supported runner/runtime; fit the homelab and current machine; keep the machine usable for development.
- Runner security: ephemeral workspaces, least privilege, no untrusted code on a persistent runner, secrets isolation, and a hosted fallback.
- CI/CD orchestration should be explicit and reviewable: dispatch, job, gate, artifact, verification, and rollback.

## Considered Options

- GitHub-hosted standard runners only.
- GitHub-hosted for validation, with an optional ephemeral self-hosted runner on a homelab for heavy/placement-sensitive jobs.
- Self-hosted runners only.
- A GitHub-hosted workflow that provisions/starts a homelab runner by reaching the homelab directly.
- Kubernetes Actions Runner Controller (ARC) on a homelab Kubernetes cluster, or equivalent managed runner pool.
- External CI/CD service.

## Decision Outcome

Chosen option: "GitHub Actions orchestrates jobs; GitHub-hosted standard runners are the default for public validation; an optional ephemeral self-hosted runner on a homelab is provisioned, started, renewed, and retired by homelab automation (Ansible/Proxmox hook/systemd/cron, or ARC/Kubernetes if the homelab uses Kubernetes), not by a GitHub-hosted workflow reaching into an offline machine," because it keeps the default simple and free, isolates heavy jobs, preserves the GitHub CLI/workflow boundary, and gives a clear automation path for runner lifecycle without making the homelab a hidden autonomous scheduler.

Rejected options: self-hosted-only runners because they add maintenance and single-point failure; external CI because it adds cost/integration; a GitHub-hosted workflow that provisions/starts a runner on an offline homelab because it cannot reach the machine without an approved network/VPN path; a persistent self-hosted runner running untrusted code because it creates a supply-chain/exposure risk; ARC/Kubernetes only when the homelab actually uses Kubernetes, not as a default complexity.

### Runner lifecycle and isolation

- Bootstrap/provision: homelab automation creates a dedicated runner host/user/VM/container or ARC namespace, registers the runner with a short-lived/least-privilege token, and configures labels/ephemeral mode.
- Start/renew/retire: homelab systemd/cron/Ansible/Proxmox hook or ARC manages process and lease lifecycle. GitHub Actions dispatches jobs; it does not need to reach an offline homelab.
- Ephemeral: one job per runner/lease where possible; clean workspace; no persistent cache/state across untrusted jobs; audit logs.
- Least privilege: dedicated runner user, no host root by default, network egress allowlist where possible, secrets only in GitHub/Hermes secret stores, no personal credentials on the runner.
- Security: pin actions to full SHAs; require review for self-hosted runner changes; separate public-validation and private-heavy jobs; test failback to GitHub-hosted; monitor runner health and disk/network.
- Confirmation: an ephemeral self-hosted job runs, cleans up, and fails over to GitHub-hosted when the runner is unavailable.

### Consequences

- Good: default hosted CI remains free/simple; heavy/placement-sensitive jobs can run locally; runner lifecycle is automated and auditable; ephemeral runners reduce persistent state; a hosted fallback prevents a single point of failure; the product surface includes CI/CD and delivery validation.
- Bad/risky: homelab maintenance, power/network/storage, security patching, runner token/secret management, VPN/network reach, Kubernetes complexity, and the risk of an unintended persistent runner or schedule.
- Neutral: the machine must remain usable for development; self-hosted jobs must be limited to approved work; website/audio builds may use either runner path.

### Confirmation

Run an end-to-end test: dispatch a job to the self-hosted runner, confirm ephemeral cleanup, secret isolation, and logs; stop the runner and confirm failback to GitHub-hosted; test runner health/renew/retire; verify no schedule or autonomous publishing was added; validate website/audio build checks. A pass means the job, cleanup, isolation, failback, and change control all hold.

## Pros and Cons of the Options

### GitHub-hosted default + optional ephemeral homelab runner

| Pros | Cons |
|---|---|
| Simple default; free public runners; heavy jobs possible; fallback | Optional runner maintenance; network/security; more automation surfaces |

### Self-hosted only

| Pros | Cons |
|---|---|
| Control/resource fit | Maintenance/cost; less standard; single-point failure; security surface |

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

Research log: `docs/architecture/adr/research-log.md`. See `.github/workflows/ci.yml`, the PR loop procedure in `commit-and-pull-request`, and the self-hosted runner implementation plan. Related ADRs: ADR-002 (orchestration/time), ADR-006 (CI/validation/security).