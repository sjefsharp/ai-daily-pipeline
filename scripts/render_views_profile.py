#!/usr/bin/env python3

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

XSI = "{http://www.w3.org/2001/XMLSchema-instance}type"

REPO_ROOT = Path(__file__).resolve().parent.parent


def _safe_repo_path(value, label):
    p = Path(value)
    if p.is_absolute() or ".." in p.parts:
        raise ValueError(f"unsafe {label}: {value}")
    resolved = (REPO_ROOT / value).resolve()
    if not resolved.is_relative_to(REPO_ROOT):
        raise ValueError(f"unsafe {label}: {value}")
    return resolved


def _safe_view_id(value):
    if value in (".", "..") or Path(value).name != value:
        raise ValueError(f"unsafe view id: {value}")
    return value


def _etype(element):
    return element.get(XSI, "")


def _short_type(value):
    return value.split(":")[-1] if ":" in value else value


def parse_model(model):
    root = ET.parse(model).getroot()
    elements = {}
    for el in root.iter():
        ty = _etype(el)
        if ty.startswith("archimate:") and el.get("id") and el.get("name") is not None:
            short = _short_type(ty)
            if short not in {"DiagramObject", "Connection", "ArchimateDiagramModel"}:
                elements[el.get("id")] = {"type": short, "name": el.get("name")}
    diagrams = {}

    def walk(node, current):
        ty = _etype(node)
        if "ArchimateDiagramModel" in ty:
            current = node.get("id")
            diagrams.setdefault(current, {"id": current, "nodes": [], "connections": []})
        elif "DiagramObject" in ty and current is not None:
            b = node.find("bounds")
            size = (
                (float(b.get("x")), float(b.get("y")), float(b.get("width")), float(b.get("height")))
                if b is not None
                else (0.0, 0.0, 120.0, 60.0)
            )
            diagrams[current]["nodes"].append(
                {
                    "id": node.get("id"),
                    "element": node.get("archimateElement"),
                    "x": size[0],
                    "y": size[1],
                    "width": size[2],
                    "height": size[3],
                }
            )
        elif "Connection" in ty and current is not None:
            points = []
            start = node.find("start")
            end = node.find("end")
            if start is not None:
                points.append((float(start.get("x")), float(start.get("y"))))
            for bp in node.findall("bendpoint"):
                points.append((float(bp.get("x")), float(bp.get("y"))))
            if end is not None:
                points.append((float(end.get("x")), float(end.get("y"))))
            diagrams[current]["connections"].append(
                {"id": node.get("id"), "source": node.get("source"), "target": node.get("target"), "points": points}
            )
        for child in list(node):
            walk(child, current)

    walk(root, None)
    return elements, diagrams


def _rect(node):
    return (node["x"], node["y"], node["x"] + node["width"], node["y"] + node["height"])


def _rect_overlap(a, b, eps=0.5):
    ax1, ay1, ax2, ay2 = a["x"], a["y"], a["x"] + a["width"], a["y"] + a["height"]
    bx1, by1, bx2, by2 = b["x"], b["y"], b["x"] + b["width"], b["y"] + b["height"]
    return ax1 < bx2 - eps and bx1 < ax2 - eps and ay1 < by2 - eps and by1 < ay2 - eps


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


def _route_edge(src, tgt, nodes):
    sx, sy = src["x"] + src["width"] / 2, src["y"] + src["height"] / 2
    tx, ty = tgt["x"] + tgt["width"] / 2, tgt["y"] + tgt["height"] / 2
    allowed = {src["id"], tgt["id"]}
    blocked = [_rect(n) for n in nodes if n["id"] not in allowed]

    def clean(path):
        for k in range(len(path) - 1):
            for r in blocked:
                if _segment_hits_rect(path[k], path[k + 1], r):
                    return False
        return True

    candidates = [
        [(sx, sy), (tx, ty)],
        [(sx, sy), (tx, sy), (tx, ty)],
        [(sx, sy), (sx, ty), (tx, ty)],
    ]
    for off in (0, 40, -40, 80, -80, 120, -120):
        candidates.append([(sx, sy), (tx + off, sy), (tx + off, ty), (tx, ty)])
        candidates.append([(sx, sy), (sx, ty + off), (tx, ty + off), (tx, ty)])
    for cand in candidates:
        if clean(cand):
            return cand
    return candidates[0]


def _edge_points(connection, by_node, nodes):
    pts = list(connection["points"])
    if pts:
        return pts
    src = by_node.get(connection["source"])
    tgt = by_node.get(connection["target"])
    if src is None or tgt is None:
        return [(0.0, 0.0), (0.0, 0.0)]
    return _route_edge(src, tgt, nodes)


def _layout_fixed(nodes, connections):
    out_nodes = [dict(n) for n in nodes]
    by_node = {n["id"]: n for n in out_nodes}
    out_edges = []
    for c in connections:
        out_edges.append({**c, "points": _edge_points(c, by_node, out_nodes)})
    return out_nodes, out_edges


def _layout_grid(nodes, connections, cols=4):
    ordered = sorted(nodes, key=lambda n: (n["element"], n["id"]))
    cw, ch, gap = 220.0, 90.0, 40.0
    out_nodes = []
    for i, n in enumerate(ordered):
        r, c = divmod(i, cols)
        out_nodes.append(
            {**n, "x": c * (cw + gap), "y": r * (ch + gap), "width": cw, "height": ch}
        )
    by_node = {n["id"]: n for n in out_nodes}
    out_edges = []
    for c in connections:
        s, t = by_node.get(c["source"]), by_node.get(c["target"])
        if s is None or t is None:
            out_edges.append({**c, "points": [(0.0, 0.0), (0.0, 0.0)]})
            continue
        out_edges.append({**c, "points": _route_edge(s, t, out_nodes)})
    return out_nodes, out_edges


def _layout_cluster(nodes, connections):
    adj = {n["id"]: set() for n in nodes}
    for c in connections:
        adj.setdefault(c["source"], set()).add(c["target"])
        adj.setdefault(c["target"], set()).add(c["source"])
    root = sorted(nodes, key=lambda n: (len(adj.get(n["id"], ())), n["element"], n["id"]))[0]["id"]
    layers = {root: 0}
    order = [root]
    i = 0
    while i < len(order):
        nid = order[i]
        for nb in sorted(adj.get(nid, ())):
            if nb not in layers:
                layers[nb] = layers[nid] + 1
                order.append(nb)
        i += 1
    for n in nodes:
        layers.setdefault(n["id"], 0)
    per_layer = {}
    for n in nodes:
        per_layer.setdefault(layers[n["id"]], []).append(n["id"])
    cw, ch, gap = 220.0, 90.0, 50.0
    out_nodes = []
    for layer, ids in per_layer.items():
        for j, nid in enumerate(sorted(ids)):
            n = next(x for x in nodes if x["id"] == nid)
            out_nodes.append(
                {**n, "x": j * (cw + gap), "y": layer * (ch + gap), "width": cw, "height": ch}
            )
    by_node = {n["id"]: n for n in out_nodes}
    out_edges = []
    for c in connections:
        s, t = by_node.get(c["source"]), by_node.get(c["target"])
        if s is None or t is None:
            out_edges.append({**c, "points": [(0.0, 0.0), (0.0, 0.0)]})
            continue
        out_edges.append({**c, "points": _route_edge(s, t, out_nodes)})
    return out_nodes, out_edges


LAYOUTS = {
    "model-fixed": _layout_fixed,
    "grid": _layout_grid,
    "cluster": _layout_cluster,
}


def build_geometry(diagram, strategy, elements):
    nodes, edges = LAYOUTS[strategy](diagram["nodes"], diagram["connections"])
    by_id = {n["id"]: n for n in diagram["nodes"]}
    for n in nodes:
        binding = by_id.get(n["id"])
        if binding is None or binding.get("element") != n["element"]:
            raise ValueError(f"view node {n['id']} is not bound to a diagram element")
        info = elements.get(n["element"], {"type": "Unknown", "name": n["element"]})
        n["type"] = info["type"]
        n["label"] = info["name"]
    for e in edges:
        e["source_element"] = next((n["element"] for n in nodes if n["id"] == e["source"]), None)
        e["target_element"] = next((n["element"] for n in nodes if n["id"] == e["target"]), None)
        e["points"] = [list(p) for p in e["points"]]
    return {"id": diagram["id"], "layout": strategy, "nodes": nodes, "edges": edges}


def _extents(nodes, edges):
    xs = [n["x"] for n in nodes] + [p[0] for e in edges for p in e["points"]]
    ys = [n["y"] for n in nodes] + [p[1] for e in edges for p in e["points"]]
    xs2 = [n["x"] + n["width"] for n in nodes] + [p[0] for e in edges for p in e["points"]]
    ys2 = [n["y"] + n["height"] for n in nodes] + [p[1] for e in edges for p in e["points"]]
    pad = 40.0
    return (min(xs) - pad, min(ys) - pad, max(xs2) + pad, max(ys2) + pad)


def _svg(geometry):
    x1, y1, x2, y2 = _extents(geometry["nodes"], geometry["edges"])
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x1} {y1} {x2 - x1} {y2 - y1}" '
        f'role="img" aria-label="View {geometry["id"]}">'
    ]
    for e in geometry["edges"]:
        pts = " ".join(f"{x},{y}" for x, y in e["points"])
        parts.append(f'<polyline points="{pts}" fill="none" stroke="#555" stroke-width="1.5"/>')
    for n in geometry["nodes"]:
        parts.append(
            f'<rect x="{n["x"]}" y="{n["y"]}" width="{n["width"]}" height="{n["height"]}" '
            f'fill="#e8eef7" stroke="#335" stroke-width="1.5"><title>{n["label"]} ({n["type"]})</title></rect>'
        )
        parts.append(
            f'<text x="{n["x"] + n["width"] / 2}" y="{n["y"] + n["height"] / 2}" '
            f'text-anchor="middle" dominant-baseline="middle" font-size="12">{n["label"]}</text>'
        )
    parts.append("</svg>")
    return "".join(parts)


def render_html(geometry, profile_view):
    return (
        "<!doctype html><html lang=\"en\"><head><meta charset=\"utf-8\">"
        "<title>"
        + profile_view["title"]
        + "</title></head><body>"
        f"<h1>{profile_view['title']}</h1>"
        f"<p>Audience: {profile_view['audience']}</p>"
        f"<p>Concern: {profile_view['concern']}</p>"
        f"<p>Reading direction: {profile_view['reading_direction']}</p>"
        f"<p>View ID: {geometry['id']} (layout: {geometry['layout']})</p>"
        + _svg(geometry)
        + "<table border=\"1\"><caption>Node and relationship index (text alternative)</caption>"
        "<tr><th>Type</th><th>Name</th><th>ID</th></tr>"
    ) + "".join(
        f"<tr><td>{n['type']}</td><td>{n['label']}</td><td>{n['id']}</td></tr>" for n in geometry["nodes"]
    ) + "</table></body></html>"


def main():
    parser = argparse.ArgumentParser(description="Render the view profile from the model.")
    parser.add_argument("--model", default="model/architecture.archimate")
    parser.add_argument("--profile", default="views/profile.json")
    parser.add_argument("--out", default="views")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    model = _safe_repo_path(args.model, "--model")
    profile_path = _safe_repo_path(args.profile, "--profile")
    profile = json.loads(profile_path.read_text())
    elements, diagrams = parse_model(model)
    out = _safe_repo_path(args.out, "--out")
    html_dir = out / "html"
    geom_dir = out / "geometry"
    if not args.check:
        html_dir.mkdir(parents=True, exist_ok=True)
        geom_dir.mkdir(parents=True, exist_ok=True)

    index_rows = []
    for view in profile["views"]:
        vid = _safe_view_id(view["id"])
        diagram = diagrams.get(vid)
        if diagram is None:
            print(f"error: view {vid} not found in model", file=sys.stderr)
            return 1
        strategy = view.get("layout", "model-fixed")
        if strategy not in LAYOUTS:
            print(f"error: unknown layout strategy {strategy!r} for {vid}", file=sys.stderr)
            return 1
        geometry = build_geometry(diagram, strategy, elements)
        html = render_html(geometry, view)
        committed_geom = geom_dir / (vid + ".json")
        committed_html = html_dir / (vid + ".html")
        if args.check:
            same = True
            if committed_geom.exists() and committed_html.exists():
                same = (
                    json.loads(committed_geom.read_text()) == geometry
                    and committed_html.read_text() == html
                )
            print(f"would write {html_dir / (vid + '.html')} and {geom_dir / (vid + '.json')} "
                  f"{'matches committed' if same else 'DIFFERS from committed'}")
            if not same:
                print(f"error: committed artifact for {vid} does not match a fresh render", file=sys.stderr)
                return 1
        else:
            (html_dir / (vid + ".html")).write_text(html)
            (geom_dir / (vid + ".json")).write_text(json.dumps(geometry, indent=2))
        index_rows.append(f'<li><a href="{vid}.html">{view["title"]}</a> — {view["audience"]}</li>')

    if not args.check:
        index = (
            '<!doctype html><html lang="en"><head><meta charset="utf-8"><title>AI Daily views</title>'
            "</head><body><h1>AI Daily Intelligence — views</h1><ul>"
            + "".join(index_rows)
            + "</ul></body></html>"
        )
        (html_dir / "index.html").write_text(index)
    return 0


if __name__ == "__main__":
    sys.exit(main())