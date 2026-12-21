# ADR-005: Inference engine and model pinning

- Status: accepted
- Date: 2026-12-21
- Decision-makers: Acting architect (agent) on behalf of owner `sjefsharp`
- Consulted: Owner `sjefsharp` (review)
- Informed: Repository readers
- Type: Technology / AI
- Tags: LLM, Ollama, llama.cpp, local inference, model pinning, hardware, TTS, provider abstraction

## Context and Problem Statement

The newsletter needs AI-assisted drafting, summarization, and editorial work, but facts, sources, gate results, and checks must remain traceable and honest. The current machine has 4 vCPU, 7.7 GiB RAM, and no assumed GPU. The machine must remain usable for development, so local LLM reasoning is not the default and local models must not compete with development work. The stack must be open source or free to use, fit this machine or an explicit hosted/self-hosted target, and avoid vendor quotas or hosted costs for the first slice where possible. An LLM must not be the sole source of truth for facts, citations, or gate outcomes. Multi-provider routing and reasoning effort are decided separately in ADR-007; this ADR fixes the inference interface, engine options, and pinning policy.

## Decision Drivers

- ADIQ-FUNC-010: vendor-neutral news judgment; no vendor quotas or forced themes; independent treatment of cross-vendor agent primitives.
- ADIQ-NFR-001: self-contained runnable output; work with limited endpoints/context; local runs must not require a hosted database or LLM.
- ADIQ-FUNC-007/008: inspectable evidence, explicit PASS/FAIL/UNVERIFIED/NOT_ASSESSABLE, no pass from absence of error.
- Open source or free to use; supported runtime; fit 4-core/7.7 GiB CPU hardware; keep the machine usable for development.
- Determinism and honesty: no fabricated searches, sources, files, or actions.
- Audio TTS is a separate inference/rendering path with its own model/engine and license considerations.

## Considered Options

- Provider-agnostic API interface with Ollama 0.40.25/llama.cpp v1.2.0 as optional local engines and no local default.
- Direct Ollama with a small open-weight model as the default.
- Direct llama.cpp with a GGUF/quantized model as the default.
- Local GPU/cloud inference as the default.
- Audio TTS via Pocket TTS/Piper with a provider-agnostic audio interface.

## Decision Outcome

Chosen option: "A provider-agnostic inference interface, with Ollama 0.40.25/llama.cpp v1.2.0 as optional local engines and no local LLM default; hosted models are selected in ADR-007, and audio TTS uses Pocket TTS 1.0 or Piper 1.9.1 through an audio-specific interface," because it keeps the current machine usable for development, avoids assuming local reasoning is better than the old CPU, and still permits a local fallback or offline test when a hosted provider is unavailable.

Rejected options: local LLM as the default because CPU generation is slower and competes with development work; cloud GPU as the default because it is outside the free/local boundary and adds cost/complexity; larger local models that do not fit the 7.7 GiB CPU budget; direct Ollama/llama.cpp as the only interface because provider swapping and fallback need an abstraction; audio via a cloud-only TTS because it adds a dependency/terms path when a local/offline option exists.

### Consequences

- Good: inference is portable; local engines remain available for tests/fallback; hosted providers can be routed in ADR-007; audio has a separate path; model/runtime/revision/quant/license are pinned and auditable; the machine stays usable for development.
- Bad/risky: a provider abstraction can add indirection; local engines need setup/maintenance; model quality on Dutch editorial tasks is unproven; local CPU generation is slow; free/provider availability changes; audio TTS quality/license must be evaluated.
- Neutral: Ollama and llama.cpp are alternatives; the pipeline should use an inference interface so the engine can be swapped; Pocket TTS and Piper are alternatives for audio.

### Confirmation

Run a local benchmark and a quality/format/JSON/evidence evaluation set for any local model used. Test the provider abstraction with a hosted provider, a local engine, and an unavailable path. Record runtime/model/revision/quant/license. For audio, run a Dutch TTS quality/length/pronunciation check. A pass means the evaluation set meets the recorded thresholds, the LLM is not used as the sole source of truth, and no secrets appear in logs.

## Boundary and traceability

- Scope status: `first-slice` for provider-agnostic inference/model pinning; hosted multi-provider routing is `first-slice/operational`; local engine is `optional/future` fallback/test; audio is `deferred`.
- Requirement refs: ADIQ-FUNC-010, ADIQ-NFR-001, ADIQ-FUNC-007, ADIQ-FUNC-008, ADIQ-CON-002.
- Model refs: `Compose and Gate Edition`, `Edition Builder`, `Daily Edition`, `Technical Audit`, `Audit Service`, `Evidence Audit`; full IDs are in the traceability matrix.
- Strategic refs: Goal “Make AI developments understandable without losing depth”; Goal “Deliver readable and spoken editions independently”; Principle “Vendor-neutral news judgment”; Principle “Evidence before claims”; Principle “Accessible and honest statuses”; Constraint “No fabrication or unverified pass”.
- Delivery boundary: inference/model pinning and optional local fallback; no external publish by the scheduled task; audio is deferred.
- Publish boundary: `none for the scheduled task`; external publication is a separate approved/manual step.
- Data boundary: no new canonical data; inference/audit outputs remain in Git/derived artifacts and optional managed paths.
- Runner boundary: GitHub-hosted standard runners primary; self-hosted homelab only as approved ephemeral fallback/exception for optional heavy jobs.
- Key handling: GitHub Actions secrets/Hermes/`.env` only; no key values in repository, logs, prompts, or generated artifacts.
- Vendor-neutrality: provider/engine choice is operational, not editorial; story selection remains vendor-neutral.
- Confirmation: benchmark/quality/format/JSON/evidence evaluation, provider/local/unavailable path test, audio Dutch check, secret scan, and separate review.

## Pros and Cons of the Options

### Provider-agnostic interface + optional local engines

| Pros | Cons |
|---|---|
| Portable; local fallback; hosted routing possible; machine stays usable | Abstraction/maintenance; local setup; quality unproven |

### Direct Ollama small model default

| Pros | Cons |
|---|---|
| Free/local; simple server interface | CPU speed; competes with development; quality/license evaluation |

### Direct llama.cpp default

| Pros | Cons |
|---|---|
| Lower-level control/quantization/small binary | More operational setup; less convenient server interface; competes with development |

### Local GPU/cloud default

| Pros | Cons |
|---|---|
| Stronger model/speed | Outside free/local boundary; cost/complexity; hardware dependency |

### Audio via Pocket TTS/Piper interface

| Pros | Cons |
|---|---|
| Dutch support; local/offline; small models; separate from LLM reasoning | TTS quality/license evaluation; voice/license variation |

## More Information

Research log: `docs/architecture/adr/research-log.md`. See `docs/architecture/business-application-technology-evaluation-plan.md` for the evaluation dimensions, and the Business/Application to ADR contract. Related ADRs: ADR-002 (orchestration/time), ADR-006 (CI/validation/security), ADR-007 (multi-provider/reasoning effort), ADR-008 (GitHub-hosted primary/self-hosted fallback), and ADR-010 (audio newsletter).