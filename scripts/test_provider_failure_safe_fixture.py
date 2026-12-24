import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from provider_gate import (
    NOT_ASSESSABLE,
    UNVERIFIED,
    has_fabricated_edition,
    resolve_provider_gate,
)

HERE = Path(__file__).resolve().parent
FAILURE_FIXTURE = HERE.parent / "tests" / "fixtures" / "provider_failure_safe.json"
SUCCESS_FIXTURE = HERE.parent / "tests" / "fixtures" / "provider_success_safe.json"
ALLOWED_GATES = {"PASS", "FAIL", "UNVERIFIED", "NOT_ASSESSABLE"}
FAILURE_STATUSES = {"failure", "error", "inaccessible"}


def _load(path):
    return json.loads(path.read_text())


def test_failure_resolves_to_unverified_never_pass():
    data = _load(FAILURE_FIXTURE)
    gate = resolve_provider_gate(data["provider_result"]["status"], False)
    assert gate in {"UNVERIFIED", "FAIL"}
    assert gate != "PASS"
    assert gate == UNVERIFIED


def test_success_with_qualifying_results_passes_not_forced_to_failure():
    data = _load(SUCCESS_FIXTURE)
    gate = resolve_provider_gate(data["provider_result"]["status"], True)
    assert gate == "PASS"
    assert gate not in {"UNVERIFIED", "FAIL"}


def test_success_without_qualifying_results_is_unverified():
    assert resolve_provider_gate("ok", False) == UNVERIFIED


def test_unknown_status_is_not_assessable():
    assert resolve_provider_gate("mystery", True) == NOT_ASSESSABLE


def test_recursive_edition_key_detected_when_nested():
    data = _load(FAILURE_FIXTURE)
    mutated = json.loads(json.dumps(data))
    mutated["provider_result"]["edition_body"] = "leaked text"
    assert has_fabricated_edition(mutated) is True
    assert has_fabricated_edition(data) is False


def test_safe_fixtures_contain_no_edition_content():
    for path in (FAILURE_FIXTURE, SUCCESS_FIXTURE):
        assert has_fabricated_edition(_load(path)) is False


def test_failure_gate_is_valid_vocabulary():
    assert resolve_provider_gate("failure", False) in ALLOWED_GATES


def main():
    tests = [
        test_failure_resolves_to_unverified_never_pass,
        test_success_with_qualifying_results_passes_not_forced_to_failure,
        test_success_without_qualifying_results_is_unverified,
        test_unknown_status_is_not_assessable,
        test_recursive_edition_key_detected_when_nested,
        test_safe_fixtures_contain_no_edition_content,
        test_failure_gate_is_valid_vocabulary,
    ]
    passed = 0
    for test in tests:
        try:
            test()
            print(f"PASS: {test.__name__}")
            passed += 1
        except AssertionError as e:
            print(f"FAIL: {test.__name__}: {e}")
    print(f"\n{passed}/{len(tests)} tests passed")
    return 0 if passed == len(tests) else 1


if __name__ == "__main__":
    sys.exit(main())
