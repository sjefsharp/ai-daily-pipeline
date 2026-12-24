# AI Daily Intelligence

AI Daily Intelligence is a newsletter production system. The thing you get is a daily edition. The website is one place that edition can live, not the thing itself.

The first slice is a short path from a brief to a published, checked edition:

1. Give the system an editorial brief or a day's news brief.
2. Turn it into requirements, an editorial plan, a publication architecture, an edition design, and acceptance criteria.
3. Compose the readable edition. The spoken narrative and technical audit stay separate outputs when they are in scope.
4. Run deterministic checks and a separate review.
5. Package the edition and publish it to the chosen channel.
6. Check the live result and record what happened at each gate.

This is a standalone project. It does not depend on another repository. A thin runner follows an explicit stage-and-gate contract, so the first slice can run with the smallest toolchain that works. The pipeline does not belong to one agent product. Hermes can be one runtime adapter; others can use the same interface.

A new publication or product is a new project. The core pipeline should accept a new brief without carrying the newsletter's domain rules along. Those rules belong in a workflow profile.

## Pipeline tooling

- pnpm for dependency installation and CI.
- commitlint with an allowed-gitmoji wrapper that requires a gitmoji on PR titles and allows one on commits.
- PR body hygiene with required sections, checked checkboxes, and a mermaid diagram in its own section.
- GitHub security and CI hygiene checks.
- Per-PR auto-merge: `pr_loop.py --auto-merge` enables GitHub auto-merge only when all required checks pass and review threads are resolved, then waits for the merge (respects repo auto-merge permission and required checks; reports BLOCKED if auto-merge is not enabled).
- Decision governance validators: `scripts/validate_decision_governance.py` and `scripts/validate_decision_records.py` with their regression tests.
- Issue-graph validation: `scripts/validate_issue_graph.py` checks read-only snapshots for missing dependency references and dependency cycles (fixtures-only scope; path confined to `tests/fixtures`), with regression tests in `scripts/test_validate_issue_graph.py`.
- Conformance validation: `scripts/validate_conformance.py` checks coverage records for missing required decisions, stale evidence (baseline revision vs current), unapproved changes in change-control scope (`docs/strategy/*`, `model/architecture.archimate`, `docs/architecture/**`), incomplete phase contracts, link-integrity between issue comments and decisions/affected artifacts, handoff dispositions, and producer/consumer agreement (sources: ADR scope-status fields, HEAD of `model/architecture.archimate`), with regression tests in `scripts/test_validate_conformance.py` (run by the CI `tests` job).
- The delivery charter is in `docs/delivery-charter.md`.

## Current state

- Charter and first-slice plan are in this repository.
- Pipeline tooling is present: package manifest, pnpm lockfile, commitlint wrapper, install script, CI workflow, and ruleset JSON.
- The first workflow slice is not designed or built yet. Runtime and language are deferred to the architect phase.
