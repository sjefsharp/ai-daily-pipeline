#!/usr/bin/env python3

import re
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
    "Issue-comment approval record",
    "highest matching risk level",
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

FALLBACK_MARKERS = ["issue comment", "PR review", "unverified"]

SURFACE_MARKERS = ["GitHub Discussion", "Issue comment", "PR review", "Direct owner clarification"]


def _escape_heading(heading):
    return re.sub(r"([\\^$.|?*+(){}])", r"\\\1", heading)


def _extract_section(content, heading):
    pattern = re.compile(
        rf"^#{{1,6}}\s+{_escape_heading(heading)}\s*$", re.MULTILINE | re.IGNORECASE
    )
    match = pattern.search(content)
    if not match:
        return ""
    start = match.end()
    rest = content[start:]
    next_heading = re.search(r"^#{1,6}\s+\S", rest, re.MULTILINE)
    end = next_heading.start() if next_heading else len(rest)
    return rest[:end]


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

    fallback_body = _extract_section(content, "GitHub Discussions disabled")
    if fallback_body:
        for marker in FALLBACK_MARKERS:
            if marker.lower() not in fallback_body.lower():
                problems.append(
                    f"GitHub Discussions disabled section must address: {marker}"
                )

    surfaces_body = _extract_section(content, "Decision surfaces")
    if surfaces_body:
        for marker in SURFACE_MARKERS:
            if marker.lower() not in surfaces_body.lower():
                problems.append(f"Decision surfaces section must map: {marker}")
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
