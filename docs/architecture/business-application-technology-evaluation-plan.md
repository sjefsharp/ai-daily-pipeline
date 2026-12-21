# Technology research and selection evaluation plan

Status: plan and evaluation method. ADRs 001-010 under `docs/architecture/adr/` record the current decisions; the [Business/Application to ADR contract](business-application-to-adr-contract.md) defines scope statuses and required ADR boundary sections. This plan remains the method for evaluating candidates and recording residual risks; it does not itself select technology.

## Goal
Provide a traceable evaluation method for the technology research and selection phase after architecture decisions are recorded.

## Inputs
- Approved requirements and constraints from the StrictDoc baseline.
- Approved architecture decision records from the decision-making phase.
- Model elements/relationships and canonical documents that consume the evaluated technology.
- The technology-independent handoff contract.

## Evaluation dimensions
Each candidate must be assessed against:
- Fit to approved requirements and constraints.
- Traceability to the decision record and model IDs.
- Security, privacy, and compliance obligations.
- Cost, licensing, and total operational cost.
- Operability, observability, recovery, and maintainability.
- Migration, exit, and lock-in risks.
- Delivery feasibility and team capability.
- Data residency and lifecycle requirements.

## Process
1. Define candidates from approved requirements and decision records; do not use unverified assumptions.
2. Score candidates with evidence and sources; mark unknown values as unknown, not zero.
3. Record a decision with rationale, alternatives, consequences, and approval.
4. Only after approval, evaluate the selected option against the model and update the decision record.
5. If selection changes a requirement or model, route it through change control; do not use a technology choice as a workaround.

## Readiness and completion
- Ready when the decision log and approved requirements/constraints are available.
- Complete when a candidate is selected by an approved decision record, with evidence and a review of residual risks.
- Not complete when the plan is only a list of candidates or a green research report without a decision.

## Boundaries
This plan does not select technology, vendor, runtime, hosting account, or delivery platform. It also does not change approved requirements or strategic intent to fit a candidate.