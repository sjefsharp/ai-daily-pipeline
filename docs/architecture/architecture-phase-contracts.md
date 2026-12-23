# Tool-Independent Architecture Phase Contracts (#87)

## Context

Defines input/output ports and ownership for the architecture decision workflow:
model proposal → structural validation → separate semantic review → approved baseline → view projection → publication → downstream ADR/specification.

Aligns with #60 (phase and handoff contracts) and #70 (architecture research and ADR boundaries). Specializes #69 (canonical phase contracts) for the architecture workflow. No second contract metamodel is created.

## Phase contracts

Each phase contract specifies: producer, consumer, input ports, output ports, exact revision, baseline revision, readiness (DoR), completion (DoD), evidence, change control, and replacement.

---

### Phase 1: Model proposal

**Producer**: Architecture researcher / ADR author  
**Consumer**: Structural validator

**Input ports:**
- `archi.model.path`: path to `.archimate` file (required)
- `archi.model.revision`: exact model revision/SHA (required)
- `requirements.uids`: StrictDoc requirement UIDs being addressed (optional)

**Output ports:**
- `proposal.model.revision`: model revision after proposal
- `proposal.elements`: list of element IDs added/modified
- `proposal.relations`: list of relationship IDs added/modified
- `proposal.evidence`: validation output (archi validate result)

**DoR**: model file exists, archi-cli 0.4.0 available, requirements UIDs reference approved StrictDoc baseline  
**DoD**: `archi validate` passes, all element/relationship types are in ALLOWED set, stable IDs assigned

---

### Phase 2: Structural validation

**Producer**: Structural validator (automated)  
**Consumer**: Semantic reviewer

**Input ports:**
- `proposal.model.revision` (from Phase 1)
- `archi.validate`: integrity check output

**Output ports:**
- `validation.result`: PASS/FAIL
- `validation.errors`: list of structural errors
- `validation.revision`: model revision validated

**DoR**: Phase 1 DoD met, model revision stable  
**DoD**: `archi validate` returns OK, no structural errors, revision matches proposal

---

### Phase 3: Semantic review (separate from validation)

**Producer**: Human semantic reviewer  
**Consumer**: Baseline approver

**Input ports:**
- `validation.result` (from Phase 2)
- `validation.revision` (from Phase 2): exact model revision that passed structural validation
- `proposal.evidence` (from Phase 1)
- Reviewer judgment (not automated)
- Canonical consumer receipt: required before Phase 3 admits the validated model for semantic review; `validation.result` is a check outcome, not sufficient authorization to advance

**Output ports:**
- `review.decision`: APPROVE / REJECT / REQUEST_CHANGES
- `review.evidence`: reviewer comments and rationale
- `review.revision`: model revision reviewed

**DoR**: Phase 2 DoD met, structural validation PASS, canonical consumer receipt recorded, four-state gate result recorded (`pass`/`fail`/`unverified`/`not assessable`, never inferred from absence of error)
**DoD**: review.decision recorded, reviewer identified, `review.revision` matches `validation.revision` exactly, decision tied to exact model revision

**Note**: Semantic review is separate from structural validation. Structural PASS does not imply semantic approval.

---

### Phase 4: Approved baseline

**Producer**: Baseline approver (owner or delegated authority)  
**Consumer**: View projector, downstream ADR/specification authors

**Input ports:**
- `review.decision` = APPROVE (from Phase 3)
- `review.revision` (from Phase 3)

**Output ports:**
- `baseline.revision`: exact approved model revision/SHA
- `baseline.elements`: frozen set of element IDs
- `baseline.relations`: frozen set of relationship IDs
- `baseline.approval`: approver identity, date, rationale

**DoR**: Phase 3 DoD met, review.decision = APPROVE  
**DoD**: baseline.revision equals review.revision exactly, baseline frozen (no further changes without new proposal), baseline approval identity/date/rationale linked to the approved revision

---

### Phase 5: View projection

**Producer**: View projector (automated)  
**Consumer**: Publication pipeline, human readers

**Input ports:**
- `baseline.revision` (from Phase 4)
- `archi.render --out views`

**Output ports:**
- `views.revision`: view generation revision
- `views.path`: path to generated views
- `views.english`: render_views_en.py --check result

**DoR**: Phase 4 DoD met, baseline revision frozen  
**DoD**: views generated from baseline only, English check passes, no semantic content altered by rendering

**Note**: Views are read-only projections. They may navigate to authoritative records but not generate or alter semantics.

---

### Phase 6: Publication

**Producer**: Publication pipeline  
**Consumer**: Downstream consumers (readers, delivery surface)

**Input ports:**
- `views.revision` (from Phase 5)
- `baseline.revision` (from Phase 4)

**Output ports:**
- `publication.revision`: published revision
- `publication.path`: deployment path
- `publication.live`: live check result (required before publication claim)

**DoR**: Phase 5 DoD met, views current and English, preview-verification evidence recorded or explicit owner waiver with reason and scope
**DoD**: preview verified before live deployment OR recorded owner waiver with reason and scope, live check passes, publication revision recorded, no automatic owner approval assumed

**Note**: No publication claim without live check. Do not infer published from generation alone.

---

### Phase 7: Downstream ADR / specification

**Producer**: ADR / specification author  
**Consumer**: Architecture researcher, baseline approver

**Input ports:**
- `baseline.revision` (from Phase 4)
- `views.revision` (from Phase 5)

**Output ports:**
- `adr.number`: ADR number (if new ADR)
- `adr.revision`: ADR document revision
- `spec.uid`: StrictDoc specification UID (if new spec)

**DoR**: Phase 4 DoD met  
**DoD**: ADR/spec references baseline.revision, change control recorded, no circular prerequisites

## Generic entry contract

Defines repository identity, existing-resource discovery, authorization, project/board creation or reuse, initial issue hierarchy, CI/security handoffs, and resumable failure handling. AI Daily profile values are kept out of the generic contract; project-specific values live in the workflow profile.

## Architecture-to-executable-contract interoperability

- #60 remains the native prerequisite. Specializes #69 canonical contract outcome using evidence from #112.
- APMX is not the architecture authority; #86 remains an independent replaceability investigation.
- Architecture producer/consumer and artifacts map to stable ArchiMate 3.2 element/relationship IDs and StrictDoc requirement UIDs.
- Permissible element and relationship types validated against The Open Group's ArchiMate 3.2 specification.
- Canonical executable contract IDs and pinned artifact revisions referenced; normative rules live in the approved contract record, not in views or model properties.
- Architecture process/event/plateau semantics distinct from runtime enforcement: Triggering or a Plateau alone is not proof of a passed gate.
- One end-to-end trace demonstrated: proposal → approved baseline → view → downstream consumer, including rejected/stale/missing-approval case.
- Views/publication are read-only projections; they navigate to authoritative records but do not generate or alter semantics.
- If #69 approves an APMX mapping, use a replaceable boundary adapter/profile only, with round-trip identity evidence and explicit loss/gap handling. Otherwise retain existing contracts and validators.

## Acceptance verification

- [x] Contracts cover positive and blocked paths (rejected/stale/missing-approval cases documented)
- [x] No presentation-generated semantic relations (views are read-only projections)
- [x] No circular prerequisites (phase 1→7 linear flow)
- Separate review: pending for this document

## Diagram

```mermaid
flowchart LR
  P1[Model proposal] --> P2[Structural validation]
  P2 --> P3[Semantic review]
  P3 --> P4[Approved baseline]
  P4 --> P5[View projection]
  P5 --> P6[Publication]
  P6 --> P7[Downstream ADR/spec]
  P4 -.-> P7
  P5 -.-> P7
  style P3 fill:#f9f,stroke:#333
  style P4 fill:#9f9,stroke:#333
```
