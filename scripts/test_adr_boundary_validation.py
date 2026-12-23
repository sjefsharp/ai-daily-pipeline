#!/usr/bin/env python3
"""Behavioral tests for ADR scope validation and reference traceability.

Tests the actual production implementation in scripts/validate_hygiene.py
by importing its functions, not copying logic.

Covers ADR boundary and traceability validation:
  - Scope status primary parsing: "first-slice for runtime and tooling" passes;
    "first-slice and deferred; audio deferred" is rejected.
  - Reference traceability: backtick-wrapped None/deferred and appended reasons
    do not count as real references; at least one real reference required.
  - Semicolon delimiters with and without preceding whitespace
  - "for" qualifier with surrounding whitespace vs. inside words
  - O(n) linear behavior (no S8786 super-linear backtracking)

Refs: issue #77, PR #128 (history), PR #136 (complete S8786 fix)
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from validate_hygiene import parse_scope_primary, has_real_reference, check_adr_boundary


def test_scope_primary_conjunction_in_qualifier_accepted():
    """Scope with 'and' in qualifier (after 'for') is valid."""
    assert parse_scope_primary("`first-slice` for runtime and tooling") == "`first-slice`"


def test_scope_primary_conjunction_rejected():
    """Scope with 'and' in primary status is rejected."""
    primary = parse_scope_primary("first-slice and deferred; audio deferred")
    assert " and " in primary
    text = f"""## Boundary and traceability

- Scope status: {primary}
- Requirement refs: ADIQ-NFR-001
"""
    errs = check_adr_boundary(text, "test")
    assert any("conjunction" in e for e in errs)


def test_scope_multiple_primary_statuses_rejected():
    """Two primary statuses joined by 'and' are rejected."""
    primary = parse_scope_primary("first-slice and deferred")
    assert " and " in primary
    text = f"""## Boundary and traceability

- Scope status: {primary}
- Requirement refs: ADIQ-NFR-001
"""
    errs = check_adr_boundary(text, "test")
    assert any("conjunction" in e for e in errs)


def test_reference_traceability_all_deferred_rejected():
    """All None/deferred refs with no real reference is rejected."""
    text = """## Boundary and traceability

- Requirement refs: `None/deferred` for requirement; `None/deferred` for model.
- Model refs: `None/deferred`.
- Strategic refs: `None/deferred`; deferred pending strategic approval.
"""
    assert not has_real_reference(text, "Requirement refs")
    assert not has_real_reference(text, "Model refs")
    assert not has_real_reference(text, "Strategic refs")
    errs = check_adr_boundary(text, "test")
    assert any("no real requirement/model/strategic trace" in e for e in errs)


def test_reference_traceability_with_real_reference_accepted():
    """Real reference with backticks and explanations is accepted."""
    text = """## Boundary and traceability

- Requirement refs: `ADIQ-NFR-001`; deferred for NFR-002 pending review.
- Model refs: `None/deferred`.
- Strategic refs: `None/deferred`.
"""
    assert has_real_reference(text, "Requirement refs")
    assert not has_real_reference(text, "Model refs")
    assert not has_real_reference(text, "Strategic refs")
    # Should NOT have the traceability error
    errs = check_adr_boundary(text, "test")
    assert not any("no real requirement/model/strategic trace" in e for e in errs)


def test_semicolon_without_preceding_whitespace():
    """Semicolon with no preceding whitespace is a valid delimiter."""
    assert parse_scope_primary("`first-slice`; audio deferred") == "`first-slice`"
    assert parse_scope_primary("operational/CI; GitHub-hosted runner primary") == "operational/CI"


def test_semicolon_with_preceding_whitespace():
    """Semicolon with preceding whitespace is also a valid delimiter."""
    assert parse_scope_primary("`first-slice` ; audio deferred") == "`first-slice`"


def test_for_delimiter_with_surrounding_whitespace():
    """'for' with surrounding whitespace is a valid delimiter."""
    assert parse_scope_primary("`first-slice` for runtime/language/tooling; audio deferred") == "`first-slice`"


def test_for_inside_word_not_matched():
    """'for' inside a word (no surrounding whitespace) does not split."""
    assert parse_scope_primary("firstforx; audio deferred") == "firstforx"


def test_valid_input_without_delimiters():
    """Input with no delimiters returns the full string."""
    assert parse_scope_primary("`first-slice`") == "`first-slice`"
    assert parse_scope_primary("operational/CI") == "operational/CI"


def test_empty_and_unusual_input():
    """Empty or unusual input handled safely."""
    assert parse_scope_primary("") == ""
    assert parse_scope_primary(";") == ""
    # "for" alone is a standalone word -> treated as delimiter, empty primary
    assert parse_scope_primary("for") == ""
    # "for" with surrounding whitespace is also a delimiter
    assert parse_scope_primary(" for ") == ""


def test_long_input_linear_no_backtracking():
    """Long inputs with many whitespace chars complete in O(n) time."""
    import time

    long_str = "x" + " " * 50000 + "deferred"
    start = time.perf_counter()
    result = parse_scope_primary(long_str)
    elapsed = time.perf_counter() - start
    assert result == long_str.strip()
    # O(n) should complete well under 1 second for 50k chars
    assert elapsed < 1.0, f"Took {elapsed:.3f}s — possible super-linear behavior"


def test_adr_convention_patterns():
    """Exact ADR convention patterns from ADR-001/006/008/010 parse correctly."""
    assert parse_scope_primary(
        "`first-slice` for runtime/language/tooling; audio is `deferred`; "
        "website/content is `optional/future`."
    ) == "`first-slice`"
    assert parse_scope_primary(
        "`operational/CI`; GitHub-hosted runner primary, "
        "self-hosted runner `optional/future` fallback/exception."
    ) == "`operational/CI`"
    assert parse_scope_primary(
        "`first-slice` for Git canonical + derived SQLite; "
        "Neon is `optional/future` managed Postgres; "
        "Supabase is `optional/future` auth/storage/realtime extension."
    ) == "`first-slice`"


def test_check_adr_boundary_complete_valid_adr():
    """A valid ADR with all required labels passes check_adr_boundary."""
    text = """# ADR-001: Test ADR

## Context

Test content.

## Boundary and traceability

- Scope status: `first-slice` for runtime/language/tooling; audio is `deferred`.
- Requirement refs: ADIQ-NFR-001
- Model refs: ADIQ-MODEL-001
- Strategic refs: ADIQ-STRAT-001
- Delivery boundary: Everything in first slice.
- Publish boundary: Public docs.
- Data boundary: No sensitive data.
- Runner boundary: GitHub-hosted runner primary.
- Key handling: No keys in repo.
- Vendor-neutrality: Uses standard tools.
- Confirmation: Confirmed by owner.
"""
    errs = check_adr_boundary(text, "ADR-001")
    assert errs == [], f"Expected no errors, got: {errs}"


def test_check_adr_boundary_missing_section():
    """ADR missing Boundary and traceability section is flagged."""
    text = "# ADR-001: Test\n\nSome content.\n"
    errs = check_adr_boundary(text, "ADR-001")
    assert any("Boundary and traceability" in e for e in errs)


def test_check_adr_boundary_missing_label():
    """ADR missing a required label is flagged."""
    text = """# ADR-001: Test

## Boundary and traceability

- Scope status: `first-slice`
- Requirement refs: ADIQ-NFR-001
- Model refs: ADIQ-MODEL-001
- Strategic refs: ADIQ-STRAT-001
"""
    errs = check_adr_boundary(text, "ADR-001")
    assert any("missing" in e for e in errs)


if __name__ == "__main__":
    tests = [
        test_scope_primary_conjunction_in_qualifier_accepted,
        test_scope_primary_conjunction_rejected,
        test_scope_multiple_primary_statuses_rejected,
        test_reference_traceability_all_deferred_rejected,
        test_reference_traceability_with_real_reference_accepted,
        test_semicolon_without_preceding_whitespace,
        test_semicolon_with_preceding_whitespace,
        test_for_delimiter_with_surrounding_whitespace,
        test_for_inside_word_not_matched,
        test_valid_input_without_delimiters,
        test_empty_and_unusual_input,
        test_long_input_linear_no_backtracking,
        test_adr_convention_patterns,
        test_check_adr_boundary_complete_valid_adr,
        test_check_adr_boundary_missing_section,
        test_check_adr_boundary_missing_label,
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