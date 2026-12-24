#!/usr/bin/env python3

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_decision_records import check_contract, CONTRACT_PATH


def load_contract():
    return CONTRACT_PATH.read_text(encoding="utf-8")


def test_contract_file_exists_and_reads():
    assert load_contract().strip(), "contract file must not be empty"


def test_contract_satisfies_contract():
    problems = check_contract(load_contract())
    assert problems == [], problems


def test_missing_statuses_fails():
    content = load_contract().replace("superseded", "obsolete")
    problems = check_contract(content)
    assert any("superseded" in p.lower() for p in problems), problems


def test_missing_field_fails():
    content = load_contract().replace("`reassessment`", "`reassessment-x`")
    problems = check_contract(content)
    assert any("reassessment" in p.lower() for p in problems), problems


def test_missing_issue_comment_approval_fails():
    content = load_contract().replace("issue-comment approval record", "approval note")
    problems = check_contract(content)
    assert any("issue-comment approval" in p.lower() for p in problems), problems


def test_all_required_sections_present():
    problems = check_contract(load_contract())
    assert not problems


if __name__ == "__main__":
    tests = [
        test_contract_file_exists_and_reads,
        test_contract_satisfies_contract,
        test_missing_statuses_fails,
        test_missing_field_fails,
        test_missing_issue_comment_approval_fails,
        test_all_required_sections_present,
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
