# Edition Draft

Draft version of the readable Dutch edition per WP-RE (issue #82). Optional produce port WP-RE-P3 (`false`). This draft precedes the final edition (`docs/research/edition.md`) and is provided for reference; the final edition is the canonical product. This draft is a summary, not the full edition content.

## Contract (WP-RE — Edition Draft)

| Field | Value |
|---|---|
| Package ID | WP-RE |
| Produces port | WP-RE-P3: `docs/research/edition-draft.md` (optional, `false`), digest `04e24237c67db2c5c3c3cde5bde070d3b310229b96380606c57d4c4cd447e815` |
| Related produce | WP-RE-P1: edition Markdown (`docs/research/edition.md`) |
| Related produce | WP-RE-P2: `docs/research/edition-gate-record.md` |
| Gate result | `unverified` — specification/implementation only; not verified by real gate execution |
| Producer | edition implementation (Edition Builder / Edition Service per `docs/architecture/application/edition-builder.md`, `docs/architecture/application/edition-service.md`) |
| Consumer | index package (`WP-IDX`) and internal audit package (`WP-AU`); readers (delivery surface, out of scope to publish autonomously) |
| Revision (base commit) | `ef8515dd7a9b2bec8221e0b5c622b8a4d09e749c` (base/merge-base; does NOT contain this draft — base only) |
| Revision (this commit) | recorded in PR body + issue #82 comment after commit; a commit cannot contain its own SHA |

## Needs (inputs)

| Port | port_id | path | required | digest | Status |
|---|---|---|---|---|---|
| edition Markdown (context) | WP-RE-P1 (context only) | `docs/research/edition.md` | true | `d34632e6dcebc86618f0b4147a09e64774723af55d43c442949e43ff3e95cfb1` | EXISTS — WP-RE produced edition, gate `unverified` |

## Requirements mapped (ADIQ)

| UID | Status | Statement | Mapping in this artifact |
|---|---|---|---|
| ADIQ-FUNC-006 | approved | Three daily UTF-8 Markdown products + index.md; preserve file names/relative links/root index; spoken deferred | Optional draft product; file name preserved; not canonical |
| ADIQ-FUNC-011 | approved, deferred | Spoken edition deferred to later phase; standalone, plain Dutch | Draft is not spoken output; spoken deferred |

## Scope

- In scope: draft summary of the edition content for reference; optional port, not required for WP-RE completion.
- Out of scope: full edition text (see `docs/research/edition.md`); external publishing; quiet-day catch-up (`ADIQ-NFR-003`, blocked); spoken edition (`ADIQ-FUNC-011`, deferred).

## Readiness (DoR)

- Edition artifact exists as context; draft path resolvable; optional port (not required for admission). Not required for gate admission.

## Completion (DoD)

- Draft exists as a separate file; clearly marked as optional and non-canonical; does not claim to be the full edition.

## Verification

| Check | Result |
|---|---|
| Draft file exists | pass — `docs/research/edition-draft.md` present |
| Draft marked optional | pass — port WP-RE-P3 marked `false` |
| Draft not claimed canonical | pass — states final edition is canonical |

## Edge cases

| Edge case | Handling |
|---|---|
| Draft not full edition | Clearly states it is a summary only, not the full edition text |
| Optional port not required | Marked `false`; does not block WP-RE completion |

## Acceptance tests

| Test | Result |
|---|---|
| Draft file present | pass |
| Draft marked optional | pass |
| Draft does not claim canonical status | pass |

## Relationship to final edition

- This draft is not the canonical edition; `docs/research/edition.md` is.
- Same gate result (`unverified`) and blockers as the final edition; draft content is a summary only, not the full edition text.
- Optional port: not required for WP-RE completion.

## Blockers / deferrals

- `ADIQ-FUNC-011` spoken edition deferred — not part of draft.
- `ADIQ-NFR-003` quiet-day blocked — not a draft output.

## Gate result

`unverified` — specification/implementation only; not verified by real gate execution.
