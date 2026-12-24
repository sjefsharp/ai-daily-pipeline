#!/usr/bin/env python3

import sys
from pathlib import Path

CONTRACT_PATH = Path(__file__).resolve().parent.parent / "docs" / "architecture" / "decision-record-contract.md"

REQUIRED_SECTIONS = [
    "Decision record format",
    "Statuses",
    "Authority",
    "Superseding a decision",
    "Not every decision needs an ADR",
    "Positive example",
    "Negative example",
    "Where records live",
    "Validation",
]

REQUIRED_FIELDS = [
    "`decision_id`",
    "`date`",
    "`status`",
    "`owner`",
    "`approver`",
    "`scope`",
    "`drivers`",
    "`rationale`",
    "`constraints`",
    "`alternatives`",
    "`consequences`",
    "`residual risks`",
    "`reversibility`",
    "`affected records`",
    "`affected issues`",
    "`reassessment`",
    "`technology_scope`",
    "`approval`",
]

STATUSES = ["proposed", "accepted", "rejected", "superseded"]

RECORD_MARKERS = [
    ("decision identifier", ["decision_id", "adr-", "owner decision record"]),
    ("date", ["date"]),
    ("status", ["status"]),
    ("owner or approver", ["owner", "approver", "decision-makers"]),
    ("rationale", ["rationale"]),
    ("alternatives", ["alternatives"]),
    ("consequences", ["consequences"]),
]


def _is_safe_path(path):
    try:
        resolved = Path(path).resolve()
    except (OSError, ValueError):
        return False
    repo_root = Path(__file__).resolve().parent.parent
    try:
        resolved.relative_to(repo_root)
        return True
    except ValueError:
        return False


def check_contract(content):
    problems = []
    for section in REQUIRED_SECTIONS:
        if section.lower() not in content.lower():
            problems.append(f"missing required section: {section}")
    for field in REQUIRED_FIELDS:
        if field.lower() not in content.lower():
            problems.append(f"missing decision record field: {field}")
    for status in STATUSES:
        if status.lower() not in content.lower():
            problems.append(f"missing status: {status}")
    if "issue-comment approval record" not in content.lower():
        problems.append("must require the issue-comment approval record (AGENTS.md L70-L70)")
    return problems


def check_record(content):
    problems = []
    lower = content.lower()
    for label, markers in RECORD_MARKERS:
        if not any(marker.lower() in lower for marker in markers):
            problems.append(f"missing decision record marker: {label}")
    return problems


def validate_path(path):
    if not _is_safe_path(path):
        print(f"FAIL: record file path escapes the repository: {path}")
        return 1
    p = Path(path)
    if not p.exists():
        print(f"FAIL: record file not found: {p}")
        return 1
    content = p.read_text(encoding="utf-8")
    problems = check_record(content)
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}")
        return 1
    print(f"PASS: decision record satisfies the record markers: {p}")
    return 0


def main():
    if len(sys.argv) == 2:
        return validate_path(sys.argv[1])
    if not CONTRACT_PATH.exists():
        print(f"FAIL: contract file not found: {CONTRACT_PATH}")
        return 1
    content = CONTRACT_PATH.read_text(encoding="utf-8")
    problems = check_contract(content)
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}")
        return 1
    print("PASS: decision record contract satisfies the contract")
    return 0


if __name__ == "__main__":
    sys.exit(main())
