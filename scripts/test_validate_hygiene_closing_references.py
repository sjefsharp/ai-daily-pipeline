#!/usr/bin/env python3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate_hygiene as vh

BODY_WITH_REPO = """### Related issues and closing references
Closes: Fixes owner/repo #123
"""

BODY_WITHOUT_KEYWORD = """### Related issues and closing references
Closes: See owner/repo #123
"""


def test_strip_repo_tail():
    assert vh._strip_repo_tail("Fixes owner/repo") == "Fixes"
    assert vh._strip_repo_tail("owner/repo") == ""
    assert vh._strip_repo_tail("Fixes #12") == "Fixes #12"
    assert vh._strip_repo_tail("owner/repo.name-x_y") == ""
    assert vh._strip_repo_tail("owner/repo #12") == "owner/repo #12"


def test_valid_closing_reference_with_repo_tail():
    vh.errors.clear()
    vh.check_closing_references(BODY_WITH_REPO)
    assert vh.errors == [], vh.errors


def test_invalid_closing_reference_without_keyword():
    vh.errors.clear()
    vh.check_closing_references(BODY_WITHOUT_KEYWORD)
    assert vh.errors, "expected a missing-keyword error"
    assert any("must use a recognized closing keyword" in e for e in vh.errors), vh.errors


def test_multiple_references_one_valid_one_invalid():
    body = """### Related issues and closing references
Closes: Fixes owner/repo #1, See owner/repo #2
"""
    vh.errors.clear()
    vh.check_closing_references(body)
    assert vh.errors, "expected at least one missing-keyword error"


if __name__ == "__main__":
    tests = [
        test_strip_repo_tail,
        test_valid_closing_reference_with_repo_tail,
        test_invalid_closing_reference_without_keyword,
        test_multiple_references_one_valid_one_invalid,
    ]
    passed = 0
    for test in tests:
        try:
            test()
            print(f"PASS: {test.__name__}")
            passed += 1
        except AssertionError as exc:
            print(f"FAIL: {test.__name__}: {exc}")
    print(f"\n{passed}/{len(tests)} passed")
    sys.exit(0 if passed == len(tests) else 1)