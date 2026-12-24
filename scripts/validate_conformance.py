#!/usr/bin/env python3
import json
import sys
from pathlib import Path

DECIDED_STATUSES = {"decided", "approved", "accepted", "complete"}
CHANGE_CONTROL_PREFIXES = ("docs/strategy/", "docs/architecture/")
CHANGE_CONTROL_FILES = {"model/architecture.archimate"}
REQUIRED_CONTRACT_FIELDS = ("input_ports", "output_ports", "revision", "readiness", "completion", "evidence", "decision_status")


def _fixture_root():
    return Path(__file__).resolve().parent.parent / "tests" / "fixtures"


def load_snapshot(snapshot):
    target = Path(snapshot)
    if not target.is_absolute():
        target = Path.cwd() / target
    target = target.resolve()
    if _fixture_root() not in target.parents:
        return None
    try:
        return json.loads(target.read_text())
    except (OSError, json.JSONDecodeError):
        return None


def validate(record, current_revision=None):
    errors = []
    if not isinstance(record, dict):
        return ["invalid snapshot: expected a mapping"]
    for decision in record.get("required_decisions", []):
        if not isinstance(decision, dict) or "id" not in decision:
            errors.append("required decision missing id")
            continue
        if decision.get("status") not in DECIDED_STATUSES:
            errors.append(f"missing required decision {decision['id']} (status={decision.get('status')!r})")
    baseline = record.get("baseline_revision")
    current = current_revision if current_revision is not None else record.get("current_revision")
    if baseline is not None and current is not None and baseline != current:
        errors.append(f"stale evidence: baseline {baseline} != current {current}")
    for artifact in record.get("artifacts", []):
        path = artifact.get("path") if isinstance(artifact, dict) else None
        if not isinstance(path, str):
            errors.append("artifact missing path")
            continue
        controlled = path in CHANGE_CONTROL_FILES or any(path.startswith(p) for p in CHANGE_CONTROL_PREFIXES)
        if controlled and artifact.get("approved") is not True:
            errors.append(f"unapproved change {path} in change-control scope")
    contract = record.get("phase_contract")
    if not isinstance(contract, dict):
        errors.append("missing phase_contract")
    else:
        for field in REQUIRED_CONTRACT_FIELDS:
            if field not in contract:
                errors.append(f"incomplete phase contract: missing {field}")
    return errors


def main():
    if len(sys.argv) != 2:
        print("usage: validate_conformance.py <snapshot.json>", file=sys.stderr)
        return 2
    record = load_snapshot(sys.argv[1])
    if record is None:
        print(f"invalid snapshot path or content: {sys.argv[1]}", file=sys.stderr)
        return 2
    errors = validate(record)
    if errors:
        for error in errors:
            print(error)
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
