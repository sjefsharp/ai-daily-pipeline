# Business and Application Architecture Handoff Contract

## Purpose
This contract defines the technology-independent output of the Business and Application Architecture modeling slice. It hands approved model content, canonical documents, and traceability to the next phase: architecture decision-making, technology research, and technology selection. It does not perform those next-phase activities.

## Scope
In scope:
- Business and Application Layer elements derived from approved StrictDoc requirements and strategic intent.
- ArchiMate relationships, canonical Markdown documents, stable identifiers, and views.
- A requirements-to-architecture traceability matrix for the StrictDoc baseline.
- The handoff contract for the next phase.

Out of scope:
- Architecture decision records and decision-making.
- Technology research, evaluation, selection, integration, and operational adoption.
- Any product, vendor, runtime, repository, or hosting choice.
- The deferred spoken edition and the blocked quiet-day/catch-up scenario.

## Phase contract alignment (#69)

This contract follows the technology-independent phase-contract format defined in `docs/architecture/canonical-phase-contract.md` (#69). It is:

- A specification of the handoff work product and its completion criteria, using canonical phase-contract ports, `port_id`, `port_ref`, readiness (DoR), and completion (DoD).
- A process handoff from requirements and strategic intent to architecture decision-making, producer-to-consumer with matching work-product ports.
- A method for translating requirements into Business and Application elements with traceability to Stable IDs and contract revisions.
- A set of artifacts: the ArchiMate model, canonical element/relationship documents, views, and the traceability matrix.

The Archi CLI is a tooling convenience, not a technology selection. Its supported model types and view rendering are used only to maintain the model.

## Inputs
- Approved StrictDoc requirements baseline: `docs/requirements/strictdoc/ai-daily-intelligence-requirements.md`.
- Approved strategic elements and relationships: `docs/strategy/` and `model/architecture.archimate`.
- Canonical Business/Application documents under `docs/architecture/`.
- Generated views under `views/`.

## Outputs
- ArchiMate model with Business and Application elements and relationships.
- One canonical Markdown document per element and relationship.
- A traceability matrix covering the StrictDoc UIDs.
- Business and Application views.
- This handoff contract.

## Handoff ports
The next phase receives:
- Approved requirements and constraints, including status and blockers.
- Strategic objectives and principles that govern the architecture.
- Stable element and relationship identifiers and their canonical documents.
- The current model, views, and traceability matrix.
- Explicit open decisions and deferred/blocked items.
- The boundary between architecture decisions (next phase) and model content (this slice).

## Readiness and completion
A handoff is ready when:
- The model validates with the strategic-model validator, including Business/Application traceability.
- Every element and relationship has a canonical document and the validator passes.
- Every in-scope StrictDoc UID is mapped in the traceability matrix.
- Deferred or blocked requirements are explicit, with reason and next action.
- Views render and are current.
- The handoff contract and traceability matrix are reviewed.

## Verification
Run through `terminal`:
```
archi --model model/architecture.archimate stats
python3 /home/sjefsharp/.hermes/skills/strategic-architecture-motivation/scripts/validate_strategic_model.py --model model/architecture.archimate --docs docs --root "$PWD" --strict --check-views --check-links
python3 scripts/render_views_en.py --model model/architecture.archimate --out views --check
```
A passing read-back is required before the handoff is reported complete.

## Change control
Obtain authorization before changing approved requirements, strategic intent, or the handoff scope. Record decision, approver, date, and rationale in the relevant issue or canonical document. A generated view is not a source of truth; the model and canonical documents are.

## Next-phase handoff
Architecture decision-making must start from the approved elements, requirements, constraints, and traceability matrix. The [Business/Application to ADR contract](business-application-to-adr-contract.md) defines scope statuses, required ADR boundary sections, publish/runner/key boundaries, and cascading verification. Technology research and selection must evaluate candidates against the approved requirements and constraints without treating any candidate as approved by this contract. The next phase owns its own decisions, records, and change control.