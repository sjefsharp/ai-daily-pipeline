# ADR-006: CI, validation, and dependency security

- Status: accepted
- Date: 2026-12-21
- Decision-makers: Acting architect (agent) on behalf of owner `sjefsharp`
- Consulted: Owner `sjefsharp` (review)
- Informed: Repository readers
- Type: Technology / process
- Tags: CI, GitHub Actions, self-hosted runner, pnpm, Dependabot, CodeQL, GitGuardian, SonarCloud, security, website, audio

## Context and Problem Statement

The repository needs deterministic checks for build, structure, links, accessibility basics, hygiene, commit conventions, and security. It is a public repository, so standard GitHub-hosted runners are free/unlimited; larger runners are billed. Dependencies and actions must be pinned and reviewed. The first slice must not add autonomous publishing or schedule/system changes. The same CI must eventually validate website/content builds and an audio newsletter. GitHub-hosted standard runners are the primary runner; a self-hosted homelab runner is an approved fallback/exception only when a job cannot run on GitHub-hosted with secrets, never the default. CI/CD automation must not pretend to start a self-hosted runner on an offline homelab from a GitHub-hosted runner. Keys stay in GitHub Actions secrets/Hermes/`.env`, not in the repository or logs.

## Decision Drivers

- ADIQ-NFR-002: preserve checks, registers, regression, and change control.
- ADIQ-NFR-001: self-contained runnable output; local runs must not depend on hosted CI.
- ADIQ-CON-001: no autonomous schedule/system changes.
- Open source/free; supported versions; security and reproducibility.
- Simplicity and cheap extensibility; validate the full product surface without adding an unnecessary CI service.
- Runner security: a self-hosted runner is code execution on the owner's infrastructure; isolate it, use ephemeral workspaces, and keep a hosted fallback.

## Considered Options

- GitHub Actions on a public repository with standard runners, pnpm frozen lockfile, Dependabot, CodeQL, GitGuardian, and SonarCloud; optional self-hosted runner via ADR-008.
- Self-hosted runners only.
- External CI or nightly scheduled CI.
- No CI for non-critical documentation-only changes.
- GitHub Actions workflow that provisions/starts a homelab self-hosted runner from a GitHub-hosted runner.

## Decision Outcome

Chosen option: "GitHub Actions on a public repository with standard GitHub-hosted runners as the primary runner, pnpm frozen lockfile, Dependabot, CodeQL, GitGuardian, and SonarCloud as configured, with actions pinned to full commit SHAs, no scheduled publish, and an optional ephemeral self-hosted homelab runner via ADR-008 only as a fallback/exception," because it provides deterministic PR/push validation, free standard-runner CI for public repos, security/dependency scanning without an external CI service, and normal API/CI jobs on GitHub-hosted runners with secrets, while keeping a controlled self-hosted fallback only when justified.

Rejected options: self-hosted-only runners because they add maintenance and single-point failure; external CI because it adds cost/integration; no CI because it weakens gates; a GitHub-hosted workflow that tries to provision/start a runner on an offline homelab because the hosted runner cannot reach the machine without an approved network/VPN path; a workflow that runs untrusted code on a persistent self-hosted runner because it creates a security risk.

### Consequences

- Good: PR/push checks are terminal and reviewable; dependency/action updates are visible; security scanning is enabled; free standard-runner CI for public repos; website/audio builds can be validated on the same checks; an optional self-hosted runner can be used only for approved heavy jobs with isolation.
- Bad/risky: pinned actions can age; SonarCloud/CodeQL/GitGuardian configuration must remain effective; Dependabot PRs need review; scheduled workflows are disabled for publishing; a self-hosted runner adds maintenance, network/VPN, secrets, and supply-chain risk.
- Neutral: manual dispatch can run one-off validation without scheduling; homelab automation handles runner lifecycle; website/audio jobs are additional checks, not a second publishing path.

### Confirmation

Run the PR loop and required checks until terminal; confirm all review threads are resolved; verify action SHAs and frozen lockfile; confirm Dependabot/security scanners are configured. For an optional self-hosted runner, test an ephemeral job, workspace cleanup, secret isolation, runner health, and failback to GitHub-hosted; prefer GitHub-hosted whenever the job can run with secrets. Validate the website/audio build checks separately. A green run without a separate review does not replace a substantive review.

## Boundary and traceability

- Scope status: `operational/CI`; GitHub-hosted runner primary, self-hosted runner `optional/future` fallback/exception.
- Requirement refs: ADIQ-NFR-001, ADIQ-NFR-002, ADIQ-CON-001, ADIQ-CON-002.
- Model refs: `Technical Audit`, `Audit Service`, `Evidence Audit`, and the no-scheduled-task/no-fabrication influences in `docs/architecture/application/` and `docs/architecture/business/`; full IDs are in the traceability matrix.
- Strategic refs: Goal “Publish one edition per scheduled day”; Driver “Publication timing governs news eligibility”; Principle “Evidence before claims”; Principle “Accessible and honest statuses”; Constraint “No scheduled task or system changes”; Constraint “No fabrication or unverified pass”.
- Delivery boundary: CI/build/preview/verification only; no product publication by the scheduled task.
- Publish boundary: `none for the scheduled task`; any external publication must be a separate approved/manual step.
- Data boundary: no new canonical data; CI reads repository/derived artifacts and optional managed data only when configured.
- Runner boundary: GitHub-hosted standard runners primary; self-hosted homelab only as approved ephemeral fallback/exception.
- Key handling: GitHub Actions secrets/Hermes/`.env` only; no key values in repository, logs, prompts, or generated artifacts.
- Vendor-neutrality: CI/runner choice is operational, not editorial; story selection remains vendor-neutral.
- Confirmation: required checks terminal, action SHAs/frozen lockfile, secret scan, optional self-hosted fallback test/failback, website/audio build checks, and separate review.

## Pros and Cons of the Options

### GitHub Actions public repo + scanners + optional self-hosted runner

| Pros | Cons |
|---|---|
| Free standard runners; PR/push checks; security scanning; full-surface validation | Pinned actions/aging; service configuration; optional runner maintenance/security |

### Self-hosted only

| Pros | Cons |
|---|---|
| Control/resource fit | Maintenance/cost; less standard; single-point failure; security surface |

### External CI/nightly

| Pros | Cons |
|---|---|
| Specialized features | Cost/integration; schedule/change risk; less repo-native |

### No CI for docs

| Pros | Cons |
|---|---|
| Less overhead | Weakens gates and review evidence; stale outputs |

## More Information

Research log: `docs/architecture/adr/research-log.md`. See `.github/workflows/ci.yml`, `scripts/validate_hygiene.py`, the PR loop procedure in `commit-and-pull-request`, and the Business/Application to ADR contract. Related ADRs: ADR-002 (orchestration/time), ADR-008 (GitHub-hosted primary/self-hosted fallback), ADR-007 (multi-provider/reasoning effort).