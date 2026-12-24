## Summary
Adds a publication link validator that checks every link in the staged publication tree against the configured basepath (`/ai-daily-pipeline/`), using browser-equivalent URL semantics. Validates that links do not escape the basepath, targets exist, fragment ids resolve, raw Markdown is not treated as canonical, and referenced pages are present. Includes regression tests, positive/negative fixtures, a CI job (`validate-publication`) and a pre-upload check in Pages deploy.

## Changes
Adds `scripts/validate_publication.py`, `scripts/test_validate_publication.py`, `tests/fixtures/publication/`, and CI / Pages wiring for publication link validation.

## Functional
- New scripts/validate_publication.py: browser-equivalent link validation (basepath escape, missing targets, raw Markdown, missing fragment ids) plus regression tests.
- New scripts/test_validate_publication.py: 8 tests covering positive site, negative escape/raw markdown/missing target/wrong case/invalid fragment/missing diagram link.
- New tests/fixtures/publication/{positive,negative}/: HTML fixtures exercising pass and fail paths.

## Technical
- .github/workflows/ci.yml: validate-publication job runs against staged publication tree.
- .github/workflows/pages.yml: pre-upload publication validation before Pages deploy.

## Diagram
```mermaid
flowchart LR
  Stage[staged publication tree]
  Validate[scripts/validate_publication.py]
  Base[basepath /ai-daily-pipeline/]
  Ci[ci.yml validate-publication job]
  Pages[pages.yml pre-upload check]
  Stage --> Validate --> Base --> Ci --> Pages
```

## Impact
- Users: none; additive validation gate only.
- Operations: CI blocks publication uploads with invalid links; Pages deploy validates before upload.
- Data/API: none.

## Risk of failure
### Risk classification
Classification: Low
Rationale: Additive read-only validation tooling; does not alter the edition pipeline or data model; confined to scripts, tests, fixtures, and CI config.

### Likelihood
Scale: Low
Basis: 8 regression tests pass; validator proven on positive and negative fixtures.

### Impact severity
Scale: Low
Basis: Failures block publication upload; no destructive writes.

### Concrete potential damage
If this fails: a publication could ship with broken links unchecked until human review.

### Mitigations
- Validator runs against every staged publication tree; regression tests prove defect detection on injected escapes, missing targets, raw Markdown, wrong case, invalid fragments, missing diagram links.

### Residual risk and uncertainty
Residual: Low
Uncertainty: none material; validation is deterministic.

### Confidence and evidence
Confidence: High
Evidence: 8 of 8 validation regression tests pass; all regression suites pass.

### Related issues and closing references
Issues: #92
Closes: Closes #92

### Validation results
- python3 scripts/test_validate_publication.py: 8 of 8 passed.
- Pre-push gate ran the full regression suite plus repo hygiene; all passed.

### Applicable visual evidence
- scripts/validate_publication.py implements the publication link validator.

## Possible damage
- If this fails: same as concrete potential damage above (duplicate for checklist completeness).

## Validation
- [x] The PR title and commits follow Conventional Commits.
- [x] The PR title includes an allowed gitmoji.
- [x] repo-hygiene, commitlint, SonarCloud, CodeQL, and GitGuardian checks pass.
- [x] The PR body has checked checkboxes and a mermaid diagram in its own section.
- [x] The PR Review Dashboard artifact is published and associated with the verified head SHA.
- [x] Any repository-specific cleanup is complete, if applicable.

