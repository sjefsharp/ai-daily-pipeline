#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
import sys
import urllib.parse
from html.parser import HTMLParser
from pathlib import Path


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links = []

    def handle_starttag(self, tag, attrs):
        for attr, value in attrs:
            if attr in ("href", "src") and value:
                self.links.append((tag, attr, value))


def _resolve_target(basepath, page_rel, href):
    base = basepath.rstrip("/") + "/"
    page_url = base + page_rel
    resolved = urllib.parse.urljoin(page_url, href)
    parsed = urllib.parse.urlparse(resolved)
    if parsed.scheme and parsed.scheme not in ("", "file"):
        return ("external", None)
    path = parsed.path
    if not path.startswith(base):
        return ("escape", None)
    within = path[len(base):]
    within = within.split("#", 1)[0].split("?", 1)[0]
    if within in ("", "/"):
        within = "index.html"
    return ("internal", within)


def _has_fragment(target_path, fragment):
    try:
        text = target_path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return False
    for m in re.finditer(r'id=[\'"]([^\'"]+)[\'"]', text):
        if m.group(1) == fragment:
            return True
    return False


def _fragment_of(basepath, page_rel, href):
    resolved = urllib.parse.urljoin(basepath.rstrip("/") + "/" + page_rel, href)
    return urllib.parse.urlparse(resolved).fragment


def validate_site(site_dir, basepath):
    site_dir = Path(site_dir).resolve()
    results = []
    ok = True

    for page in sorted(site_dir.rglob("*.html")):
        page_rel = str(page.relative_to(site_dir))
        parser = LinkParser()
        parser.feed(page.read_text(encoding="utf-8", errors="replace"))
        for _tag, _attr, href in parser.links:
            kind, resolved = _resolve_target(basepath, page_rel, href)
            if kind == "external":
                results.append(
                    {
                        "page": page_rel,
                        "link": href,
                        "target": None,
                        "status": "external",
                        "reason": "external or non-file scheme",
                    }
                )
                continue
            if kind == "escape":
                results.append(
                    {
                        "page": page_rel,
                        "link": href,
                        "target": resolved,
                        "status": "fail",
                        "reason": "relative link escapes the publication basepath",
                    }
                )
                ok = False
                continue

            target_path = site_dir / resolved
            try:
                target_path.resolve().relative_to(site_dir)
            except ValueError:
                results.append(
                    {
                        "page": page_rel,
                        "link": href,
                        "target": resolved,
                        "status": "fail",
                        "reason": "link escapes the publication basepath",
                    }
                )
                ok = False
                continue

            if not target_path.exists():
                results.append(
                    {
                        "page": page_rel,
                        "link": href,
                        "target": resolved,
                        "status": "fail",
                        "reason": "missing target",
                    }
                )
                ok = False
                continue

            if target_path.suffix.lower() == ".md":
                results.append(
                    {
                        "page": page_rel,
                        "link": href,
                        "target": resolved,
                        "status": "ok",
                        "reason": "canonical source document",
                    }
                )
                continue

            fragment = _fragment_of(basepath, page_rel, href)
            if target_path.suffix.lower() == ".html" and fragment:
                if not _has_fragment(target_path, fragment):
                    results.append(
                        {
                            "page": page_rel,
                            "link": href,
                            "target": resolved,
                            "status": "fail",
                            "reason": f"fragment #{fragment} not present in target",
                        }
                    )
                    ok = False
                    continue

            results.append(
                {
                    "page": page_rel,
                    "link": href,
                    "target": resolved,
                    "status": "ok",
                    "reason": "resolves within publication basepath",
                }
            )

    return ok, results


def main():
    parser = argparse.ArgumentParser(description="Validate publication links against a basepath.")
    parser.add_argument("site_dir")
    parser.add_argument("basepath")
    args = parser.parse_args()

    ok, results = validate_site(args.site_dir, args.basepath)
    for r in results:
        print(f"{r['status'].upper():6}  {r['page']} <- {r['link']} -> {r['target']}  ({r['reason']})")
    print(f"{'PASS' if ok else 'FAIL'}: {sum(1 for r in results if r['status']=='ok')} ok, {sum(1 for r in results if r['status']!='ok' and r['status']!='external')} failing, {sum(1 for r in results if r['status']=='external')} external")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())