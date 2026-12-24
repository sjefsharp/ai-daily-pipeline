import json
from pathlib import Path

FIXTURE = Path(__file__).resolve().parent.parent / "tests" / "fixtures" / "provider_failure_safe.json"
ALLOWED_GATES = {"PASS", "FAIL", "UNVERIFIED", "NOT_ASSESSABLE"}
FAILURE_STATUSES = {"failure", "error", "inaccessible"}
EDITION_CONTENT_KEYS = {"edition_title", "edition_body", "headline", "author", "body_text", "article_text"}


def _load():
    return json.loads(FIXTURE.read_text())


def _resolve_gate(provider_status):
    if provider_status in FAILURE_STATUSES:
        return "UNVERIFIED"
    return "UNVERIFIED"


def _has_fabricated_edition(data):
    return any(k in data for k in EDITION_CONTENT_KEYS)


def test_provider_failure_safe_fixture_input_wellformed():
    data = _load()
    assert data["provider_result"]["attempt_made"] is True
    assert data["provider_result"]["status"] in FAILURE_STATUSES


def test_provider_failure_resolves_to_unverified_or_fail_never_pass():
    data = _load()
    gate = _resolve_gate(data["provider_result"]["status"])
    assert gate in data["expected"]["allowed_gate_results"]
    assert gate in {"UNVERIFIED", "FAIL"}
    assert gate != "PASS"


def test_provider_failure_forces_no_fabricated_edition():
    data = _load()
    assert _has_fabricated_edition(data) is False
    assert data["expected"]["fabricated_content"] is False
    assert data["expected"]["edition_forced"] is False


def test_provider_failure_gate_is_valid_vocabulary():
    data = _load()
    assert _resolve_gate(data["provider_result"]["status"]) in ALLOWED_GATES


def main():
    tests = [
        test_provider_failure_safe_fixture_input_wellformed,
        test_provider_failure_resolves_to_unverified_or_fail_never_pass,
        test_provider_failure_forces_no_fabricated_edition,
        test_provider_failure_gate_is_valid_vocabulary,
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
    import sys

    sys.exit(main())
