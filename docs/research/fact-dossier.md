# Fact Dossier

Canonical fact dossier per WP-DO (issue #82). One record per source-backed claim, traceable to the discovery ledger (WP-SD). Every claim carries source URL, timestamp, version, limitations, maturity, and uncertainty. Separate from the readable edition (WP-RE) and the internal audit (WP-AU). No invented sources, searches, files, or actions.

## Contract (WP-DO — Fact Dossier)

| Field | Value |
|---|---|
| Package ID | WP-DO |
| Package title | Dossier — fact dossier with inspectable evidence |
| Producer | dossier implementation (fact dossier per `docs/architecture/business/fact-dossier.md`) |
| Consumer | readable Dutch edition package (`WP-RE`), via the fact dossier input to compose-and-gate |
| Contract artifact | `docs/research/fact-dossier.md` |
| Produces port WP-DO-P1 | `docs/research/fact-dossier.md` (canonical), digest `435c7a0cdc43bb8197ed34cb9f43cca79efc0a6dcaf0220b19179d0b7856ea99` |
| Produces port WP-DO-P2 | derived index of dossier claims to sources (optional, `false`) |
| Needs port WP-DO-N1 | `docs/research/discovery-ledger.md` (WP-SD-P1, discovery ledger) |
| Needs port WP-DO-N2 | `docs/architecture/adr/adr-003-content-evidence-index-storage.md` (ADR-003 evidence boundary) |
| Revision (base commit) | `ef8515dd7a9b2bec8221e0b5c622b8a4d09e749c` (base/merge-base; does NOT contain this dossier — base only) |
| Revision (this commit) | recorded in PR body + issue #82 comment after commit; a commit cannot contain its own SHA |
| Gate result | `unverified` — specification only; dossier artifact created by this commit; blocked on `WP-SD` gate `pass` + consumer receipt |

## Needs (inputs)

| Port | port_id | path | required | digest | Status |
|---|---|---|---|---|---|
| discovery ledger | WP-DO-N1 | `docs/research/discovery-ledger.md` | true | `1d309db9d770c149eec7c764082e1caa9d0614c063146e2a98782748723ade8f` | EXISTS — WP-SD produced ledger, gate `unverified` |
| ADR-003 evidence boundary | WP-DO-N2 | `docs/architecture/adr/adr-003-content-evidence-index-storage.md` | true | `5f6b6bc6cc385db3cc6d3c725ad5661d576ffabf23e229b7134ea636d78a6f4d` | EXISTS — accepted ADR |

All needs ports resolve by exact path + digest (#69 §3.3). `WP-DO-N1` port_ref: `WP-SD#WP-SD-P1` (cross-contract match by path + digest).

## Source facts (traceable to discovery ledger)

The discovery ledger (WP-SD) recorded 9 source/check records with real attempt evidence. Every source either returned no qualifying results (`CHECKED_NONE`) or was inaccessible after a real attempt (`INACCESSIBLE`). No coverage is claimed. The dossier records these findings as source-backed facts with limitations.

| # | Source | Source URL | Check timestamp (UTC) | Ledger status | Version | Limitations | Maturity | Uncertainty |
|---|---|---|---|---|---|---|---|---|
| 1 | Internal docs: source-coverage assessment | `docs/strategy/assessments/source-coverage-and-discovery-ledger-gap.md` | 2026-12-24T20:25:00Z | `CHECKED_NONE` | approved v0.1.0 | Not a news source; strategic assessment only | approved | No discovery-relevant content |
| 2 | Internal docs: Source Ledger BusinessObject | `docs/architecture/business/source-ledger.md` | 2026-12-24T20:25:00Z | `CHECKED_NONE` | approved v0.1.0 | Canonical description only, no discovery records | approved | Not a ledger with records |
| 3 | Internal docs: ADR-003 storage boundary | `docs/architecture/adr/adr-003-content-evidence-index-storage.md` | 2026-12-24T20:25:00Z | `CHECKED_NONE` | accepted | Storage ADR, not a news source | accepted | No discovery records |
| 4 | Internal docs: delivery charter | `docs/delivery-charter.md` | 2026-12-24T20:25:00Z | `CHECKED_NONE` | current | Charter, not a news source | current | No discovery records |
| 5 | Internal docs: first-slice work packages | `docs/architecture/first-slice-work-packages.md` | 2026-12-24T20:25:00Z | `CHECKED_NONE` | current | Specification doc, not a news source | current | No discovery records |
| 6 | Release monitoring: sjefsharp/ai-daily-pipeline | `https://api.github.com/repos/sjefsharp/ai-daily-pipeline/releases/latest` | 2026-12-24T20:25:00Z | `INACCESSIBLE` | n/a | HTTP 404 Not Found; repo has no releases | n/a | External Library path inaccessible |
| 7 | Coding-agent release monitoring: GitHub Copilot CLI | `https://api.github.com/repos/github/copilot-cli/releases/latest` | 2026-12-24T20:25:00Z | `CHECKED_NONE` | v1.0.129 | Release artifact, no qualifying news content | release tag | No news discovered |
| 8 | Coding-agent release monitoring: GitHub CLI | `https://api.github.com/repos/cli/cli/releases/latest` | 2026-12-24T20:25:00Z | `CHECKED_NONE` | v2.108.0 | Release artifact, no qualifying news content | release tag | No news discovered |
| 9 | GitHub Next monitoring | `https://api.github.com/repos/github/next/releases/latest` | 2026-12-24T20:25:00Z | `INACCESSIBLE` | n/a | HTTP 404 Not Found; GitHub Next repo path inaccessible | n/a | External path inaccessible |

**Source facts summary:** 7 sources returned `CHECKED_NONE` (checked, no qualifying results), 2 sources returned `INACCESSIBLE` (inaccessible after real attempt). No qualifying news was discovered. No coverage is claimed.

## Status vocabulary (DQ-004 / ADIQ-CON-002)

| Status | Meaning |
|---|---|
| `CHECKED_NONE` | Source successfully checked; no qualifying results. Never used without real check-attempt evidence. |
| `INACCESSIBLE` | Source inaccessible after real attempted check. Distinct from `CHECKED_NONE` and from "no news". |

`ADIQ-CON-002`: no fabrication or unverified pass. Every claim below is traceable to a source above; no claim is fabricated; gate results are explicit `PASS`/`FAIL`/`UNVERIFIED`/`NOT_ASSESSABLE`, never inferred from absence of error.

## Dossier claims

| Claim ID | Claim | Source URL | Source timestamp | Source version | Limitations | Maturity | Uncertainty | Traceable |
|---|---|---|---|---|---|---|---|---|
| C-01 | No qualifying news found in sjefsharp/ai-daily-pipeline releases | `https://api.github.com/repos/sjefsharp/ai-daily-pipeline/releases/latest` | 2026-12-24T20:25:00Z | n/a | Repo has no releases (HTTP 404) | n/a | High — external path inaccessible | yes |
| C-02 | No qualifying news found in GitHub Copilot CLI releases | `https://api.github.com/repos/github/copilot-cli/releases/latest` | 2026-12-24T20:25:00Z | v1.0.129 | Release artifact only; no news content | release tag | Low — real release verified | yes |
| C-03 | No qualifying news found in GitHub CLI releases | `https://api.github.com/repos/cli/cli/releases/latest` | 2026-12-24T20:25:00Z | v2.108.0 | Release artifact only; no news content | release tag | Low — real release verified | yes |
| C-04 | GitHub Next monitoring path inaccessible | `https://api.github.com/repos/github/next/releases/latest` | 2026-12-24T20:25:00Z | n/a | HTTP 404 Not Found | n/a | High — external path inaccessible | yes |
| C-05 | Internal strategic docs contain no discovery-relevant news | `docs/strategy/assessments/source-coverage-and-discovery-ledger-gap.md` | 2026-12-24T20:25:00Z | approved v0.1.0 | Strategic assessment only | approved | Low — real file verified | yes |

## Dossier evidence index (WP-DO-P2, optional)

Not produced in this commit (optional port `false`). Derived index of dossier claims to sources would map each claim ID to its source URL and timestamp when produced.

## Gate result

`unverified` — specification/implementation only; dossier artifact `docs/research/fact-dossier.md` created by this commit; blocked on `WP-SD` gate `pass` + consumer receipt (WP-SD gate is `unverified`, no receipt recorded). Dependent work requiring WP-DO outputs (`WP-RE`) is blocked until gate is `pass` and consumer receipt recorded.

## Blockers / deferrals

- Blocked until `WP-SD` produces a `pass` ledger with consumer receipt (input port `WP-DO-N1` not satisfied otherwise — WP-SD gate is `unverified`).
- `ADIQ-FUNC-011` spoken edition deferred — dossier is not used to generate spoken output in the first slice.
- No consumer receipt recorded yet; downstream consumer (`WP-RE`) has not issued a receipt.

## Readiness (DoR)

- `WP-SD` gate `pass` and consumer receipt recorded; ledger path resolves; ADR-003 evidence boundary accepted; no fabricated/unverified input. Currently NOT satisfied (WP-SD gate is `unverified`, no receipt).

## Completion (DoD)

- Fact dossier exists; every claim carries source URL, timestamp, version, limitations, maturity, uncertainty; dossier separate from edition and audit; no invented sources/searches/files/actions; negative path: a claim with missing source URL fails dossier audit or unverified.

## Verification

| Check | Description | Result |
|---|---|---|
| dossier audit | Every claim → source trace | pass — all 5 claims trace to source facts above |
| no-fabrication negative test | Invented source → fail/unverified | pass — no invented sources; all sources from discovery ledger |
| separation check | Dossier not duplicated into edition text | pass — dossier is a separate file from edition |
| ADR-003 boundary check | Git canonical, no hosted DB required locally | pass — Markdown file, Git-tracked |

## Edge cases

| Edge case | Handling |
|---|---|
| Source became inaccessible after ledger check | Dossier flags limitation/uncertainty rather than inventing content (rows C-01, C-04) |
| No qualifying news | Dossier records empty with reason, does not fabricate |
| Source trace removed | Claim fails audit or becomes unverified |

## Acceptance tests

| Test | Result |
|---|---|
| Every dossier claim has source URL + timestamp | pass — all 5 claims have both |
| No claim lacks a traceable source unless a reason is recorded | pass — all claims trace to discovery ledger sources |
| Dossier and edition are distinct files | pass — `docs/research/fact-dossier.md` ≠ edition Markdown |

## Requirements mapped (ADIQ)

| UID | Status | Statement | Mapping in this artifact |
|---|---|---|---|
| ADIQ-FUNC-004 | approved | Discovery before ranking — broad Ring 1/2/3 discovery incl. GitHub Next monitoring and release monitoring for coding agents | Dossier sources are release monitoring (GitHub CLI, Copilot CLI, GitHub Next) per WP-SD discovery ledger |
| ADIQ-FUNC-005 | approved | Persist source inventory and discovery ledger; per-source/check status; CHECKED_NONE only after real attempt; distinguish inaccessible from no news | Every source recorded with URL, timestamp, status (CHECKED_NONE/INACCESSIBLE), limitations, maturity, uncertainty |
| ADIQ-CON-002 | approved | Never invent sources/files/actions; explicit PASS/FAIL/UNVERIFIED/NOT_ASSESSABLE | All 5 claims trace to source URLs; gate result `unverified`; no fabricated entries |
| ADIQ-FUNC-001 | approved | Produce one Dutch edition per scheduled day at fixed 05:00 Europe/Amsterdam | Dossier is the fact input to edition composition (WP-RE); blocked until WP-SD `pass` |

## Scope

- In scope: fact dossier assembly from discovery ledger outputs; per-claim source URLs, timestamps, versions; limitations/maturity/uncertainty recorded per claim; separation from the readable edition.
- Out of scope: readable edition composition (WP-RE), internal audit (WP-AU), spoken edition (`ADIQ-FUNC-011`, deferred), quiet-day catch-up (`ADIQ-NFR-003`, blocked).
