# Owner decision record — APMX adapter vs continued existing contract validation

## Issue and status
- Decision under: issue #69 "2.2 Define canonical phase contracts and matching work-product ports" (parent head #60, programme #58); dependency #112 (APMX bounded research) satisfied with static evidence.
- This record is the **owner decision record**, not a draft. It records the decision, rationale, version, migration/rollback, unresolved gaps, and the remaining future-pilot boundary. It is **not** an APMX adoption decision.
- Status: **owner decision recorded 2026-12-22 — APMX not adopted now**. #69 remains open until this PR is merged and closure is recorded; B-68-1 remains a separate architecture blocker for finalizing/consuming new phase-contract semantics until #109 is recorded/approved. This record is the canonical APMX decision evidence.
- Decision source: issue #69 comment `7962348619` by `sjefsharp` on 2026-12-22.
- Source: issue #112 research artifact, sha256 `ee10221c6d42c1742812ea09b0f04c11bc6701423e8223ca47caaf512e8bbc0a` (§1 recommendation, §2 fit-gap matrix FG-01–FG-29, §7 security boundary, §8 validator/CI comparison, §9 Hermes integration, §10 proposed ADR-011, §13 blockers).
- Repository baseline: `main` = `932cf7460d367e94849f460f50b94df8ddc14c50`; changes on branch `chore/canonical-phase-contracts-69`, PR #114 open; decision recorded; merge pending.

## Owner boundary (authoritative)
Owner `sjefsharp` authorized issue #112 as **bounded research/planning only on 2026-12-22** and has **not**:
- adopted APMX,
- authorized APMX installation,
- authorized a runtime proof of concept,
- authorized a new dependency,
- authorized repo changes on `main`.

Therefore #69 finalizes **only** the canonical contract format decision. The owner has now recorded the adapter decision: not adopted now; existing validation remains canonical; a thin replaceable adapter is a future option only with separate authorization. The APMX adapter question remains open as a future option, not blocked for #69.

## Decision record (owner decision recorded 2026-12-22)

| Field | Recorded value |
|---|---|
| **Decision** | Not adopted now. Continue existing canonical phase contracts, ArchiMate model, StrictDoc baseline, validators, and CI as the default. APMX is not adopted as architecture authority, replacement for ArchiMate/StrictDoc/Hermes/existing contracts, or mandatory workflow engine. A thin replaceable adapter/profile remains a future option only with separate owner authorization. |
| **Rationale** | #112 fit-gap matrix (static, v0.8.0): APMX is a narrow agent-only contract runner; no native Hermes adapter (runtime registry: Copilot/OpenCode/replay, Codex refused); no sandbox or spend cap (`isolation: unavailable`, `spend_cap: unavailable`); harness/model recorded, not enforced; upstream #30 (package identity in receipts) and #39 (harness/model policy) open; #60 (APM 1.0.0 backend) open; repo CI has no attestation job and no `factories.signers`; APMX `COMPLETE/0`, `audit VALID/0`, or check exit 0 is not final handoff PASS; missing receipt/definition mismatch/23 → blocked/unverified. Existing checks cover PR/commit hygiene, generated views, StrictDoc export, and model validation but not yet phase-contract ports/DoR/DoD/approval/receipt (FG-25, static/unverified — #78/#79 own implementation). |
| **Version (if later piloted)** | APMX 0.8.0, source `33f1a5e92e40ecae81aafcd697bbd7127731f811` ≡ v0.8.0 release `fae2067a0dc6ff07beda714015ff9e648f41ce63` (`src/`/`tests/` identical to tag), docs `3b52dff220ee61fe391d81407ce0fc1511ab6d3b`; exact revision/digest recorded at pilot time. |
| **Migration** | None now. Any later migration uses a **thin, replaceable adapter/profile** behind the canonical contract record; no fork, no Hermes core changes, no core replacement. APMX used only for optional static plan/check/replay/audit evidence in an isolated, read-only, disposable fixture outside the repository; no model calls, no paid usage, no upstream contact, no repository mutation; existing CI trust anchor and independent reviewer retained. |
| **Rollback** | Revert validator/CI/workflow changes; keep historical receipts; re-run existing checks; record rollback evidence. Adapter/profile is removable; no lockfile/CI adoption until separately approved. |
| **Unresolved gaps** | No native Hermes adapter observed (new integration surface, design + owner approval required); no isolation/spend certification; unsigned local receipts are content-bound, not authenticated (requires `require_signed` + allowed signer + online audit); signer identity absent from repo CI; #30/#39/#60 upstream open; B-68-1 architecture blocker pending #109. |
| **Exact blocker** | No unresolved blocker for the APMX adapter decision or the #69 format decision as a proposal. APMX adoption remains not approved; a future pilot requires separate authorization and the conditions in Migration. B-68-1 remains an architecture blocker for finalizing/consuming new phase-contract semantics until #109 is recorded/approved. #69 may close after this record is merged and PR #114 is verified; no runtime PASS or adoption is claimed. |
| **Approver** | `sjefsharp` (owner/decider) |
| **Date** | 2026-12-22 |

## Related positions carried forward
- `ADIQ-NFR-003`: proposed and blocked, pending approved charter exception/amendment; not a design or verification input, not PASS.
- `ADIQ-FUNC-011`: approved but deferred (spoken edition); not delivered in the first slice, not PASS.
- No new ArchiMate element types or invented relations (Work Package, Implementation Event, Deliverable, Contract) — proposed only under #112 §5.4, not applied; any addition requires #109 ADR and owner approval.
- No second contract metamodel: the canonical record references ArchiMate IDs/StrictDoc UIDs/APMX fields without duplicating them (#112 §5.1).
