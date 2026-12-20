# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Repository security enablement through `gh-secure`.
- Reusable CI workflow with Conventional Branch, Conventional Commits, gitmoji, and pull request hygiene checks.
- Commitlint with an allowed-gitmoji wrapper, commit-msg hook installer, and `commitlint` CI job.
- Switch dependency installation and CI to pnpm; replace `package-lock.json` with `pnpm-lock.yaml`.
- Consolidated the AI Daily Intelligence charter, README, and AGENTS.md into this repository.

### Changed

- Updated `actions/checkout` and `actions/setup-python` to current major versions using Node 24.
- Added `commitlint` to the main-branch ruleset required checks.
- Add CodeQL and GitGuardian Security Checks to the main-branch ruleset required checks.

## [1.0.0] - 2026-12-20

### Added

- Initial repository setup with MIT license and repository hygiene workflow.
