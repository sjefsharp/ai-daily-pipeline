#!/usr/bin/env python3
import argparse
import json
import subprocess
import sys


def evaluate(pr, rules, checks, reviews):
    reasons = []
    if not rules.get("allow_auto_merge"):
        reasons.append("repository auto-merge is disabled")
    if (pr.get("state") or "").lower() != "open":
        reasons.append(f"PR state is {pr.get('state')}")
    if pr.get("mergedAt"):
        reasons.append("PR is already merged")
    expected = rules.get("expected_head")
    head = pr.get("headRefOid")
    if not expected:
        reasons.append("no expected head configured")
    elif head != expected:
        reasons.append("PR head changed since evaluation")
    method = (rules.get("requested_method") or rules.get("method") or "").lower()
    allowed = {str(m).lower() for m in rules.get("allowed_methods", [])}
    if method not in allowed:
        reasons.append(f"merge method {method!r} is not allowed")
    mergeable = pr.get("mergeable")
    if mergeable not in {"MERGEABLE", True, "true"}:
        reasons.append("PR is not mergeable")
    base = pr.get("baseRefName")
    if rules.get("base") and base and base != rules["base"]:
        reasons.append(f"PR base {base!r} does not match {rules['base']!r}")
    required_checks = rules.get("required_checks") or []
    if not required_checks:
        reasons.append("no required checks configured")
    by_name = {c.get("name"): (c.get("state") or "").lower() for c in checks if c.get("name")}
    for name in required_checks:
        state = by_name.get(name)
        if state is None:
            reasons.append(f"required check missing: {name}")
        elif state != "success":
            reasons.append(f"required check not successful: {name} ({state or 'unknown'})")
    required_approvals = int(rules.get("required_approvals", 0) or 0)
    approvals = current_approvals(reviews)
    if required_approvals and approvals < required_approvals:
        reasons.append(f"only {approvals}/{required_approvals} required approvals")
    return (not reasons), reasons


def current_approvals(reviews):
    if isinstance(reviews, dict):
        reviews = reviews.get("reviews", [])
    latest = {}
    for review in reviews:
        author = review.get("author") or {}
        login = author.get("login") if isinstance(author, dict) else str(author or "")
        if not login:
            continue
        submitted = review.get("submittedAt") or ""
        previous = latest.get(login)
        if previous is None or submitted >= previous.get("submittedAt", ""):
            latest[login] = review
    return sum(1 for review in latest.values() if (review.get("state") or "").upper() == "APPROVED")


def child_closure_issues(closed_numbers, children_states):
    blocked = []
    for number in closed_numbers:
        children = children_states.get(number, [])
        open_children = [c.get("number") for c in children if (c.get("state") or "").lower() != "closed"]
        if open_children:
            blocked.append((number, open_children))
    return blocked


def fetch_pr(number, repo):
    args = ["gh", "pr", "view", str(number), "--repo", repo, "--json", "state,mergedAt,mergeable,headRefOid,headRefName,baseRefName,closingIssuesReferences"]
    result = subprocess.run(args, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or "gh pr view failed")
    return json.loads(result.stdout)


def fetch_repo(repo):
    args = ["gh", "api", f"repos/{repo}"]
    result = subprocess.run(args, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or "gh api repos failed")
    return json.loads(result.stdout)


def fetch_checks(number, repo):
    args = ["gh", "pr", "checks", str(number), "--repo", repo, "--json", "name,state"]
    result = subprocess.run(args, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or "gh pr checks failed")
    return json.loads(result.stdout)


def fetch_reviews(number, repo):
    args = ["gh", "pr", "view", str(number), "--repo", repo, "--json", "reviews"]
    result = subprocess.run(args, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or "gh pr view reviews failed")
    data = json.loads(result.stdout)
    return data.get("reviews", []) if isinstance(data, dict) else data


def fetch_children(repo, number):
    args = ["gh", "api", f"repos/{repo}/issues/{number}/sub_issues"]
    result = subprocess.run(args, capture_output=True, text=True)
    if result.returncode != 0:
        if "404" in result.stderr:
            return []
        raise RuntimeError(result.stderr.strip() or "gh api sub_issues failed")
    data = json.loads(result.stdout)
    return [{"number": c.get("number"), "state": c.get("state")} for c in data]


def fetch_issue(repo, number):
    args = ["gh", "api", f"repos/{repo}/issues/{number}"]
    result = subprocess.run(args, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or "gh api issue failed")
    return json.loads(result.stdout)


def build_rules(repo, base, allowed_methods, required_checks, required_approvals, expected_head, method=None):
    if allowed_methods is None:
        allowed_methods = []
        if repo.get("allow_squash_merge"):
            allowed_methods.append("squash")
        if repo.get("allow_merge_commit"):
            allowed_methods.append("merge")
        if repo.get("allow_rebase_merge"):
            allowed_methods.append("rebase")
    return {
        "allow_auto_merge": bool(repo.get("allow_auto_merge")),
        "allowed_methods": allowed_methods,
        "required_checks": required_checks,
        "required_approvals": required_approvals,
        "expected_head": expected_head,
        "base": base,
        "requested_method": method,
    }


def check_closing_issues(repo, pr):
    numbers = [i.get("number") for i in pr.get("closingIssuesReferences", []) if i.get("number")]
    if not numbers:
        return ["PR has no closing issues"]
    problems = []
    for number in numbers:
        try:
            fetch_issue(repo, number)
        except RuntimeError as exc:
            problems.append(f"could not inspect closing issue #{number}: {exc}")
        try:
            children = fetch_children(repo, number)
        except RuntimeError as exc:
            problems.append(f"could not inspect children of closing issue #{number}: {exc}")
            continue
        blocked = child_closure_issues([number], {number: children})
        for closed_number, open_children in blocked:
            problems.append(
                f"closing issue #{closed_number} has open children {open_children}; parent closure requires independent acceptance"
            )
    return problems


def request_auto_merge(number, method, repo, expected_head):
    flag = {"squash": "--squash", "merge": "--merge", "rebase": "--rebase"}[method]
    args = ["gh", "pr", "merge", str(number), "--auto", flag, "--repo", repo]
    if expected_head:
        args += ["--match-head-commit", expected_head]
    result = subprocess.run(args, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or "gh pr merge failed")


def verify_after_merge(number, expected_head, repo):
    pr = fetch_pr(number, repo)
    problems = []
    if not pr.get("mergedAt"):
        problems.append("PR is not merged")
    if expected_head and pr.get("headRefOid") != expected_head:
        problems.append("merged head differs from the evaluated head")
    numbers = [i.get("number") for i in pr.get("closingIssuesReferences", []) if i.get("number")]
    if not numbers:
        problems.append("no closing issues found in the merged PR")
    for number in numbers:
        try:
            issue = fetch_issue(repo, number)
        except RuntimeError as exc:
            problems.append(f"could not inspect closing issue #{number}: {exc}")
            continue
        if (issue.get("state") or "").lower() != "closed":
            problems.append(f"closing issue #{number} is {issue.get('state')}, not closed")
        try:
            children = fetch_children(repo, number)
        except RuntimeError as exc:
            problems.append(f"could not inspect children of closing issue #{number}: {exc}")
            continue
        blocked = child_closure_issues([number], {number: children})
        for closed_number, open_children in blocked:
            problems.append(
                f"closed issue #{closed_number} has open children {open_children}; parent closure requires independent acceptance"
            )
    return problems, pr


def validate_cli_args(repo, method, base, expected_head, required_approvals=0):
    parts = repo.split("/")
    if len(parts) != 2 or not all(parts) or repo.startswith("-") or any(not all(c.isalnum() or c in "._-" for c in p) for p in parts):
        raise SystemExit(f"error: --repo must be owner/repo, got: {repo!r}")
    if method not in {"squash", "merge", "rebase"}:
        raise SystemExit(f"error: --method must be one of squash, merge, rebase, got: {method!r}")
    if base.startswith("-") or any(c.isspace() for c in base) or not all(c.isalnum() or c in "./_-" for c in base):
        raise SystemExit(f"error: --base is not a valid branch name, got: {base!r}")
    if expected_head and not (7 <= len(expected_head) <= 40 and all(c in "0123456789abcdef" for c in expected_head)):
        raise SystemExit(f"error: --expected-head must be a hex commit SHA, got: {expected_head!r}")
    if required_approvals < 0:
        raise SystemExit("error: --required-approvals must be zero or greater")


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

    validate_cli_args(args.repo, args.method, args.base, args.expected_head, args.required_approvals)

    try:
        repo = fetch_repo(args.repo)
        pr = fetch_pr(args.number, args.repo)
        checks = fetch_checks(args.number, args.repo)
        reviews = fetch_reviews(args.number, args.repo)
    except RuntimeError as exc:
        print(f"error: could not read PR state: {exc}", file=sys.stderr)
        sys.exit(1)

    expected = args.expected_head or pr.get("headRefOid")
    if (args.request_auto or args.verify) and not expected:
        print("error: --expected-head is required with --request-auto or --verify", file=sys.stderr)
        sys.exit(2)

    required_checks = [c for c in args.required_checks.split(",") if c]
    if args.rules_json:
        rules = json.loads(args.rules_json)
        rules.setdefault("requested_method", args.method)
        rules.setdefault("base", args.base)
        rules.setdefault("expected_head", expected)
    else:
        rules = build_rules(repo, args.base, None, required_checks, args.required_approvals, expected, args.method)

    if args.verify:
        try:
            problems, merged = verify_after_merge(args.number, expected, args.repo)
        except RuntimeError as exc:
            print(f"error: post-merge verification could not run: {exc}", file=sys.stderr)
            sys.exit(1)
        for problem in problems:
            print(f"- {problem}")
        if problems:
            print("Post-merge verification found issues.")
            sys.exit(1)
        print("Post-merge verification passed: merged, closing issues closed, parents complete.")
        return

    eligible, reasons = evaluate(pr, rules, checks, reviews)
    if eligible:
        reasons = check_closing_issues(args.repo, pr)
        eligible = not reasons
    print(f"eligible={eligible} reasons={reasons}")
    if not eligible:
        sys.exit(2)
    if args.request_auto:
        fresh = fetch_pr(args.number, args.repo)
        if fresh.get("headRefOid") != expected:
            print("PR head changed before request; refusing to request auto-merge.", file=sys.stderr)
            sys.exit(2)
        try:
            request_auto_merge(args.number, args.method, args.repo, expected)
        except RuntimeError as exc:
            print(f"error: could not request auto-merge: {exc}", file=sys.stderr)
            sys.exit(1)
        print(f"auto-merge requested for PR #{args.number} via {args.method} at {expected}.")
    else:
        print("dry run: no merge requested.")


if __name__ == "__main__":
    main()