# ADR-002: Orchestration, scheduling, and time

- Status: accepted
- Date: 2026-12-21
- Decision-makers: Acting architect (agent) on behalf of owner `sjefsharp`
- Consulted: Owner `sjefsharp` (review)
- Informed: Repository readers
- Type: Technology / process
- Tags: orchestration, scheduling, time, timezone, DST, GitHub Actions, self-hosted runner, audio

## Context and Problem Statement

The system must produce one edition per scheduled day at 05:00 Europe/Amsterdam, compute a half-open eligibility window with DST, and not shift the window when a run starts late. It must not autonomously change the scheduled task or other systems, and it must preserve the existing schedule and notification settings. The first slice needs a repeatable runner that can be started locally or validated in CI without autonomous publishing. The same orchestration must eventually cover website/content and a deferred audio newsletter, with GitHub-hosted standard runners as the primary CI runner and a self-hosted homelab runner only as an approved fallback/exception.

## Decision Drivers

- ADIQ-FUNC-001: fixed 05:00 Europe/Amsterdam reference time; no shifting when a run starts late.
- ADIQ-FUNC-002: half-open local interval, DST-aware instants, publication/first-disclosure time.
- ADIQ-CON-001: no autonomous schedule/system changes; preserve schedule and notification settings; snapshot and read back before any authorized future change.
- ADIQ-NFR-001: self-contained runnable output; no new daily files or external publishing from the scheduled task.
- ADIQ-NFR-002: preserve checks and change control.
- The orchestration must support manual one-off runs, CI validation, a future approved daily schedule, and the later website/audio surfaces without a second uncontrolled automation path.
- Simplicity and explicit stage/gate behavior.

## Considered Options

- Python CLI with explicit stages and GitHub Actions for CI/manual validation; self-hosted runner optional via ADR-008.
- Cron/systemd autonomous scheduler that runs the pipeline.
- Airflow/Dagster or another workflow engine.
- GitHub Actions scheduled publish workflow.
- A homelab scheduler/systemd timer that provisions or starts a self-hosted runner for heavy CI jobs.

## Decision Outcome

Chosen option: "A Python CLI with explicit stages, plus GitHub Actions for CI/manual validation and a future approved schedule, using Python `zoneinfo` for Europe/Amsterdam time," because it makes the stage and gate contract explicit, keeps local reproduction simple, and avoids autonomous scheduling or system changes before an approved change control. The runner target is separate: GitHub-hosted standard runners are the primary CI runner; a homelab self-hosted runner is an approved fallback/exception only when a job cannot run on GitHub-hosted with secrets, as decided in ADR-008.

Rejected options: cron/systemd autonomous scheduling because it creates schedule/system-change risk outside the approved boundary; Airflow/Dagster because they are heavier than the first slice; a GitHub Actions scheduled publish because it would publish without the required review/change control; a homelab scheduler as the primary automation because the GitHub CLI/workflow boundary is clearer for the first slice.

### Consequences

- Good: explicit stages and gates; local and CI runs are reproducible; no autonomous schedule/system changes; time logic is testable; the future approved schedule can use the same CLI without changing the orchestration contract.
- Bad/risky: manual or one-off operation until a scheduled publish is separately approved; a future scheduler requires a change record and snapshot/read-back; an optional self-hosted fallback adds homelab maintenance/network/security considerations only if actually needed.
- Neutral: the 05:00 schedule remains configured elsewhere; the runner must not change it; website/audio builds are additional jobs, not a second schedule by default; GitHub-hosted runners are primary, with self-hosted only as an approved fallback.

### Confirmation

CI/workflow has no scheduled publish job. Local runner exposes explicit stages. Timezone/DST tests cover the half-open window and late starts. Any future schedule/system change records the current configuration snapshot, changes only authorized fields, and reads back discrepancies. A GitHub-hosted job with secrets verifies normal CI; an optional self-hosted fallback test confirms ephemeral cleanup, secret isolation, and failback to GitHub-hosted when used.

## Boundary and traceability

- Scope status: `first-slice` for scheduling/time/CLI orchestration; GitHub-hosted runner `operational/CI`; self-hosted runner `optional/future` fallback/exception.
- Requirement refs: ADIQ-FUNC-001, ADIQ-FUNC-002, ADIQ-NFR-001, ADIQ-CON-001.
- Model refs: `Compose and Gate Edition`, `Daily Edition`, `Eligibility Window`, `Eligibility Service`, `Edition Service`, `Technical Audit`, `Audit Service`; full IDs are in the traceability matrix.
- Strategic refs: Goal “Publish one edition per scheduled day”; Driver “Publication timing governs news eligibility”; Principle “Evidence before claims”; Principle “Accessible and honest statuses”; Constraint “No scheduled task or system changes”.
- Delivery boundary: CLI/stage orchestration and CI/manual validation; the scheduled task does not publish externally.
- Publish boundary: `none for the scheduled task`; any external publication must be a separate approved/manual step.
- Data boundary: no new canonical data; time/eligibility inputs come from the approved model/content registers.
- Runner boundary: GitHub-hosted primary; self-hosted homelab only as approved ephemeral fallback/exception.
- Key handling: GitHub Actions secrets/Hermes/`.env` only; no key values in repository, logs, prompts, or generated artifacts.
- Vendor-neutrality: orchestration/runner choice is operational, not editorial; story selection remains vendor-neutral.
- Confirmation: DST/timezone tests, no scheduled publish job, snapshot/read-back for any future schedule change, GitHub-hosted secret job, optional self-hosted fallback/failback, and separate review.

## Pros and Cons of the Options

### Python CLI + GitHub Actions CI/manual + optional self-hosted runner

| Pros | Cons |
|---|---|
| Explicit stages; local reproducible; CI/manual validation; clear future schedule hook | Manual operation until scheduling is approved; optional runner maintenance |

### Cron/systemd

| Pros | Cons |
|---|---|
| Native scheduling | Autonomous schedule/system changes; harder change control |

### Airflow/Dagster

| Pros | Cons |
|---|---|
| Rich orchestration | Heavy for the first slice; extra service/dependency |

### GitHub Actions scheduled publish

| Pros | Cons |
|---|---|
| Platform-native scheduling | Publishing before review/change control; schedule/system-change risk |

### Homelab scheduler for runner only

| Pros | Cons |
|---|---|
| Can provision/start/renew a runner without GitHub-hosted runner network reach | Another automation surface to secure; only justified when the runner is actually needed |

## More Information

Research log: `docs/architecture/adr/research-log.md`. See `docs/requirements/strictdoc/ai-daily-intelligence-requirements.md` for ADIQ-FUNC-001/002 and ADIQ-CON-001. Related ADRs: ADR-006 (CI/validation/security), ADR-007 (multi-provider/reasoning effort), and ADR-008 (GitHub-hosted primary/self-hosted fallback). See the Business/Application to ADR contract.