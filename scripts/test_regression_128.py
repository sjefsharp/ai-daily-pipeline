#!/usr/bin/env python3
"""Regression tests for PR #128 (#77) Codex review findings.

Tests the two ADR boundary check logic fixes directly:
 1. Scope status primary parsing: "first-slice for runtime and tooling" passes;
    "first-slice and deferred; audio deferred" is rejected.
 2. Reference traceability: backtick-wrapped None/deferred and appended reasons
    do not count as real references; at least one real reference required.
"""

import re


def parse_primary_scope(scope_val):
    """Extract primary status before " for " or ";". Do not split on " and "."""
    primary = re.split(r"\s+(?:for|;)", scope_val, maxsplit=1)[0].strip()
    return primary


def check_scope_status(scope_val):
    """Return True if scope status is valid (no conjunction in primary)."""
    primary = parse_primary_scope(scope_val)
    return " and " not in primary


def has_real_ref(text, field_label):
    """Return True if the field has at least one real (non-None/deferred) reference."""
    m = re.search(rf"^- {field_label}\s*(.+)$", text, re.MULTILINE)
    if not m:
        return False
    val = m.group(1).strip()
    val = val.split(";")[0].strip()
    val = re.sub(r"`", "", val).strip().rstrip(".")
    first_token = val.split()[0] if val.split() else ""
    return bool(first_token) and first_token.lower() not in {
        "none", "none/deferred", "not modeled/deferred", "not modeled", "deferred", ""
    }


def test_scope_status_primary_conjunction():
    """Test 1: 'first-slice for runtime and tooling' passes (and in qualifier)."""
    assert check_scope_status("`first-slice` for runtime and tooling"), \
        "Valid scope status with 'and' in qualifier should pass"
    print("PASS: scope status with 'and' in qualifier accepted")


def test_scope_status_primary_conjunction_rejected():
    """Test 1b: 'first-slice and deferred; audio deferred' rejected (and in primary)."""
    assert not check_scope_status("first-slice and deferred; audio deferred"), \
        "Scope status with 'and' in primary should be rejected"
    print("PASS: scope status with 'and' in primary rejected")


def test_scope_status_multiple_primary_statuses():
    """Test 1c: Multiple primary statuses joined by 'and' are rejected."""
    assert not check_scope_status("first-slice and deferred"), \
        "Two primary statuses joined by 'and' should be rejected"
    print("PASS: multiple primary statuses rejected")


def test_reference_traceability_real_ref():
    """Test 2: All None/deferred refs have no real reference."""
    text = (
        "- Requirement refs: `None/deferred` for requirement; `None/deferred` for model.\n"
        "- Model refs: `None/deferred`.\n"
        "- Strategic refs: `None/deferred`; deferred pending strategic approval.\n"
    )
    assert not has_real_ref(text, "Requirement refs:")
    assert not has_real_ref(text, "Model refs:")
    assert not has_real_ref(text, "Strategic refs:")
    print("PASS: all None/deferred refs rejected")


def test_reference_traceability_with_real_ref():
    """Test 2b: Real reference passes even with backticks and explanations."""
    text = (
        "- Requirement refs: `ADIQ-NFR-001`; deferred for NFR-002 pending review.\n"
        "- Model refs: `None/deferred`.\n"
        "- Strategic refs: `None/deferred`.\n"
    )
    assert has_real_ref(text, "Requirement refs:"), \
        "Real reference with backticks and explanation should pass"
    assert not has_real_ref(text, "Model refs:")
    assert not has_real_ref(text, "Strategic refs:")
    print("PASS: real reference accepted with backticks and explanations")


if __name__ == "__main__":
    test_scope_status_primary_conjunction()
    test_scope_status_primary_conjunction_rejected()
    test_scope_status_multiple_primary_statuses()
    test_reference_traceability_real_ref()
    test_reference_traceability_with_real_ref()
    print("\nAll regression tests passed.")
