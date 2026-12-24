#!/usr/bin/env python3

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import yaml

import render_views_profile as rvp
from render_views_profile import _rect


def _segment_hits_rect(p1, p2, rect, eps=0.5):
    x1, y1, x2, y2 = rect
    rx1, ry1, rx2, ry2 = x1 - eps, y1 - eps, x2 + eps, y2 + eps
    dx, dy = p2[0] - p1[0], p2[1] - p1[1]
    t0, t1 = 0.0, 1.0
    for p, q in (
        (-dx, p1[0] - rx1),
        (dx, rx2 - p1[0]),
        (-dy, p1[1] - ry1),
        (dy, ry2 - p1[1]),
    ):
        if p == 0:
            if q < 0:
                return False
        else:
            r = q / p
            if p < 0:
                if r > t1:
                    return False
                if r > t0:
                    t0 = r
            else:
                if r < t0:
                    return False
                if r < t1:
                    t1 = r
    return t1 > t0


def _rect_overlap(a, b, eps=0.5):
    ax1, ay1, ax2, ay2 = a["x"], a["y"], a["x"] + a["width"], a["y"] + a["height"]
    bx1, by1, bx2, by2 = b["x"], b["y"], b["x"] + b["width"], b["y"] + b["height"]
    return ax1 < bx2 - eps and bx1 < ax2 - eps and ay1 < by2 - eps and by1 < ay2 - eps


def check_view(view, diagram, geometry, html, elements):
    checks = []

    def record(name, ok, detail):
        checks.append({"check": name, "result": "pass" if ok else "fail", "detail": detail})

    node_ids = {n["id"] for n in geometry["nodes"]}
    diagram_node_ids = {n["id"] for n in diagram["nodes"]}
    record(
        "identity.view_id",
        view["id"] == geometry["id"],
        f"profile id {view['id']} == geometry id {geometry['id']}",
    )
    record(
        "identity.node_set",
        node_ids == diagram_node_ids,
        f"view nodes {len(node_ids)} == diagram nodes {len(diagram_node_ids)}",
    )
    semantic_ok = True
    semantic_detail = "all node elements resolve with matching type/name"
    for n in geometry["nodes"]:
        info = elements.get(n["element"])
        if info is None:
            semantic_ok = False
            semantic_detail = f"node {n['id']} element {n['element']} not in model"
            break
        if info["type"] != n.get("type") or info["name"] != n.get("label"):
            semantic_ok = False
            semantic_detail = f"node {n['id']} type/name altered"
            break
    record("identity.semantics", semantic_ok, semantic_detail)

    diagram_conn_ids = {c["id"] for c in diagram["connections"]}
    edge_ids = {e["id"] for e in geometry["edges"]}
    missing = diagram_conn_ids - edge_ids
    record(
        "coverage.selected_relations",
        not missing,
        f"{len(diagram_conn_ids - edge_ids)} missing of {len(diagram_conn_ids)}",
    )

    connected_pairs = set()
    for e in geometry["edges"]:
        connected_pairs.add(frozenset((e["source"], e["target"])))
    overlaps = []
    nodes = geometry["nodes"]
    for i in range(len(nodes)):
        for j in range(i + 1, len(nodes)):
            a, b = nodes[i], nodes[j]
            if _rect_overlap(a, b) and frozenset((a["id"], b["id"])) not in connected_pairs:
                overlaps.append(f"{a['id']} ~ {b['id']}")
    record("geometry.no_unrelated_overlap", not overlaps, f"{len(overlaps)} overlapping unrelated pair(s)")

    through = []
    for e in geometry["edges"]:
        pts = e["points"]
        allowed = {e["source"], e["target"]}
        hit = False
        for k in range(len(pts) - 1):
            for n in nodes:
                if n["id"] in allowed:
                    continue
                if _segment_hits_rect(pts[k], pts[k + 1], _rect(n)):
                    through.append(f"{e['id']} through {n['id']}")
                    hit = True
                    break
            if hit:
                break
    record("geometry.no_edge_through_node", not through, f"{len(through)} crossing(s)")

    accessible = ("<table" in html) or ("role=" in html) or ("aria-label" in html) or ("<title>" in html)
    record("accessibility.text_alternative", accessible, "text/role/aria/label present")
    bad_links = ("http://localhost" in html) or ("file://" in html)
    record("link.no_absolute_dev_paths", not bad_links, "no localhost/file absolute paths")

    return checks


def main():
    parser = argparse.ArgumentParser(description="Validate rendered views.")
    parser.add_argument("--model", default="model/architecture.archimate")
    parser.add_argument("--profile", default="views/profile.yaml")
    parser.add_argument("--out", default="views")
    args = parser.parse_args()

    profile = yaml.safe_load(Path(args.profile).read_text())
    elements, diagrams = rvp.parse_model(Path(args.model))
    out = Path(args.out)

    results = []
    all_ok = True
    for view in profile["views"]:
        geom_path = out / "geometry" / (view["id"] + ".json")
        html_path = out / "html" / (view["id"] + ".html")
        if not geom_path.exists() or not html_path.exists():
            results.append({"view": view["title"], "checks": [{"check": "presence", "result": "fail", "detail": "missing geometry or html"}]})
            all_ok = False
            continue
        geometry = json.loads(geom_path.read_text())
        html = html_path.read_text()
        checks = check_view(view, diagrams[view["id"]], geometry, html, elements)
        ok = all(c["result"] == "pass" for c in checks)
        all_ok = all_ok and ok
        results.append({"view": view["title"], "id": view["id"], "checks": checks, "result": "pass" if ok else "fail"})

    evidence = {"profile": str(args.profile), "model": str(args.model), "views": results, "result": "pass" if all_ok else "fail"}
    (out / "profile-evidence.json").write_text(json.dumps(evidence, indent=2))
    for r in results:
        print(f"{r['result'].upper():4}  {r['view']}")
        for c in r["checks"]:
            if c["result"] != "pass":
                print(f"        FAIL {c['check']}: {c['detail']}")
    print("RESULT:", "PASS" if all_ok else "FAIL")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())