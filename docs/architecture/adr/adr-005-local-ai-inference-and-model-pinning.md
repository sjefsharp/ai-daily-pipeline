# ADR-005: Local AI inference and model pinning

- Status: accepted
- Date: 2026-12-21
- Decision-makers: Acting architect (agent) on behalf of owner `sjefsharp`
- Consulted: Owner `sjefsharp` (review)
- Informed: Repository readers
- Type: Technology / AI
- Tags: LLM, Ollama, llama.cpp, local inference, model pinning, hardware

## Context and Problem Statement

The newsletter needs AI-assisted drafting, summarization, and editorial work, but facts, sources, gate results, and checks must remain traceable and honest. The current machine has 4 vCPU, 7.7 GiB RAM, and no assumed GPU. The stack must be open source or free to use, fit this machine, and avoid vendor quotas or hosted costs for the first slice. An LLM must not be the sole source of truth for facts, citations, or gate outcomes.

## Decision Drivers

- ADIQ-FUNC-010: vendor-neutral news judgment; no vendor quotas or forced themes; independent treatment of cross-vendor agent primitives.
- ADIQ-NFR-001: self-contained runnable output; work with limited endpoints/context.
- ADIQ-FUNC-007/008: inspectable evidence, explicit PASS/FAIL/UNVERIFIED/NOT_ASSESSABLE, no pass from absence of error.
- Open source or free to use; supported runtime; fit 4-core/7.7 GiB CPU hardware; simple/stupid/extensible.
- Determinism and honesty: no fabricated searches, sources, files, or actions.

## Considered Options

- Ollama 0.40.25 with a small open-weight model (default SmolLM3 3B Q4_K_M; fallback Qwen3.5 4B or Granite 4.2 3B).
- Direct llama.cpp v1.2.0 with GGUF/quantization.
- Hosted API with a free/paid tier.
- Cloud GPU or a larger local model.

## Decision Outcome

Chosen option: "Ollama 0.40.25 as a local inference server, with SmolLM3 3B Q4_K_M as the default model and Qwen3.5 4B/Granite 4.2 3B as benchmark fallbacks, pinned by runtime/model/revision/quant," because it is free/open source, fits the CPU/RAM budget, avoids vendor quotas, and can be evaluated against the repository's quality/format/evidence tests.

Rejected options: hosted API because it adds vendor dependency/cost/terms for the first slice; cloud GPU because it is outside the free/local boundary; larger models because they do not fit the 7.7 GiB CPU budget.

### Consequences

- Good: local inference, no per-token quota for the first slice, model/runtime pinning, fallback candidates, and a clear boundary that the LLM drafts/summarizes while facts/citations come from the source ledger and verification.
- Bad/risky: CPU generation is slower; model quality on Dutch editorial tasks is unproven; model licenses/revisions must be checked; no automatic model updates.
- Neutral: Ollama and llama.cpp are alternatives; the pipeline should use an inference interface so the engine can be swapped.

### Confirmation

Run a local benchmark and a quality/format/JSON/evidence evaluation set. Test the fallback model and the no-model/unavailable path. Record runtime/model/revision/quant and license. A pass means the evaluation set meets the recorded thresholds and the LLM is not used as the sole source of truth.

## Pros and Cons of the Options

### Ollama + small open-weight model

| Pros | Cons |
|---|---|
| Free/local, easy server interface, fits hardware | CPU speed; quality/license evaluation needed |

### Direct llama.cpp

| Pros | Cons |
|---|---|
| Lower-level control, quantization, small binary | More operational setup; less convenient server interface |

### Hosted API

| Pros | Cons |
|---|---|
| Faster/higher quality possible | Vendor/cost/terms dependency; quota/context limits |

### Cloud GPU/larger model

| Pros | Cons |
|---|---|
| Stronger model/speed | Outside free/local boundary; cost/complexity |

## More Information

Research log: `docs/architecture/adr/research-log.md`. See `docs/architecture/business-application-technology-evaluation-plan.md` for the evaluation dimensions.