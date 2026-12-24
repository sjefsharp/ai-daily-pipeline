# View profile evidence (issue #91, parent #85)

## Baseline

- Model revision: `77b42c4` (HEAD at evidence time)
- Profile: `views/profile.yaml` (9 views)
- Render adapter: `scripts/render_views_profile.py` (read-only, strategies model-fixed | grid | cluster)
- Validator: `scripts/validate_views.py`; tests: `scripts/test_validate_views.py`

## Phase-contract ports

- **Model → Profile**: 9 `ArchimateDiagramModel` IDs, 95 `DiagramObject`s, 44 `Connection`s.
- **Profile → Geometry**: per-view `{id, layout, nodes[], edges[]}` in `views/geometry/<id>.json`.
- **Geometry → HTML**: accessible SVG plus a node/relationship index table (text alternative).
- **HTML/Geometry → Evidence**: `views/profile-evidence.json` and this file.

## Producer completion

- Model (`#85`) supplies 9 complete diagrams with bounds/waypoints; no blockers.

## Consumer readiness

- View/validate pipeline consumes the model read-only; consumers are the human-readable
  edition surfaces and CI geometry gate.

## Verification results

- `python3 scripts/render_views_profile.py` — 9 views rendered deterministically (`--check` clean).
- `python3 scripts/validate_views.py` — RESULT: PASS (all 9 views, all checks).
- `python3 scripts/test_validate_views.py` — 5/5 passed (clean pass, overlap rejected,
  missing relation rejected, router avoids obstacles, adapter read-only).

Per-view: all 9 pass identity, coverage, geometry (no unrelated overlap, no edge-through-node),
and link/accessibility checks.

## Blockers

None. (GitHub Actions check-run propagation lag observed on PR #163 was a tooling
observation, not a view-work blocker; resolved by re-running the job.)