#!/usr/bin/env python3
import json
import os
import re
import subprocess
import sys
from pathlib import Path

# Gate results are explicit: PASS, FAIL, UNVERIFIED, or NOT_ASSESSABLE.
# Do not infer PASS from the absence of an error.
# A document acceptance result is not implementation verification;
# keep artifact, implementation and publication states separate.
# Closure receipts identify the verified revision and exact blocker;
# a green check is not closure.
errors = []


def check(condition, message):
    if not condition:
        errors.append(message)


title = os.environ.get("PR_TITLE", "")
body = os.environ.get("PR_BODY", "")
head_ref = os.environ.get("HEAD_REF", "")
base_sha = os.environ.get("BASE_SHA", "")
head_sha = os.environ.get("HEAD_SHA", "")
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
    try:
        if target:
            commits = subprocess.check_output(
                ["git", "log", "-1", "--format=%s", target],
                text=True,
            )
        else:
            commits = subprocess.check_output(
                ["git", "log", "-1", "--format=%s"],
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

# ADR boundary contract: every ADR must carry the required traceability fields.
adr_dir = Path("docs/architecture/adr")
required_adr_labels = [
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
]
adr_files = sorted(adr_dir.glob("adr-*.md"))
check(len(adr_files) >= 10, "Expected at least ten ADR files under docs/architecture/adr.")
for adr in adr_files:
    text = adr.read_text(encoding="utf-8")
    check("## Boundary and traceability" in text, f"{adr.name} is missing the Boundary and traceability section.")
    for label in required_adr_labels:
        check(re.search(rf"^- {re.escape(label)}\s", text, re.MULTILINE) is not None, f"{adr.name} is missing {label}")

    # ADR boundary validation: combined status, missing trace, unauthorized publishing
    scope_match = re.search(r"^- Scope status:\s*(.+)$", text, re.MULTILINE)
    if scope_match:
        scope_val = scope_match.group(1).strip()
        # Combined status: multiple co-equal statuses joined by " and " (not "; " which separates
        # primary status from qualifiers). Example: "first-slice and deferred and operational/CI".
        if " and " in scope_val and ";" not in scope_val:
            status_count = len([s for s in re.split(r"\s+and\s+", scope_val) if s.strip()])
            if status_count > 1:
                check(False, f"{adr.name} has combined scope status ({scope_val}); exactly one required.")
    req_match = re.search(r"^- Requirement refs:\s*(.+)$", text, re.MULTILINE)
    model_match = re.search(r"^- Model refs:\s*(.+)$", text, re.MULTILINE)
    strat_match = re.search(r"^- Strategic refs:\s*(.+)$", text, re.MULTILINE)
    if req_match and model_match and strat_match:
        req_val = req_match.group(1).strip().lower()
        model_val = model_match.group(1).strip().lower()
        strat_val = strat_match.group(1).strip().lower()
        none_vals = {"none", "none/deferred", "not modeled/deferred", "not modeled", "deferred"}
        if req_val in none_vals and model_val in none_vals and strat_val in none_vals:
            check(False, f"{adr.name} has no requirement/model/strategic trace (all None/deferred).")
    pub_match = re.search(r"^- Publish boundary:\s*(.+)$", text, re.MULTILINE)
    if pub_match:
        pub_val = pub_match.group(1).strip().lower()
        if "none for the scheduled" not in pub_val:
            check(False, f"{adr.name} declares external publishing ({pub_val}); must be 'none for the scheduled table' unless separately authorized.")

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
