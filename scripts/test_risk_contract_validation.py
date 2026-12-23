#!/usr/bin/env python3
"""Regression tests for PR #140 structured risk contract validation.

Covers the check_valid_risk_contract() behavior in validate_hygiene.py:
 1. Valid complete contract passes
 2. Missing required section fails
 3. Empty or placeholder content fails
 4. Invalid likelihood or impact scale fails
 5. Inconsistent risk classification fails
 6. Missing damage or mitigation explanation fails
 7. Unsupported numerical precision rejected (no invented percentages)
 8. Legitimate not-applicable visual evidence passes
 9. Body-only change (unchanged head SHA) still validated via content
10. Confidence scale validated
"""

import sys
import subprocess
import os
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_hygiene import check_valid_risk_contract, _extract_section

REPO_ROOT = Path(__file__).resolve().parent.parent
VALIDATE_SCRIPT = REPO_ROOT / "scripts" / "validate_hygiene.py"


def make_body(**overrides):
    """Build a valid PR body with the full risk contract, allowing field overrides."""
    body = f"""## Summary
Test summary.

## Changes
### Functional
- Test functional change

### Technical
- Test technical change

## Diagram
```mermaid
flowchart LR
  Before[Before] --> After[After]
```

## Impact
- Users: test users
- Operations: test ops
- Data/API: none

## Risk of failure
### Risk classification
- Classification: {overrides.get('classification', 'Low')}
- Rationale: test rationale

### Likelihood
- Scale: {overrides.get('likelihood', 'Low')}
- Basis: test basis

### Impact severity
- Scale: {overrides.get('impact', 'Low')}
- Basis: test basis

### Concrete potential damage
- If this fails: {overrides.get('damage', 'test damage')}

### Mitigations
- {overrides.get('mitigations', '- test mitigation')}

### Residual risk and uncertainty
- Residual: {overrides.get('residual', 'Low')}
- Uncertainty: {overrides.get('uncertainty', 'None')}

### Confidence and evidence
- Confidence: {overrides.get('confidence', 'High')}
- Evidence: {overrides.get('evidence', 'test evidence')}

### Related issues and closing references
- Issues: {overrides.get('issues', 'none')}
- Closes: {overrides.get('closes', 'none')}

### Validation results
- {overrides.get('validation', '- test validation')}

### Applicable visual evidence
- {overrides.get('visual', '- Not applicable: documentation change')}

## Possible damage
- If this fails: test damage

## Validation
- [x] All checks pass
"""
    return body


def run_validator(body, title="🧪 test: risk contract", head_ref="feat/test"):
    """Run validate_hygiene.py with the given body and return exit code."""
    env = os.environ.copy()
    # Resolve base SHA from local repo; fall back to HEAD~1 if origin/main unavailable
    try:
        base_sha = subprocess.check_output(
            ["git", "merge-base", "HEAD", "origin/main"], text=True, cwd=REPO_ROOT
        ).strip()
    except subprocess.CalledProcessError:
        base_sha = subprocess.check_output(
            ["git", "rev-parse", "HEAD~1"], text=True, cwd=REPO_ROOT
        ).strip()
    # Resolve head SHA: prefer PR head ref (not merge commit) in CI
    try:
        head_ref_env = os.environ.get("GITHUB_HEAD_REF", "HEAD")
        head_sha_val = subprocess.check_output(
            ["git", "rev-parse", f"origin/{head_ref_env}"], text=True, cwd=REPO_ROOT
        ).strip()
    except subprocess.CalledProcessError:
        try:
            head_sha_val = subprocess.check_output(
                ["git", "rev-parse", head_ref_env], text=True, cwd=REPO_ROOT
            ).strip()
        except subprocess.CalledProcessError:
            head_sha_val = subprocess.check_output(
                ["git", "rev-parse", "HEAD"], text=True, cwd=REPO_ROOT
            ).strip()
    env.update({
        "PR_TITLE": title,
        "PR_BODY": body,
        "HEAD_REF": head_ref,
        "BASE_SHA": base_sha,
        "HEAD_SHA": head_sha_val,
        "EVENT_NAME": "pull_request",
    })
    result = subprocess.run(
        ["python3", str(VALIDATE_SCRIPT)],
        capture_output=True, text=True, env=env, cwd=REPO_ROOT,
    )
    return result.returncode, result.stdout + result.stderr


def test_valid_complete_contract_passes():
    """Valid, complete PR contract passes validation."""
    code, out = run_validator(make_body())
    assert code == 0, f"Valid body should pass, got exit {code}: {out}"


def test_missing_risk_section_fails():
    """Missing required risk section fails validation."""
    body = make_body()
    # Remove the Confidence and evidence section
    body = body.replace("### Confidence and evidence\n", "### Removed\n")
    code, out = run_validator(body)
    assert code != 0, "Missing section should fail"
    assert "Confidence and evidence" in out, "Should report missing section"


def test_empty_or_placeholder_content_fails():
    """Empty or placeholder content fails validation."""
    body = make_body(damage="<!-- placeholder -->")
    code, out = run_validator(body)
    assert code != 0, "Placeholder content should fail"


def test_invalid_likelihood_fails():
    """Invalid likelihood scale (not Low/Medium/High) fails validation."""
    code, out = run_validator(make_body(likelihood="VeryHigh"))
    assert code != 0, "Invalid likelihood should fail"
    assert "Likelihood" in out


def test_invalid_impact_fails():
    """Invalid impact scale (not Low/Medium/High) fails validation."""
    code, out = run_validator(make_body(impact="Critical"))
    assert code != 0, "Invalid impact should fail"
    assert "Impact" in out


def test_inconsistent_classification_fails():
    """Risk classification inconsistent with likelihood x impact fails."""
    # High + High should be High, not Medium
    code, out = run_validator(
        make_body(likelihood="High", impact="High", classification="Medium")
    )
    assert code != 0, "Inconsistent classification should fail"
    assert "inconsistent" in out.lower() or "High" in out


def test_consistent_classification_passes():
    """Consistent classification passes (High+High=High)."""
    code, out = run_validator(
        make_body(likelihood="High", impact="High", classification="High")
    )
    assert code == 0, f"Consistent High+High=High should pass: {out}"


def test_missing_damage_fails():
    """Missing concrete damage explanation fails validation."""
    body = make_body()
    body = body.replace("- If this fails: test damage", "- If this fails: <!-- placeholder -->")
    code, out = run_validator(body)
    assert code != 0, "Missing/placeholder damage should fail"


def test_missing_mitigations_content_fails():
    """Free-form Mitigations section with no content fails validation."""
    body = make_body(mitigations="<!-- placeholder -->")
    code, out = run_validator(body)
    assert code != 0, "Empty Mitigations section should fail"


def test_not_applicable_visual_evidence_passes():
    """Legitimate not-applicable visual evidence passes."""
    code, out = run_validator(
        make_body(visual="- Not applicable: documentation change only")
    )
    assert code == 0, f"N/A visual evidence should pass: {out}"


def test_missing_visual_evidence_section_fails():
    """Missing Applicable visual evidence section fails validation."""
    body = make_body()
    body = body.replace("### Applicable visual evidence\n", "### Removed\n")
    code, out = run_validator(body)
    assert code != 0, "Missing visual evidence section should fail"


def test_invalid_confidence_fails():
    """Invalid confidence scale fails validation."""
    code, out = run_validator(make_body(confidence="Certain"))
    assert code != 0, "Invalid confidence should fail"


def test_no_invented_percentages():
    """Qualitative methodology rejects unsupported numerical precision in risk fields.

    The validator enforces Low/Medium/High scales; invented percentages in
    basis text are a methodology violation caught by human review, not by
    automated validation. This test asserts the scale enforcement that
    supports the methodology.
    """
    # A valid body with proper scales passes
    code, out = run_validator(make_body(likelihood="Low", impact="Low", classification="Low"))
    assert code == 0, f"Valid qualitative scales should pass: {out}"

    # An invalid scale (invented precision like "75%") fails
    code, out = run_validator(make_body(likelihood="75%", impact="Low", classification="Low"))
    assert code != 0, f"Invented percentage '75%' should fail scale validation: {out}"


def test_body_change_without_head_sha_still_validated():
    """Body-only changes (unchanged head SHA) are still validated by content."""
    # This simulates a body edit that doesn't change the head SHA.
    # The validator reads the body content directly, so it still applies.
    body1 = make_body()
    code1, _ = run_validator(body1)
    assert code1 == 0, "First body should pass"

    # Modified body with invalid content should fail even with same head SHA
    body2 = make_body(likelihood="InvalidScale")
    code2, _ = run_validator(body2)
    assert code2 != 0, "Modified body should fail even with same head SHA"


def test_closing_references_not_validated_by_risk_contract():
    """Risk contract does not validate closing references (separate concern)."""
    # The risk contract validates Issues/Closes fields are present,
    # not that they're valid. This documents scope.
    body = make_body(closes="none")
    code, _ = run_validator(body)
    assert code == 0, "Risk contract should not validate closing references"


if __name__ == "__main__":
    tests = [
        test_valid_complete_contract_passes,
        test_missing_risk_section_fails,
        test_empty_or_placeholder_content_fails,
        test_invalid_likelihood_fails,
        test_invalid_impact_fails,
        test_inconsistent_classification_fails,
        test_consistent_classification_passes,
        test_missing_damage_fails,
        test_missing_mitigations_content_fails,
        test_not_applicable_visual_evidence_passes,
        test_missing_visual_evidence_section_fails,
        test_invalid_confidence_fails,
        test_no_invented_percentages,
        test_body_change_without_head_sha_still_validated,
        test_closing_references_not_validated_by_risk_contract,
    ]
    passed = 0
    for test in tests:
        try:
            test()
            print(f"PASS: {test.__name__}")
            passed += 1
        except AssertionError as e:
            print(f"FAIL: {test.__name__}: {e}")
    print(f"\n{passed}/{len(tests)} tests passed")
    if passed < len(tests):
        sys.exit(1)