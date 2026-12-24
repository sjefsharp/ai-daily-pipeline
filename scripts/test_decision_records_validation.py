#!/usr/bin/env python3

import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_decision_records import check_contract, check_record, validate_path, CONTRACT_PATH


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


def test_valid_record_passes():
    record = (
        "# ADR-999: Example decision\n\n"
        "- decision_id: ADR-999\n"
        "- date: 2026-12-23\n"
        "- status: accepted\n"
        "- owner: sjefsharp\n"
        "- approver: sjefsharp\n"
        "- scope: example\n"
        "- drivers: example driver\n"
        "- rationale: example rationale\n"
        "- constraints: example constraint\n"
        "- alternatives: option A rejected\n"
        "- consequences: example consequence\n"
    )
    problems = check_record(record)
    assert problems == [], problems


def test_incomplete_record_fails():
    record = "# ADR-999: Example decision\n- status: accepted\n"
    problems = check_record(record)
    assert problems, problems


def test_validate_path_nonexistent_fails():
    assert validate_path("/definitely/not/a/record.md") == 1


def test_path_traversal_blocked():
    assert validate_path("../../etc/passwd") == 1


if __name__ == "__main__":
    tests = [
        test_contract_file_exists_and_reads,
        test_contract_satisfies_contract,
        test_missing_statuses_fails,
        test_missing_field_fails,
        test_missing_issue_comment_approval_fails,
        test_all_required_sections_present,
        test_valid_record_passes,
        test_incomplete_record_fails,
        test_validate_path_nonexistent_fails,
        test_path_traversal_blocked,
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
