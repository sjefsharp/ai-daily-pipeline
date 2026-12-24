#!/usr/bin/env python3

from __future__ import annotations

import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import render_views_profile as rvp
import validate_views as vv

MODEL_TEMPLATE = """<?xml version="1.0" encoding="UTF-8"?>
<archimate:model xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:archimate="http://www.archimatetool.com/archimate" name="t" id="id-model-1" version="5.0.0">
  <element xsi:type="archimate:BusinessActor" name="Reader" id="id-e-reader"/>
  <element xsi:type="archimate:BusinessActor" name="Engineer" id="id-e-engineer"/>
  <child xsi:type="archimate:ArchimateDiagramModel" id="id-diag-1">
    <child xsi:type="archimate:DiagramObject" id="id-n1" archimateElement="id-e-reader"><bounds x="0" y="0" width="220" height="90"/></child>
    <child xsi:type="archimate:DiagramObject" id="id-n2" archimateElement="id-e-engineer"><bounds x="400" y="0" width="220" height="90"/></child>
    <child xsi:type="archimate:Connection" id="id-c1" source="id-n1" target="id-n2">
      <start x="110" y="45"/><end x="400" y="45"/>
    </child>
  </child>
</archimate:model>
"""


def _build():
    tmp = tempfile.TemporaryDirectory()
    d = Path(tmp.name)
    model = d / "model.archimate"
    model.write_text(MODEL_TEMPLATE)
    elements, diagrams = rvp.parse_model(model)
    geometry = rvp.build_geometry(diagrams["id-diag-1"], "model-fixed", elements)
    return tmp, d, model, elements, diagrams, geometry


def _check(view_id, diagram, geometry, html, elements):
    return vv.check_view(
        {"id": view_id, "title": "t", "layout": "model-fixed"},
        diagram,
        geometry,
        html,
        elements,
    )


def _failing(checks):
    return {c["check"] for c in checks if c["result"] == "fail"}


def test_clean_geometry_passes_all_checks():
    tmp, _d, _m, elements, diagrams, geometry = _build()
    try:
        checks = _check("id-diag-1", diagrams["id-diag-1"], geometry, "<table/>", elements)
        assert not _failing(checks), [c for c in checks if c["result"] == "fail"]
    finally:
        tmp.cleanup()


def test_injected_unrelated_overlap_is_rejected():
    tmp, _d, _m, elements, diagrams, geometry = _build()
    try:
        geometry["nodes"][1]["x"] = geometry["nodes"][0]["x"]
        geometry["edges"] = []
        checks = _check("id-diag-1", diagrams["id-diag-1"], geometry, "<table/>", elements)
        assert "geometry.no_unrelated_overlap" in _failing(checks)
    finally:
        tmp.cleanup()


def test_missing_selected_relation_is_rejected():
    tmp, _d, _m, elements, diagrams, geometry = _build()
    try:
        geometry["edges"] = []
        checks = _check("id-diag-1", diagrams["id-diag-1"], geometry, "<table/>", elements)
        assert "coverage.selected_relations" in _failing(checks)
    finally:
        tmp.cleanup()


def test_router_avoids_obstacle_nodes():
    nodes = [
        {"id": "a", "x": 0, "y": 0, "width": 100, "height": 60},
        {"id": "b", "x": 300, "y": 0, "width": 100, "height": 60},
        {"id": "obstacle", "x": 150, "y": 10, "width": 120, "height": 60},
    ]
    path = rvp._route_edge(nodes[0], nodes[1], nodes)
    obstacle = next(n for n in nodes if n["id"] == "obstacle")
    for k in range(len(path) - 1):
        assert not vv._segment_hits_rect(path[k], path[k + 1], rvp._rect(obstacle))


def test_render_adapter_leaves_model_untouched():
    tmp, _d, model, _elements, _diagrams, _geometry = _build()
    try:
        before = model.read_text()
        rvp.parse_model(model)
        assert model.read_text() == before
    finally:
        tmp.cleanup()


def main():
    tests = [
        test_clean_geometry_passes_all_checks,
        test_injected_unrelated_overlap_is_rejected,
        test_missing_selected_relation_is_rejected,
        test_router_avoids_obstacle_nodes,
        test_render_adapter_leaves_model_untouched,
    ]
    passed = 0
    for test in tests:
        try:
            test()
            print(f"PASS: {test.__name__}")
            passed += 1
        except AssertionError as e:
            print(f"FAIL: {test.__name__}: {e}")
    print(f"\n{passed}/{len(tests)} tests passed")
    return 0 if passed == len(tests) else 1


if __name__ == "__main__":
    sys.exit(main())