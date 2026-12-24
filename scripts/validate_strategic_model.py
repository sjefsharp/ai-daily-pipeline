#!/usr/bin/env python3

from __future__ import annotations

import argparse
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

XSI = "{http://www.w3.org/2001/XMLSchema-instance}"
ARCH = "{http://www.archimatetool.com/archimate}"

ALLOWED_ELEMENT_TYPES = {
    "Stakeholder","Driver","Assessment","Goal","Outcome","Principle","Requirement",
    "Constraint","Meaning","Value","Resource","Capability","ValueStream",
    "CourseOfAction","BusinessActor","BusinessRole","BusinessService",
    "BusinessProcess","BusinessFunction","BusinessEvent","BusinessInteraction",
    "BusinessInterface","BusinessCollaboration","BusinessObject",
    "ApplicationComponent",
    "ApplicationService","ApplicationProcess","ApplicationFunction",
    "ApplicationEvent","ApplicationInteraction","ApplicationInterface",
    "ApplicationCollaboration","Node","Device","SystemSoftware",
    "TechnologyCollaboration","TechnologyFunction","TechnologyService",
    "TechnologyEvent","TechnologyInteraction","TechnologyInterface",
    "TechnologyProcess","Artifact","Contract","DataObject","Deliverable",
    "Gap","Grouping","Location","Material","Plateau","Path","Product",
    "Representation","WorkPackage","AccessPoint","CommunicationNetwork",
    "DistributionNetwork","Equipment","Facility","Junction","Material",
}

ALLOWED_RELATIONSHIP_TYPES = {
    "Access","Aggregation","Assignment","Association","Composition","Flow",
    "Influence","Realization","Serving","Specialization","Triggering",
}

TRACEABLE_TYPES = {"Goal","Driver","Principle","Outcome","Requirement","Constraint"}
STRATEGIC_ENDPOINTS = {"Goal","Driver","Principle"}

ENDPOINT_RULES = {
    "Serving": {"source": {"ApplicationComponent","ApplicationService","BusinessService","BusinessActor","BusinessProcess","ApplicationProcess"},
                "target": {"BusinessProcess","BusinessService","BusinessActor","BusinessFunction"}},
    "Realization": {"source": {"ApplicationComponent","BusinessProcess","ApplicationService","WorkPackage"},
                   "target": {"ApplicationService","BusinessService","Deliverable"}},
    "Access": {"source": {"ApplicationComponent","BusinessProcess","ApplicationService","BusinessActor","BusinessRole"},
              "target": {"DataObject","BusinessObject","Resource"}},
    "Assignment": {"source": {"BusinessRole","BusinessActor","ApplicationComponent"},
                 "target": {"BusinessProcess","BusinessFunction","BusinessRole","BusinessActor"}},
    "Flow": {"source": {"BusinessObject","BusinessProcess","DataObject","BusinessFunction"},
           "target": {"BusinessProcess","BusinessObject","DataObject","BusinessFunction"}},
    "Influence": {"source": None, "target": None},
}
def norm_rel(t: str) -> str:
    return t[:-len("Relationship")] if t.endswith("Relationship") else t

MISSION_VISION_TYPES = {"Mission", "Vision"}

def parse_frontmatter(path: Path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---", 4)
    if end == -1:
        return {}, text
    block = text[4:end]
    meta: dict[str, object] = {}
    current_list_key: str | None = None
    for raw in block.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("- ") and current_list_key is not None and isinstance(meta.get(current_list_key), list):
            meta[current_list_key].append(line[2:].strip().strip("\"'"))
            continue
        current_list_key = None
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if value == "":
            meta[key] = []
            current_list_key = key
            continue
        if value.startswith("[") and value.endswith("]"):
            meta[key] = [v.strip().strip("\"'") for v in value[1:-1].split(",") if v.strip()]
        elif value.lower() in ("true", "false"):
            meta[key] = value.lower() == "true"
        elif (value.startswith('"') and value.endswith('"')) or (value.startswith("'") and value.endswith("'")):
            meta[key] = value[1:-1]
        else:
            meta[key] = value
    return meta, text[end + 4:]

def section_content(body: str, heading: str) -> str:
    target = "## " + heading
    lines = body.splitlines()
    start = -1
    for i, line in enumerate(lines):
        if line.strip() == target:
            start = i + 1
            break
    if start == -1:
        return ""
    parts = []
    for line in lines[start:]:
        if line.strip().startswith("## "):
            break
        parts.append(line)
    return "\n".join(parts).strip()

def parse_model(path: Path, errors: list[str]):
    tree = ET.parse(path)
    root = tree.getroot()
    elements: dict[str, dict] = {}
    relationships: dict[str, dict] = {}
    for el in root.iter():
        type_attr = el.get(XSI + "type")
        if not type_attr:
            continue
        local = type_attr.rsplit(":", 1)[-1]
        if local in {"ArchimateDiagramModel", "DiagramObject", "Connection", "Folder"}:
            continue
        eid = el.get("id")
        if not eid:
            continue
        props = {p.get("key"): p.get("value", "") for p in el.findall("property")}
        doc_el = el.find("documentation")
        documentation = doc_el.text.strip() if doc_el is not None and doc_el.text else ""
        if local.endswith("Relationship"):
            if eid in relationships:
                errors.append(f"Duplicate relationship ID {eid!r}")
                continue
            relationships[eid] = {
                "id": eid,
                "name": el.get("name") or "",
                "type": local,
                "source": el.get("source"),
                "target": el.get("target"),
                "properties": props,
                "documentation": documentation,
            }
        else:
            if eid in elements:
                errors.append(f"Duplicate element ID {eid!r}")
                continue
            if local not in ALLOWED_ELEMENT_TYPES:
                errors.append(f"Unknown element type {local!r} for element {eid!r}")
            elements[eid] = {
                "id": eid,
                "name": el.get("name") or "",
                "type": local,
                "properties": props,
                "documentation": documentation,
            }
    return elements, relationships

def load_docs(docs_dir: Path, root: Path, errors: list[str]):
    docs: dict[str, dict] = {}
    if not docs_dir.exists():
        errors.append(f"Documentation directory does not exist: {docs_dir}")
        return docs
    root = root.resolve()
    for path in sorted(docs_dir.rglob("*.md")):
        abs_path = path if path.is_absolute() else Path.cwd() / path
        rel = abs_path.relative_to(root).as_posix()
        meta, body = parse_frontmatter(abs_path)
        docs[rel] = {"path": rel, "meta": meta, "body": body}
    return docs

def validate(elements, relationships, docs, root, strict, require_mission_vision, errors, warnings):
    element_docs: dict[str, str] = {}
    relationship_docs: dict[str, str] = {}
    mission_vision_docs: list[str] = []

    for rel, info in docs.items():
        meta = info["meta"]
        aid = meta.get("archimate_id")
        dt = meta.get("document_type")
        if dt in MISSION_VISION_TYPES:
            mission_vision_docs.append(rel)
            continue
        if aid:
            if dt == "Relationship":
                if aid in relationship_docs:
                    errors.append(f"Duplicate relationship document ID {aid!r}: {relationship_docs[aid]} and {rel}")
                    continue
                relationship_docs[aid] = rel
                continue
            if aid in element_docs:
                errors.append(f"Duplicate element document ID {aid!r}: {element_docs[aid]} and {rel}")
                continue
            element_docs[aid] = rel

    doc_owner: dict[str, str] = {}
    for eid, element in elements.items():
        props = element["properties"]
        doc_prop = props.get("document")
        if not doc_prop:
            errors.append(f"Element {eid!r} ({element['type']}) has no canonical document property")
            continue
        if Path(doc_prop).is_absolute():
            errors.append(f"Element {eid!r} document path must be repository-relative, not absolute: {doc_prop}")
            continue
        target = root / doc_prop
        if doc_prop not in docs:
            errors.append(f"Element {eid!r} references missing document {doc_prop}")
            continue
        doc = docs[doc_prop]
        meta = doc["meta"]
        if meta.get("archimate_id") != eid:
            errors.append(f"Element {eid!r} document {doc_prop} has archimate_id {meta.get('archimate_id')!r}")
        if meta.get("type") != element["type"]:
            errors.append(f"Element {eid!r} document {doc_prop} type {meta.get('type')!r} does not match model type {element['type']!r}")
        if meta.get("document_type") != "Element":
            errors.append(f"Element document {doc_prop} must have document_type Element")
        if doc_prop in doc_owner:
            errors.append(f"Document {doc_prop} is assigned to both element {doc_owner[doc_prop]} and element {eid}")
        else:
            doc_owner[doc_prop] = eid

    for rid, relationship in relationships.items():
        props = relationship["properties"]
        doc_prop = props.get("document")
        if not doc_prop:
            errors.append(f"Relationship {rid!r} ({relationship['type']}) has no canonical document property")
            continue
        if Path(doc_prop).is_absolute():
            errors.append(f"Relationship {rid!r} document path must be repository-relative, not absolute: {doc_prop}")
            continue
        if doc_prop not in docs:
            errors.append(f"Relationship {rid!r} references missing document {doc_prop}")
            continue
        doc = docs[doc_prop]
        meta = doc["meta"]
        if meta.get("archimate_id") != rid:
            errors.append(f"Relationship {rid!r} document {doc_prop} has archimate_id {meta.get('archimate_id')!r}")
        if meta.get("document_type") != "Relationship":
            errors.append(f"Relationship document {doc_prop} must have document_type Relationship")
        if norm_rel(meta.get("type")) != norm_rel(relationship["type"]):
            errors.append(f"Relationship {rid!r} document {doc_prop} type {meta.get('type')!r} does not match model type {relationship['type']!r}")
        if meta.get("source") != relationship["source"]:
            errors.append(f"Relationship {rid!r} document {doc_prop} source does not match model")
        if meta.get("target") != relationship["target"]:
            errors.append(f"Relationship {rid!r} document {doc_prop} target does not match model")
        rationale = section_content(doc["body"], "Semantic rationale")
        if not rationale:
            errors.append(f"Relationship document {doc_prop} is missing semantic rationale")
        if doc_prop in doc_owner:
            errors.append(f"Document {doc_prop} is assigned to both element {doc_owner[doc_prop]} and relationship {rid}")
        else:
            doc_owner[doc_prop] = rid
        if norm_rel(relationship["type"]) not in ALLOWED_RELATIONSHIP_TYPES:
            errors.append(f"Relationship {rid!r} uses unknown type {relationship['type']!r}")
        if norm_rel(relationship["type"]) == "Association":
            warnings.append(f"Relationship {rid!r} uses generic Association; confirm a precise ArchiMate relationship applies")
        if relationship["source"] not in elements:
            errors.append(f"Relationship {rid!r} source {relationship['source']!r} does not exist")
        if relationship["target"] not in elements:
            errors.append(f"Relationship {rid!r} target {relationship['target']!r} does not exist")

    for aid, rel in element_docs.items():
        if aid not in elements:
            errors.append(f"Element document {rel} references missing element {aid}")
    for aid, rel in relationship_docs.items():
        if aid not in relationships:
            errors.append(f"Relationship document {rel} references missing relationship {aid}")

    if require_mission_vision:
        mv_types = {docs[rel]["meta"].get("document_type") for rel in mission_vision_docs}
        if "Mission" not in mv_types:
            errors.append("No Mission document found (--require-mission-vision)")
        if "Vision" not in mv_types:
            errors.append("No Vision document found (--require-mission-vision)")

    approved_mv = 0
    for rel in mission_vision_docs:
        meta = docs[rel]["meta"]
        approved = str(meta.get("approved", "")).lower()
        status = str(meta.get("status", "")).lower()
        if approved == "yes" and status == "approved":
            approved_mv += 1
        else:
            errors.append(
                f"Mission/Vision document {rel!r} is not approved "
                f"(approved={meta.get('approved')!r}, status={meta.get('status')!r})"
            )
    for eid, element in elements.items():
        if element["type"] not in TRACEABLE_TYPES:
            continue
        doc_rel = element["properties"].get("document")
        if not doc_rel or doc_rel not in docs:
            continue
        meta = docs[doc_rel]["meta"]
        approved = str(meta.get("approved", "")).lower()
        status = str(meta.get("status", "")).lower()
        if approved == "yes" and status == "approved":
            continue
        errors.append(
            f"Element {eid!r} ({element['type']}) document {doc_rel!r} is not approved "
            f"(approved={meta.get('approved')!r}, status={meta.get('status')!r})"
        )
    if not mission_vision_docs or approved_mv == 0:
        errors.append("Approval gap: no approved Mission/Vision document exists for strategic traceability")
    for eid in TRACEABLE_TYPES and {eid for eid, e in elements.items() if e["type"] in TRACEABLE_TYPES}:
        element = elements[eid]
        doc_rel = element["properties"].get("document")
        if not doc_rel or doc_rel not in docs:
            continue
        derived = docs[doc_rel]["meta"].get("derived_from", [])
        if isinstance(derived, str):
            derived = [derived]
        if not any(d in mission_vision_docs for d in derived):
            errors.append(f"Element {eid!r} ({element['type']}) has no derived_from link to a Mission/Vision document")

    graph: dict[str, set[str]] = {eid: set() for eid in elements}
    for rid, relationship in relationships.items():
        src = relationship["source"]
        tgt = relationship["target"]
        if src in elements and tgt in elements:
            graph.setdefault(src, set()).add(tgt)
            graph.setdefault(tgt, set()).add(src)

    check_endpoint_compatibility(elements, relationships, errors)

    endpoints = {eid for eid, e in elements.items() if e["type"] in STRATEGIC_ENDPOINTS}
    for eid, element in elements.items():
        if element["type"] not in {"Requirement", "Constraint"}:
            continue
        if not endpoints:
            errors.append(f"{element['type']} {eid!r} cannot trace to strategic intent: no Goal/Driver/Principle exists")
            continue
        seen = {eid}
        stack = [eid]
        reached = False
        while stack:
            cur = stack.pop()
            if cur in endpoints:
                reached = True
                break
            for nb in graph.get(cur, set()):
                if nb not in seen:
                    seen.add(nb)
                    stack.append(nb)
        if not reached:
            errors.append(f"{element['type']} {eid!r} has no path to an approved Goal/Driver/Principle")

def check_endpoint_compatibility(elements, relationships, errors):
    for rid, relationship in relationships.items():
        rule = ENDPOINT_RULES.get(norm_rel(relationship["type"]))
        if rule is None:
            continue
        src = elements.get(relationship["source"])
        tgt = elements.get(relationship["target"])
        if src is None or tgt is None:
            continue
        if rule["source"] is None or rule["target"] is None:
            continue
        if src["type"] not in rule["source"] or tgt["type"] not in rule["target"]:
            errors.append(
                f"Relationship {rid!r} ({relationship['type']}) endpoints "
                f"{src['type']}->{tgt['type']} are not compatible with this relationship type"
            )

def check_business_application_traceability(elements, relationships, docs, errors):

    business_application_types = {
        "BusinessActor","BusinessRole","BusinessService","BusinessProcess",
        "BusinessFunction","BusinessEvent","BusinessInteraction",
        "BusinessInterface","BusinessCollaboration","BusinessObject",
        "ApplicationComponent","ApplicationService","ApplicationProcess",
        "ApplicationFunction","ApplicationEvent","ApplicationInteraction",
        "ApplicationInterface","ApplicationCollaboration","DataObject",
    }
    targets = {"Requirement","Constraint","Goal","Driver","Principle"}
    graph: dict[str, set[str]] = {eid: set() for eid in elements}
    for relationship in relationships.values():
        src = relationship["source"]
        tgt = relationship["target"]
        if src in elements and tgt in elements:
            graph.setdefault(src, set()).add(tgt)
            graph.setdefault(tgt, set()).add(src)

    def reaches(start: str) -> bool:
        seen = {start}
        stack = [start]
        while stack:
            cur = stack.pop()
            if elements[cur]["type"] in targets:
                return True
            for nb in graph.get(cur, set()):
                if nb not in seen:
                    seen.add(nb)
                    stack.append(nb)
        return False

    for eid, element in elements.items():
        if element["type"] not in business_application_types:
            continue
        doc_rel = element["properties"].get("document")
        if not doc_rel or doc_rel not in docs:
            continue
        derived = docs[doc_rel]["meta"].get("derived_from", [])
        if isinstance(derived, str):
            derived = [derived]
        if not derived:
            errors.append(f"Business/Application element {eid!r} ({element['type']}) has no derived_from target")
        for target in derived:
            if target not in docs:
                errors.append(f"Business/Application element {eid!r} ({element['type']}) derived_from target {target!r} does not exist")
        if not reaches(eid):
            errors.append(f"Business/Application element {eid!r} ({element['type']}) has no path to a Requirement, Constraint, Goal, Driver, or Principle")

def check_view_references(model: Path, elements: dict, relationships: dict, errors: list[str], warnings: list[str]) -> None:

    tree = ET.parse(model)

    def check_diagram_objects(parent):
        for child in parent.findall("child"):
            if child.get(XSI + "type") != "archimate:DiagramObject":

                check_diagram_objects(child)
                continue
            elem_id = child.get("archimateElement")
            if elem_id and elem_id not in elements:
                errors.append(f"View {view_name!r} references missing element {elem_id!r}")

            check_diagram_objects(child)

    for view in tree.getroot().iter():
        if view.get(XSI + "type") != "archimate:ArchimateDiagramModel":
            continue
        view_name = view.get("name") or view.get("id") or "view"
        check_diagram_objects(view)
        for conn in view.iter("sourceConnection"):
            if conn.get(XSI + "type") != "archimate:Connection":
                continue
            rel_id = conn.get("archimateRelationship")
            if rel_id and rel_id not in relationships:
                errors.append(f"View {view_name!r} references missing relationship {rel_id!r}")

def check_markdown_links(docs_dir: Path, root: Path, errors: list[str]) -> None:

    if not docs_dir.exists():
        return
    link_re = re.compile(r"\[([^\]]*)\]\(([^)]+)\)")
    for path in sorted(docs_dir.rglob("*.md")):
        base = path.parent
        text = path.read_text(encoding="utf-8")
        for _label, target in link_re.findall(text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = target.split("#", 1)[0]
            if not target:
                continue
            target_path = (base / target).resolve()
            try:
                target_path.relative_to(root.resolve())
            except ValueError:
                errors.append(f"{path} links outside repository root: {target}")
                continue
            if not target_path.exists():
                errors.append(f"{path} has broken link {target!r} -> {target_path}")

def localize_tree(root: Path) -> None:

    replacements = [
        ("<!-- Gegenereerd door `archi render` — niet handmatig bewerken -->",
         "<!-- Generated by `archi render` — do not edit manually -->"),
        ('<html lang="nl">', '<html lang="en">'),
        (">Motivatie</span>", ">Motivation</span>"),
        ("beïnvloedt of realiseert", "influences or realizes"),
        ("overige relatie", "other relationship"),
        ("Bedrijf", "Business"),
        ("Applicatie", "Application"),
        ("Gegenereerd uit `model/architecture.archimate`. Deze bestanden worden gegenereerd door `archi render`; bewerk ze niet handmatig.",
         "Views generated from `model/architecture.archimate`. These files are generated by `archi render`; do not edit them manually."),
        ("*Gegenereerd uit `model/architecture.archimate` — pijlstijlen: `--o` bevat (aggregatie/compositie), `-.->` gestippeld (beïnvloedt/realiseert), `-->` overig.*",
         "*Generated from `model/architecture.archimate` — line styles: `--o` contains (aggregation/composition), `-.->` dashed (influences/realizes), `-->` other.*"),
        ('text="Alle views"', 'text="All views"'),
        ('<p class="doc">Views gegenereerd uit <code>model/architecture.archimate</code>, met de layout zoals die in het model is vastgelegd.</p>',
         '<p class="doc">Views generated from <code>model/architecture.archimate</code>, with the layout fixed in the model.</p>'),
        (" elementen, ", " elements, "),
        (" elementen · ", " elements · "),
        (" getekende verbindingen", " drawn connections"),
        (" verbindingen", " connections"),
        (" gegenereerd uit ", " generated from "),
        (" vastgelegd.", " fixed."),
    ]
    leftover_dutch = (
        "Gegenereerd", "Gerenderde", "bewerk", "Motivatie", "beïnvloedt",
        "pijlstijlen", "aggregatie", "compositie", "gestippeld", "overig",
        'lang="nl"', "Alle", "elementen", "verbindingen", "getekende",
        "gegenereerd", "vastgelegd",
    )
    for path in sorted(root.rglob("*")):
        if path.is_file() and path.suffix in {".md", ".html"}:
            text = path.read_text(encoding="utf-8")
            for old, new in replacements:
                text = text.replace(old, new)
            leftover = [word for word in leftover_dutch if word in text]
            if leftover:
                errors.append(f"Untranslated Dutch text remains in {path}: {', '.join(sorted(set(leftover)))}")
                return
            path.write_text(text, encoding="utf-8")

def check_generated(model: Path, generated: Path, errors: list[str]):
    tmp = Path(tempfile.mkdtemp(prefix="archi-render-check-"))
    try:

        try:
            model_path = model.resolve(strict=True)
            model_path.relative_to(Path.cwd().resolve())
            if not model_path.is_file() or model_path.suffix != ".archimate":
                raise ValueError("Expected an ArchiMate model file")
        except (OSError, ValueError):
            errors.append("Model path must identify an existing .archimate file within the repository")
            return
        result = subprocess.run(
            ["archi", f"--model={model_path}", "render", "--out", str(tmp)],
            text=True,
            capture_output=True,
        )
        if result.returncode != 0:
            errors.append(f"archi render failed: {result.stderr.strip() or result.stdout.strip()}")
            return

        localize_tree(tmp)
        generated_md = {}
        if generated.exists():
            for p in generated.rglob("*.md"):
                generated_md[p.relative_to(generated).as_posix()] = p.read_text(encoding="utf-8")
        rendered_md = {}
        for p in tmp.rglob("*.md"):
            rendered_md[p.relative_to(tmp).as_posix()] = p.read_text(encoding="utf-8")
        if set(generated_md) != set(rendered_md):
            errors.append(f"Generated view set mismatch: committed {sorted(generated_md)}, rendered {sorted(rendered_md)}")
            return
        for name in generated_md:
            if generated_md[name] != rendered_md[name]:
                errors.append(f"Generated view {name} is stale; re-run archi render")
    finally:
        import shutil
        shutil.rmtree(tmp, ignore_errors=True)

def main() -> int:
    parser = argparse.ArgumentParser(description="Validate ArchiMate strategic model and canonical documentation.")
    parser.add_argument("--model", required=True, help="Path to the .archimate model")
    parser.add_argument("--docs", required=True, help="Documentation directory")
    parser.add_argument("--root", default=".", help="Repository root for relative paths")
    parser.add_argument("--strict", action="store_true", help="Treat warnings as failures")
    parser.add_argument("--require-mission-vision", action="store_true", help="Require Mission and Vision documents")
    parser.add_argument("--check-generated", default=None, help="Directory with generated views to compare")
    parser.add_argument("--check-links", action="store_true", help="Check local Markdown links in docs resolve")
    parser.add_argument("--check-views", action="store_true", help="Check view references to model content")
    args = parser.parse_args()

    errors: list[str] = []
    warnings: list[str] = []

    model = Path(args.model)
    docs_dir = Path(args.docs)
    root = Path(args.root)

    if not model.exists():
        errors.append(f"Model not found: {model}")
    elements, relationships = parse_model(model, errors)
    docs = load_docs(docs_dir, root, errors)
    validate(elements, relationships, docs, root, args.strict, args.require_mission_vision, errors, warnings)
    check_business_application_traceability(elements, relationships, docs, errors)
    if args.check_links:
        check_markdown_links(docs_dir, root, errors)
    if args.check_views:
        check_view_references(model, elements, relationships, errors, warnings)
    if args.check_generated:
        check_generated(model, Path(args.check_generated), errors)

    if errors:
        for e in errors:
            print(f"ERROR: {e}")
    if warnings:
        for w in warnings:
            print(f"WARN: {w}")
    if errors:
        print(f"FAIL: {len(errors)} error(s), {len(warnings)} warning(s)")
        return 1
    if warnings and args.strict:
        print(f"FAIL: {len(warnings)} warning(s) treated as failures")
        return 1
    if warnings:
        print(f"OK with {len(warnings)} warning(s)")
        return 0
    print("OK: strategic model and canonical documentation are consistent")
    return 0

if __name__ == "__main__":
    sys.exit(main())
