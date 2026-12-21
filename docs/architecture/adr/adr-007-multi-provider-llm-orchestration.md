# ADR-007: Multi-provider LLM orchestration and reasoning effort

- Status: accepted
- Date: 2026-12-21
- Decision-makers: Acting architect (agent) on behalf of owner `sjefsharp`
- Consulted: Owner `sjefsharp` (review)
- Informed: Repository readers
- Type: Technology / AI
- Tags: OpenRouter, NVIDIA NIM, OpenAI, GPT-6.2, GPT-5.1, fallback, reasoning effort, cost, privacy, provider abstraction

## Context and Problem Statement

The pipeline needs a strong, vendor-neutral LLM path for drafting, summarization, classification, and gate review without becoming dependent on one provider or one model. The owner authorizes using the same API keys already configured in Hermes and the `.env` file, with OpenRouter as the primary provider, NVIDIA as a fallback, and OpenAI ChatGPT as a fallback. The machine is old and the owner needs it for development, so local LLM reasoning is not a good default. The provider must support a configurable reasoning effort, and the system must record which provider/model/reasoning effort produced a draft or judgment, with no secrets in logs or commits. Facts, citations, source status, and gate outcomes remain deterministic and traceable; the LLM assists judgment and drafting, not the source of truth.

## Decision Drivers

- ADIQ-FUNC-010: vendor-neutral news judgment; no vendor quotas or forced themes; independent treatment of cross-vendor agent primitives.
- ADIQ-NFR-001: self-contained runnable output; work with limited endpoints/context; local runs must not require a hosted LLM.
- ADIQ-FUNC-007/008: inspectable evidence, explicit PASS/FAIL/UNVERIFIED/NOT_ASSESSABLE, no pass from absence of error.
- Use the owner's existing OpenRouter, NVIDIA, and OpenAI ChatGPT credentials; keep them in Hermes/.env and CI secret stores, never in the repository or logs.
- No local default on 4-core/7.7 GiB hardware; keep the machine usable for development.
- Support a configurable reasoning effort and a primary/fallback chain; record cost, tokens, latency, and provider/model.
- Privacy, quotas, rate limits, model deprecation, and exit/lock-in must be explicit.

## Considered Options

- Single-provider OpenRouter with a fixed model.
- Single-provider OpenAI GPT-6.2.
- Single-provider NVIDIA NIM.
- Multi-provider orchestration: OpenRouter primary, NVIDIA NIM fallback, OpenAI GPT-6.2 fallback, with reasoning effort by task.
- Local LLM default with hosted fallback.
- Cloud GPU/larger model default.

## Decision Outcome

Chosen option: "Multi-provider orchestration: OpenRouter primary, NVIDIA NIM fallback, and OpenAI ChatGPT/GPT-6.2 fallback, using the existing Hermes/.env API keys and GitHub CI secrets; no local LLM default; reasoning effort set by task; explicit model slugs and a provider abstraction with a fallback chain," because it uses the owner's authorized credentials, keeps the machine available for development, provides a practical free/cheap primary path and stronger fallbacks, and preserves auditability.

Rejected options: single-provider OpenRouter because it concentrates quota/availability risk; single-provider OpenAI because it is cost/availability dependent; single-provider NVIDIA because it is a fallback, not the broadest primary path; local LLM default because the old CPU and development load make it unsuitable; cloud GPU/larger model because it is outside the free/local boundary and adds cost/complexity; ChatGPT 5.1 as the fallback because it is deprecated and shuts down on 2027-04-01, while new projects should start with GPT-6.2.

### Reasoning effort policy

| Task class | Default effort | Use |
|---|---|---|
| Extraction, formatting, classification, validation | `none` or `low` | Cheap deterministic-style assistance; do not use for ambiguous source judgment |
| Drafting, summarization, newsletter prose | `medium` | Balance quality/cost/latency |
| Analysis, cross-source comparison, gate review, high-risk wording | `high` | More reasoning; review outputs; prefer the strongest available provider |
| Ambiguous/high-stakes editorial or audit decision | `high`, with a separate deterministic/gate check | AI assists; the gate remains explicit and auditable |

Map provider-specific effort values to the documented range (`none`/`low`/`medium`/`high`, or the provider's equivalent) and record the mapping. Do not assume every provider supports every level; fail explicitly if a requested level is unsupported or if the provider's minimum/maximum differs.

### Fallback and circuit breaker

- Primary: OpenRouter. Fallback 1: NVIDIA NIM. Fallback 2: OpenAI GPT-6.2.
- Try fallback only when the primary fails for an explicit reason: unavailable provider/model, rate/quota limit, timeout, or an explicit quality/validation failure that the policy permits. Do not silently switch for a user-intent change or for a source/verification failure.
- Record provider, model slug, reasoning effort, tokens, latency, cost (if known), attempt number, and result in the run log/evidence.
- Use a circuit breaker/backoff; avoid hammering a provider during quota/rate-limit failures.
- Do not send secrets to providers; redact credentials and sensitive personal data where the source/privacy policy allows. News content may be sent to a provider only under the approved privacy/data boundary.
- Prefer a cheap extraction model and a stronger reasoning model for distinct steps; do not use one call for everything by default.
- No automatic fallback for irreversible actions; a draft or gate review may be recomputed, but a published edition must pass the separate review/gate path.
- Provider/model routing is operational, not editorial. Story selection, novelty, and vendor-neutral judgment remain independent of the LLM provider.

### Consequences

- Good: vendor-neutral, practical primary path, free/cheap options, stronger fallbacks, explicit reasoning effort, auditable provider/model, secrets stay out of the repo, and the old machine remains available for development.
- Bad/risky: provider/model/rate/price changes; privacy/sending news content to providers; cost/quota surprises; fallback may reduce quality; more routing/audit complexity; model deprecations.
- Neutral: the local engine path in ADR-005 remains for offline tests/fallback; audio TTS is separate; the source ledger/verification remains authoritative.

### Confirmation

Run a provider failover drill for each fallback, a reasoning-effort matrix, a cost/latency/quality evaluation, and an audit-log check. Confirm secrets are absent from logs/commits, that each provider's model slug/effort is pinned, and that a failed primary triggers a recorded fallback only when policy allows. A pass means the fallback works, the audit is complete, and the LLM is not the sole source of truth.

## Boundary and traceability

- Scope status: `first-slice/operational` for multi-provider LLM routing and reasoning effort; audio is `deferred`; self-hosted runner is `optional/future` fallback only.
- Requirement refs: ADIQ-FUNC-010, ADIQ-NFR-001, ADIQ-FUNC-007, ADIQ-FUNC-008, ADIQ-CON-002.
- Model refs: `Compose and Gate Edition`, `Edition Builder`, `Daily Edition`, `Technical Audit`, `Audit Service`, `Evidence Audit`; full IDs are in the traceability matrix.
- Strategic refs: Goal “Make AI developments understandable without losing depth”; Goal “Deliver readable and spoken editions independently”; Principle “Vendor-neutral news judgment”; Principle “Evidence before claims”; Principle “Accessible and honest statuses”; Constraint “No scheduled task or system changes”; Constraint “No fabrication or unverified pass”.
- Delivery boundary: LLM routing/reasoning/audit only; no external publish by the scheduled task; audio is deferred.
- Publish boundary: `none for the scheduled task`; external publication is a separate approved/manual step.
- Data boundary: no new canonical data; provider/audit outputs remain in Git/derived artifacts and optional managed paths.
- Runner boundary: GitHub-hosted standard runners primary; self-hosted homelab only as approved ephemeral fallback/exception for optional heavy jobs.
- Key handling: existing Hermes/`.env` and GitHub Actions secrets only; no key values in repository, logs, prompts, or generated artifacts; no automatic secret fallback outside the approved credential path.
- Vendor-neutrality: provider/model routing is operational, not editorial; story selection, novelty, and vendor-neutral judgment remain independent of the provider.
- Confirmation: failover drill for each fallback, reasoning-effort matrix, cost/latency/quality evaluation, audit-log check, secret scan, and separate review.

## Pros and Cons of the Options

### Multi-provider OpenRouter/NVIDIA/OpenAI

| Pros | Cons |
|---|---|
| Uses authorized credentials; primary + fallbacks; reasoning effort; practical free path; auditability | More routing/complexity; provider/model/price changes; privacy/quota risk; fallback quality variance |

### Single-provider OpenRouter

| Pros | Cons |
|---|---|
| Simple interface; broad model catalog | Quota/availability/dependency risk; fewer explicit fallbacks |

### Single-provider OpenAI GPT-6.2

| Pros | Cons |
|---|---|
| Strong/reasoning-capable fallback | Cost/terms/dependency; not the owner's primary free path |

### Local LLM default

| Pros | Cons |
|---|---|
| Local/offline; no per-token quota | Old CPU/7.7 GiB; competes with development; quality/speed unproven |

### Cloud GPU/larger model

| Pros | Cons |
|---|---|
| Stronger model/speed | Cost/complexity; outside free/local boundary; hardware dependency |

## More Information

Research log: `docs/architecture/adr/research-log.md`. See `docs/architecture/business-application-technology-evaluation-plan.md` and the Business/Application to ADR contract. Related ADRs: ADR-005 (inference/model pinning), ADR-006 (CI/validation/security), ADR-008 (GitHub-hosted primary/self-hosted fallback), and ADR-010 (audio newsletter).