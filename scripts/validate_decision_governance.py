#!/usr/bin/env python3

import sys
from pathlib import Path

POLICY_REQUIRED_MARKERS = [
    "Selected answer is not approval",
    "Authority",
    "Risk-based escalation",
    "GitHub Discussions disabled",
    "Decision record contract",
    "Promotion and closure",
    "Testing and verification",
]

ESCALATION_ROWS = ["| Low |", "| Medium |", "| High |"]

RECORD_FIELDS = [
    "`decision_id`",
    "`date`",
    "`status`",
    "`owner`",
    "`approver`",
    "`scope`",
    "`drivers`",
    "`alternatives`",
    "`rationale`",
    "`residual risks`",
    "`reversibility`",
]


def check_policy(content):
    problems = []
    for marker in POLICY_REQUIRED_MARKERS:
        if marker.lower() not in content.lower():
            problems.append(f"missing required section: {marker}")
    for row in ESCALATION_ROWS:
        if row.lower() not in content.lower():
            problems.append(f"missing escalation row: {row}")
    for field in RECORD_FIELDS:
        if field.lower() not in content.lower():
            problems.append(f"missing decision record field: {field}")
    if "selected answer is not approval" not in content.lower():
        problems.append("must state selected answer is not approval")
    if "discussions disabled" not in content.lower():
        problems.append("must document disabled Discussions fallback")
    return problems


def main():
    policy_path = Path(__file__).resolve().parent.parent / "docs" / "architecture" / "decision-governance-policy.md"
    if not policy_path.exists():
        print(f"FAIL: policy file not found: {policy_path}")
        return 1
    content = policy_path.read_text(encoding="utf-8")
    problems = check_policy(content)
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}")
        return 1
    print("PASS: decision governance policy satisfies the contract")
    return 0


if __name__ == "__main__":
    sys.exit(main())
