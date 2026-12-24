#!/usr/bin/env python3
import json
import sys
from pathlib import Path

DECIDED_STATUSES = {"decided", "approved", "accepted", "complete"}
CHANGE_CONTROL_PREFIXES = ("docs/strategy/", "docs/architecture/")
CHANGE_CONTROL_FILES = {"model/architecture.archimate"}
REQUIRED_CONTRACT_FIELDS = ("input_ports", "output_ports", "revision", "readiness", "completion", "evidence", "decision_status")
HANDOFF_DISPOSITIONS = {"proposed", "agreed", "accepted", "rejected"}
AGREEMENT_FIELDS = ("input_ports", "output_ports", "revision", "readiness", "decision_status")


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


def _comment_ref_ok(comment_ref):
    if not isinstance(comment_ref, str) or not comment_ref:
        return False
    if comment_ref.startswith("#") and comment_ref[1:].isdigit():
        return True
    if "issuecomment-" in comment_ref:
        return True
    return False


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
    artifact_paths = []
    for artifact in record.get("artifacts", []):
        path = artifact.get("path") if isinstance(artifact, dict) else None
        if not isinstance(path, str):
            errors.append("artifact missing path")
            continue
        controlled = path in CHANGE_CONTROL_FILES or any(path.startswith(p) for p in CHANGE_CONTROL_PREFIXES)
        if controlled and artifact.get("approved") is not True:
            errors.append(f"unapproved change {path} in change-control scope")
        artifact_paths.append(path)
    contract = record.get("phase_contract")
    if not isinstance(contract, dict):
        errors.append("missing phase_contract")
    else:
        for field in REQUIRED_CONTRACT_FIELDS:
            if field not in contract:
                errors.append(f"incomplete phase contract: missing {field}")
    decision_ids = {d.get("id") for d in record.get("required_decisions", []) if isinstance(d, dict)}
    for link in record.get("links", []):
        if not isinstance(link, dict):
            errors.append("link missing object")
            continue
        decision_id = link.get("decision_id")
        artifact_path = link.get("artifact_path")
        comment_ref = link.get("comment_ref")
        if decision_id not in decision_ids:
            errors.append(f"link references unknown decision {decision_id!r}")
        if not isinstance(artifact_path, str) or artifact_path not in artifact_paths:
            errors.append(f"link artifact {artifact_path!r} not a known artifact")
        if not _comment_ref_ok(comment_ref):
            errors.append(f"link comment reference malformed: {comment_ref!r}")
    handoff = record.get("handoff")
    if isinstance(handoff, dict):
        disposition = handoff.get("disposition")
        if disposition not in HANDOFF_DISPOSITIONS:
            errors.append(f"missing or invalid handoff disposition: {disposition!r}")
        if not isinstance(handoff.get("producer"), str) or not handoff.get("producer"):
            errors.append("handoff missing producer")
        if not isinstance(handoff.get("consumer"), str) or not handoff.get("consumer"):
            errors.append("handoff missing consumer")
    producer = record.get("producer_contract")
    consumer = record.get("consumer_contract")
    if isinstance(producer, dict) and isinstance(consumer, dict):
        for field in AGREEMENT_FIELDS:
            if producer.get(field) != consumer.get(field):
                errors.append(f"producer/consumer agreement mismatch on {field}")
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
