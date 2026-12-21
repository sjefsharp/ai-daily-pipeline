# ADR-003: Content, evidence, and index storage

- Status: accepted
- Date: 2026-12-21
- Decision-makers: Acting architect (agent) on behalf of owner `sjefsharp`
- Consulted: Owner `sjefsharp` (review)
- Informed: Repository readers
- Type: Technology / data
- Tags: storage, content, evidence, SQLite, indexes, Git, Neon, Supabase, database

## Context and Problem Statement

The system must preserve readable Markdown products, a source inventory/discovery ledger, technical and research audit evidence, indexes, thesaurus, principles register, seven-day regression, Q1-Q10 checks, event-omission checks, Book Delta, and change control. The data is small and must remain inspectable, versioned, and runnable on a 4-core/7.7 GiB machine without an external database service. The same data may later need shared CI access, multiple runners, structured queries, and a website/content surface. Neon and Supabase are available as free managed data options; they must be evaluated against the actual access pattern, not chosen because a name is familiar. Audio files are larger binary artifacts and should not be canonicalized as database rows.

## Decision Drivers

- ADIQ-FUNC-005: persist source inventory and discovery ledger with per-source/per-check status; distinguish no news from inaccessible access.
- ADIQ-FUNC-006: generate the three UTF-8 Markdown products and daily index; preserve file names, links, and root index.
- ADIQ-FUNC-007: separate, inspectable technical and research audit with source URLs, timestamps, versions, limitations, maturity, and uncertainty.
- ADIQ-NFR-001: self-contained runnable output; local runs must not require a hosted database.
- ADIQ-NFR-002: preserve indexes, thesaurus, principles register, seven-day regression, Q1-Q10, event-omission, Book Delta, and change control.
- Open source/free, simple, inspectable, fit the machine, and allow a managed Postgres path when shared/multi-runner or growth requires it.
- Keep audio and large binary artifacts out of relational canonical data unless the content is explicitly metadata.

## Considered Options

- Git-tracked Markdown/JSON/CSV as canonical content/registers; SQLite via Python stdlib as a derived local index/cache.
- Git canonical + SQLite derived local + Neon Free managed Postgres for structured content/evidence/state.
- Git canonical + SQLite derived local + Supabase Free for auth/storage/realtime as the primary data platform.
- PostgreSQL or MongoDB as the canonical system of record.
- Object storage or an external database service for everything.

## Decision Outcome

Chosen option: "Git-tracked UTF-8 Markdown/JSON/CSV for canonical content and registers, with SQLite via the Python standard library as a derived local index/cache; Neon Free managed Postgres for structured content/evidence/state when shared CI, multiple runners, or growth requires it; and Supabase Free as an optional extension for auth/file storage/realtime only if the website needs those capabilities," because it keeps the source of truth inspectable in Git, provides fast local queries for the required indexes/registers, and leaves a clear managed Postgres path without making a hosted service a hard dependency for local runs.

Rejected options: PostgreSQL/MongoDB as the canonical system of record because an external service is unnecessary for this scale and Git/SQLite cover the current product; Supabase as the primary relational store because its free-tier Postgres/storage limits and pause behavior are not a better fit than Neon for this workload; object storage or an external database service for everything because it adds credentials/network dependency and reduces inspectability; JSON-only without an index because it risks the preserved checks and regression cost.

### Consequences

- Good: canonical data is versioned and reviewable; SQLite is built into Python; no external DB or credentials for local runs; a rebuildable derived cache supports indexes; Neon provides a managed Postgres path for shared state; Supabase is optional and scoped.
- Bad/risky: SQLite files must not be treated as canonical or committed; schema/migration and rebuild checks are required; Neon/Supabase free tiers have limits, pauses, and backup/restore limitations; credentials must live in the secret store; migrations must remain portable enough to move away from either provider.
- Neutral: content/evidence paths must be documented; the first slice defines them before implementation; audio files belong in static/object storage with metadata in the database/content registers.

### Confirmation

Run the deterministic validators and index/regression checks. Rebuild the SQLite cache from Git-tracked sources and compare key counts/checks. Confirm no binary SQLite artifact is committed and no external DB service is required for local mode. For the managed path, test schema migration, backup/restore, pause/scale-to-zero behavior, storage/egress budgets, and query performance. Confirm Neon/Supabase credentials are stored in the secret store, not the repo, and that an exit/export path exists. A green build and clean Git status confirm the canonical/derived split.

## Boundary and traceability

- Scope status: `first-slice` for Git canonical + derived SQLite; Neon is `optional/future` managed Postgres; Supabase is `optional/future` auth/storage/realtime extension.
- Requirement refs: ADIQ-FUNC-005, ADIQ-FUNC-006, ADIQ-FUNC-007, ADIQ-NFR-001, ADIQ-NFR-002.
- Model refs: `Source Ledger`, `Discover and Filter News`, `Evidence Audit`, `Technical Audit`, `Audit Service`, `Eligibility Window`; full IDs are in the traceability matrix.
- Strategic refs: Driver “Evidence and traceability are required for trust”; Principle “Evidence before claims”; Principle “Accessible and honest statuses”; Constraint “No scheduled task or system changes”; Constraint “No fabrication or unverified pass”.
- Delivery boundary: local generation/validation; managed data optional; no external publish by the scheduled task.
- Publish boundary: `none for the scheduled task`; external publication is a separate approved/manual step.
- Data boundary: Git canonical, SQLite derived local, Neon optional managed Postgres, Supabase optional extension; local mode must not require hosted services.
- Runner boundary: GitHub-hosted standard runners primary; self-hosted homelab only as approved ephemeral fallback/exception for CI jobs.
- Key handling: GitHub Actions secrets/Hermes/`.env` only; no key values in repository, logs, prompts, or generated artifacts.
- Vendor-neutrality: storage/provider choice is operational, not editorial; story selection remains vendor-neutral.
- Confirmation: index/regression checks, SQLite rebuild, managed migration/restore/pause/egress tests, secret scan, and separate review.

## Pros and Cons of the Options

### Git canonical + derived SQLite

| Pros | Cons |
|---|---|
| Inspectable, versioned, no external service | Binary cache must stay derived; schema/migration checks |

### Git canonical + derived SQLite + Neon Free

| Pros | Cons |
|---|---|
| Inspectable source of truth; managed shared Postgres; free tier; SQL migration/restore path | Free-tier limits/pauses; credential/egress/backup management; possible vendor/provider dependency |

### Git canonical + derived SQLite + Supabase Free as primary

| Pros | Cons |
|---|---|
| Bundled auth/storage/realtime; free tier | Smaller Postgres/storage budget than Neon; pause after one week; less flexible as a generic Postgres target for this workload |

### PostgreSQL/MongoDB as canonical

| Pros | Cons |
|---|---|
| Mature query/admin features | External service, credentials, cost/complexity; unnecessary for this scale |

### Object storage/external DB for everything

| Pros | Cons |
|---|---|
| Scalable storage | Network/credential dependency; less local inspectability; canonical/binary mix |

## More Information

Research log: `docs/architecture/adr/research-log.md`. See `docs/architecture/business-application-traceability.md` and the canonical element/relationship documents for the evidence and audit boundaries, and the Business/Application to ADR contract. Related ADRs: ADR-009 (Neon vs Supabase), ADR-008 (GitHub-hosted primary/self-hosted fallback).