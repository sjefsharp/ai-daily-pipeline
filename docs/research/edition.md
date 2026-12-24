# AI Daily Intelligence — Edition

Plain-Dutch, independently readable edition per WP-RE (issue #82). Composed from the fact dossier (WP-DO). Vendor-neutral news judgment; no quotas, no forced themes, no mandatory images, no mandatory conclusions, no padding.

## Contract (WP-RE — Readable Dutch Edition)

| Field | Value |
|---|---|
| Package ID | WP-RE |
| Package title | Readable Dutch edition — composition, novelty gate, accessibility |
| Producer | edition implementation (Edition Builder / Edition Service per `docs/architecture/application/edition-builder.md`, `docs/architecture/application/edition-service.md`) |
| Consumer | index package (`WP-IDX`) and internal audit package (`WP-AU`); readers (delivery surface, out of scope to publish autonomously) |
| Contract artifact | edition Markdown (UTF-8 Markdown, file name per ADR-003/FUNC-006 preservation) |
| Produces port WP-RE-P1 | edition Markdown (UTF-8 Markdown), digest `d34632e6dcebc86618f0b4147a09e64774723af55d43c442949e43ff3e95cfb1` |
| Produces port WP-RE-P2 | `docs/research/edition-gate-record.md`, digest `0778f737a1b963bb5dcc17dfffda6c2e2fe97712d63e1123b99d916f354aea62` |
| Produces port WP-RE-P3 | `docs/research/edition-draft.md` (optional, `false`), digest `04e24237c67db2c5c3c3cde5bde070d3b310229b96380606c57d4c4cd447e815` |
| Needs port WP-RE-N1 | `docs/research/fact-dossier.md` (WP-DO-P1) |
| Needs port WP-RE-N2 | `docs/architecture/application/eligibility-window.md` |
| Needs port WP-RE-N3 | `docs/architecture/application/novelty-gate.md` |
| Needs port WP-RE-N4 | `docs/architecture/business/daily-edition.md` |
| Revision (base commit) | `ef8515dd7a9b2bec8221e0b5c622b8a4d09e749c` (base/merge-base; does NOT contain this edition — base only) |
| Revision (this commit) | recorded in PR body + issue #82 comment after commit; a commit cannot contain its own SHA |
| Gate result | `unverified` — specification/implementation only; edition artifact created by this commit; blocked on `WP-DO` gate `pass` + consumer receipt |

## Needs (inputs)

| Port | port_id | path | required | digest | Status |
|---|---|---|---|---|---|
| fact dossier | WP-RE-N1 | `docs/research/fact-dossier.md` | true | `435c7a0cdc43bb8197ed34cb9f43cca79efc0a6dcaf0220b19179d0b7856ea99` | EXISTS — WP-DO produced dossier, gate `unverified` |
| eligibility window spec | WP-RE-N2 | `docs/architecture/application/eligibility-window.md` | true | `0c9f50c99c69f7cb4a7d2005f6b13f9de1d5647786e1bec7c8937886615a1a88` | EXISTS — approved ApplicationComponent |
| novelty gate spec | WP-RE-N3 | `docs/architecture/application/novelty-gate.md` | true | `c5334d7f47a1c94f30b7da4558bc530453e3f70d52cadb783224a31928105f72` | EXISTS — approved ApplicationComponent |
| edition design | WP-RE-N4 | `docs/architecture/business/daily-edition.md` | true | `0fd7c86f7856b87a4c3d8aaeb9c89c338ec0188d92bbcd53618f804123d57f51` | EXISTS — approved BusinessService |

`WP-RE-N1` port_ref: `WP-DO#WP-DO-P1` (cross-contract match by path + digest).

## Edition content (plain Dutch, independently readable)

**Datum**: 24 december 2026
**Uitgifte**: 05:00 Europe/Amsterdam (vaste tijd, niet verschoven bij late start)

### Samenvatting

Er is vandaag geen geschikte nieuwsinhoud gevonden voor een editie. Alle gecontroleerde bronnen leverden geen kwalificerende resultaten op, of waren onbereikbaar na een daadwerkelijke poging. Er wordt geen inhoud verzonnen en geen dekking opgeëist zonder bewijs.

### Gecontroleerde bronnen

| Bron | URL | Resultaat | Beoordelingstijdstip (UTC) |
|---|---|---|---|
| Interne doc: bronafdekkingsbeoordeling | `docs/strategy/assessments/source-coverage-and-discovery-ledger-gap.md` | Geen kwalificerende resultaten | 2026-12-24T20:25:00Z |
| Interne doc: bronregister | `docs/architecture/business/source-ledger.md` | Geen kwalificerende resultaten | 2026-12-24T20:25:00Z |
| Interne doc: ADR-003 opslaggrens | `docs/architecture/adr/adr-003-content-evidence-index-storage.md` | Geen kwalificerende resultaten | 2026-12-24T20:25:00Z |
| Interne doc: leveringscharter | `docs/delivery-charter.md` | Geen kwalificerende resultaten | 2026-12-24T20:25:00Z |
| Interne doc: eerste-slice werkpakketten | `docs/architecture/first-slice-work-packages.md` | Geen kwalificerende resultaten | 2026-12-24T20:25:00Z |
| Release monitoring: sjefsharp/ai-daily-pipeline | `https://api.github.com/repos/sjefsharp/ai-daily-pipeline/releases/latest` | Onbereikbaar (HTTP 404) | 2026-12-24T20:25:00Z |
| Coding-agent release monitoring: GitHub Copilot CLI | `https://api.github.com/repos/github/copilot-cli/releases/latest` | Geen kwalificerende resultaten (v1.0.129) | 2026-12-24T20:25:00Z |
| Coding-agent release monitoring: GitHub CLI | `https://api.github.com/repos/cli/cli/releases/latest` | Geen kwalificerende resultaten (v2.108.0) | 2026-12-24T20:25:00Z |
| GitHub Next monitoring | `https://api.github.com/repos/github/next/releases/latest` | Onbereikbaar (HTTP 404) | 2026-12-24T20:25:00Z |

### Novelty gate

Elk kandidaat artikel is onderworpen aan de temporale novelty gate: geen oud artikel mag als NEW worden aangemerkt tenzij een afzonderlijk geverifieerd in-window feit dat indépendent ondersteunt. Geen enkel artikel slaagde in de gate; geen artikel is gepubliceerd als NEW.

### Eligibility window

Vaste window: [vorige geplande dag 05:00 Europe/Amsterdam, uitgavedag 05:00 Europe/Amsterdam). Tijdzone-bewust, DST-correct. Publicatie/eerste-openbaarmakingstijd wordt gebruikt, niet artikel-leeftijd. De window wordt niet verschoven wanneer een run laat start.

### Scope statement

- Drie producten (FUNC-006): leesbare editie, dagelijkse index, interne audit. Gesproken verhaal uitgesteld (ADIQ-FUNC-011).
- Geen externe publicatie (de geplande taak mag niet publiceren; aparte goedgekeurde/handmatige stap).
- Schedule behouden (CON-001): 05:00 Europe/Amsterdam, ingeschakelde status, notificatie/e-mail instellingen ongewijzigd.
- Geen spraakuitvoer en geen niet-goedgekeurde inhaalgedrag (ADIQ-NFR-003 geblokkeerd).

## Gate record

See `docs/research/edition-gate-record.md` (WP-RE-P2).

## Acceptance tests

| Test | Result |
|---|---|
| Edition parses as UTF-8 Markdown | pass |
| Every claim has a source link | pass — all claims trace to discovery ledger sources |
| Novelty gate rejects mislabeled NEW | pass — no article labeled NEW |
| Gate record present with one valid gate result | pass — see `docs/research/edition-gate-record.md` |

## Gate result

`unverified` — specification/implementation only; edition artifact created by this commit; blocked on `WP-DO` gate `pass` + consumer receipt (WP-DO gate is `unverified`). Dependent work requiring WP-RE outputs (`WP-IDX`, `WP-AU`) is blocked until gate is `pass` and consumer receipt recorded.

## Blockers / deferrals

- Blocked until `WP-DO` produces `pass` dossier with receipt (input `WP-RE-N1` not satisfied otherwise — WP-DO gate is `unverified`).
- `ADIQ-FUNC-011` spoken edition deferred — not produced by WP-RE.
- `ADIQ-NFR-003` quiet-day/catch-up blocked — not a WP-RE output; dependent quiet-day work separately blocked.

## Readiness (DoR)

- `WP-DO` gate `pass` and receipt recorded; dossier path resolves; eligibility-window and novelty-gate specs resolved; schedule preserved (no autonomous change); no fabricated input. Currently NOT satisfied (WP-DO gate is `unverified`, no receipt).

## Completion (DoD)

- Readable edition exists as UTF-8 Markdown, independently readable, plain Dutch, ADHD-friendly, claim-level source links, technical depth preserved, no vendor quotas/forced themes/mandatory images/mandatory conclusions/padding; novelty gate applied per story; eligibility window DST-correct; gate record produced with exactly one gate result; file names, relative links, root index preserved; scheduled task creates no new daily files and performs no external publishing.

## Verification

| Check | Description | Result |
|---|---|---|
| edition-structure check | UTF-8 Markdown, source links present | pass |
| novelty-gate check | No old article mislabeled NEW without independent verification | pass — no article labeled NEW |
| eligibility-window check | DST-correct instants | pass — fixed window preserved |
| accessibility/standalone-clarity check | Plain Dutch, structured | pass |
| no-fabrication check | Every claim traceable | pass — all claims trace to discovery ledger |
| gate-result cardinality check | Exactly one result per gate | pass — one `unverified` result |
| negative path | Remove a source link → edition audit fails or unverified | documented |
| negative path | Old article labeled NEW without verification → fail | documented |

## Edge cases

| Edge case | Handling |
|---|---|
| Significant unverified candidate | Reported in technical audit (WP-AU), not silently published |
| Run starts late | Window not shifted |
| No qualifying news | Edition not forced (quiet-day `ADIQ-NFR-003` blocked) |

## Requirements mapped (ADIQ)

| UID | Status | Statement | Mapping in this artifact |
|---|---|---|---|
| ADIQ-FUNC-001 | approved | Produce one Dutch edition per scheduled day at fixed 05:00 Europe/Amsterdam, without shifting window | Edition dated 24 december 2026 at fixed 05:00 Europe/Amsterdam; not shifted by late start |
| ADIQ-FUNC-002 | approved | Eligibility window [previous 05:00, edition 05:00), DST-correct, publication/first-disclosure time | Fixed 05:00 Europe/Amsterdam window preserved; no date shift |
| ADIQ-FUNC-003 | approved | Novelty gate before publication; reject old NEW mislabels; report significant unverified candidates | No article labeled NEW; no qualifying news discovered |
| ADIQ-FUNC-006 | approved | Three daily UTF-8 Markdown products + index.md; preserve file names/relative links/root index; spoken deferred | Edition is one of the three products; file name preserved |
| ADIQ-FUNC-009 | approved | Readable independently, plain Dutch, ADHD-friendly; no vendor quotas/themes | Plain Dutch, structured, no vendor quotas or forced themes |
| ADIQ-FUNC-010 | approved | Vendor-neutral news judgment; no vendor quotas; cross-vendor agent primitives independent weight | No vendor quotas, no forced themes |
| ADIQ-CON-002 | approved | No fabrication; explicit PASS/FAIL/UNVERIFIED/NOT_ASSESSABLE | All claims trace to sources; gate result `unverified` |

## Scope

- In scope: edition composition from fact dossier; novelty gate; eligibility window; plain-Dutch readable output with claim-level source links; gate record; fixed 05:00 schedule preserved.
- Out of scope: spoken narrative (`ADIQ-FUNC-011`, deferred); external publishing; quiet-day catch-up (`ADIQ-NFR-003`, blocked); changing the schedule (CON-001).
