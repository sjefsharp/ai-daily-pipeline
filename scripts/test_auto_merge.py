#!/usr/bin/env python3

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from auto_merge import evaluate, child_closure_issues

SHA = "a" * 40


def make_pr(**overrides):
    pr = {
        "state": "open",
        "merged": False,
        "mergeable": True,
        "mergeMethod": "squash",
        "head": {"sha": SHA},
    }
    pr.update(overrides)
    return pr


def make_rules(**overrides):
    rules = {
        "allow_auto_merge": True,
        "allowed_methods": ["squash"],
        "required_checks": ["ci"],
        "required_approvals": 1,
        "expected_head": SHA,
        "base": "main",
    }
    rules.update(overrides)
    return rules


def good_checks():
    return [{"name": "ci", "conclusion": "success"}]


def good_reviews():
    return [{"state": "APPROVED"}]


def test_eligible_when_all_good():
    eligible, reasons = evaluate(make_pr(), make_rules(), good_checks(), good_reviews())
    assert eligible, f"Should be eligible, got reasons: {reasons}"


def test_disabled_auto_merge_ineligible():
    eligible, reasons = evaluate(make_pr(), make_rules(allow_auto_merge=False), good_checks(), good_reviews())
    assert not eligible
    assert any("disabled" in r for r in reasons)


def test_changed_head_ineligible():
    eligible, reasons = evaluate(make_pr(head={"sha": "b" * 40}), make_rules(), good_checks(), good_reviews())
    assert not eligible
    assert any("changed" in r for r in reasons)


def test_failed_check_ineligible():
    checks = [{"name": "ci", "conclusion": "failure"}]
    eligible, reasons = evaluate(make_pr(), make_rules(), checks, good_reviews())
    assert not eligible
    assert any("failed" in r for r in reasons)


def test_pending_check_ineligible():
    checks = [{"name": "ci", "conclusion": "pending"}]
    eligible, reasons = evaluate(make_pr(), make_rules(), checks, good_reviews())
    assert not eligible
    assert any("pending" in r for r in reasons)


def test_missing_required_check_ineligible():
    eligible, reasons = evaluate(make_pr(), make_rules(required_checks=["ci", "security"]), good_checks(), good_reviews())
    assert not eligible
    assert any("missing" in r for r in reasons)


def test_insufficient_approvals_ineligible():
    eligible, reasons = evaluate(make_pr(), make_rules(), good_checks(), [])
    assert not eligible
    assert any("approvals" in r for r in reasons)


def test_merge_method_not_allowed_ineligible():
    eligible, reasons = evaluate(make_pr(mergeMethod="rebase"), make_rules(), good_checks(), good_reviews())
    assert not eligible
    assert any("not allowed" in r for r in reasons)


def test_already_merged_ineligible():
    eligible, reasons = evaluate(make_pr(merged=True), make_rules(), good_checks(), good_reviews())
    assert not eligible
    assert any("already merged" in r for r in reasons)


def test_child_gate_parent_with_open_child_blocked():
    blocked = child_closure_issues([10], {10: [{"number": 11, "state": "open"}]})
    assert blocked == [(10, [11])]


def test_child_gate_all_children_closed_ok():
    blocked = child_closure_issues([10], {10: [{"number": 11, "state": "closed"}]})
    assert blocked == []


def test_child_gate_no_children_ok():
    blocked = child_closure_issues([10], {10: []})
    assert blocked == []


if __name__ == "__main__":
    tests = [
        test_eligible_when_all_good,
        test_disabled_auto_merge_ineligible,
        test_changed_head_ineligible,
        test_failed_check_ineligible,
        test_pending_check_ineligible,
        test_missing_required_check_ineligible,
        test_insufficient_approvals_ineligible,
        test_merge_method_not_allowed_ineligible,
        test_already_merged_ineligible,
        test_child_gate_parent_with_open_child_blocked,
        test_child_gate_all_children_closed_ok,
        test_child_gate_no_children_ok,
    ]
    passed = 0
    for test in tests:
        try:
            test()
            print(f"PASS: {test.__name__}")
            passed += 1
        except AssertionError as e:
            print(f"FAIL: {test.__name__}: {e}")
    print(f"\n{passed}/{len(tests)} passed")
    sys.exit(0 if passed == len(tests) else 1)
