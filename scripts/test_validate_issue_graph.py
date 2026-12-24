#!/usr/bin/env python3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from validate_issue_graph import validate

FIXTURES = Path(__file__).resolve().parent.parent / "tests" / "fixtures" / "issue_graph"


def test_valid_chain_accepted():
    errors = validate(FIXTURES / "valid.json")
    assert errors == []


def test_missing_dependency_rejected():
    errors = validate(FIXTURES / "missing.json")
    assert any("missing dependency" in e for e in errors)


def test_cycle_rejected():
    errors = validate(FIXTURES / "cycle.json")
    assert any("cycle" in e for e in errors)


def test_missing_blockedby_rejected():
    snapshot = FIXTURES / "missing_blockedby.json"
    errors = validate(snapshot)
    assert any("missing blockedBy" in e for e in errors)


def test_unsafe_path_rejected():
    errors = validate("/etc/passwd")
    assert any("unsafe snapshot path" in e for e in errors)


def test_duplicate_number_rejected():
    snapshot = FIXTURES / "duplicate.json"
    errors = validate(snapshot)
    assert any("duplicate issue number" in e for e in errors)


def test_malformed_json_rejected():
    snapshot = FIXTURES / "malformed.txt"
    errors = validate(snapshot)
    assert any("invalid snapshot" in e for e in errors)


def test_blockedby_not_list_rejected():
    snapshot = FIXTURES / "blockedby_not_list.json"
    errors = validate(snapshot)
    assert any("blockedBy must be a list" in e for e in errors)


def test_toplevel_not_list_rejected():
    snapshot = FIXTURES / "toplevel_not_list.json"
    errors = validate(snapshot)
    assert any("expected a list of issues" in e for e in errors)


def test_non_issue_element_rejected():
    snapshot = FIXTURES / "non_issue_element.json"
    errors = validate(snapshot)
    assert any("issue missing number" in e for e in errors)


def test_missing_file_rejected():
    snapshot = FIXTURES / "does_not_exist.json"
    errors = validate(snapshot)
    assert any("invalid snapshot" in e for e in errors)


def main():
    failures = 0
    for name, func in sorted(globals().items()):
        if name.startswith("test_") and callable(func):
            try:
                func()
                print(f"PASS {name}")
            except AssertionError as error:
                failures += 1
                print(f"FAIL {name}: {error}")
    if failures:
        print(f"{failures} test(s) failed", file=sys.stderr)
        sys.exit(1)
    print("all tests passed")


if __name__ == "__main__":
    main()
