#!/usr/bin/env python3
import json
import sys
from pathlib import Path


def validate(snapshot):
    root = Path(__file__).resolve().parent.parent / "tests" / "fixtures"
    target = Path(snapshot)
    if not target.is_absolute():
        target = Path.cwd() / target
    target = target.resolve()
    if root not in target.parents:
        return [f"unsafe snapshot path: {snapshot}"]
    try:
        issues = json.loads(target.read_text())
    except (OSError, json.JSONDecodeError) as error:
        return [f"invalid snapshot: {snapshot}: {error}"]
    if not isinstance(issues, list):
        return [f"invalid snapshot: {snapshot}: expected a list of issues"]
    by_number = {}
    for issue in issues:
        if not isinstance(issue, dict) or "number" not in issue:
            return [f"invalid snapshot: {snapshot}: issue missing number"]
        number = issue["number"]
        if number in by_number:
            return [f"invalid snapshot: {snapshot}: duplicate issue number {number}"]
        by_number[number] = issue
    errors = []
    for number, issue in by_number.items():
        if "blockedBy" not in issue:
            errors.append(f"issue {number}: missing blockedBy")
            continue
        if not isinstance(issue["blockedBy"], list):
            errors.append(f"issue {number}: blockedBy must be a list")
            continue
        for dep in issue["blockedBy"]:
            if dep not in by_number:
                errors.append(f"issue {number}: missing dependency {dep}")
    WHITE, GRAY, BLACK = 0, 1, 2
    color = {number: WHITE for number in by_number}

    def visit(node, path):
        color[node] = GRAY
        path.append(node)
        for dep in by_number[node]["blockedBy"]:
            if dep not in by_number:
                continue
            if color[dep] == GRAY:
                cycle = path + [dep]
                errors.append("cycle: " + " -> ".join(str(n) for n in cycle))
            elif color[dep] == WHITE:
                visit(dep, path)
        path.pop()
        color[node] = BLACK

    for number, issue in by_number.items():
        if "blockedBy" not in issue:
            continue
        if color[number] == WHITE:
            visit(number, [])
    return errors


def main():
    if len(sys.argv) != 2:
        print("usage: validate_issue_graph.py <snapshot.json>", file=sys.stderr)
        return 2
    errors = validate(sys.argv[1])
    if errors:
        for error in errors:
            print(error)
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
