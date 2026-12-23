#!/usr/bin/env python3
import json
import os
import re
import subprocess
import sys
from pathlib import Path

errors = []

def check(condition, message):
    if not condition:
        errors.append(message)

title = os.environ.get("PR_TITLE", "")
body = os.environ.get("PR_BODY", "")
head_ref = os.environ.get("HEAD_REF", "")
base_sha = os.environ.get("BASE_SHA", "")
head_sha = os.environ.get("HEAD_SHA", "")
base_ref = os.environ.get("BASE_REF", "")
default_branch = os.environ.get("DEFAULT_BRANCH", "")
event_name = os.environ.get("EVENT_NAME") or os.environ.get("GITHUB_EVENT_NAME", "")
is_pr = event_name == "pull_request"

commit_re = re.compile(
    r"^(feat|fix|docs|style|refactor|perf|test|build|ci|chore|revert)"
    r"(\([a-z0-9.-]+\))?!?: .+"
)
branch_re = re.compile(
    r"^(?:main|master|develop"
    r"|(?:feature|feat|bugfix|fix|hotfix|release|chore|ai|copilot|cursor|claude|codex)"
    r"/[a-z0-9]+(?:[.-][a-z0-9]+)*)$"
)

catalog_path = Path(__file__).resolve().parent.parent / "assets" / "gitmojis.json"
try:
    catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
except (OSError, json.JSONDecodeError) as exc:
    print(f"Cannot load gitmoji catalog: {exc}")
    sys.exit(1)

gitmoji_codes = {item["code"] for item in catalog.get("gitmojis", [])}
gitmoji_emojis = {item["emoji"] for item in catalog.get("gitmojis", [])}
gitmoji_code_pattern = "|".join(re.escape(code) for code in sorted(gitmoji_codes, key=len, reverse=True))
gitmoji_emoji_pattern = "|".join(re.escape(emoji) for emoji in sorted(gitmoji_emojis, key=len, reverse=True))
gitmoji_re = re.compile(
    rf"^\s*(?P<gitmoji>(?:{gitmoji_code_pattern}|{gitmoji_emoji_pattern}))\s*(?P<rest>.*)$",
    re.UNICODE,
)

def check_commit(message):
    match = gitmoji_re.match(message)
    gitmoji = match.group("gitmoji") if match else None
    rest = match.group("rest") if match else message
    if not commit_re.match(rest):
        return False, f"Commit message does not follow Conventional Commits: {message!r}"
    if gitmoji is None:
        return True, ""
    return True, ""

def split_gitmoji(text):
    match = gitmoji_re.match(text)
    if match:
        return match.group("rest"), match.group("gitmoji")
    return text, None

def has_mermaid_section(body):
    in_diagram_section = False
    for line in body.splitlines():
        if re.match(r"^#{1,6}\s+", line):
            in_diagram_section = bool(re.search(r"diagram", line, re.IGNORECASE))
        elif in_diagram_section and "```mermaid" in line:
            return True
    return False

RISK_SCALES = {"Low", "Medium", "High"}
RISK_FIELDS = {
    "### Risk classification": ["Classification:", "Rationale:"],
    "### Likelihood": ["Scale:", "Basis:"],
    "### Impact severity": ["Scale:", "Basis:"],
    "### Concrete potential damage": ["If this fails:"],
    "### Mitigations": [],
    "### Residual risk and uncertainty": ["Residual:", "Uncertainty:"],
    "### Confidence and evidence": ["Confidence:", "Evidence:"],
    "### Related issues and closing references": ["Issues:", "Closes:"],
    "### Validation results": [],
    "### Applicable visual evidence": [],
}

PLACEHOLDER_RE = re.compile(r"^<!--.*-->$|^-?$|^-$|^none?$", re.MULTILINE | re.IGNORECASE | re.DOTALL)

def _extract_section(body, heading):

    lines = body.splitlines()
    start = None
    for i, line in enumerate(lines):
        if re.match(rf"^{re.escape(heading)}\s*$", line, re.IGNORECASE):
            start = i
            break
    if start is None:
        return ""
    end = len(lines)
    for j in range(start + 1, len(lines)):
        if re.match(r"^#{1,6}\s+", lines[j]):
            end = j
            break
    return "\n".join(lines[start:end])

def _field_value(section_text, field_label):

    pattern = re.compile(rf"{re.escape(field_label)}\s*(.+)$", re.MULTILINE)
    match = pattern.search(section_text)
    if not match:
        return None
    value = match.group(1).strip()

    value = re.sub(r"<!--.*?-->", "", value, flags=re.DOTALL).strip()

    value = re.sub(r"^\*\*(.*?)\*\*\s*$", r"\1", value)
    value = re.sub(r"\*\*(.*?)\*\*$", r"\1", value)
    return value if value else None

def _is_risk_scale(value):
    return bool(value) and value.strip().lower() in {s.lower() for s in RISK_SCALES}

def check_valid_risk_contract(body):

    for heading, fields in RISK_FIELDS.items():
        section = _extract_section(body, heading)
        check(bool(section.strip()), f"PR body risk contract is missing section: {heading}")
        if not section.strip():
            continue
        for field in fields:
            value = _field_value(section, field)
            check(
                bool(value),
                f"PR body risk field is missing or placeholder: {heading} -> {field}",
            )

        if not fields:
            content_lines = []
            for ln in section.splitlines()[1:]:
                stripped = ln.strip()
                if not stripped:
                    continue

                stripped = re.sub(r"^[-*]\s+", "", stripped)
                stripped = re.sub(r"^\d+\.\s+", "", stripped)

                if re.match(r"^<!--.*-->\s*$", stripped, re.DOTALL):
                    continue
                content_lines.append(ln)
            check(
                bool(content_lines),
                f"PR body risk section has no content: {heading}",
            )

    classification = _field_value(_extract_section(body, "### Risk classification"), "Classification:")
    likelihood = _field_value(_extract_section(body, "### Likelihood"), "Scale:")
    impact = _field_value(_extract_section(body, "### Impact severity"), "Scale:")
    confidence = _field_value(_extract_section(body, "### Confidence and evidence"), "Confidence:")

    for name, value in [
        ("Classification", classification),
        ("Likelihood Scale", likelihood),
        ("Impact severity Scale", impact),
        ("Confidence", confidence),
    ]:
        check(_is_risk_scale(value), f"PR body risk {name} must be Low/Medium/High, got: {value!r}")

    if _is_risk_scale(classification) and _is_risk_scale(likelihood) and _is_risk_scale(impact):
        def rank(scale):
            return {"low": 0, "medium": 1, "high": 2}[scale.strip().lower()]

        combo = (rank(likelihood), rank(impact))

        expected = "High" if combo == (2, 2) else ("Low" if combo == (0, 0) else "Medium")
        check(
            classification.strip().lower() == expected.lower(),
            f"PR body risk classification {classification!r} inconsistent with "
            f"likelihood={likelihood!r} impact={impact!r}; expected {expected}",
        )

CLOSING_KEYWORD_RE = re.compile(
    r"\b(close|closes|closed|fix|fixes|fixed|resolve|resolves|resolved):?\s*$",
    re.IGNORECASE,
)
ISSUE_REF_RE = re.compile(r"(?:([A-Za-z0-9_.-]+)/)?#(\d+)")
ISSUE_URL_RE = re.compile(
    r"https?://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+/issues/(\d+)",
    re.IGNORECASE,
)


def check_closing_references(body):
    section = _extract_section(body, "### Related issues and closing references")
    raw_closes = _field_value(section, "Closes:")
    if raw_closes is None:
        return
    closes_value = raw_closes.strip()
    lower = closes_value.lower()
    if lower in {"none", "none/deferred", "not applicable", ""}:
        return
    found_any_ref = False
    repo_tail_re = re.compile(r"([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)$")
    for m in ISSUE_REF_RE.finditer(closes_value):
        found_any_ref = True
        before = closes_value[max(0, m.start() - 80):m.start()].rstrip()
        m2 = repo_tail_re.search(before)
        if m2:
            before = before[:m2.start()].rstrip()
        if not CLOSING_KEYWORD_RE.search(before):
            check(
                False,
                f"Closing reference #{m.group(2)} must use a recognized closing keyword "
                f"(Closes/Fixes/Resolves), got: {closes_value!r}",
            )
            return
    for m in ISSUE_URL_RE.finditer(closes_value):
        found_any_ref = True
        before = closes_value[max(0, m.start() - 80):m.start()].rstrip()
        if not CLOSING_KEYWORD_RE.search(before):
            check(
                False,
                f"Issue URL #{m.group(1)} must use a recognized closing keyword "
                f"(Closes/Fixes/Resolves), got: {closes_value!r}",
            )
            return
    if not found_any_ref:
        check(False, f"Closing references section has no recognized issue reference, got: {closes_value!r}")

repo_tail_re = re.compile(r"([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)$")

def _ref_closing_status(value):
    if value is None:
        return []
    results = []
    for m in ISSUE_REF_RE.finditer(value):
        before = value[max(0, m.start() - 80):m.start()].rstrip()
        m2 = repo_tail_re.search(before)
        if m2:
            before = before[:m2.start()].rstrip()
        results.append((m.group(2), bool(CLOSING_KEYWORD_RE.search(before))))
    return results

def check_linkage(body):
    section = _extract_section(body, "### Related issues and closing references")
    issues_val = _field_value(section, "Issues:")
    closes_val = _field_value(section, "Closes:")
    related = _ref_closing_status(issues_val)
    closes = _ref_closing_status(closes_val)
    related_nums = {n for n, c in related if not c}
    closes_nums = {n for n, c in closes if c}
    overlap = closes_nums & related_nums
    if overlap:
        check(False, f"Issue(s) {sorted(overlap, key=int)} are closed in Closes but also listed as non-closing related; reconcile linkage.")
    for n, c in related:
        if c:
            check(False, f"Related issue #{n} uses a closing keyword in the Issues/Related field; partial work must use non-closing references.")
    for n, c in closes:
        if not c:
            check(False, f"Closing reference #{n} must use a recognized closing keyword (Closes/Fixes/Resolves).")

def check_closing_base(body):
    if not (base_ref and default_branch):
        return
    section = _extract_section(body, "### Related issues and closing references")
    closes_val = _field_value(section, "Closes:")
    if closes_val is None:
        return
    lower = closes_val.strip().lower()
    if lower in {"none", "none/deferred", "not applicable", ""}:
        return
    if any(c for _, c in _ref_closing_status(closes_val)) and base_ref != default_branch:
        check(False, f"Closing keywords only take effect when merged to the default branch; base is {base_ref!r} but default is {default_branch!r}.")

def parse_scope_primary(scope_val):

    return re.split(r"\bfor\b|;", scope_val, maxsplit=1)[0].strip()

def has_real_reference(text, field_label):

    m = re.search(rf"^- {re.escape(field_label)}:\s*(.+)$", text, re.MULTILINE)
    if not m:
        return False
    val = m.group(1).strip()

    val = val.split(";")[0].strip()
    val = re.sub(r"`", "", val).strip().rstrip(".")
    first_token = val.split()[0] if val.split() else ""
    return bool(first_token) and first_token.lower() not in {
        "none", "none/deferred", "not modeled/deferred", "not modeled", "deferred", "",
    }

def check_adr_boundary(text, adr_name):

    errs = []
    if "## Boundary and traceability" not in text:
        errs.append(f"{adr_name} is missing the Boundary and traceability section.")
        return errs

    for label in [
        "Scope status:",
        "Requirement refs:",
        "Model refs:",
        "Strategic refs:",
        "Delivery boundary:",
        "Publish boundary:",
        "Data boundary:",
        "Runner boundary:",
        "Key handling:",
        "Vendor-neutrality:",
        "Confirmation:",
    ]:
        if re.search(rf"^- {re.escape(label)}", text, re.MULTILINE) is None:
            errs.append(f"{adr_name} is missing {label}")

    scope_match = re.search(r"^- Scope status:\s+(.+)$", text, re.MULTILINE)
    if scope_match:
        scope_val = scope_match.group(1).strip()
        primary = parse_scope_primary(scope_val)
        if " and " in primary:
            errs.append(f"{adr_name} Scope status contains conjunction in primary status: {primary!r}")

    has_real = (
        has_real_reference(text, "Requirement refs")
        or has_real_reference(text, "Model refs")
        or has_real_reference(text, "Strategic refs")
    )
    if not has_real:
        errs.append(f"{adr_name} has no real requirement/model/strategic trace (all None/deferred or empty)")
    return errs

def main():

    if is_pr:
        if title:
            rest, gitmoji = split_gitmoji(title)
            check(gitmoji is not None, "PR title must include an allowed gitmoji.")
            check(bool(commit_re.match(rest)), f"PR title does not follow Conventional Commits: {title!r}")
        else:
            errors.append("PR_TITLE is empty; pass the pull request title to the validator.")

        if body:
            for section in [
                "## Summary",
                "## Changes",
                "## Functional",
                "## Technical",
                "## Impact",
                "## Risk of failure",
                "## Possible damage",
                "## Validation",
            ]:
                check(section in body, f"PR body is missing {section}")
            check(not re.search(r"^\s*[-*]\s*\[ \]", body, re.MULTILINE), "PR body has unchecked checkboxes; check them off before review.")
            check(has_mermaid_section(body), "PR body must include a mermaid diagram in its own identifiable section, such as a `## Diagram` heading.")

            check_valid_risk_contract(body)
            check_closing_references(body)
            check_linkage(body)
            check_closing_base(body)
        else:
            errors.append("PR_BODY is empty; pass the pull request body to the validator.")

    if head_ref:
        check(bool(branch_re.match(head_ref)), f"Branch name does not follow Conventional Branch: {head_ref!r}")

    if is_pr:
        if not (base_sha and head_sha):
            errors.append("PR_BASE_SHA and PR_HEAD_SHA are required for pull request validation.")
        else:
            try:
                commits = subprocess.check_output(
                    ["git", "log", "--format=%s", f"{base_sha}..{head_sha}"],
                    text=True,
                )
            except subprocess.CalledProcessError as exc:
                errors.append(f"Could not read commits between {base_sha} and {head_sha}: {exc}")
                commits = ""
            for line in commits.splitlines():
                line = line.strip()
                if line:
                    valid, message = check_commit(line)
                    if not valid:
                        errors.append(message)
    else:
        target = head_sha if head_sha else None
        if target:
            try:
                commits = subprocess.check_output(
                    ["git", "log", "-1", "--format=%s", target],
                    text=True,
                )
            except subprocess.CalledProcessError as exc:
                errors.append(f"Could not read the latest commit: {exc}")
                commits = ""
            for line in commits.splitlines():
                line = line.strip()
                if line:
                    valid, message = check_commit(line)
                    if not valid:
                        errors.append(message)

    changelog = Path("CHANGELOG.md")
    if changelog.exists():
        text = changelog.read_text(encoding="utf-8")
        check("## [Unreleased]" in text, "CHANGELOG.md is missing an [Unreleased] section.")
        types = [
            "### Added",
            "### Changed",
            "### Deprecated",
            "### Removed",
            "### Fixed",
            "### Security",
        ]
        check(any(item in text for item in types), "CHANGELOG.md has no Keep a Changelog type section.")
    else:
        errors.append("CHANGELOG.md is missing; add it or explicitly decide the repository does not use one.")

    adr_dir = Path("docs/architecture/adr")
    adr_files = sorted(adr_dir.glob("adr-*.md"))
    check(len(adr_files) >= 10, "Expected at least ten ADR files under docs/architecture/adr.")
    for adr in adr_files:
        text = adr.read_text(encoding="utf-8")
        for error in check_adr_boundary(text, adr.name):
            check(False, error)

    audio_adr = adr_dir / "adr-010-audio-newsletter-multisurface.md"
    if audio_adr.exists():
        text = audio_adr.read_text(encoding="utf-8")
        check("deferred" in text.lower(), "ADR-010 does not mark audio as deferred.")
        check(
            "not delivered in the first slice" in text.lower() or "first slice does not generate audio" in text.lower(),
            "ADR-010 does not state that audio is not delivered in the first slice.",
        )

    runner_adr = adr_dir / "adr-008-self-hosted-runner-homelab-cicd.md"
    if runner_adr.exists():
        text = runner_adr.read_text(encoding="utf-8")
        check(
            "GitHub-hosted standard runners are the primary" in text,
            "ADR-008 does not state that GitHub-hosted runners are the primary runner.",
        )
        check("fallback" in text.lower(), "ADR-008 does not record the self-hosted fallback path.")

    if errors:
        print("Hygiene checks failed:")
        for error in errors:
            print(f"- {error}")
        sys.exit(1)

    print("Hygiene checks passed.")

if __name__ == "__main__":
    main()
