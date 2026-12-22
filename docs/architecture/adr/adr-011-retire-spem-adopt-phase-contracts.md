# ADR-011: Retire SPEM as normative dependency; adopt existing technology-independent phase contracts

- Status: accepted — owner approval recorded in issue #109 on 2026-12-22; the retirement direction was owner-approved in #108 on 2026-12-22.
- Date: 2026-12-22
- Decision-makers: `sjefsharp` (owner/decider); direction approved in #108 and exact ADR approved in #109 on 2026-12-22.
- Consulted: issue #58 coordinator correction, issue #108, issue #109, issue #68, issue #69, issue #112 research evidence, `docs/architecture/adr/research-log.md`.
- Informed: programme #58, heads #60–#71, #76–#79, #85–#94, #95–#106.
- Type: process/method, architecture dependency retirement
- Tags: SPEM, Phase Contract, ADR, Migration, Factory

## Context and Problem Statement

The software factory currently references SPEM 2.0 as a normative process standard in skills, handoff contracts, and coordinator instructions. The owner approved retiring SPEM as a normative dependency in #108 on 2026-12-22. This ADR records the replacement direction, migration boundaries, and what is preserved.

The factory keeps useful phase-handoff concepts: ArchiMate describes architecture, StrictDoc owns requirements, canonical phase contracts define obligations, and Hermes/GitHub/CI enforce them. ArchiMate is not an execution engine. No product, vendor, runtime, repository, hosting, schedule, credential, or publishing change is made by this ADR.

## Decision Drivers

- Owner-approved direction in #108: remove SPEM as a normative software-factory dependency.
- Preserve existing useful handoff obligations: `HANDOFF-STRAT-REQ-001`, stable IDs, traceability, approval/deferral states, producer/consumer obligations.
- No new ArchiMate element type or invented relation; current model has 42 elements and 45 relationships; motivation has 18 elements and 9 relationships.
- Preserve StrictDoc 0.33.1 and archi-cli 0.4.0 unless evidence and a separately authorized decision justify a change.
- Keep factory lifecycle separate from product-runtime processes.

## Considered Options

1. Keep SPEM 2.0 as a normative factory dependency.
2. Replace SPEM with another process standard.
3. Reuse existing technology-independent phase contracts and canonical documents (#69, B/A handoff, B/A-to-ADR contract, decision handoff, release/scheduling authority).

## Decision Outcome

Chosen option: "3 — Reuse existing technology-independent phase contracts", because it is the minimum fit for the owner-approved direction, preserves existing obligations, adds no new dependency, and keeps SPEM references historical only.

Rejected options:
- Option 1: SPEM is not implemented by the installed tools, validators, or CI; keeping it normative adds a process standard without executable enforcement and conflicts with the #58/#108 correction.
- Option 2: Another process standard would add a new dependency and decision surface; it is not minimal and has no owner-approved selection.

### Consequences
- Good: existing contracts, ArchiMate model, StrictDoc baseline, validators, and CI remain the enforcement points; no new dependency or runtime change.
- Bad/risky: SPEM-specific language in skills/docs/models must be reconciled individually; active SPEM references remain in installed skills/docs and are tracked by #110; ADR-011 is accepted and adds no operational SPEM requirement.
- Neutral: historical PRs, issues, changelog entries, and approvals are preserved; they are not rewritten.

### Confirmation
- ADR-011 is accepted and adds no operational SPEM requirement. Active SPEM references remain in installed skills/docs (listed in inventory); #110 verifies and retires them. Historical SPEM references remain where marked historical; not every SPEM mention is historical.
- Every prior useful handoff obligation is traced to its replacement in #69/#71/#76–#79.
- #110 independently verifies migration completeness and retires active SPEM dependencies.

## Boundary and traceability

- Scope status: `operational/CI` — internal delivery/validation process change; no product, external publishing, or scheduled-task action.
- Requirement refs: None changed; no approved requirement is changed by this ADR. Existing requirements and constraints remain approved and are preserved by migration verification.
- Model refs: Not modeled/deferred; no ArchiMate element or relationship is added, changed, or removed. The model remains 42 elements and 45 relationships; motivation remains 18 elements and 9 relationships.
- Strategic refs: Mission `docs/strategy/mission.md` (one trustworthy edition; depth, original sources, traceability, accessibility; no scheduled-task/external publishing changes); Vision `docs/strategy/vision.md` (trusted edition, inspectable claims, separate technical publication/research audit, edition as product); Goal `Make AI developments understandable without losing depth` (`docs/strategy/goals/make-ai-developments-understandable.md`, ArchiMate `id-1de3d09d-d88d-488f-9bc5-4bde6afa1afc`); Goal `Publish one edition per scheduled day` (`docs/strategy/goals/publish-one-edition-per-scheduled-day.md`, ArchiMate `id-f4fae70f-fb1e-470e-9f62-073343ec713a`); Driver `Evidence and traceability are required for trust` (`docs/strategy/drivers/evidence-and-traceability-required.md`, ArchiMate `id-fa04e974-ea2e-47dd-a777-4f70ec34f905`); Principles `Evidence before claims` (`id-734ddd30-390e-45eb-9196-b4a1fa68f3f4`), `Accessible and honest statuses` (`id-bcf487bf-ddf5-4ffc-a635-9b11383c991e`), and `Vendor-neutral news judgment` (`id-42125392-3815-4c73-93ba-dbf788e57883`). These sources support the decision; the decision does not change them.
- Delivery boundary: produces an ADR document and process guidance only; no edition, website, content, or audio artifact.
- Publish boundary: `none for the scheduled task`; no external publication.
- Data boundary: Git canonical; no hosted data, Neon/Supabase, or new state.
- Runner boundary: GitHub-hosted runner primary; no self-hosted runner provisioning or homelab change.
- Key handling: no credentials, tokens, or key values; none in repository, logs, prompts, or generated artifacts.
- Vendor-neutrality: no provider/model routing or story-selection change.
- Confirmation: `scripts/validate_hygiene.py`, `render_views_en.py --check`, `git diff --check`, `pnpm run lint:commits:last`, separate Codex review, and #110 migration verification.

## Migration boundaries

SPEM-specific references are mapped to generic concepts without changing approved requirements or history:
- SPEM work package/deliverable/contract concepts map to existing phase-contract ports and work products, not to new ArchiMate elements.
- Method/process guidance maps to canonical phase-contract DoR/DoD, readiness/completion, verification, evidence, approval, and blockers in #69.
- SPEM roles map to existing producer/consumer identities and Hermes role cards; no role is assigned to ArchiMate.

Rejected ArchiMate semantics (per #108 and ArchiMate 3.2):
- Contract must not aggregate Data Object, Deliverable, or Constraint.
- Application Event must not trigger Work Package.
- A plateau represents architecture state, not an executable gate.
- Contract data and executable validation are separately governed.

Positive ArchiMate 3.2 derivation rules:
- Work Package → Realization → Deliverable: the matrix row `WorkPackage` → `Deliverable` includes relation code `r` (Realization), with `a` (Access) and `o` (Association).
- Implementation Event → Triggering → Work Package: the matrix row `ImplementationEvent` → `WorkPackage` includes relation code `t` (Triggering), with `f` (Flow) and `o` (Association).

These are matrix-derivation rules, not model semantics; semantic review remains required for this ADR's use.

Normative ArchiMate 3.2 evidence: ArchiMate 3.2 specification Appendix B and Archi's relationships matrix (`https://github.com/archimatetool/archi/blob/master/com.archimatetool.model/model/relationships.xml`, downloaded 2026-12-22, sha256 `82cc8d11b174f3edf700fc8d6e3e061d4d9d8e65e5ec0f3c323d94f98a2681e7`) contain the matrix rows checked above. Matrix checks are distinct from semantic review; semantic review for this ADR's model use is still required by #110, and unavailable evidence is reported as `unverified`, not inferred as pass.

## Inventory preserved by this ADR

| Area | Preserved items | Status |
|---|---|---|
| Contracts | `docs/requirements/strictdoc/handoff-contract.md` (defines `HANDOFF-STRAT-REQ-001`), `docs/architecture/canonical-phase-contract.md` (#69), `docs/architecture/business-application-handoff-contract.md`, `docs/architecture/business-application-to-adr-contract.md`, `docs/architecture/business-application-decision-handoff.md`, `docs/architecture/release-and-scheduling-authority.md` (#65), `docs/architecture/delivery-release-handoff.md` (#71 draft) | Canonical; `HANDOFF-STRAT-REQ-001` IDs unchanged |
| Model | ArchiMate `model/architecture.archimate`: 42 elements, 45 relationships; motivation slice 18 elements, 9 relationships | No new element type/relation |
| Requirements | StrictDoc baseline `docs/requirements/strictdoc/ai-daily-intelligence-requirements.md`; `ADIQ-NFR-003` remains proposed/blocked | Approved baseline unchanged |
| Skills | `software-factory-meta`, `github-issue-interaction`, `github-project-board`, `adr-research-issue-graph`, `strategic-architecture-motivation`, `commit-and-pull-request`, `humanizer`, `secure-repo-hygiene` | SPEM references not reconciled yet; active SPEM references remain in installed skills, including `github-issue-interaction/SKILL.md` line 141, `strategic-architecture-motivation/SKILL.md` line 54, and `strategic-architecture-motivation/references/business-application-modeling.md` line 47 (not exhaustive); full inventory and retirement tracked by #110 |
| Pinned tools | StrictDoc 0.33.1, archi-cli 0.4.0 | Preserved unless separately authorized |
| Issue graph | Programme #58; head #60; children #70/#71 blocked by #69 only; #68 blocked by #109/#59 and closed; #108 parent; #109 child of #108; #110 child of #108 and blocked by #93/#79/#75/#104/#109; #96 blocked by #109 | Native dependencies preserved |

## Change control

Changing approved requirements, strategic intent, model content, contract ports, required/optional status, completion criteria, or evidence rules requires owner approval and re-verification. This ADR is accepted; future changes require owner approval and a change-control record. Historical references and approvals remain intact.

## Related

- #108: Architecture correction — Retire SPEM and adopt executable phase contracts
- #110: SPEM correction B — Verify migration completeness and retire SPEM
- #69: Canonical phase contracts and matching work-product ports
- #71: Delivery and release handoffs
- `docs/architecture/adr/business-application-to-adr-contract.md`
