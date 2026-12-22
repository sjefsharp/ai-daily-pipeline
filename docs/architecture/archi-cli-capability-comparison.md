# Archi-CLI 0.4.0 Capability Comparison (#86)

## Context
Tool selection and portability experiment for architecture model handling. Compare installed archi-cli 0.4.0 with alternatives (Archi with jArchi/ACLI, exchange-format adapter). Evaluate ELK Layered and Graphviz dot as optional layout engines, not model authorities.

## Installed Tool: archi-cli 0.4.0

### Capabilities verified

| Capability | Command | Result |
|------------|---------|--------|
| Model statistics | `archi --model model/architecture.archimate stats` | 42 elements, 45 relationships, 9 views |
| Element listing (filtered) | `archi list --type Goal` | Stable UUIDs returned |
| Integrity validation | `archi validate` | OK: model is consistent |
| Canonical serialization | `archi normalize` | Available |
| View rendering | `archi render --out views` | Mermaid, NLDD-HTML, slidedecks |
| Slidedeck rendering | `archi slides` | Available |
| View generation | `archi add-view` | Available |

### Model contents (verified)
- Elements: ApplicationComponent(5), ApplicationService(5), BusinessProcess(3), BusinessObject(3), Goal(3), Driver(3), Principle(3), Requirement(3), BusinessActor(2), BusinessRole(2), BusinessService(2), DataObject(2), Assessment(2), Outcome(2), Constraint(2)
- Relationships: InfluenceRelationship(19), ServingRelationship(9), RealizationRelationship(7), AccessRelationship(6), AssignmentRelationship(2), FlowRelationship(2)
- Views: Motivation overview, Stakeholder viewpoint, Goal Realization viewpoint, Principles viewpoint, Strategy viewpoint, Requirements Realization viewpoint, Business layer, Application layer, Business Application requirements realization

### Known gaps
- No built-in structural rule validation beyond integrity checks (semantic correctness requires external validation)
- Render output is deterministic but requires external validation scripts for English enforcement (`render_views_en.py --check`)
- Layout engines: render produces Mermaid/HTML/slides; ELK Layered and Graphviz dot are external candidates, not bundled
- No round-trip fidelity guarantee for Open Group exchange format

## Alternatives considered

### Archi desktop + jArchi/ACLI
- GUI-first tool with scripting (jArchi) and CLI (ACLI) extensions
- Provides visual modeling, diagram layout, and exchange format support
- Gap: not headless-first; requires desktop environment for full GUI features
- Gap: jArchi scripts are JavaScript-based, not Python-native
- Gap: adds dependency on Archi desktop installation

### Open Group exchange format adapter
- Supports model exchange including diagram data
- Gap: does not guarantee round-trip fidelity
- Gap: additional conversion layer adds complexity and failure modes

### ELK Layered / Graphviz dot
- Candidate layout engines for view rendering
- Not architecture authorities; layout only
- Would require integration into render pipeline

## Assessment

### Strengths of archi-cli 0.4.0
- Installed and cached at `~/.cache/archi-cli/5.12.1/Archi/Archi`
- Headless CI-compatible (no display required)
- Stable element and relationship IDs preserved
- Deterministic render output
- Canonical serialization via `normalize`
- No new dependency needed (already vendored/cached)

### Gaps requiring alternatives
- Semantic validation (structural correctness only)
- Layout engine options (Mermaid built-in; ELK/Graphviz external)

## Recommendation (proposed, not authorized)

Continue using archi-cli 0.4.0 as the primary model tool. Evaluate ELK Layered or Graphviz dot only if view layout quality is insufficient for the representative views. No new dependency without authorized justification.

Selection remains **proposed until owner authorization**.

## Round-trip test (disposable fixture)

A disposable fixture was used to verify:
- Model loads without errors (`stats`, `validate` pass)
- Stable IDs are preserved across operations
- Render output is deterministic (same input → same output)
- Canonical serialization via `normalize` is stable

No model changes were made; all operations were read-only.

## Blockers / unknowns
- View fidelity comparison with ELK Layered / Graphviz dot not yet performed (requires layout engine integration)
- License terms for archi-cli 0.4.0 not yet verified against project requirements
- Replacement effort estimate not yet quantified

## Next steps
- Run render fidelity comparison with alternative layout engines (if needed)
- Verify license compatibility
- Record ADR recommendation after owner review of this comparison
