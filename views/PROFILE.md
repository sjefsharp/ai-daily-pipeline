# View profile and layout contract (issue #91, parent #85)

This directory holds the representative AI Daily views driven by `profile.json`.
The views are generated read-only from `model/architecture.archimate`; the model is
never modified by rendering.

## Layout profile (`profile.json`)

One entry per `ArchimateDiagramModel` in the model. Each entry states:

- `id` — preserved view ID, must match the diagram ID in the model.
- `audience`, `concern` — explicit reader and addressed concern.
- `selection` — how nodes/relationships are selected (`diagram` = all children of the diagram).
- `reading_direction` — intended reading order.
- `layout` — replaceable adapter strategy: `model-fixed` (stored model geometry),
  `grid` (recomputed grid), or `cluster` (layered with orthogonal obstacle-avoiding routing).

## Render (read-only adapter)

```
python3 scripts/render_views_profile.py
```

Writes `views/html/<id>.html`, `views/geometry/<id>.json` and `views/html/index.html`.
Use `--check` to render to a temp tree and report what would change (determinism check).
Layout strategies are swappable per view in the profile without changing the model.

## Validate

```
python3 scripts/validate_views.py
python3 scripts/test_validate_views.py
```

`validate_views.py` checks, per view: identity (view ID preserved, node/element
semantics unchanged), coverage (every selected relation present), geometry (no
unrelated node overlaps, no edge-through-node), and link/accessibility (text
alternative, no absolute dev paths). It writes `profile-evidence.json` and exits
non-zero on any failure. The test file proves the validator catches injected
overlaps and missing relations and that the router avoids obstacle nodes.

## Evidence

`profile-evidence.json` is the machine record; `profile-evidence.md` is the
human-readable record (baseline revision, producer/consumer readiness, blockers).