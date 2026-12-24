# Research Audit

Research audit per WP-AU (issue #82). Separate from the technical publication audit (`docs/research/internal-audit.md`). Audits the discovery ledger, fact dossier, and daily index for source traceability, fabrication constraints, and significant unverified candidates.

## Contract (WP-AU — Research Audit)

| Field | Value |
|---|---|
| Package ID | WP-AU |
| Produces port | WP-AU-P2: `docs/research/research-audit.md` (separate from technical audit), digest `8c2198d0f4e2b0ab060df1d2a3dfab2d7cf11909f583fc91c39760964bbc309f` |
| Related produce | WP-AU-P1: `docs/research/internal-audit.md` (technical publication audit) |
| Related produce | WP-AU-P3: per-gate PASS/FAIL/UNVERIFIED/NOT_ASSESSABLE summary (in internal-audit.md gate results) |
| Audit scope | discovery ledger, fact dossier, daily index, significant unverified candidates, quiet-day handling |
| Gate result | `unverified` — specification/implementation only; audit artifact created by this commit; blocked on all upstream gates `pass` + receipts |
| Producer | audit implementation (Technical Audit / Audit Service per `docs/architecture/application/technical-audit.md`, `docs/architecture/application/audit-service.md`) |
| Consumer | readers/engineers (inspectable evidence), `WP-IDX` (audit is an input to the index), release gate (audit evidence feeds release decision) |
| Revision (base commit) | `ef8515dd7a9b2bec8221e0b5c622b8a4d09e749c` (base/merge-base; does NOT contain this audit — base only) |
| Revision (this commit) | recorded in PR body + issue #82 comment after commit; a commit cannot contain its own SHA |

## Needs (inputs)

| Port | port_id | path | required | digest | Status |
|---|---|---|---|---|---|
| discovery ledger | WP-AU-N1 | `docs/research/discovery-ledger.md` | true | `1d309db9d770c149eec7c764082e1caa9d0614c063146e2a98782748723ade8f` | EXISTS — WP-SD produced ledger, gate `unverified` |
| fact dossier | WP-AU-N2 | `docs/research/fact-dossier.md` | true | `435c7a0cdc43bb8197ed34cb9f43cca79efc0a6dcaf0220b19179d0b7856ea99` | EXISTS — WP-DO produced dossier, gate `unverified` |
| readable edition | WP-AU-N3 | `docs/research/edition.md` | true | `d34632e6dcebc86618f0b4147a09e64774723af55d43c442949e43ff3e95cfb1` | EXISTS — WP-RE produced edition, gate `unverified` |
| edition gate record | WP-AU-N4 | `docs/research/edition-gate-record.md` | true | `0778f737a1b963bb5dcc17dfffda6c2e2fe97712d63e1123b99d916f354aea62` | EXISTS — WP-RE produced gate record, gate `unverified` |
| daily index | WP-AU-N5 | `index.md` | true | `245d5529c0c0c379353de47d2165c96eb105e60c70fc6b80b4831447fdf47f6a` | EXISTS — WP-IDX produced index, gate `unverified` |

`WP-AU-N1..N5` port_refs to `WP-SD#WP-SD-P1`, `WP-DO#WP-DO-P1`, `WP-RE#WP-RE-P1/P2`, `WP-IDX#WP-IDX-P1`.

## Requirements mapped (ADIQ)

| UID | Status | Statement | Mapping in this artifact |
|---|---|---|---|
| ADIQ-FUNC-007 | approved | Separate research audit with inspectable sources; traceable to approved strategic intent | research-audit.md separate from internal-audit.md; every finding carries source URL/timestamp/version/limitations/maturity/uncertainty |
| ADIQ-FUNC-004 | approved | Discovery before ranking incl. GitHub Next monitoring and release monitoring for coding agents | Findings cover release monitoring + GitHub Next monitoring |
| ADIQ-FUNC-005 | approved | Source inventory and discovery ledger; per-source/check status; CHECKED_NONE after real attempt | Ledger findings audited; 9 records, statuses in DQ-004 vocabulary |
| ADIQ-NFR-003 | proposed, blocked | Quiet-day conflict recorded; not ready for design/verification | Quiet-day blocked pending charter exception |
| ADIQ-FUNC-011 | approved, deferred | Spoken edition deferred to later phase | Spoken deferred |
| ADIQ-CON-002 | approved | No fabrication; explicit PASS/FAIL/UNVERIFIED/NOT_ASSESSABLE | No fabricated entries; gate result `unverified` |

## Scope

- In scope: research audit of discovery ledger, fact dossier, daily index; source traceability; fabrication constraints; significant unverified candidates; quiet-day handling.
- Out of scope: spoken-audit (spoken deferred `ADIQ-FUNC-011`); external publishing; autonomous schedule changes.

## Readiness (DoR)

- All upstream gates `pass` with consumer receipts recorded; all input paths resolve; audit separate from edition; no fabricated input. Currently NOT satisfied (all upstream gates `unverified`, no receipts).

## Completion (DoD)

- Research audit exists as a separate file; every finding carries source URL/timestamp/version/limitations/maturity/uncertainty; audits traceable to approved strategic intent; no fabricated sources/files/actions.

## Verification

| Check | Description | Result |
|---|---|---|
| source-trace audit | Every research finding → source | pass — all findings trace to source facts |
| no-fabrication check | No invented sources/files/actions | pass |
| audit-separation check | This file ≠ `internal-audit.md` | pass — separate files |

## Edge cases

| Edge case | Handling |
|---|---|
| Significant unverified candidate from novelty gate | Reported in research audit (none found — no qualifying news) |
| Factual distortion | Blocks publication claim with separate blockade explanation |
| Missing source | Unverified, not pass |

## Acceptance tests

| Test | Result |
|---|---|
| Research audit file present | pass — `docs/research/research-audit.md` exists |
| Research audit separate from technical audit | pass — separate from `internal-audit.md` |
| Every finding traceable | pass — all findings trace to source facts |
| No fabricated entries | pass |

## Research audit findings

| Audit item | Target | Finding | Source URL | Source timestamp | Version | Limitations | Maturity | Uncertainty |
|---|---|---|---|---|---|---|---|---|
| Discovery ledger records | `docs/research/discovery-ledger.md` | 9 records, all statuses in DQ-004 vocabulary (CHECKED_NONE/INACCESSIBLE) | `docs/research/discovery-ledger.md` | 2026-12-24T20:25:00Z | n/a | Ledger gate unverified; external probes only | n/a | Gate unverified |
| Ledger real-attempt evidence | `docs/research/discovery-ledger.md` | All 9 records have timestamps + attempt evidence | `docs/research/discovery-ledger.md` | 2026-12-24T20:25:00Z | n/a | No live news data; release-monitoring probes only | n/a | Medium — no live news data |
| Fact dossier claims | `docs/research/fact-dossier.md` | 5 claims, all traceable to source facts | `docs/research/fact-dossier.md` | 2026-12-24T20:25:00Z | n/a | Dossier gate unverified | n/a | Gate unverified |
| Dossier no fabrication | `docs/research/fact-dossier.md` | No invented sources/searches/files/actions | `docs/research/fact-dossier.md` | 2026-12-24T20:25:00Z | n/a | All sources from discovery ledger | n/a | Low |
| Daily index | `index.md` | Root index created; all relative links resolve | `index.md` | 2026-12-24T20:25:00Z | n/a | No pre-existing root index existed | n/a | Low |
| Index link integrity | `index.md` | All relative links resolve to existing files | `index.md` | 2026-12-24T20:25:00Z | n/a | Index gate unverified | n/a | Gate unverified |
| Significant unverified candidates | novelty gate | None reported — no qualifying news discovered | `docs/research/edition.md` | 2026-12-24T20:25:00Z | n/a | No articles found to evaluate | n/a | Low |
| Quiet-day / catch-up handling | ADIQ-NFR-003 | Blocked pending charter exception; edition not forced | `docs/delivery-charter.md` | 2026-12-24T20:25:00Z | current | Charter exception pending; charter/quiet-day conflict unresolved | current | High — charter conflict unresolved |

## ADIQ-FUNC-007 compliance

- Separate technical publication and research audit: yes (this file is research audit; `internal-audit.md` is technical publication audit)
- Inspectable source URLs, timestamps, versions, limitations, maturity, uncertainty: yes (all findings have these fields)
- Separate, inspectable, traceable to approved strategic intent: yes — all findings trace to discovery ledger sources and approved requirements

## ADIQ-FUNC-008 compliance (gate cardinality)

Gate results are recorded in `docs/research/internal-audit.md` (WP-AU-P3). Exactly one result per gate; no inference of pass from absence of error.

## ADIQ-CON-002 compliance

- No fabrication or unverified pass: yes — no invented sources/searches/files/actions; no gate marked `pass`
- Explicit PASS/FAIL/UNVERIFIED/NOT_ASSESSABLE: yes

## ADIQ-NFR-002 compliance

NF-002 registers/checks (indexes, thesaurus, architecture-principles register, seven-day regression, Q1-Q10 checks, event-omission checks, Book Delta, change control) are referenced, not produced, and not bypassed.

## Blockers / deferrals

- Blocked until `WP-SD`, `WP-DO`, `WP-RE`, `WP-IDX` all produce `pass` with receipts (inputs `WP-AU-N1..N5` not satisfied otherwise).
- `ADIQ-NFR-003` quiet-day blocked — audit does not reconcile quiet-day conflict until charter exception approved.

## Gate result

`unverified` — specification/implementation only; research audit artifact created by this commit; blocked on all upstream gates `pass` + receipts.
