#!/usr/bin/env python3

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_decision_governance import check_policy, _extract_section

POLICY_PATH = Path(__file__).resolve().parent.parent / "docs" / "architecture" / "decision-governance-policy.md"


def load_policy():
    return POLICY_PATH.read_text(encoding="utf-8")


def test_policy_file_exists_and_reads():
    assert load_policy().strip(), "policy file must not be empty"


def test_policy_satisfies_contract():
    problems = check_policy(load_policy())
    assert problems == [], problems


def test_missing_selected_answer_is_not_approval_fails():
    content = load_policy().replace("Selected answer is not approval", "Removed")
    problems = check_policy(content)
    assert any("selected answer" in p.lower() for p in problems), problems


def test_missing_escalation_row_fails():
    content = load_policy().replace("| High |", "| Very high |")
    problems = check_policy(content)
    assert any("high" in p.lower() for p in problems), problems


def test_missing_discussions_disabled_fails():
    content = load_policy().replace("GitHub Discussions disabled", "GitHub Discussions enabled")
    problems = check_policy(content)
    assert any("discussions disabled" in p.lower() for p in problems), problems


def test_missing_record_field_fails():
    content = load_policy().replace("`reversibility`", "`reversibility-x`")
    problems = check_policy(content)
    assert any("reversibility" in p.lower() for p in problems), problems


def test_fallback_section_body_keeps_heading_but_loses_content_fails():
    content = load_policy()
    body = _extract_section(content, "GitHub Discussions disabled")
    assert body, "fixture: fallback section must exist"
    headless = content.replace(body.strip(), "See the canonical record locations.")
    problems = check_policy(headless)
    assert any("unverified" in p.lower() for p in problems), problems


def test_decision_surfaces_body_keeps_heading_but_loses_matrix_fails():
    content = load_policy()
    body = _extract_section(content, "Decision surfaces")
    assert body, "fixture: decision surfaces section must exist"
    headless = content.replace(body.strip(), "See the canonical record locations.")
    problems = check_policy(headless)
    assert any("decision surfaces section must map" in p.lower() for p in problems), problems


def test_fallback_section_marks_live_path_unverified():
    body = _extract_section(load_policy(), "GitHub Discussions disabled")
    assert "unverified" in body.lower(), body


def test_all_required_fields_present():
    problems = check_policy(load_policy())
    assert not problems


if __name__ == "__main__":
    tests = [
        test_policy_file_exists_and_reads,
        test_policy_satisfies_contract,
        test_missing_selected_answer_is_not_approval_fails,
        test_missing_escalation_row_fails,
        test_missing_discussions_disabled_fails,
        test_missing_record_field_fails,
        test_fallback_section_body_keeps_heading_but_loses_content_fails,
        test_decision_surfaces_body_keeps_heading_but_loses_matrix_fails,
        test_fallback_section_marks_live_path_unverified,
        test_all_required_fields_present,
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
