# Architecture decision records

This directory holds MADR/ADR records for architecture decisions. The Business/Application model, canonical documents, and traceability matrix remain authoritative for structure and requirements. ADRs record the technology and operating choices that implement them.

## Order

Research current options first, compare them against explicit criteria, then record ADRs, then obtain owner approval/change control where required, then implement. Do not make a decision before the research and options comparison exist.

## Index

- [ADR-001: Language and runtime](adr-001-language-and-runtime.md)
- [ADR-002: Orchestration, scheduling, and time](adr-002-orchestration-and-time.md)
- [ADR-003: Content, evidence, and index storage](adr-003-content-evidence-index-storage.md)
- [ADR-004: Static delivery, hosting, website content, and audio distribution](adr-004-static-delivery-and-hosting.md)
- [ADR-005: Inference engine and model pinning](adr-005-local-ai-inference-and-model-pinning.md)
- [ADR-006: CI, validation, and dependency security](adr-006-ci-validation-and-dependency-security.md)
- [ADR-007: Multi-provider LLM orchestration and reasoning effort](adr-007-multi-provider-llm-orchestration.md)
- [ADR-008: Self-hosted runner, homelab automation, and CI/CD orchestration](adr-008-self-hosted-runner-homelab-cicd.md)
- [ADR-009: Managed data platform: Neon vs Supabase](adr-009-managed-data-neon-supabase.md)
- [ADR-010: Audio newsletter and multi-surface delivery](adr-010-audio-newsletter-multisurface.md)
- [Research log](research-log.md)
- [MADR/ADR template](template.md)

## Status rule

Use `proposed` before owner approval or explicit acting-architect authority, then `accepted` when the decision is made. Record rejected options, consequences, and confirmation. A technology choice that changes a requirement or model is a change-control item.

## Hardware boundary

The current machine is a 4-vCPU Intel Core i5-4570S at 2.90 GHz, 7.7 GiB RAM, 394 GiB free disk, and x86_64. No GPU is assumed. Local AI inference must fit CPU and RAM, and the machine must remain usable for development. The stack must be open source or free to use and must fit this machine unless the owner explicitly approves a hosted or larger target.

## Ambition and scope

The architecture covers the full newsletter surface: readable text/HTML edition, website/content, deferred audio newsletter, internal audit, and future surfaces. It includes multi-provider LLM fallback (OpenRouter, NVIDIA NIM, OpenAI ChatGPT/GPT-6.2) with reasoning effort, no local reasoning default, a self-hosted runner/homelab path, Neon/Supabase managed data, static website/content delivery, and audio with a Dutch voice, transcript, and RSS/podcast path. Provider/model/runtimes are pinned; free tiers are temporary with fallback/exit paths.