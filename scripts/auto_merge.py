#!/usr/bin/env python3
import argparse
import json
import subprocess
import sys

NON_SUCCESS = {"failure", "cancelled", "timed_out", "action_required", "stale"}
PENDING = {"pending", "queued", "in_progress", "waiting", "required"}


def run_gh(args):
    result = subprocess.run(["gh", *args], capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or f"gh {' '.join(args)} failed")
    return result.stdout


def gh_json(args):
    return json.loads(run_gh(args))


def evaluate(pr, rules, checks, reviews):
    reasons = []
    if not rules.get("allow_auto_merge"):
        reasons.append("repository auto-merge is disabled")
    if pr.get("state") != "open":
        reasons.append(f"PR state is {pr.get('state')}")
    if pr.get("merged"):
        reasons.append("PR is already merged")
    expected = rules.get("expected_head")
    if expected and pr.get("head", {}).get("sha") != expected:
        reasons.append("PR head changed since evaluation")
    method = (pr.get("mergeMethod") or "").lower()
    allowed = {m.lower() for m in rules.get("allowed_methods", [])}
    if method not in allowed:
        reasons.append(f"merge method {method!r} is not allowed")
    if pr.get("mergeable") is False:
        reasons.append("PR is not mergeable")
    by_name = {c.get("name"): c.get("conclusion") for c in checks}
    for name in rules.get("required_checks", []):
        conclusion = by_name.get(name)
        if conclusion is None:
            reasons.append(f"required check missing: {name}")
        elif conclusion in NON_SUCCESS:
            reasons.append(f"required check failed: {name}")
        elif conclusion in PENDING:
            reasons.append(f"required check pending: {name}")
    required_approvals = int(rules.get("required_approvals", 0))
    approvals = sum(1 for r in reviews if r.get("state") == "APPROVED")
    if required_approvals and approvals < required_approvals:
        reasons.append(f"only {approvals}/{required_approvals} required approvals")
    return (not reasons), reasons


def child_closure_issues(closed_numbers, children_states):
    blocked = []
    for number in closed_numbers:
        children = children_states.get(number, [])
        open_children = [c for c in children if c.get("state") != "closed"]
        if open_children:
            blocked.append((number, [c.get("number") for c in open_children]))
    return blocked


def fetch_pr(number):
    return gh_json(["pr", "view", str(number), "--json", "state,merged,mergeable,mergeMethod,head,closingIssuesReferences"])


def fetch_repo(repo):
    return gh_json(["api", f"repos/{repo}"])


def fetch_checks(number):
    return gh_json(["pr", "checks", str(number), "--json", "name,conclusion"])


def fetch_reviews(number):
    return gh_json(["pr", "view", str(number), "--json", "reviews"])


def fetch_children(repo, number):
    try:
        data = gh_json(["api", f"repos/{repo}/issues/{number}/sub_issues"])
        return [{"number": c.get("number"), "state": c.get("state")} for c in data]
    except RuntimeError:
        return []


def build_rules(repo, base, allowed_methods, required_checks, required_approvals, expected_head):
    return {
        "allow_auto_merge": bool(repo.get("allow_auto_merge")),
        "allowed_methods": allowed_methods,
        "required_checks": required_checks,
        "required_approvals": required_approvals,
        "expected_head": expected_head,
        "base": base,
    }


def request_auto_merge(number, method):
    run_gh(["pr", "merge", str(number), "--auto", "--method", method])
    return True


def verify_after_merge(number, expected_head, repo):
    pr = fetch_pr(number)
    problems = []
    if not pr.get("merged"):
        problems.append("PR is not merged")
    if expected_head and pr.get("head", {}).get("sha") != expected_head:
        problems.append("merged head differs from the evaluated head")
    closed_numbers = [i.get("number") for i in pr.get("closingIssuesReferences", []) if i.get("number")]
    if not closed_numbers:
        problems.append("no closing issues found in the merged PR")
    children_states = {}
    for number in closed_numbers:
        children_states[number] = fetch_children(repo, number)
    blocked = child_closure_issues(closed_numbers, children_states)
    for number, open_children in blocked:
        problems.append(
            f"closed issue #{number} has open children {open_children}; parent closure requires independent acceptance"
        )
    return problems, pr


def gather_rules(repo, base, required_checks, required_approvals, expected_head, allowed_methods=None):
    methods = allowed_methods
    if methods is None:
        methods = repo.get("allowed_merge_methods") or ["squash"]
    return build_rules(repo, base, methods, required_checks, required_approvals, expected_head)


def validate_cli_args(repo, method, base, expected_head):
    parts = repo.split("/")
    if len(parts) != 2 or not all(parts) or repo.startswith("-") or any(not all(c.isalnum() or c in "._-" for c in p) for p in parts):
        raise SystemExit(f"error: --repo must be owner/repo, got: {repo!r}")
    if method not in {"squash", "merge", "rebase"}:
        raise SystemExit(f"error: --method must be one of squash, merge, rebase, got: {method!r}")
    if base.startswith("-") or any(c.isspace() for c in base) or not all(c.isalnum() or c in "._/-" for c in base):
        raise SystemExit(f"error: --base is not a valid branch name, got: {base!r}")
    if expected_head and not (7 <= len(expected_head) <= 40 and all(c in "0123456789abcdef" for c in expected_head)):
        raise SystemExit(f"error: --expected-head must be a hex commit SHA, got: {expected_head!r}")


def main():
    parser = argparse.ArgumentParser(description="Safe auto-merge eligibility, request, and post-merge verification.")
    parser.add_argument("--number", type=int, required=True)
    parser.add_argument("--repo", required=True)
    parser.add_argument("--base", required=True)
    parser.add_argument("--expected-head")
    parser.add_argument("--method", default="squash")
    parser.add_argument("--required-checks", default="")
    parser.add_argument("--required-approvals", type=int, default=0)
    parser.add_argument("--rules-json")
    parser.add_argument("--request-auto", action="store_true")
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()

    validate_cli_args(args.repo, args.method, args.base, args.expected_head)

    repo = fetch_repo(args.repo)
    pr = fetch_pr(args.number)
    checks = fetch_checks(args.number)
    reviews = fetch_reviews(args.number)
    allowed_methods = None
    required_checks = [c for c in args.required_checks.split(",") if c]
    if args.rules_json:
        rules = json.loads(args.rules_json)
    else:
        rules = gather_rules(repo, args.base, required_checks, args.required_approvals, args.expected_head, allowed_methods)
        rules["expected_head"] = args.expected_head or pr.get("head", {}).get("sha")

    eligible, reasons = evaluate(pr, rules, checks, reviews)
    if args.verify:
        problems, merged = verify_after_merge(args.number, args.expected_head or pr.get("head", {}).get("sha"), args.repo)
        for problem in problems:
            print(f"- {problem}")
        if problems:
            print("Post-merge verification found issues.")
            sys.exit(1)
        print("Post-merge verification passed: merged, closing issues closed, parents complete.")
        return
    print(f"eligible={eligible} reasons={reasons}")
    if not eligible:
        sys.exit(2)
    if args.request_auto:
        request_auto_merge(args.number, args.method)
        print(f"auto-merge requested for PR #{args.number} via {args.method}.")
    else:
        print("dry run: no merge requested.")


if __name__ == "__main__":
    main()
