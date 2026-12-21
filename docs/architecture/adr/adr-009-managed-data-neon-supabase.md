# ADR-009: Managed data platform: Neon vs Supabase

- Status: accepted
- Date: 2026-12-21
- Decision-makers: Acting architect (agent) on behalf of owner `sjefsharp`
- Consulted: Owner `sjefsharp` (review)
- Informed: Repository readers
- Type: Technology / data platform
- Tags: Neon, Supabase, Postgres, SQLite, managed data, free tier, backup, scale-to-zero, auth/storage/realtime

## Context and Problem Statement

The system needs canonical content/registers in Git, a derived local index/cache, and possibly shared structured state for content, evidence, audit metadata, eligibility, novelty, and audit results. Neon and Supabase are free managed options. The machine must remain usable for development and local runs must not require a hosted database. The decision must account for free-tier limits, pause/scale-to-zero behavior, backups/restore, storage/egress, auth/storage/realtime needs, migration/portability, and exit/lock-in. Audio files are larger artifacts and should remain in static/object storage with metadata in the database/content registers.

## Decision Drivers

- ADIQ-FUNC-005: persist source inventory/discovery ledger and per-source/per-check status; distinguish no news from inaccessible access.
- ADIQ-FUNC-006: generate Markdown products and index; preserve file names/links/root index.
- ADIQ-FUNC-007: inspectable technical/research audit with source URLs, timestamps, versions, limitations, maturity, uncertainty.
- ADIQ-NFR-001: self-contained runnable output; local runs must not require a hosted database.
- ADIQ-NFR-002: preserve checks/registers/regression/change control.
- Open source/free; simple; fit the machine; support a managed path when shared/multi-runner or growth requires it.
- Exit/portability: standard SQL/schema where possible, export/backup, and no hidden dependence on one platform's proprietary features.

## Considered Options

- Git canonical + SQLite derived local only.
- Git canonical + SQLite derived local + Neon Free Postgres for structured content/evidence/state; Supabase optional for auth/storage/realtime.
- Git canonical + SQLite derived local + Supabase Free as the primary relational/auth/storage/realtime platform.
- PostgreSQL/MongoDB canonical external system of record.
- No managed data platform; all state in Git/SQLite forever.

## Decision Outcome

Chosen option: "Git canonical + derived SQLite local; Neon Free managed Postgres for structured content/evidence/state when shared CI, multiple runners, or growth requires it; Supabase Free as an optional extension for auth/file storage/realtime only if the website needs those capabilities," because Neon's Postgres-oriented free tier fits the workload better than Supabase as a generic Postgres target, while Supabase remains useful for bundled auth/storage/realtime features that the website may need later.

Rejected options: Supabase as the primary relational store for this workload because its free-tier Postgres/storage limits and pause behavior are not a better fit than Neon; MongoDB because it adds a non-relational database/ODM without a current need; PostgreSQL/MongoDB as a canonical system of record because an external service is unnecessary for this scale and Git/SQLite cover the current product; all-in-Git/SQLite forever because shared/multi-runner or growth can require a managed Postgres projection; object storage for canonical/binary data because it mixes storage/semantic data.

### Data boundaries

- Canonical content/registers: Git-tracked Markdown/JSON/CSV. Git is the reviewable source of truth.
- Derived local index/cache: SQLite via Python stdlib; rebuilt from Git canonical; not committed as canonical.
- Structured managed state: Neon Free Postgres for content/evidence/state that benefits from shared access, transactions, indexes, or migrations. Use standard SQL/schema; keep migrations/exportable.
- Supabase: optional for authentication, file storage, realtime, or Supabase-specific website features. Do not make Supabase the primary Postgres store for this workload unless a later ADR changes that.
- Audio/binary artifacts: static/object storage or a podcast host; metadata (title, edition, duration, transcript path, RSS URL) in content/database registers.
- Local mode: Git + SQLite only; no hosted DB required. Managed mode is an explicit optional path with credentials in the secret store.

### Consequences

- Good: inspectable Git source of truth; fast local SQLite; managed Postgres for shared state; optional Supabase for website/auth/storage/realtime; clear exit/migration path; no hidden local dependency.
- Bad/risky: free-tier limits/pauses (Neon 1 GB/project/100 CU-hours/5 GB egress/project/scale-to-zero; Supabase 500 MB/project/2 projects/1 GB storage/5 GB egress/50k MAU/pause after 1 week); backup/restore limitations; credentials; egress/storage costs; provider-specific features/lock-in; migrations must be tested.
- Neutral: website/content may be static first; dynamic queries can use Neon/Supabase later; audio distribution remains separate.

### Confirmation

Test schema migration, backup/restore, pause/scale-to-zero, storage/egress budgets, query performance, and exit/export. Confirm local mode works with Git + SQLite only. Confirm credentials are in the secret store and not in logs/commits. Confirm canonical/derived/binary boundaries and that no SQLite file or audio binary is committed as canonical. A pass means local mode, managed mode, migration/restore, budgets, and exit/export all hold.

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

### Git + SQLite + Neon Free + optional Supabase

| Pros | Cons |
|---|---|
| Inspectable source of truth; local fast; managed Postgres fit; optional Supabase extension | Free-tier limits/pauses; credentials/backup/egress; provider/portability management |

### Git + SQLite + Supabase as primary

| Pros | Cons |
|---|---|
| Bundled auth/storage/realtime; free tier | Smaller Postgres/storage budget than Neon; pause after one week; less generic Postgres fit |

### Git + SQLite only forever

| Pros | Cons |
|---|---|
| Simplest; no hosted service; local | No shared/multi-runner structured state; growth/integration limits |

### External PostgreSQL/MongoDB canonical

| Pros | Cons |
|---|---|
| Mature/admin features | External service/credentials/cost; unnecessary complexity; exit/lock-in |

## More Information

Research log: `docs/architecture/adr/research-log.md`. See `docs/architecture/business-application-traceability.md` and the canonical element/relationship documents, and the Business/Application to ADR contract. Related ADRs: ADR-003 (content/evidence/index storage), ADR-008 (GitHub-hosted primary/self-hosted fallback).