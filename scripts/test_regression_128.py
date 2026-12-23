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
    """Extract primary status before " for " or ";". Do not split on " and ".

    Pattern avoids S8786 (python:S8786): ";" is first-char delimiter with trailing
    whitespace only; "for" requires surrounding whitespace. No leading \\s* on alternation.
    """
    primary = re.split(r";\s*|\s+for\s+", scope_val, maxsplit=1)[0].strip()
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
    assert has_real_ref(text, "Requirement refs"), \
        "Real reference with backticks and explanation should pass"
    assert not has_real_ref(text, "Model refs:")
    assert not has_real_ref(text, "Strategic refs:")
    print("PASS: real reference accepted with backticks and explanations")


def test_semicolon_without_preceding_whitespace():
    """Test 3a: ';' with no preceding whitespace is a valid delimiter."""
    assert parse_primary_scope("`first-slice`; audio deferred") == "`first-slice`"
    assert parse_primary_scope("operational/CI; GitHub-hosted runner primary") == "operational/CI"
    print("PASS: semicolon without preceding whitespace parsed correctly")


def test_semicolon_with_preceding_whitespace():
    """Test 3b: ';' with preceding whitespace is also a valid delimiter."""
    assert parse_primary_scope("`first-slice` ; audio deferred") == "`first-slice`"
    print("PASS: semicolon with preceding whitespace parsed correctly")


def test_for_delimiter_with_surrounding_whitespace():
    """Test 3c: 'for' with surrounding whitespace is a valid delimiter."""
    assert parse_primary_scope("`first-slice` for runtime/language/tooling; audio deferred") == "`first-slice`"
    print("PASS: 'for' delimiter with surrounding whitespace parsed correctly")


def test_for_delimiter_not_matched_without_whitespace():
    """Test 3d: 'for' without surrounding whitespace should not split."""
    assert parse_primary_scope("firstforx; audio deferred") == "firstforx"
    print("PASS: 'for' without surrounding whitespace does not split")


def test_valid_input_without_delimiters():
    """Test 3e: Input with no delimiters returns the full string."""
    assert parse_primary_scope("`first-slice`") == "`first-slice`"
    assert parse_primary_scope("operational/CI") == "operational/CI"
    print("PASS: valid input without delimiters returns full string")


def test_empty_and_unusual_input():
    """Test 3f: Empty or unusual input handled safely."""
    assert parse_primary_scope("") == ""
    assert parse_primary_scope(";") == ""
    assert parse_primary_scope("for") == "for"
    print("PASS: empty and unusual input handled safely")


def test_long_input_no_backtracking():
    """Test 3g: Long inputs with many whitespace chars do not cause catastrophic backtracking."""
    long_str = "x" + " " * 5000 + "deferred"
    result = parse_primary_scope(long_str)
    # No delimiter present, so the full string should be returned (after strip)
    # The key property is that it completes quickly (no catastrophic backtracking)
    assert result == long_str.strip()
    print("PASS: long input (5000 whitespace chars) handled without backtracking")


def test_adr_convention_no_whitespace_before_semicolon():
    """Test 3h: ADR convention 'status; next' (no space before ;) splits correctly."""
    # Exact pattern from ADR-001/006/008/010
    assert parse_primary_scope("`first-slice` for runtime/language/tooling; audio is `deferred`; website/content is `optional/future`.") == "`first-slice`"
    assert parse_primary_scope("`operational/CI`; GitHub-hosted runner primary, self-hosted runner `optional/future` fallback/exception.") == "`operational/CI`"
    assert parse_primary_scope("`first-slice` for Git canonical + derived SQLite; Neon is `optional/future` managed Postgres; Supabase is `optional/future` auth/storage/realtime extension.") == "`first-slice`"
    print("PASS: ADR convention patterns parsed correctly")


if __name__ == "__main__":
    test_scope_status_primary_conjunction()
    test_scope_status_primary_conjunction_rejected()
    test_scope_status_multiple_primary_statuses()
    test_reference_traceability_real_ref()
    test_reference_traceability_with_real_ref()
    test_semicolon_without_preceding_whitespace()
    test_semicolon_with_preceding_whitespace()
    test_for_delimiter_with_surrounding_whitespace()
    test_for_delimiter_not_matched_without_whitespace()
    test_valid_input_without_delimiters()
    test_empty_and_unusual_input()
    test_long_input_no_backtracking()
    test_adr_convention_no_whitespace_before_semicolon()
    print("\nAll regression tests passed.")
