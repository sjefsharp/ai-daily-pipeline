#!/usr/bin/env python3
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

FIXTURES = Path("tests/fixtures/publication")


def _run(site):
    return subprocess.run(
        ["python3", "scripts/validate_publication.py", str(site), "/test/"],
        capture_output=True,
        text=True,
    )


def test_positive_site_passes_all_links():
    result = _run(FIXTURES / "positive")
    assert result.returncode == 0, result.stdout + result.stderr
    assert "PASS:" in result.stdout


def test_negative_escape_fails():
    result = _run(FIXTURES / "negative")
    assert result.returncode != 0, result.stdout
    assert any("escapes the publication basepath" in line for line in result.stdout.splitlines())


def test_negative_raw_markdown_is_canonical_source():
    result = _run(FIXTURES / "negative")
    assert result.returncode != 0, result.stdout
    assert any("docs/overview.md" in line and "canonical source" in line for line in result.stdout.splitlines())


def test_negative_missing_target_fails():
    result = _run(FIXTURES / "negative")
    assert result.returncode != 0, result.stdout
    missing = [line for line in result.stdout.splitlines() if "missing target" in line]
    assert len(missing) >= 1, result.stdout


def test_negative_wrong_case_fails():
    result = _run(FIXTURES / "negative")
    assert result.returncode != 0, result.stdout
    assert any("Views/A.html" in line for line in result.stdout.splitlines())


def test_negative_invalid_fragment_fails():
    result = _run(FIXTURES / "negative")
    assert result.returncode != 0, result.stdout
    assert any("fragment #zzz not present" in line for line in result.stdout.splitlines())


def test_negative_missing_diagram_link_fails():
    result = _run(FIXTURES / "negative")
    assert result.returncode != 0, result.stdout
    assert any("diagrams/missing.svg" in line for line in result.stdout.splitlines())


def test_diagnostics_include_source_link_target_reason():
    result = _run(FIXTURES / "negative")
    assert result.returncode != 0, f"expected nonzero exit, got {result.returncode}: {result.stdout[:200]}"
    fail_lines = [line for line in result.stdout.splitlines() if line.startswith("FAIL") and " <- " in line]
    assert fail_lines, "expected at least one per-link FAIL line"
    for line in fail_lines:
        page_part, rest = line.split(" <- ", 1)
        assert " -> " in rest, f"expected 'target -> reason': {line!r}"


def main():
    tests = [
        test_positive_site_passes_all_links,
        test_negative_escape_fails,
        test_negative_raw_markdown_is_canonical_source,
        test_negative_missing_target_fails,
        test_negative_wrong_case_fails,
        test_negative_invalid_fragment_fails,
        test_negative_missing_diagram_link_fails,
        test_diagnostics_include_source_link_target_reason,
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