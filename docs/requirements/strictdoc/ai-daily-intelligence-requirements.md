# AI Daily Intelligence requirements

This is the owner-approved StrictDoc requirements baseline. It is not a replacement for the ArchiMate model. Approved ArchiMate elements remain the strategic source of truth. The baseline was approved by owner `sjefsharp` on 2026-12-21 as written, except `ADIQ-NFR-003`, which is proposed and blocked pending an approved charter exception or amendment. Scope deferrals and remaining design details are recorded in `decisions.md`. The operational contract draft is not approved strategic intent and is not used as a source.

## Scheduled edition delivery

**UID**: ADIQ-FUNC-001
**Status**: approved
**Statement**: The system shall produce one trustworthy Dutch edition per scheduled day at the fixed 05:00 Europe/Amsterdam reference time, without shifting the window when a run starts late.

## Eligibility window

**UID**: ADIQ-FUNC-002
**Status**: approved
**Statement**: The system shall compute the eligibility window as the half-open local interval [previous scheduled day 05:00, edition day 05:00) in Europe/Amsterdam, converted to timezone-aware instants with DST handled correctly, and shall use publication or first-disclosure time rather than the age of the underlying event.

## Novelty gate

**UID**: ADIQ-FUNC-003
**Status**: approved
**Statement**: The system shall apply the final per-story temporal novelty gate before publication, reject old articles mislabeled NEW unless a distinct qualifying in-window fact is independently verified, and report significant unverified candidates in the technical audit.

## Discovery before ranking

**UID**: ADIQ-FUNC-004
**Status**: approved
**Statement**: The system shall perform broad Ring 1/2/3 discovery before editorial ranking, including mandatory GitHub Next monitoring and release monitoring for coding agents.

## Source inventory and discovery ledger

**UID**: ADIQ-FUNC-005
**Status**: approved
**Statement**: The system shall persist a source inventory and discovery ledger with per-source and per-check status, shall use CHECKED_NONE only after a real attempted check, and shall distinguish inaccessible access from no news without claiming coverage without evidence.

## First-slice product set

**UID**: ADIQ-FUNC-006
**Status**: approved
**Statement**: The system shall generate exactly the existing three daily UTF-8 Markdown products and daily index.md for the full product state; the first slice delivers the readable edition, daily index, and internal audit, while the spoken narrative is deferred to a later phase; file names, relative links, and the existing root index shall be preserved.

## Evidence and audit separation

**UID**: ADIQ-FUNC-007
**Status**: approved
**Statement**: The system shall preserve a separate technical publication and research audit with inspectable source URLs, timestamps, versions, limitations, maturity, and uncertainty, and shall keep the technical publication and research audit separate, inspectable, and traceable to approved strategic intent.

## Gate statuses

**UID**: ADIQ-FUNC-008
**Status**: approved
**Statement**: The system shall record exactly one gate result of PASS, FAIL, UNVERIFIED, or NOT_ASSESSABLE per gate, shall not infer pass from the absence of an error, and shall let a critical known unresolved omission or factual distortion block a claim of completed publication while explaining the blockade separately.

## Readable accessibility and standalone clarity

**UID**: ADIQ-FUNC-009
**Status**: approved
**Statement**: The readable edition shall be independently readable, visually structured, in plain Dutch, and ADHD-friendly while preserving technical depth and claim-level source links, without vendor quotas, forced topical themes, mandatory images, mandatory architecture conclusions, or padding.

## Vendor-neutral news judgment

**UID**: ADIQ-FUNC-010
**Status**: approved
**Statement**: The system shall apply vendor-neutral news judgment before personal tooling preference, shall not use vendor quotas, forced themes, mandatory images, mandatory conclusions, or padding, shall not start story selection from GitHub/Copilot/VS Code by default, and shall give cross-vendor agent primitives independent technical weight.

## Spoken independence (deferred)

**UID**: ADIQ-FUNC-011
**Status**: approved
**Statement**: The spoken edition shall stand alone for listeners who cannot reread, view illustrations, or click links, shall use plain Dutch and shall not read out citation strings, headings, or operational commentary, and shall be independently authored from one fact dossier without copying wording or structure from the readable edition. This requirement is deferred to a later phase and shall not be delivered in the first slice.

## Self-contained runnable output

**UID**: ADIQ-NFR-001
**Status**: approved
**Statement**: The repository shall remain self-contained and runnable by different tool-using models even when endpoints rate-limit or context is limited, the edition shall remain usable as UTF-8 Markdown, and the scheduled task shall not create new daily files or perform external publishing actions.

## Preserved checks and registers

**UID**: ADIQ-NFR-002
**Status**: approved
**Statement**: The system shall preserve the existing indexes, thesaurus, architecture-principles register, seven-day regression, Q1-Q10 checks, event-omission checks, Book Delta, and change control, and shall not bypass them.

## No scheduled task or system changes

**UID**: ADIQ-CON-001
**Status**: approved
**Statement**: The system shall not autonomously change this scheduled task or other systems, shall preserve the daily 05:00 Europe/Amsterdam schedule, enabled state, and existing notification/email settings, and before any separately authorized future task change shall snapshot the full current automation configuration, change only authorized fields, and read back and report discrepancies.

## No fabrication or unverified pass

**UID**: ADIQ-CON-002
**Status**: approved
**Statement**: The system shall never invent successful searches, sources, accessibility, files, or actions, shall not mark a gate passed merely because it is listed, and shall record explicit PASS, FAIL, UNVERIFIED, or NOT_ASSESSABLE results.

## Quiet-day and catch-up handling

**UID**: ADIQ-NFR-003
**Status**: proposed
**Statement**: The system shall record the conflict between a scheduled quiet day and the delivery charter's first-milestone requirement that the edition contain at least two items; it shall not fabricate, invent, or substitute stale content, and shall not use the quiet-day scenario as ready for design or verification until an approved charter exception or amendment reconciles the two contracts. Catch-up editions, if separately authorized later, shall be clearly labeled, shall not count toward the scheduled daily total, and shall not change the schedule.