# AGENTS.md

## Project

This repository is the production system and operating charter for the AI Daily Intelligence newsletter, with the pipeline tooling. The end product is a daily newsletter edition, not a website. A website or audio feed is a delivery surface, not the product.

The repo contains the charter, README, pipeline tooling, and CI. The first workflow slice is not designed or built yet.

## Repository layout

- `README.md`: project overview and current state.
- `AGENTS.md`: this operating contract.
- `docs/delivery-charter.md`: scope, stage details, gates, acceptance criteria, and operating rules; the detailed authority.
- `package.json`, `pnpm-lock.yaml`: pipeline tooling and dependencies.
- `.github/workflows/ci.yml`: reusable CI with hygiene and commitlint jobs.
- `.github/rulesets/main-protection.json`: main-branch ruleset.
- `scripts/`: commitlint wrapper, hook installer, and hygiene validator.

## Working rules

- Treat `docs/delivery-charter.md` as the authority when it is more specific than this file or `README.md`. If they conflict, flag the conflict; do not silently choose.
- Keep the product as the edition. Delivery channels are adapters, not the product.
- Treat a different publication or product as a new project. Domain rules such as source rings, language, and editorial gates belong in a workflow profile, not the core.
- Keep public content and the internal technical audit separate.
- Keep production credentials out of the repository and out of prompts.
- Do not claim publication from generation or upload alone. Distinguish generated, validated, published, and verified. A live check is required before "published" or "verified".
- Use exactly one gate result: `pass`, `fail`, `unverified`, or `not assessable`. Do not infer pass from the absence of an error.
- Work only in this repository unless the user explicitly authorizes another folder. Do not infer conventions from sibling projects.
- When this repository is under version control, use a new branch or worktree for changes. Do not alter another branch without authorization.
- Ask before changing the pipeline, schedule, hosting account, or product scope.
- Extra repositories are allowed in this factory and its applicable skills. Work in the current working directory; do not read or take sibling folders into context. The second-repository mistake was corrected: `ai-daily-pipeline` is the repository.
- Do not use npm; use pnpm.

## Dev environment

- This repository uses Node.js 20+ and pnpm 12.24.0.
- Use pnpm, not npm, for dependency installation and scripts:
  - `pnpm install`
  - `pnpm install --frozen-lockfile` (CI)
  - `pnpm run lint:commits`
  - `pnpm run lint:commits:last`
  - `pnpm run install:commitlint-hook`
- Do not use npm or npx for dependency installation. The commitlint wrapper invokes `node` and `/usr/bin/git`.
- If code or automation is added, add the manifest or config and document the exact commands here before relying on them.

## Build and test

- In this repository: `pnpm install --frozen-lockfile` and `pnpm run lint:commits:last`.
- Regenerate or verify generated strategic architecture views: `python3 scripts/render_views_en.py --model model/architecture.archimate --out views`; use `--check` to fail on stale or non-English output. Requires `archi-cli` (`archi` v0.4.0) and Python 3.12+. Generated views under `views/` are derived artifacts; do not hand-edit them.
- Validate the strategic model and canonical documentation: `python3 scripts/validate_strategic_model.py --model model/architecture.archimate --docs docs --root "$PWD" --strict --check-views --check-links`.
- Run regression tests: `python3 scripts/test_adr_boundary_validation.py`, `python3 scripts/test_strategic_model_validation.py`, `python3 scripts/test_risk_contract_validation.py`, and `python3 scripts/test_decision_governance_validation.py`. Each exits non-zero on failure.
- Validate the decision governance policy: `python3 scripts/validate_decision_governance.py`.
- Before adding a command, define what it checks and add it to this file with the exact invocation.

## Agent instruction maintenance

- When creating, changing, or auditing AGENTS.md, load `agents-md-quality-standard`. Inspect the full instruction hierarchy and referenced resources. Verify scope, authority, obligation and consistency before reporting completion.
- Use ISO/IEC/IEEE 29148 for requirements quality and BCP 14 for normative keywords where adopted. Keep detailed procedures in their canonical resources and preserve essential instructions here.

## Factory workflow

- After project creation, create an issue for each later step or task with the `humanizer` skill. Each issue describes the next step or task. Read the issue and perform it. For reading and interacting with issues, load `github-issue-interaction`; read the full body, comments, labels, state, and project item before acting.
- Write miscellaneous documents, except Agent Customizations, with the `humanizer` skill.
- Work in the current working directory; do not read or take sibling folders into context.

## Issue reading and interaction

- Load `github-issue-interaction` before reading or updating issues.
- Read the full issue body, comments, labels, state, and project item; do not treat an emoji reaction as approval.
- Record explicit written approval in an issue comment with approver, date, and scope; update `approved: yes`/change control in canonical documents.
- Apply issue state and labels together, sync project Status, and close/reopen one issue per command.

## Strategic Architecture & Motivation Modeling

- The native `.archimate` model is authoritative for formal structure, element identity, and typed relationships. Canonical Markdown in `docs/` is authoritative for descriptive and normative content. Generated views, indexes, and reports are derived artifacts, not sources of truth.
- Before deriving requirements or making architectural decisions, agents MUST consult the strategic model when strategic intent is in scope. If no approved Mission, Vision, Goals, Drivers, Principles, Requirements, or Constraints exist, do not invent them; report the gap and request approval or clarification.
- Requirements and architectural decisions MUST remain traceable to approved strategic intent. Respect approved strategic boundaries. Escalate strategic conflicts, gaps, and ambiguities before proceeding. Obtain authorization before changing approved strategic intent.
- Mission and Vision are canonical Markdown strategic documents; they are not native ArchiMate element types. Do not introduce non-standard element types.
- Load the `strategic-architecture-motivation` skill for modeling, canonical documentation, `archi-cli` workflows, validation, views, and change control. This file states the authority and obligations; the skill owns detailed conventions.

## PR checks

- The PR title requires an allowed gitmoji and follows Conventional Commits. Commit messages may include an allowed gitmoji optionally. The commitlint CI job checks them.
- The PR body follows the required sections, checks its boxes, and includes a mermaid diagram in its own `## Diagram` section. The `repo-hygiene` CI job checks this.
- The commit-msg hook covers commit messages; CI covers PR title and body.
- SonarCloud: when `SonarCloud Code Analysis` fails or a PR is blocked, query the actual Quality Gate (`GET /api/qualitygates/project_status?projectKey=...&pullRequest=...`) and issues (`GET /api/issues/search?...&pullRequest=...`) — a green GitHub check can coexist with an OPEN SonarCloud issue. For `python:S8786` (super-linear backtracking), fix the regex behavior (word boundaries or fixed delimiters), verify with a scale test on large inputs, and re-query after pushing. Do not disable rules or suppress genuine findings.
- pr_loop.py: only `SUCCESS` is acceptable for required checks (SKIPPED/NEUTRAL required checks must block, exit 1). Re-read the PR view head SHA after collecting evidence; if it changed, re-loop or exit 2 on timeout. Merge with `--match-head-commit <VERIFIED_SHA>` where supported. Do not treat empty check lists, old head SHAs, or auto-merge requests as proof of readiness.
- Test file names should describe the behavior under test (e.g. `test_adr_boundary_validation.py`), not PR/issue numbers. Keep traceability in issue or PR records and canonical documentation. Do not encode issue or PR numbers in file names, function names, or code comments. Use the shared domain vocabulary and descriptive behavior names for files, scripts, functions, and tests. Do not name them after issues, pull requests, tickets, or transient work. Preserve actual domain identifiers such as ADR numbers. Tests should import production functions, not copy logic — copied logic can conceal production defects. Extract production logic into module-level functions first, then import in tests. Verify CI discovers and runs the new test file.

## Conventions

See [Source code policy](docs/source-code-policy.md) for the naming, comment, and documentation boundaries.

- Do not add code comments, docstrings, or inline explanatory prose to hand-written source. Express behavior through clear names, types, and tests. Record decisions and rationale in the appropriate canonical documentation or ADR, with explicit approval where required. Preserve executable directives, vendor code, generated artifacts, StrictDoc content, Archi model data, and configuration. GitHub decisions and reviews remain permitted.

- Use Markdown with short headings and lists. Keep the charter's stage names: Intake, Specification, Architecture and design, Work breakdown, Implementation, Verification and validation, Release, Operate.
- Keep the charter's terms stable: edition, publication, delivery surface, gate, run record. If a term needs a precise definition, add it to the charter or a dedicated term register before using it in prompts.
- Keep the two current deliverables separate: the readable newsletter edition and the internal technical audit. The spoken narrative is explicitly out of scope for the first slice.
- Do not add a native mobile app or the full operational contract to the first slice.

## Pitfalls

- Treating the website as the product. The edition is the product.
- Starting with the full operational contract or a native app. Start with one edition and the smallest runner that proves the path.
- Using one giant prompt or one agent per stage. Deterministic code owns scheduling, state, file writes, checks, and deployments; agents own ambiguous judgment. A separate reviewer is useful; the same model reviewing its own draft is not independent validation.
- Hardcoding newsletter-specific rules into the core pipeline. They are a workflow profile.
- Treating `unverified` as `pass`, or calling an upload a publication without a live check.
- Changing schedules, credentials, or other systems without explicit authorization.
- Using npm instead of pnpm.
- Taking a sibling folder into context or carrying a stale second repository forward. Work in the current working directory; extra repositories are allowed. The second-repository mistake was corrected by merging into `ai-daily-pipeline`.
