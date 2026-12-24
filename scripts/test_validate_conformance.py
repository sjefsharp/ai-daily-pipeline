#!/usr/bin/env python3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from validate_conformance import load_snapshot, validate

FIXTURES = Path(__file__).resolve().parent.parent / "tests" / "fixtures" / "conformance"


def _load(name):
    record = load_snapshot(FIXTURES / name)
    assert record is not None, f"could not load {name}"
    return record


def test_good_accepted():
    assert validate(_load("good.json")) == []


def test_missing_decision_rejected():
    errors = validate(_load("missing_decision.json"))
    assert any("missing required decision" in e for e in errors)


def test_stale_evidence_rejected():
    errors = validate(_load("stale.json"))
    assert any("stale evidence" in e for e in errors)


def test_unapproved_change_rejected():
    errors = validate(_load("unapproved_change.json"))
    assert any("unapproved change" in e for e in errors)


def test_incomplete_contract_rejected():
    errors = validate(_load("incomplete_contract.json"))
    assert any("incomplete phase contract" in e for e in errors)


def test_unsafe_path_rejected():
    assert load_snapshot("/etc/passwd") is None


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
