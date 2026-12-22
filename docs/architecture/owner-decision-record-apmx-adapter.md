# Owner decision record — APMX adapter vs continued existing contract validation

## Issue and status
- Decision under: issue #69 "2.2 Define canonical phase contracts and matching work-product ports" (parent head #60, programme #58); dependency #112 (APMX bounded research) satisfied with static evidence.
- This record is a **draft for owner sign-off**. It records the decision, rationale, version, migration/rollback, and unresolved gaps before finalizing the canonical contract format. It is **not** an adoption decision.
- Status: open — awaiting owner decision. #69 remains open per the #58 coordinator/closure protocol; this record is evidence for coordinator verification, not a closure record.
- Source: issue #112 research artifact, sha256 `ee10221c6d42c1742812ea09b0f04c11bc6701423e8223ca47caaf512e8bbc0a` (§1 recommendation, §2 fit-gap matrix FG-01–FG-29, §7 security boundary, §8 validator/CI comparison, §9 Hermes integration, §10 proposed ADR-011, §13 blockers).
- Repository baseline: `main` = `932cf7460d367e94849f460f50b94df8ddc14c50`; changes on branch `chore/canonical-phase-contracts-69` only, committed locally; not pushed, not merged to main.

## Owner boundary (authoritative)
Owner `sjefsharp` authorized issue #112 as **bounded research/planning only on 2026-12-22** and has **not**:
- adopted APMX,
- authorized APMX installation,
- authorized a runtime proof of concept,
- authorized a new dependency,
- authorized repo changes on `main`.

Therefore #69 finalizes **only** the canonical contract format decision. Continued existing contract validation is the default; the APMX adapter question remains open and blocked pending a separate owner decision.

## Decision record (fields to be completed/signed by the owner)

| Field | Recorded value (draft) |
|---|---|
| **Decision** | Not adopted (draft). Continue existing canonical phase contracts, ArchiMate model, StrictDoc baseline, validators, and CI as the default. APMX is not adopted as architecture authority, replacement for ArchiMate/StrictDoc/Hermes/existing contracts, or mandatory workflow engine. |
| **Rationale** | #112 fit-gap matrix (static, v0.8.0): APMX is a narrow agent-only contract runner; no native Hermes adapter (runtime registry: Copilot/OpenCode/replay, Codex refused); no sandbox or spend cap (`isolation: unavailable`, `spend_cap: unavailable`); harness/model recorded, not enforced; upstream #30 (package identity in receipts) and #39 (harness/model policy) open; #60 (APM 1.0.0 backend) open; repo CI has no attestation job and no `factories.signers`; APMX `COMPLETE/0`, `audit VALID/0`, or check exit 0 is not final handoff PASS; missing receipt/definition mismatch/23 → blocked/unverified. Existing checks cover PR/commit hygiene, generated views, StrictDoc export, and model validation but not yet phase-contract ports/DoR/DoD/approval/receipt (FG-25, static/unverified — #78/#79 own implementation). |
| **Version (if later piloted)** | APMX 0.8.0, source `33f1a5e92e40ecae81aafcd697bbd7127731f811` ≡ v0.8.0 release `fae2067a0dc6ff07beda714015ff9e648f41ce63` (`src/`/`tests/` identical to tag), docs `3b52dff220ee61fe391d81407ce0fc1511ab6d3b`; exact revision/digest recorded at pilot time. |
| **Migration** | None now. Any later migration uses a **thin, replaceable adapter/profile** behind the canonical contract record; no fork, no Hermes core changes, no core replacement. APMX used only for optional static plan/check/replay/audit evidence in an isolated, read-only, disposable fixture outside the repository; no model calls, no paid usage, no upstream contact, no repository mutation; existing CI trust anchor and independent reviewer retained. |
| **Rollback** | Revert validator/CI/workflow changes; keep historical receipts; re-run existing checks; record rollback evidence. Adapter/profile is removable; no lockfile/CI adoption until separately approved. |
| **Unresolved gaps** | No native Hermes adapter observed (new integration surface, design + owner approval required); no isolation/spend certification; unsigned local receipts are content-bound, not authenticated (requires `require_signed` + allowed signer + online audit); signer identity absent from repo CI; #30/#39/#60 upstream open. |
| **Exact blocker** | Owner `sjefsharp` has not adopted APMX and has not authorized APMX installation, runtime PoC, new dependency, or repo changes on `main`. #69 format decision proceeds with existing contracts as canonical; APMX adapter question stays open and blocked until a separate owner decision. #69 stays open; coordinator verifies; do not close. |
| **Approver** | Pending owner decision (`sjefsharp`) |
| **Date** | Pending owner decision |

## Related positions carried forward
- `ADIQ-NFR-003`: proposed and blocked, pending approved charter exception/amendment; not a design or verification input, not PASS.
- `ADIQ-FUNC-011`: approved but deferred (spoken edition); not delivered in the first slice, not PASS.
- No new ArchiMate element types or invented relations (Work Package, Implementation Event, Deliverable, Contract) — proposed only under #112 §5.4, not applied; any addition requires #109 ADR and owner approval.
- No second contract metamodel: the canonical record references ArchiMate IDs/StrictDoc UIDs/APMX fields without duplicating them (#112 §5.1).
