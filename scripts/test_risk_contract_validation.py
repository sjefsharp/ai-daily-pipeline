#!/usr/bin/env python3

import sys
import subprocess
import os
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_hygiene import check_valid_risk_contract, check_closing_references, _extract_section

REPO_ROOT = Path(__file__).resolve().parent.parent
VALIDATE_SCRIPT = REPO_ROOT / "scripts" / "validate_hygiene.py"

def make_body(**overrides):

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

def run_validator(body, title="🧪 test: risk contract", head_ref="feat/test", base_ref=None, default_branch=None):

    env = os.environ.copy()

    try:
        base_sha = subprocess.check_output(
            ["git", "merge-base", "HEAD", "origin/main"], text=True, cwd=REPO_ROOT
        ).strip()
    except subprocess.CalledProcessError:
        base_sha = subprocess.check_output(
            ["git", "rev-parse", "HEAD~1"], text=True, cwd=REPO_ROOT
        ).strip()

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
    if base_ref is not None:
        env["BASE_REF"] = base_ref
    if default_branch is not None:
        env["DEFAULT_BRANCH"] = default_branch
    result = subprocess.run(
        ["python3", str(VALIDATE_SCRIPT)],
        capture_output=True, text=True, env=env, cwd=REPO_ROOT,
    )
    return result.returncode, result.stdout + result.stderr

def test_valid_complete_contract_passes():

    code, out = run_validator(make_body())
    assert code == 0, f"Valid body should pass, got exit {code}: {out}"

def test_missing_risk_section_fails():

    body = make_body()

    body = body.replace("### Confidence and evidence\n", "### Removed\n")
    code, out = run_validator(body)
    assert code != 0, "Missing section should fail"
    assert "Confidence and evidence" in out, "Should report missing section"

def test_empty_or_placeholder_content_fails():

    body = make_body(damage="<!-- placeholder -->")
    code, out = run_validator(body)
    assert code != 0, "Placeholder content should fail"

def test_invalid_likelihood_fails():

    code, out = run_validator(make_body(likelihood="VeryHigh"))
    assert code != 0, "Invalid likelihood should fail"
    assert "Likelihood" in out

def test_invalid_impact_fails():

    code, out = run_validator(make_body(impact="Critical"))
    assert code != 0, "Invalid impact should fail"
    assert "Impact" in out

def test_inconsistent_classification_fails():

    code, out = run_validator(
        make_body(likelihood="High", impact="High", classification="Medium")
    )
    assert code != 0, "Inconsistent classification should fail"
    assert "inconsistent" in out.lower() or "High" in out

def test_consistent_classification_passes():

    code, out = run_validator(
        make_body(likelihood="High", impact="High", classification="High")
    )
    assert code == 0, f"Consistent High+High=High should pass: {out}"

def test_missing_damage_fails():

    body = make_body()
    body = body.replace("- If this fails: test damage", "- If this fails: <!-- placeholder -->")
    code, out = run_validator(body)
    assert code != 0, "Missing/placeholder damage should fail"

def test_missing_mitigations_content_fails():

    body = make_body(mitigations="<!-- placeholder -->")
    code, out = run_validator(body)
    assert code != 0, "Empty Mitigations section should fail"

def test_not_applicable_visual_evidence_passes():

    code, out = run_validator(
        make_body(visual="- Not applicable: documentation change only")
    )
    assert code == 0, f"N/A visual evidence should pass: {out}"

def test_missing_visual_evidence_section_fails():

    body = make_body()
    body = body.replace("### Applicable visual evidence\n", "### Removed\n")
    code, out = run_validator(body)
    assert code != 0, "Missing visual evidence section should fail"

def test_invalid_confidence_fails():

    code, out = run_validator(make_body(confidence="Certain"))
    assert code != 0, "Invalid confidence should fail"

def test_no_invented_percentages():

    code, out = run_validator(make_body(likelihood="Low", impact="Low", classification="Low"))
    assert code == 0, f"Valid qualitative scales should pass: {out}"

    code, out = run_validator(make_body(likelihood="75%", impact="Low", classification="Low"))
    assert code != 0, f"Invented percentage '75%' should fail scale validation: {out}"

def test_body_change_without_head_sha_still_validated():

    body1 = make_body()
    code1, _ = run_validator(body1)
    assert code1 == 0, "First body should pass"

    body2 = make_body(likelihood="InvalidScale")
    code2, _ = run_validator(body2)
    assert code2 != 0, "Modified body should fail even with same head SHA"

def test_closing_reference_with_keyword_passes():

    body = make_body(closes="Closes #120")
    code, _ = run_validator(body)
    assert code == 0, f"Valid closing keyword should pass: {code}"

def test_closing_reference_case_insensitive_passes():

    body = make_body(closes="closes #120")
    code, _ = run_validator(body)
    assert code == 0, f"Lowercase closing keyword should pass: {code}"

def test_multiple_closing_keywords_pass():

    body = make_body(closes="Closes #120 and Fixes #121")
    code, _ = run_validator(body)
    assert code == 0, f"Multiple closing keywords should pass: {code}"

def test_none_closes_passes():

    body = make_body(closes="none")
    code, _ = run_validator(body)
    assert code == 0, f"'none' closes should pass: {code}"

def test_placeholder_closes_fails():

    body = make_body(closes="<!-- Issue numbers this PR closes, or 'none' -->")
    code, _ = run_validator(body)
    assert code != 0, f"Placeholder closes should fail: {code}"

def test_bare_issue_reference_fails():

    body = make_body(closes="Related to #120")
    code, _ = run_validator(body)
    assert code != 0, f"Bare issue reference without closing keyword should fail: {code}"

def test_bare_number_fails():

    body = make_body(closes="#120")
    code, _ = run_validator(body)
    assert code != 0, f"Bare #number should fail: {code}"


def test_mixed_bare_and_keyword_fails():

    body = make_body(closes="Closes #120 and Related to #121")
    code, _ = run_validator(body)
    assert code != 0, f"Bare #121 mixed with a keyword should fail: {code}"


def test_fix_keyword_passes():

    body = make_body(closes="Fix #120")
    code, _ = run_validator(body)
    assert code == 0, f"Singular Fix keyword should pass: {code}"


def test_fixes_repo_qualified_passes():

    body = make_body(closes="Fixes owner/repo#120")
    code, _ = run_validator(body)
    assert code == 0, f"Repo-qualified Fixes should pass: {code}"


def test_closing_colon_keyword_passes():

    body = make_body(closes="Closes:#120")
    code, _ = run_validator(body)
    assert code == 0, f"Colon-suffixed keyword should pass: {code}"


def test_issue_url_without_keyword_fails():

    body = make_body(closes="https://github.com/owner/repo/issues/120")
    code, _ = run_validator(body)
    assert code != 0, f"Issue URL without keyword should fail: {code}"


def test_issue_url_with_keyword_passes():

    body = make_body(closes="Closes https://github.com/owner/repo/issues/120")
    code, _ = run_validator(body)
    assert code == 0, f"Issue URL with keyword should pass: {code}"


def test_issue_url_closing_in_closes_passes():

    body = make_body(closes="Closes https://github.com/owner/repo/issues/120")
    code, _ = run_validator(body)
    assert code == 0, f"Issue URL in Closes should pass linkage/base validation: {code}"


def test_issue_url_in_related_fails():

    body = make_body(issues="Closes https://github.com/owner/repo/issues/120", closes="none")
    code, _ = run_validator(body)
    assert code != 0, f"Closing keyword in an issue URL should fail: {code}"


def test_issue_url_wrong_base_fails():

    body = make_body(closes="Closes https://github.com/owner/repo/issues/120")
    code, _ = run_validator(body, base_ref="feature/x", default_branch="main")
    assert code != 0, f"Issue URL closing on non-default base should fail: {code}"


def test_arbitrary_text_fails():

    body = make_body(closes="garbage")
    code, _ = run_validator(body)
    assert code != 0, f"Arbitrary text should fail: {code}"


def test_repo_qualified_without_keyword_fails():

    body = make_body(closes="owner/repo#120")
    code, _ = run_validator(body)
    assert code != 0, f"Repo-qualified reference without keyword should fail: {code}"



def test_wrong_base_closing_fails():

    body = make_body(closes="Closes #120")
    code, _ = run_validator(body, base_ref="feature/x", default_branch="main")
    assert code != 0, f"Closing keyword on non-default base should fail: {code}"


def test_partial_work_uses_non_closing_passes():

    body = make_body(issues="Related to #120", closes="none")
    code, _ = run_validator(body)
    assert code == 0, f"Partial work with non-closing reference should pass: {code}"


def test_partial_different_issue_passes():

    body = make_body(issues="Related to #120", closes="Closes #121")
    code, _ = run_validator(body)
    assert code == 0, f"Partial related + different closing should pass: {code}"


def test_partial_with_closing_keyword_fails():

    body = make_body(issues="Closes #120", closes="none")
    code, _ = run_validator(body)
    assert code != 0, f"Closing keyword in Related field should fail: {code}"


def test_closing_issue_in_both_passes():

    body = make_body(issues="Related to #120", closes="Closes #120")
    code, _ = run_validator(body)
    assert code == 0, f"Closing issue also listed in related (convention) should pass: {code}"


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
        test_closing_reference_with_keyword_passes,
        test_closing_reference_case_insensitive_passes,
        test_multiple_closing_keywords_pass,
        test_none_closes_passes,
        test_placeholder_closes_fails,
        test_bare_issue_reference_fails,
        test_bare_number_fails,
        test_mixed_bare_and_keyword_fails,
        test_fix_keyword_passes,
        test_fixes_repo_qualified_passes,
        test_closing_colon_keyword_passes,
        test_issue_url_without_keyword_fails,
        test_issue_url_with_keyword_passes,
        test_issue_url_closing_in_closes_passes,
        test_issue_url_in_related_fails,
        test_issue_url_wrong_base_fails,
        test_arbitrary_text_fails,
        test_repo_qualified_without_keyword_fails,
        test_wrong_base_closing_fails,
        test_partial_work_uses_non_closing_passes,
        test_partial_different_issue_passes,
        test_partial_with_closing_keyword_fails,
        test_closing_issue_in_both_passes,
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
