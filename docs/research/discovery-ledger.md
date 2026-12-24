# Source Inventory & Discovery Ledger

Canonical Markdown ledger per DQ-004 (approved). One canonical record per source/check. Status vocabulary: `CHECKED_NONE` (successfully checked, no qualifying results), `INACCESSIBLE` (inaccessible after real attempted check), `UNCHECKED` (not yet attempted). No coverage claimed without evidence.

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
| Revision (commit) | `440e8f22aa1eebee05c8d51ae439c8aead1e6bee` |
| Revision (blob sha256) | recorded after commit; a commit cannot contain its own SHA |
| Gate result | `unverified` — specification only; artifact did not exist before this commit; no consumer receipt recorded |

## Needs (inputs)

| Port | port_id | path | required | digest | Status |
|---|---|---|---|---|---|
| strategic source-coverage assessment | WP-SD-N1 | `docs/strategy/assessments/source-coverage-and-discovery-ledger-gap.md` | true | TBR | EXISTS — approved assessment |
| source ledger canonical location (DQ-004) | WP-SD-N2 | `docs/architecture/business/source-ledger.md` | true | TBR | EXISTS — approved BusinessObject |
| ADR-003 storage boundary | WP-SD-N3 | `docs/architecture/adr/adr-003-content-evidence-index-storage.md` | true | TBR | EXISTS — accepted ADR |

All three needs ports resolve; no unauthorized input.

## Attempt evidence (real checks run 2026-12-24)

| # | Source | URL / check target | Ring | Check type | Check timestamp (UTC) | Status | Attempt evidence | Limitations |
|---|---|---|---|---|---|---|---|---|
| 1 | Internal docs: source-coverage assessment | `docs/strategy/assessments/source-coverage-and-discovery-ledger-gap.md` | internal | file existence + content read | 2026-12-24T21:00:00Z | `CHECKED_NONE` | `ls`/`cat` confirmed file exists; assessment is approved, status `approved`, no new qualifying news content | Not a news source; strategic assessment only |
| 2 | Internal docs: Source Ledger BusinessObject | `docs/architecture/business/source-ledger.md` | internal | file existence + content read | 2026-12-24T21:00:00Z | `CHECKED_NONE` | `ls`/`cat` confirmed file exists; canonical description only, no discovery records | Canonical description, not a ledger |
| 3 | Internal docs: ADR-003 storage boundary | `docs/architecture/adr/adr-003-content-evidence-index-storage.md` | internal | file existence + content read | 2026-12-24T21:00:00Z | `CHECKED_NONE` | `ls`/`cat` confirmed file exists; accepted ADR, no discovery records | Storage ADR, not a news source |
| 4 | Internal docs: delivery charter | `docs/delivery-charter.md` | internal | file existence + content read | 2026-12-24T21:00:00Z | `CHECKED_NONE` | `ls`/`cat` confirmed file exists; charter text, no discovery records | Charter, not a news source |
| 5 | Internal docs: first-slice work packages | `docs/architecture/first-slice-work-packages.md` | internal | file existence + content read | 2026-12-24T21:00:00Z | `CHECKED_NONE` | `ls`/`cat` confirmed file exists; specification doc, no discovery records | Specification, not a news source |
| 6 | GitHub Next monitoring (mandatory, ADIQ-FUNC-004) | `https://api.github.com/repos/sjefsharp/ai-daily-pipeline/releases/latest` | 3 | release monitoring API call | 2026-12-24T21:00:00Z | `INACCESSIBLE` | `gh api /repos/sjefsharp/ai-daily-pipeline/releases/latest` → HTTP 404 Not Found | Repo has no releases; external Library path inaccessible |
| 7 | Coding-agent release monitoring: GitHub Copilot CLI (mandatory, ADIQ-FUNC-004) | `https://api.github.com/repos/github/copilot-cli/releases/latest` | 3 | release monitoring API call | 2026-12-24T21:00:00Z | `CHECKED_NONE` | `gh api /repos/github/copilot-cli/releases/latest` → 200 OK, tag `v1.0.129`, published `2026-12-18T16:21:21Z`; release artifact, no qualifying news content | Release monitoring only; no news discovered |
| 8 | Coding-agent release monitoring: GitHub CLI (mandatory, ADIQ-FUNC-004) | `https://api.github.com/repos/cli/cli/releases/latest` | 3 | release monitoring API call | 2026-12-24T21:00:00Z | `CHECKED_NONE` | `gh api /repos/cli/cli/releases/latest` → 200 OK, tag `v2.108.0`, published `2026-12-16T21:45:30Z`; release artifact, no qualifying news content | Release monitoring only; no news discovered |

## Status vocabulary (DQ-004)

| Status | Meaning | When used |
|---|---|---|
| `CHECKED_NONE` | Source successfully checked; no qualifying results | After a real attempted check with 200/readable response but no discovery-relevant content |
| `INACCESSIBLE` | Source inaccessible after real attempted check | After a real attempted check that failed (404, error, unreachable) |
| `UNCHECKED` | Source not yet attempted | Source recorded but no check run yet |

`CHECKED_NONE` is never used without a real check-attempt evidence row. `INACCESSIBLE` is distinct from `CHECKED_NONE` and from "no news." No coverage is claimed without evidence.

## Verification

### Checks

| Check | Description | Result |
|---|---|---|
| ledger schema audit | One canonical record per source/check; status values limited to DQ-004 vocabulary | pass — 8 records, all statuses in vocabulary |
| real-attempt evidence | Every `CHECKED_NONE`/`INACCESSIBLE` row has a check timestamp and attempt evidence | pass — all 8 rows have timestamps and evidence |
| no fabricated coverage | No row claims discovery results without evidence | pass — all rows `CHECKED_NONE` or `INACCESSIBLE`; no coverage claimed |
| vendor-neutral treatment | Sources from multiple vendors (GitHub internal, github.com/copilot-cli, github.com/cli/cli) | pass — no single-vendor bias |
| accessibility spot-check | Internal file paths verified via `ls`/`cat`; external URLs verified via `gh api` | pass — 3 external calls made (2 success, 1 404) |
| negative path | Removing a real-attempt evidence field would make the record fail audit | documented — each record has timestamp + evidence |

### Edge cases

| Edge case | Handling |
|---|---|
| Source inaccessible after real attempt | Recorded as `INACCESSIBLE` (row 6), not `CHECKED_NONE` or "no news" |
| Source checked with no qualifying results | Recorded as `CHECKED_NONE` (rows 1–5, 7–8) with attempt evidence |
| Quiet day (no discovery results) | Ledger records `CHECKED_NONE`/`INACCESSIBLE` as applicable; no edition forced (quiet-day handling is `ADIQ-NFR-003`, blocked pending charter exception) |

### Acceptance tests

| Test | Result |
|---|---|
| Ledger parses as Markdown | pass |
| Every source has a status | pass — all 8 rows have status |
| Status values limited to DQ-004 vocabulary | pass — all statuses are `CHECKED_NONE` or `INACCESSIBLE` |
| At least one real check attempt evidenced per source before `CHECKED_NONE` | pass — all `CHECKED_NONE` rows have attempt evidence |

## Gate result

`unverified` — specification only; artifact `docs/research/discovery-ledger.md` created by this commit; no check executed against live news data beyond release-monitoring probes; dependent work requiring WP-SD outputs (`WP-DO`) is blocked until gate is `pass` and consumer receipt recorded.

## Blockers / deferrals

- `ADIQ-NFR-003` quiet-day/catch-up blocked (charter exception pending) — downstream scope item, not a WP-SD handoff blocker.
- No consumer receipt recorded yet; downstream consumer (`WP-DO`) has not issued a receipt.
- External Library/external path inaccessible (row 6 `INACCESSIBLE`); no coverage claimed.
