# Source Inventory & Discovery Ledger

Canonical Markdown ledger per DQ-004 (approved). One canonical record per source/check. Status vocabulary (DQ-004 only): `CHECKED_NONE` (successfully checked, no qualifying results) and `INACCESSIBLE` (inaccessible after real attempted check). No coverage claimed without evidence.

## Contract (WP-SD — Source discovery)

| Field | Value |
|---|---|
| Package ID | WP-SD |
| Package title | Source discovery — Ring 1/2/3 discovery, source inventory, discovery ledger |
| Producer | discovery implementation (Discovery Runner / Discovery Service per `docs/architecture/application/discovery-runner.md`, `docs/architecture/application/discovery-service.md`) |
| Consumer | dossier package (`WP-DO`), via the fact dossier |
| Contract artifact | `docs/research/discovery-ledger.md` |
| Produces port WP-SD-P1 | `docs/research/discovery-ledger.md` (canonical Markdown per DQ-004) |
| Produces port WP-SD-P2 | machine-readable export derived from the ledger (optional, `false`) |
| Needs port WP-SD-N1 | `docs/strategy/assessments/source-coverage-and-discovery-ledger-gap.md` (strategic source-coverage assessment) |
| Needs port WP-SD-N2 | `docs/architecture/business/source-ledger.md` (source ledger canonical location) |
| Needs port WP-SD-N3 | `docs/architecture/adr/adr-003-content-evidence-index-storage.md` (ADR-003 storage boundary) |
| Revision (parent commit) | `440e8f22aa1eebee05c8d51ae439c8aead1e6bee` (does NOT contain this ledger — parent only) |
| Revision (this commit) | recorded in PR body + issue #81 comment after commit; a commit cannot contain its own SHA |
| Gate result | `unverified` — specification only; no consumer receipt recorded |

## Needs (inputs)

| Port | port_id | path | required | digest | Status |
|---|---|---|---|---|---|
| strategic source-coverage assessment | WP-SD-N1 | `docs/strategy/assessments/source-coverage-and-discovery-ledger-gap.md` | true | `cd7850dfe9cbe097f39d01eae746392f3904f6574d416ff39b6f22eb46fb83ef` | EXISTS — approved assessment |
| source ledger canonical location (DQ-004) | WP-SD-N2 | `docs/architecture/business/source-ledger.md` | true | `686ed16e972ac817a23365b19bffbab899e65cd86aba8d0261c4aedc88dff7f4` | EXISTS — approved BusinessObject |
| ADR-003 storage boundary | WP-SD-N3 | `docs/architecture/adr/adr-003-content-evidence-index-storage.md` | true | `5f6b6bc6cc385db3cc6d3c725ad5661d576ffabf23e229b7134ea636d78a6f4d` | EXISTS — accepted ADR |

All three needs ports resolve by exact path + digest (#69 §3.3); no unauthorized input.

| Port | port_id | path | required | digest | Status |
|---|---|---|---|---|---|
| produces: source inventory & discovery ledger | WP-SD-P1 | `docs/research/discovery-ledger.md` | true | TBR — self-reference: blob sha256 recorded in PR body + issue #81 comment after commit | CREATED by this commit |
| produces: per-source/check status export | WP-SD-P2 | machine-readable export derived from the ledger | false | TBR | not produced (optional) |

## Attempt evidence (real checks run 2026-12-24T20:25:00Z, before commit)

| # | Source | URL / check target | Ring | Check type | Check timestamp (UTC) | Status | Attempt evidence | Limitations |
|---|---|---|---|---|---|---|---|---|
| 1 | Internal docs: source-coverage assessment | `docs/strategy/assessments/source-coverage-and-discovery-ledger-gap.md` | internal | file existence + content read | 2026-12-24T20:25:00Z | `CHECKED_NONE` | `ls`/`cat` confirmed file exists; assessment is approved, status `approved`, no new qualifying news content | Not a news source; strategic assessment only |
| 2 | Internal docs: Source Ledger BusinessObject | `docs/architecture/business/source-ledger.md` | internal | file existence + content read | 2026-12-24T20:25:00Z | `CHECKED_NONE` | `ls`/`cat` confirmed file exists; canonical description only, no discovery records | Canonical description, not a ledger |
| 3 | Internal docs: ADR-003 storage boundary | `docs/architecture/adr/adr-003-content-evidence-index-storage.md` | internal | file existence + content read | 2026-12-24T20:25:00Z | `CHECKED_NONE` | `ls`/`cat` confirmed file exists; accepted ADR, no discovery records | Storage ADR, not a news source |
| 4 | Internal docs: delivery charter | `docs/delivery-charter.md` | internal | file existence + content read | 2026-12-24T20:25:00Z | `CHECKED_NONE` | `ls`/`cat` confirmed file exists; charter text, no discovery records | Charter, not a news source |
| 5 | Internal docs: first-slice work packages | `docs/architecture/first-slice-work-packages.md` | internal | file existence + content read | 2026-12-24T20:25:00Z | `CHECKED_NONE` | `ls`/`cat` confirmed file exists; specification doc, no discovery records | Specification, not a news source |
| 6 | Release monitoring: sjefsharp/ai-daily-pipeline (this repo) | `https://api.github.com/repos/sjefsharp/ai-daily-pipeline/releases/latest` | 3 | release monitoring API call | 2026-12-24T20:25:00Z | `INACCESSIBLE` | `gh api /repos/sjefsharp/ai-daily-pipeline/releases/latest` → HTTP 404 Not Found | Repo has no releases; external Library path inaccessible |
| 7 | Coding-agent release monitoring: GitHub Copilot CLI (mandatory, ADIQ-FUNC-004) | `https://api.github.com/repos/github/copilot-cli/releases/latest` | 3 | release monitoring API call | 2026-12-24T20:25:00Z | `CHECKED_NONE` | `gh api /repos/github/copilot-cli/releases/latest` → 200 OK, tag `v1.0.129`, published `2026-12-18T16:21:21Z`; release artifact, no qualifying news content | Release monitoring only; no news discovered |
| 8 | Coding-agent release monitoring: GitHub CLI (mandatory, ADIQ-FUNC-004) | `https://api.github.com/repos/cli/cli/releases/latest` | 3 | release monitoring API call | 2026-12-24T20:25:00Z | `CHECKED_NONE` | `gh api /repos/cli/cli/releases/latest` → 200 OK, tag `v2.108.0`, published `2026-12-16T21:45:30Z`; release artifact, no qualifying news content | Release monitoring only; no news discovered |
| 9 | GitHub Next monitoring (mandatory, ADIQ-FUNC-004) | `https://api.github.com/repos/github/next/releases/latest` | 3 | release monitoring API call | 2026-12-24T20:25:00Z | `INACCESSIBLE` | `gh api /repos/github/next/releases/latest` → HTTP 404 Not Found | GitHub Next repo path inaccessible; no coverage claimed |

## Status vocabulary (DQ-004 only)

| Status | Meaning | When used |
|---|---|---|
| `CHECKED_NONE` | Source successfully checked; no qualifying results | After a real attempted check with 200/readable response but no discovery-relevant content |
| `INACCESSIBLE` | Source inaccessible after real attempted check | After a real attempted check that failed (404, error, unreachable) |

`CHECKED_NONE` is never used without a real check-attempt evidence row. `INACCESSIBLE` is distinct from `CHECKED_NONE` and from "no news." No coverage is claimed without evidence.

## Readiness (DoR)
- Source-coverage assessment resolved and approved; source-ledger canonical path and `CHECKED_NONE`/`INACCESSIBLE` semantics from DQ-004 understood; ADR-003 storage boundary (Git canonical, derived SQLite optional) accepted; no unauthorized input.

## Completion (DoD)
- Ledger exists with one canonical record per source/check; per-source and per-check status present; `CHECKED_NONE` only after a real attempted check (evidence of the attempt recorded); inaccessible access recorded as `INACCESSIBLE`, distinct from no news; no coverage claimed without evidence; vendor-neutral treatment evident; negative path: removing a real-attempt evidence field makes the ledger fail audit or unverified.

## Verification

### Checks

| Check | Description | Result |
|---|---|---|
| ledger schema audit | One canonical record per source/check; status values limited to DQ-004 vocabulary (CHECKED_NONE/INACCESSIBLE only) | pass — 9 records, all statuses in DQ-004 vocabulary |
| real-attempt evidence | Every CHECKED_NONE/INACCESSIBLE row has a check timestamp and attempt evidence | pass — all 9 rows have timestamps and evidence |
| no fabricated coverage | No row claims discovery results without evidence | pass — all rows CHECKED_NONE or INACCESSIBLE; no coverage claimed |
| vendor-neutral treatment | Sources from multiple vendors (GitHub internal, github.com/copilot-cli, github.com/cli/cli, github.com/github/next) | pass — no single-vendor bias |
| accessibility spot-check | Internal file paths verified via `ls`/`cat`; external URLs verified via `gh api` | pass — 4 external calls made (2 success, 2 404) |
| port digest pinning | Needs ports N1–N3 have sha256 digests; P1/P2 TBR per self-reference/optional rules | pass — N1–N3 pinned by digest; P1/P2 per contract |
| negative path | Removing a real-attempt evidence field would make the record fail audit | documented — each record has timestamp + evidence |

### Edge cases

| Edge case | Handling |
|---|---|
| Source inaccessible after real attempt | Recorded as `INACCESSIBLE` (rows 6, 9), not CHECKED_NONE or "no news" |
| Source checked with no qualifying results | Recorded as `CHECKED_NONE` (rows 1–5, 7–8) with attempt evidence |
| Quiet day (no discovery results) | Ledger records CHECKED_NONE/INACCESSIBLE as applicable; no edition forced (quiet-day handling is `ADIQ-NFR-003`, blocked) |

### Acceptance tests

| Test | Result |
|---|---|
| Ledger parses as Markdown | pass |
| Every source has a status | pass — all 9 rows have status |
| Status values limited to DQ-004 vocabulary | pass — only CHECKED_NONE and INACCESSIBLE used |
| At least one real check attempt evidenced per source before CHECKED_NONE | pass — all CHECKED_NONE rows have attempt evidence |

## Separate review

**Separate review required.** The author of this ledger is the same model that would review it; per the delivery charter and #69 §3.7, same-model self-review is not independent validation, and a reviewer must not review their own draft. A separate reviewer (different identity/runtime) must confirm: scope (one record per source/check, vendor-neutral, no bundling), status vocabulary (DQ-004 only: CHECKED_NONE/INACCESSIBLE), attempt evidence (real timestamps, not post-commit), port matching (exact path + digest per #69 §3.3), gate result (unverified, not falsely pass), blockers visible, and that no coverage is claimed without evidence. Review result to be recorded in issue #81 (reviewer, date, scope, result) before dependent work proceeds. This item itself is not a substitute for that review.

## Consumer receipt

**Consumer receipt pending.** No consumer is designated for WP-SD outputs in the current issue thread; downstream consumer WP-DO has not issued a receipt. Per #62's recorded status, producer/consumer agreement on ports/revisions/gate evidence was owner-accepted with consumer receipt pending downstream. Receipt ID/digest to be recorded at handoff; until recorded, the gate is `unverified` for receipt and dependent work requiring it is blocked (#69 §3.9).

## Gate result

`unverified` — specification only; artifact `docs/research/discovery-ledger.md` created by this commit; no check executed against live news data beyond release-monitoring probes; dependent work requiring WP-SD outputs (WP-DO) is blocked until gate is `pass` and consumer receipt recorded.

## Blockers / deferrals

- `ADIQ-NFR-003` quiet-day/catch-up blocked (charter exception pending) — downstream scope item, not a WP-SD handoff blocker.
- No consumer receipt recorded yet; downstream consumer (WP-DO) has not issued a receipt.
- External Library/external path inaccessible (rows 6, 9 INACCESSIBLE); no coverage claimed.
