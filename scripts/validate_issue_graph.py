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
    issues = json.loads(target.read_text())
    by_number = {issue["number"]: issue for issue in issues}
    errors = []
    for issue in issues:
        number = issue["number"]
        for dep in issue.get("blockedBy", []):
            if dep not in by_number:
                errors.append(f"issue {number}: missing dependency {dep}")
    WHITE, GRAY, BLACK = 0, 1, 2
    color = {issue["number"]: WHITE for issue in issues}

    def visit(node, path):
        color[node] = GRAY
        path.append(node)
        for dep in by_number[node].get("blockedBy", []):
            if dep not in by_number:
                continue
            if color[dep] == GRAY:
                cycle = path + [dep]
                errors.append("cycle: " + " -> ".join(str(n) for n in cycle))
            elif color[dep] == WHITE:
                visit(dep, path)
        path.pop()
        color[node] = BLACK

    for issue in issues:
        if color[issue["number"]] == WHITE:
            visit(issue["number"], [])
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
