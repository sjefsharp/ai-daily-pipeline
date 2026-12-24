# Business and Application Architecture

This directory contains the canonical Business and Application architecture slice. The ArchiMate model and these Markdown documents are authoritative; `views/` is generated.

## Handoff and traceability
- [Handoff contract](business-application-handoff-contract.md): technology-independent, phase-contract aligned output for architecture decision-making, technology research, and selection (#69 canonical phase contracts).
- [Traceability matrix](business-application-traceability.md): StrictDoc UID to element/relationship mapping, including deferred and blocked items.
- [Architecture decision-making handoff](business-application-decision-handoff.md): decision-record contract and readiness/completion criteria for the next phase.
- [Technology research and selection evaluation plan](business-application-technology-evaluation-plan.md): evaluation dimensions and process for the following phase.
- [Architecture decision records](adr/README.md): MADR/ADR index, research log, template, and decisions for language/runtime, orchestration/time, storage, delivery/hosting/website/audio distribution, inference/model pinning, multi-provider LLM/reasoning effort, GitHub-hosted runner primary/self-hosted fallback CI/CD, managed data (Neon/Supabase), and CI/security.
- [Business/Application to ADR contract](business-application-to-adr-contract.md): scope statuses, required ADR boundary section, publish/runner/key rules, and cascading verification between the B/A layer, research, decision-making, and ADRs.
- [First-slice work packages](first-slice-work-packages.md): bounded implementation packages for source discovery, dossier, readable Dutch edition, index, and internal audit (issue #80), using the canonical phase-contract format (#69) with producer/consumer ports, readiness/completion, verification, and blockers. Spoken edition and quiet-day behavior deferred.

## Business layer
- [Reader](business/reader.md)
- [Engineer](business/engineer.md)
- [Editor](business/editor.md)
- [Reviewer](business/reviewer.md)
- [Discover and Filter News](business/discover-and-filter-news.md)
- [Compose and Gate Edition](business/compose-and-gate-edition.md)
- [Review and Approve Edition](business/review-and-approve-edition.md)
- [Daily Edition](business/daily-edition.md)
- [Evidence Audit](business/evidence-audit.md)
- [Fact Dossier](business/fact-dossier.md)
- [Source Ledger](business/source-ledger.md)
- [Gate Decision](business/gate-decision.md)

## Application layer
- [Discovery Runner](application/discovery-runner.md)
- [Eligibility Window](application/eligibility-window.md)
- [Novelty Gate](application/novelty-gate.md)
- [Edition Builder](application/edition-builder.md)
- [Technical Audit](application/technical-audit.md)
- [Discovery Service](application/discovery-service.md)
- [Eligibility Service](application/eligibility-service.md)
- [Novelty Service](application/novelty-service.md)
- [Edition Service](application/edition-service.md)
- [Audit Service](application/audit-service.md)
- [Edition Draft](application/edition-draft.md)
- [Gate Record](application/gate-record.md)

## Generated views
- `views/business-layer.md`
- `views/application-layer.md`
- `views/business-application-requirements-realization.md`
- `views/README.md`

## Model and views
The authoritative model is `model/architecture.archimate`. The views are generated artifacts and are never independent sources of truth.

