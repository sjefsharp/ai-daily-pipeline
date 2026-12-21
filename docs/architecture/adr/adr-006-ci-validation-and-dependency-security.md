# ADR-006: CI, validation, and dependency security

- Status: accepted
- Date: 2026-12-21
- Decision-makers: Acting architect (agent) on behalf of owner `sjefsharp`
- Consulted: Owner `sjefsharp` (review)
- Informed: Repository readers
- Type: Technology / process
- Tags: CI, GitHub Actions, pnpm, Dependabot, CodeQL, GitGuardian, SonarCloud, security

## Context and Problem Statement

The repository needs deterministic checks for build, structure, links, accessibility basics, hygiene, commit conventions, and security. It is a public repository, so standard GitHub-hosted runners are free/unlimited; larger runners are billed. Dependencies and actions must be pinned and reviewed. The first slice must not add autonomous publishing or schedule/system changes.

## Decision Drivers

- ADIQ-NFR-002: preserve checks, registers, regression, and change control.
- ADIQ-NFR-001: self-contained runnable output.
- ADIQ-CON-001: no autonomous schedule/system changes.
- Open source/free; supported versions; security and reproducibility.
- Simplicity and cheap extensibility.

## Considered Options

- GitHub Actions on a public repository with standard runners, pnpm frozen lockfile, Dependabot, CodeQL, GitGuardian, and SonarCloud.
- Self-hosted runners only.
- External CI or nightly scheduled CI.
- No CI for non-critical documentation-only changes.

## Decision Outcome

Chosen option: "GitHub Actions on a public repository with standard runners, pnpm frozen lockfile, Dependabot, CodeQL, GitGuardian, and SonarCloud as configured, with actions pinned to full commit SHAs and no scheduled publish," because it provides deterministic PR/push validation, free standard-runner CI for public repos, and security/dependency scanning without an external CI service.

Rejected options: self-hosted-only runners because they add maintenance; external CI because it adds cost/integration; no CI because it weakens gates.

### Consequences

- Good: PR/push checks are terminal and reviewable; dependency/action updates are visible; security scanning is enabled; free standard-runner CI for public repos.
- Bad/risky: pinned actions can age; SonarCloud/CodeQL/GitGuardian configuration must remain effective; Dependabot PRs need review; scheduled workflows are disabled for publishing.
- Neutral: manual dispatch can run one-off validation without scheduling.

### Confirmation

Run the PR loop and required checks until terminal; confirm all review threads are resolved; verify action SHAs and frozen lockfile; confirm Dependabot/security scanners are configured. A green run without a separate review does not replace a substantive review.

## Pros and Cons of the Options

### GitHub Actions public repo + scanners

| Pros | Cons |
|---|---|
| Free standard runners; PR/push checks; security scanning | Pinned actions/aging; service configuration |

### Self-hosted only

| Pros | Cons |
|---|---|
| Control/resource fit | Maintenance/cost; less standard |

### External CI/nightly

| Pros | Cons |
|---|---|
| Specialized features | Cost/integration; schedule/change risk |

### No CI for docs

| Pros | Cons |
|---|---|
| Less overhead | Weakens gates and review evidence |

## More Information

Research log: `docs/architecture/adr/research-log.md`. See `.github/workflows/ci.yml`, `scripts/validate_hygiene.py`, and the PR loop procedure in `commit-and-pull-request`.