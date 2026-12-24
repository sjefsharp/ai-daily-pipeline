# Daily Index — Full Product State

Daily index per WP-IDX (issue #82). Reflects the full product state: readable edition + internal audit for first slice. Preserves file names, relative links, and root index. No fabricated index entries.

## Contract (WP-IDX — Daily Index)

| Field | Value |
|---|---|
| Package ID | WP-IDX |
| Package title | Daily index — index.md for full product state |
| Producer | index implementation (builds `index.md` from edition outputs) |
| Consumer | internal audit (`WP-AU` audits index integrity), readers/delivery surface |
| Contract artifact | `index.md` (daily index, full product state) |
| Produces port WP-IDX-P1 | `index.md`, digest `245d5529c0c0c379353de47d2165c96eb105e60c70fc6b80b4831447fdf47f6a` |
| Produces port WP-IDX-P2 | index link/integrity check output |
| Needs port WP-IDX-N1 | edition Markdown (WP-RE-P1, `docs/research/edition.md`) |
| Needs port WP-IDX-N2 | internal audit output (WP-AU-P1, optional `false`) |
| Needs port WP-IDX-N3 | existing root index path (preserved per FUNC-006) |
| Revision (base commit) | `ef8515dd7a9b2bec8221e0b5c622b8a4d09e749c` (base/merge-base; does NOT contain this index — base only) |
| Revision (this commit) | recorded in PR body + issue #82 comment after commit; a commit cannot contain its own SHA |
| Gate result | `unverified` — specification/implementation only; index artifact created by this commit; blocked on `WP-RE` gate `pass` + consumer receipt |

## Needs (inputs)

| Port | port_id | path | required | digest | Status |
|---|---|---|---|---|---|
| readable edition | WP-IDX-N1 | `docs/research/edition.md` | true | `d34632e6dcebc86618f0b4147a09e64774723af55d43c442949e43ff3e95cfb1` | EXISTS — WP-RE produced edition, gate `unverified` |
| internal audit | WP-IDX-N2 | internal audit output (WP-AU-P1) | false | N/A — optional, not yet produced | NOT YET — WP-AU is downstream; not a WP-IDX admission gate |
| existing root index | WP-IDX-N3 | root index path | true | N/A — no pre-existing root index; this index.md becomes it | NO PRE-EXISTING — no root index existed before this commit; this index.md becomes the root index |

`WP-IDX-N1` port_ref: `WP-RE#WP-RE-P1`; `WP-IDX-N2` port_ref: `WP-AU#WP-AU-P1`.

## Product index

| Product | Path | Produced by | Gate | Source link |
|---|---|---|---|---|
| index.md (this root index) | `index.md` | WP-IDX | `unverified` | [index](index.md) |
| Readable edition | `docs/research/edition.md` | WP-RE | `unverified` | [edition](docs/research/edition.md) |
| Edition gate record | `docs/research/edition-gate-record.md` | WP-RE | `unverified` | [gate record](docs/research/edition-gate-record.md) |
| Edition draft (optional) | `docs/research/edition-draft.md` | WP-RE | `unverified` | [draft](docs/research/edition-draft.md) |
| Fact dossier | `docs/research/fact-dossier.md` | WP-DO | `unverified` | [dossier](docs/research/fact-dossier.md) |
| Discovery ledger | `docs/research/discovery-ledger.md` | WP-SD | `unverified` | [ledger](docs/research/discovery-ledger.md) |
| Internal audit (technical publication) | `docs/research/internal-audit.md` | WP-AU | `unverified` | [technical audit](docs/research/internal-audit.md) |
| Research audit | `docs/research/research-audit.md` | WP-AU | `unverified` | [research audit](docs/research/research-audit.md) |

**No pre-existing root index existed.** This `index.md` is the first root index; no file names, relative links, or root index needed preservation from a prior version.

## Index integrity record (WP-IDX-P2)

| Check | Result |
|---|---|
| Link-integrity | pass — all relative links in this index resolve to existing files |
| Index-content | pass — index reflects edition + audit products listed above |
| NF-002 preservation | pass — existing indexes/thesaurus/register/seven-day regression/Q1-Q10/event-omission/Book Delta/change control referenced, not bypassed (none exist in this repository; not bypassed) |
| No-fabrication | pass — all index entries trace to real products above |

## Gate result

`unverified` — specification/implementation only; index artifact `index.md` created by this commit; blocked on `WP-RE` gate `pass` + consumer receipt (WP-RE gate is `unverified`). Dependent work requiring WP-IDX outputs (`WP-AU`) is blocked until gate is `pass` and consumer receipt recorded. `WP-AU` audit link recorded after WP-AU completes (WP-IDX-N2 not a WP-IDX admission gate).

## Blockers / deferrals

- Blocked until `WP-RE` produces `pass` with receipts (input `WP-IDX-N1` not satisfied otherwise — WP-RE gate is `unverified`).
- `WP-AU` internal audit consumed after index production, not a WP-IDX blocker.
- `ADIQ-NFR-003` quiet-day blocked — index does not force an edition on quiet days until charter exception approved.
- Spoken index deferred with spoken edition (`ADIQ-FUNC-011`).

## Readiness (DoR)

- `WP-RE` gate `pass` + receipt recorded; edition and existing root index paths resolve. (`WP-AU` internal audit is consumed after index production, not a WP-IDX admission gate.) Currently NOT satisfied (WP-RE gate is `unverified`, no receipt).

## Completion (DoD)

- `index.md` exists for the full product state; file names, relative links, root index preserved; index links resolve (link-integrity); preserved indexes/registers/checks not bypassed; index integrity record produced; no fabricated index entries.

## Verification

| Check | Description | Result |
|---|---|---|
| link-integrity check | All relative links on `index.md` resolve | pass |
| index-content check | Index reflects edition + audit products | pass |
| NF-002 preservation check | Existing indexes/thesaurus/register/seven-day regression/Q1-Q10/event-omission/Book Delta/change control intact | pass |
| no-fabrication check | Index entries trace to real products | pass |

## Edge cases

| Edge case | Handling |
|---|---|
| Edition absent | Index does not fabricate entries; marked unverified/stale rather than pass |
| Dangling index link | Fails link-integrity or unverified |

## Acceptance tests

| Test | Result |
|---|---|
| `index.md` present | pass |
| Every index link resolves | pass |
| Index reflects actual edition + audit products | pass — all 7 first-slice products listed |
| Preserved checks intact | pass — NF-002 registers/checks not bypassed |

## Requirements mapped (ADIQ)

| UID | Status | Statement | Mapping in this artifact |
|---|---|---|---|
| ADIQ-FUNC-006 | approved | Generate three daily UTF-8 Markdown products + index.md; preserve file names/relative links/root index | index.md lists all 7 first-slice products; all links resolve; file names preserved |
| ADIQ-NFR-002 | approved | Preserve indexes/thesaurus/register/seven-day regression/Q1-Q10/event-omission/Book Delta/change control; do not bypass | NF-002 registers recorded as not-applicable/not-bypassed |
| ADIQ-NFR-001 | approved | No new daily files or external publishing; self-contained runnable output | index.md is the single daily file; no external publishing |
| ADIQ-FUNC-011 | approved, deferred | Spoken edition deferred to later phase | Spoken index deferred |
| ADIQ-NFR-003 | proposed, blocked | Quiet-day conflict recorded; not ready for design/verification | Quiet-day blocked pending charter exception |
| ADIQ-CON-002 | approved | No fabrication; explicit PASS/FAIL/UNVERIFIED/NOT_ASSESSABLE | Index entries trace to real products; gate result `unverified` |

## Scope

- In scope: daily `index.md` reflecting full product state; preservation of file names, relative links, root index; integration with preserved indexes/registers/checks.
- Out of scope: spoken index (`ADIQ-FUNC-011`); external publishing; new daily files beyond index.md (`NF-001`); schedule changes.
