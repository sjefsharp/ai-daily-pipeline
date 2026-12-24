#!/usr/bin/env python3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from validate_conformance import load_snapshot, validate
from run_suite import run_all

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


def test_links_integrity_rejected():
    errors = validate(_load("bad_links_unknown_decision.json"))
    assert any("link references unknown decision" in e for e in errors)


def test_links_commentref_rejected():
    errors = validate(_load("bad_links_commentref.json"))
    assert any("comment reference malformed" in e for e in errors)


def test_links_accepted():
    assert validate(_load("good_links.json")) == []


def test_handoff_absent_accepted():
    assert validate(_load("handoff_missing.json")) == []


def test_handoff_disposition_rejected():
    errors = validate(_load("handoff_bad_disposition.json"))
    assert any("invalid handoff disposition" in e for e in errors)


def test_agreement_mismatch_rejected():
    errors = validate(_load("agreement_mismatch.json"))
    assert any("producer/consumer agreement mismatch" in e for e in errors)


if __name__ == "__main__":
    run_all(globals())
