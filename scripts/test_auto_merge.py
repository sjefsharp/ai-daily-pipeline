#!/usr/bin/env python3

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import auto_merge

SHA = "a" * 40
OTHER = "b" * 40


def make_pr(**overrides):
    pr = {
        "state": "OPEN",
        "mergedAt": None,
        "mergeable": "MERGEABLE",
        "headRefOid": SHA,
        "headRefName": "chore/test",
        "baseRefName": "main",
        "closingIssuesReferences": [{"number": 121}],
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
        "requested_method": "squash",
    }
    rules.update(overrides)
    return rules


def good_checks():
    return [{"name": "ci", "state": "SUCCESS"}]


def good_reviews():
    return [{"author": {"login": "reviewer"}, "state": "APPROVED", "submittedAt": "2026-01-01T00:00:00Z"}]


def test_eligible_when_all_good():
    eligible, reasons = auto_merge.evaluate(make_pr(), make_rules(), good_checks(), good_reviews())
    assert eligible, f"Should be eligible, got reasons: {reasons}"


def test_uppercase_check_state_passes():
    eligible, reasons = auto_merge.evaluate(make_pr(), make_rules(), good_checks(), good_reviews())
    assert eligible, reasons


def test_disabled_auto_merge_ineligible():
    eligible, reasons = auto_merge.evaluate(make_pr(), make_rules(allow_auto_merge=False), good_checks(), good_reviews())
    assert not eligible
    assert any("disabled" in r for r in reasons)


def test_changed_head_ineligible():
    eligible, reasons = auto_merge.evaluate(make_pr(headRefOid=OTHER), make_rules(), good_checks(), good_reviews())
    assert not eligible
    assert any("changed" in r for r in reasons)


def test_no_expected_head_ineligible():
    eligible, reasons = auto_merge.evaluate(make_pr(), make_rules(expected_head=None), good_checks(), good_reviews())
    assert not eligible
    assert any("expected head" in r for r in reasons)


def test_failed_check_ineligible():
    checks = [{"name": "ci", "state": "FAILURE"}]
    eligible, reasons = auto_merge.evaluate(make_pr(), make_rules(), checks, good_reviews())
    assert not eligible
    assert any("not successful" in r for r in reasons)


def test_pending_check_ineligible():
    checks = [{"name": "ci", "state": "PENDING"}]
    eligible, reasons = auto_merge.evaluate(make_pr(), make_rules(), checks, good_reviews())
    assert not eligible
    assert any("not successful" in r for r in reasons)


def test_skipped_check_ineligible():
    checks = [{"name": "ci", "state": "SKIPPED"}]
    eligible, reasons = auto_merge.evaluate(make_pr(), make_rules(), checks, good_reviews())
    assert not eligible
    assert any("not successful" in r for r in reasons)


def test_neutral_check_ineligible():
    checks = [{"name": "ci", "state": "NEUTRAL"}]
    eligible, reasons = auto_merge.evaluate(make_pr(), make_rules(), checks, good_reviews())
    assert not eligible
    assert any("not successful" in r for r in reasons)


def test_missing_required_check_ineligible():
    eligible, reasons = auto_merge.evaluate(make_pr(), make_rules(required_checks=["ci", "security"]), good_checks(), good_reviews())
    assert not eligible
    assert any("missing" in r for r in reasons)


def test_no_required_checks_ineligible():
    eligible, reasons = auto_merge.evaluate(make_pr(), make_rules(required_checks=[]), good_checks(), good_reviews())
    assert not eligible
    assert any("no required checks" in r for r in reasons)


def test_insufficient_approvals_ineligible():
    eligible, reasons = auto_merge.evaluate(make_pr(), make_rules(), good_checks(), [])
    assert not eligible
    assert any("approvals" in r for r in reasons)


def test_approvals_from_distinct_reviewers_pass():
    reviews = [
        {"author": {"login": "a"}, "state": "APPROVED", "submittedAt": "2026-01-01T00:00:00Z"},
        {"author": {"login": "b"}, "state": "APPROVED", "submittedAt": "2026-01-01T00:00:00Z"},
    ]
    eligible, reasons = auto_merge.evaluate(make_pr(), make_rules(required_approvals=2), good_checks(), reviews)
    assert eligible, reasons


def test_latest_review_decides_each_reviewer():
    reviews = [
        {"author": {"login": "a"}, "state": "APPROVED", "submittedAt": "2026-01-01T00:00:00Z"},
        {"author": {"login": "b"}, "state": "APPROVED", "submittedAt": "2026-01-01T00:00:00Z"},
        {"author": {"login": "a"}, "state": "CHANGES_REQUESTED", "submittedAt": "2026-01-02T00:00:00Z"},
    ]
    eligible, reasons = auto_merge.evaluate(make_pr(), make_rules(required_approvals=2), good_checks(), reviews)
    assert not eligible
    assert any("approvals" in r for r in reasons)


def test_reviews_object_unwrap():
    eligible, reasons = auto_merge.evaluate(make_pr(), make_rules(), good_checks(), {"reviews": good_reviews()})
    assert eligible, reasons


def test_merge_method_not_allowed_ineligible():
    eligible, reasons = auto_merge.evaluate(make_pr(), make_rules(requested_method="rebase"), good_checks(), good_reviews())
    assert not eligible
    assert any("not allowed" in r for r in reasons)


def test_already_merged_ineligible():
    eligible, reasons = auto_merge.evaluate(make_pr(mergedAt="2026-01-01T00:00:00Z"), make_rules(), good_checks(), good_reviews())
    assert not eligible
    assert any("already merged" in r for r in reasons)


def test_closed_state_ineligible():
    eligible, reasons = auto_merge.evaluate(make_pr(state="CLOSED"), make_rules(), good_checks(), good_reviews())
    assert not eligible


def test_not_mergeable_ineligible():
    eligible, reasons = auto_merge.evaluate(make_pr(mergeable="CONFLICTING"), make_rules(), good_checks(), good_reviews())
    assert not eligible
    assert any("not mergeable" in r for r in reasons)


def test_base_mismatch_ineligible():
    eligible, reasons = auto_merge.evaluate(make_pr(baseRefName="feature/x"), make_rules(), good_checks(), good_reviews())
    assert not eligible
    assert any("base" in r for r in reasons)


def test_child_gate_parent_with_open_child_blocked():
    blocked = auto_merge.child_closure_issues([10], {10: [{"number": 11, "state": "OPEN"}]})
    assert blocked == [(10, [11])]


def test_child_gate_all_children_closed_ok():
    blocked = auto_merge.child_closure_issues([10], {10: [{"number": 11, "state": "closed"}]})
    assert blocked == []


def test_child_gate_no_children_ok():
    blocked = auto_merge.child_closure_issues([10], {10: []})
    assert blocked == []


def test_check_closing_issues_open_children_blocked():
    pr = make_pr()
    old_pr, old_issue, old_children = auto_merge.fetch_pr, auto_merge.fetch_issue, auto_merge.fetch_children
    auto_merge.fetch_pr = lambda number, repo: pr
    auto_merge.fetch_issue = lambda repo, number: {"number": number, "state": "open"}
    auto_merge.fetch_children = lambda repo, number: [{"number": 122, "state": "OPEN"}]
    try:
        problems = auto_merge.check_closing_issues("owner/repo", pr)
    finally:
        auto_merge.fetch_pr, auto_merge.fetch_issue, auto_merge.fetch_children = old_pr, old_issue, old_children
    assert any("open children" in p for p in problems), problems


def test_check_closing_issues_issue_lookup_fails():
    pr = make_pr()
    old_pr, old_issue, old_children = auto_merge.fetch_pr, auto_merge.fetch_issue, auto_merge.fetch_children

    def boom(repo, number):
        raise RuntimeError("403 forbidden")

    auto_merge.fetch_pr = lambda number, repo: pr
    auto_merge.fetch_issue = boom
    auto_merge.fetch_children = lambda repo, number: []
    try:
        problems = auto_merge.check_closing_issues("owner/repo", pr)
    finally:
        auto_merge.fetch_pr, auto_merge.fetch_issue, auto_merge.fetch_children = old_pr, old_issue, old_children
    assert any("could not inspect closing issue" in p for p in problems), problems


def test_verify_not_merged():
    pr = make_pr(mergedAt=None)
    old_pr, old_issue, old_children = auto_merge.fetch_pr, auto_merge.fetch_issue, auto_merge.fetch_children
    auto_merge.fetch_pr = lambda number, repo: pr
    auto_merge.fetch_issue = lambda repo, number: {"number": number, "state": "closed"}
    auto_merge.fetch_children = lambda repo, number: []
    try:
        problems, _ = auto_merge.verify_after_merge(121, SHA, "owner/repo")
    finally:
        auto_merge.fetch_pr, auto_merge.fetch_issue, auto_merge.fetch_children = old_pr, old_issue, old_children
    assert any("not merged" in p for p in problems), problems


def test_verify_head_mismatch():
    pr = make_pr(mergedAt="2026-01-01T00:00:00Z", headRefOid=OTHER)
    old_pr, old_issue, old_children = auto_merge.fetch_pr, auto_merge.fetch_issue, auto_merge.fetch_children
    auto_merge.fetch_pr = lambda number, repo: pr
    auto_merge.fetch_issue = lambda repo, number: {"number": number, "state": "closed"}
    auto_merge.fetch_children = lambda repo, number: []
    try:
        problems, _ = auto_merge.verify_after_merge(121, SHA, "owner/repo")
    finally:
        auto_merge.fetch_pr, auto_merge.fetch_issue, auto_merge.fetch_children = old_pr, old_issue, old_children
    assert any("head differs" in p for p in problems), problems


def test_verify_open_closing_issue():
    pr = make_pr(mergedAt="2026-01-01T00:00:00Z")
    old_pr, old_issue, old_children = auto_merge.fetch_pr, auto_merge.fetch_issue, auto_merge.fetch_children
    auto_merge.fetch_pr = lambda number, repo: pr
    auto_merge.fetch_issue = lambda repo, number: {"number": number, "state": "open"}
    auto_merge.fetch_children = lambda repo, number: []
    try:
        problems, _ = auto_merge.verify_after_merge(121, SHA, "owner/repo")
    finally:
        auto_merge.fetch_pr, auto_merge.fetch_issue, auto_merge.fetch_children = old_pr, old_issue, old_children
    assert any("not closed" in p for p in problems), problems


def test_verify_open_children():
    pr = make_pr(mergedAt="2026-01-01T00:00:00Z")
    old_pr, old_issue, old_children = auto_merge.fetch_pr, auto_merge.fetch_issue, auto_merge.fetch_children
    auto_merge.fetch_pr = lambda number, repo: pr
    auto_merge.fetch_issue = lambda repo, number: {"number": number, "state": "closed"}
    auto_merge.fetch_children = lambda repo, number: [{"number": 122, "state": "OPEN"}]
    try:
        problems, _ = auto_merge.verify_after_merge(121, SHA, "owner/repo")
    finally:
        auto_merge.fetch_pr, auto_merge.fetch_issue, auto_merge.fetch_children = old_pr, old_issue, old_children
    assert any("open children" in p for p in problems), problems


def test_verify_child_lookup_fails():
    pr = make_pr(mergedAt="2026-01-01T00:00:00Z")
    old_pr, old_issue, old_children = auto_merge.fetch_pr, auto_merge.fetch_issue, auto_merge.fetch_children

    def boom(repo, number):
        raise RuntimeError("403 forbidden")

    auto_merge.fetch_pr = lambda number, repo: pr
    auto_merge.fetch_issue = lambda repo, number: {"number": number, "state": "closed"}
    auto_merge.fetch_children = boom
    try:
        problems, _ = auto_merge.verify_after_merge(121, SHA, "owner/repo")
    finally:
        auto_merge.fetch_pr, auto_merge.fetch_issue, auto_merge.fetch_children = old_pr, old_issue, old_children
    assert any("could not inspect children" in p for p in problems), problems


def test_verify_no_closing_issues():
    pr = make_pr(mergedAt="2026-01-01T00:00:00Z", closingIssuesReferences=[])
    old_pr, old_issue, old_children = auto_merge.fetch_pr, auto_merge.fetch_issue, auto_merge.fetch_children
    auto_merge.fetch_pr = lambda number, repo: pr
    auto_merge.fetch_issue = lambda repo, number: {"number": number, "state": "closed"}
    auto_merge.fetch_children = lambda repo, number: []
    try:
        problems, _ = auto_merge.verify_after_merge(121, SHA, "owner/repo")
    finally:
        auto_merge.fetch_pr, auto_merge.fetch_issue, auto_merge.fetch_children = old_pr, old_issue, old_children
    assert any("no closing issues" in p for p in problems), problems


def test_valid_cli_inputs_accepted():
    assert _exit_code(lambda: auto_merge.validate_cli_args("owner/repo", "squash", "main", SHA)) is None
    assert _exit_code(lambda: auto_merge.validate_cli_args("owner/repo", "squash", "main", SHA, 0)) is None


def test_invalid_repo_rejected():
    for repo in ("owner/repo/extra", "owner/", "/repo", "-owner/repo", "owner/re po", "owner/repo;rm"):
        assert _exit_code(lambda repo=repo: auto_merge.validate_cli_args(repo, "squash", "main", None)) != 0, repo


def test_invalid_method_rejected():
    assert _exit_code(lambda: auto_merge.validate_cli_args("owner/repo", "merge-by-force", "main", None)) != 0


def test_invalid_base_rejected():
    for base in ("-main", "ma in", "main;rm", "main\x00"):
        assert _exit_code(lambda base=base: auto_merge.validate_cli_args("owner/repo", "squash", base, None)) != 0, repr(base)


def test_invalid_expected_head_rejected():
    for head in ("abc", "g" * 40, "a" * 41, "ABCDEF1234567"):
        assert _exit_code(lambda head=head: auto_merge.validate_cli_args("owner/repo", "squash", "main", head)) != 0, head


def test_negative_approvals_rejected():
    assert _exit_code(lambda: auto_merge.validate_cli_args("owner/repo", "squash", "main", None, -1)) != 0


def _exit_code(fn):
    try:
        fn()
    except SystemExit as exc:
        return exc.code
    return None


if __name__ == "__main__":
    tests = [
        test_eligible_when_all_good,
        test_uppercase_check_state_passes,
        test_disabled_auto_merge_ineligible,
        test_changed_head_ineligible,
        test_no_expected_head_ineligible,
        test_failed_check_ineligible,
        test_pending_check_ineligible,
        test_skipped_check_ineligible,
        test_neutral_check_ineligible,
        test_missing_required_check_ineligible,
        test_no_required_checks_ineligible,
        test_insufficient_approvals_ineligible,
        test_approvals_from_distinct_reviewers_pass,
        test_latest_review_decides_each_reviewer,
        test_reviews_object_unwrap,
        test_merge_method_not_allowed_ineligible,
        test_already_merged_ineligible,
        test_closed_state_ineligible,
        test_not_mergeable_ineligible,
        test_base_mismatch_ineligible,
        test_child_gate_parent_with_open_child_blocked,
        test_child_gate_all_children_closed_ok,
        test_child_gate_no_children_ok,
        test_check_closing_issues_open_children_blocked,
        test_check_closing_issues_issue_lookup_fails,
        test_verify_not_merged,
        test_verify_head_mismatch,
        test_verify_open_closing_issue,
        test_verify_open_children,
        test_verify_child_lookup_fails,
        test_verify_no_closing_issues,
        test_valid_cli_inputs_accepted,
        test_invalid_repo_rejected,
        test_invalid_method_rejected,
        test_invalid_base_rejected,
        test_invalid_expected_head_rejected,
        test_negative_approvals_rejected,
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