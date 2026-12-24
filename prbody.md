## Summary
- Adds representative AI Daily views driven by a per-view layout profile (audience, concern, selection, reading direction).
- Adds a read-only render adapter with replaceable model-fixed / grid / cluster layouts and an orthogonal, obstacle-avoiding edge router.
- Adds a geometry validator (identity, coverage, no unrelated overlap, no edge-through-node) plus link / accessibility checks and regression tests.
- Evidence recorded with baseline revision and producer / consumer readiness.

## Changes
### Functional
- Nine representative views render deterministically from the model; all pass identity, coverage, geometry, link and accessibility checks.
### Technical
- New scripts/render_views_profile.py, scripts/validate_views.py, scripts/test_validate_views.py and views/profile.json plus views/PROFILE.md and evidence artifacts.
- Renderer is read-only (model untouched); geometry is deterministic across re-renders.

## Diagram
```mermaid
flowchart LR
  Model[model/architecture.archimate]
  Profile[views/profile.json]
  Render[render adapter: model-fixed | grid | cluster]
  Geometry[views/geometry/*.json]
  Validate[scripts/validate_views.py]
  Evidence[views/profile-evidence.json]
  Model --> Profile --> Render --> Geometry --> Validate --> Evidence
```

## Impact
- Users: none; additive tooling only.
- Operations: CI gains a deterministic geometry gate for representative views.
- Data/API: none.

## Risk of failure
### Risk classification
- Classification: Low
- Rationale: Additive read-only tooling; does not alter the model, CI config, or the edition pipeline; changes confined to new scripts and views artifacts.
### Likelihood
- Scale: Low
- Basis: Validator covers the named acceptance criteria; regression tests assert overlap, missing relation and router avoidance; render is deterministic.
### Impact severity
- Scale: Low
- Basis: New tooling only; no production or delivery path changes.
### Concrete potential damage
- If this fails: a representative view could ship with geometry or identity defects undetected until human review.
### Mitigations
- Validator runs against every profile view; regression tests prove the validator catches injected overlaps and missing relations.
### Residual risk and uncertainty
- Residual: Low
- Uncertainty: none material; model inventory and geometry are deterministic.
### Confidence and evidence
- Confidence: High
- Evidence: 9 of 9 views pass all checks; 5 of 5 regression tests pass; negative tests confirm defect detection.

### Related issues and closing references
- Issues: #85, #91
- Closes: Closes #91

### Validation results
- python3 scripts/render_views_profile.py --check: deterministic, clean.
- python3 scripts/validate_views.py: RESULT: PASS (all 9 views).
- python3 scripts/test_validate_views.py: 5 of 5 passed.
- Pre-push gate ran the full regression suite plus repo hygiene; all passed.

### Applicable visual evidence
- views/PROFILE.md documents the render contract; views/profile-evidence.json and views/profile-evidence.md record baseline revision, per-check results and producer / consumer readiness.

## Possible damage
- If this fails: same as concrete potential damage above (duplicate for checklist completeness).

## Validation
- [x] The PR title and commits follow Conventional Commits.
- [x] The PR title includes an allowed gitmoji.
- [x] repo-hygiene, commitlint, SonarCloud, CodeQL, and GitGuardian checks pass.
- [x] The PR body has checked checkboxes and a mermaid diagram in its own section.
- [x] The PR Review Dashboard artifact is published and associated with the verified head SHA.
- [x] Any repository-specific cleanup is complete, if applicable.
