# ADR-003: Content, evidence, and index storage

- Status: accepted
- Date: 2026-12-21
- Decision-makers: Acting architect (agent) on behalf of owner `sjefsharp`
- Consulted: Owner `sjefsharp` (review)
- Informed: Repository readers
- Type: Technology / data
- Tags: storage, content, evidence, SQLite, indexes, Git

## Context and Problem Statement

The system must preserve readable Markdown products, a source inventory/discovery ledger, technical and research audit evidence, indexes, thesaurus, principles register, seven-day regression, Q1-Q10 checks, event-omission checks, Book Delta, and change control. The data is small and must remain inspectable, versioned, and runnable on a 4-core/7.7 GiB machine without an external database service.

## Decision Drivers

- ADIQ-FUNC-005: persist source inventory and discovery ledger with per-source/per-check status; distinguish no news from inaccessible access.
- ADIQ-FUNC-006: generate the three UTF-8 Markdown products and daily index; preserve file names, links, and root index.
- ADIQ-FUNC-007: separate, inspectable technical and research audit with source URLs, timestamps, versions, limitations, maturity, and uncertainty.
- ADIQ-NFR-001: self-contained runnable output.
- ADIQ-NFR-002: preserve indexes, thesaurus, principles register, seven-day regression, Q1-Q10, event-omission, Book Delta, and change control.
- Open source/free, simple, inspectable, and fit the machine.

## Considered Options

- Git-tracked Markdown/JSON/CSV as canonical content/registers; SQLite via Python stdlib as a derived local index/cache.
- PostgreSQL or MongoDB.
- Object storage or an external database service.
- JSON-only content with no separate index cache.

## Decision Outcome

Chosen option: "Git-tracked UTF-8 Markdown/JSON/CSV for canonical content and registers, with SQLite via the Python standard library as a derived local index/cache," because it keeps the source of truth inspectable in Git, avoids an external service, and still provides fast local queries for the required indexes/registers.

Rejected options: PostgreSQL/MongoDB because an external service is unnecessary for this scale; object storage because it adds credentials/network dependency and reduces inspectability; JSON-only without an index because it risks the preserved checks and regression cost.

### Consequences

- Good: canonical data is versioned and reviewable; SQLite is built into Python; no external DB or credentials; rebuildable cache.
- Bad/risky: SQLite files must not be treated as canonical or committed; schema/migration and rebuild checks are required.
- Neutral: content/evidence paths must be documented; the first slice defines them before implementation.

### Confirmation

Run the deterministic validators and index/regression checks. Rebuild the SQLite cache from Git-tracked sources and compare key counts/checks. Confirm no binary SQLite artifact is committed and no external DB service is required. A green build and clean Git status confirm the split between canonical and derived data.

## Pros and Cons of the Options

### Git + derived SQLite

| Pros | Cons |
|---|---|
| Inspectable, versioned, no external service | Binary cache must stay derived; schema/migration checks |

### PostgreSQL/MongoDB

| Pros | Cons |
|---|---|
| Mature query/admin features | External service, credentials, cost/complexity |

### Object storage/external DB

| Pros | Cons |
|---|---|
| Scalable storage | Network/credential dependency; less local inspectability |

### JSON-only no index

| Pros | Cons |
|---|---|
| Simple source of truth | Preserved indexes/registers/checks may be slower or duplicated |

## More Information

Research log: `docs/architecture/adr/research-log.md`. See `docs/architecture/business-application-traceability.md` and the canonical element/relationship documents for the evidence and audit boundaries.