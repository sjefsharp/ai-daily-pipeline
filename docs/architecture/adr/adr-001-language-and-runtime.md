# ADR-001: Language and runtime

- Status: accepted
- Date: 2026-12-21
- Decision-makers: Acting architect (agent) on behalf of owner `sjefsharp`
- Consulted: Owner `sjefsharp` (review)
- Informed: Repository readers
- Type: Technology
- Tags: runtime, language, python, nodejs, pnpm, multi-surface, audio, ai

## Context and Problem Statement

The product produces a readable Dutch newsletter edition and a separate internal technical audit. The same system must eventually serve a website with content and produce a deferred audio newsletter, while the machine must remain usable for development. The repository already uses Node/pnpm for commitlint and Python scripts for architecture views and validation. The machine has 4 vCPU, 7.7 GiB RAM, 394 GiB free disk, and x86_64, with no GPU assumed. The first slice must remain self-contained, runnable by different tool-using models, open source or free to use, and fit this machine. A language/runtime decision must not quietly select the AI model or make the machine a dedicated inference server.

## Decision Drivers

- ADIQ-NFR-001: self-contained runnable output; no new daily files or external publishing from a scheduled task.
- ADIQ-NFR-002: preserve existing indexes, thesaurus, registers, checks, and change control.
- ADIQ-FUNC-009: readable plain Dutch, accessible, standalone, and ADHD-friendly.
- ADIQ-FUNC-006: three UTF-8 Markdown products and daily index; website/content and audio delivery are separate surfaces.
- ADIQ-CON-001: no autonomous schedule or system changes.
- Open source or free to use; supported versions; fit the current machine; keep the machine usable for development.
- Simplicity, operability, cheap extensibility, and a multi-provider AI path without pinning the language to a vendor.

## Considered Options

- Python 3.15.3 for pipeline/processing/HTML/validation, Node.js 26.15.1 LTS for commitlint/tooling, pnpm 12.30.1 for dependencies.
- Node.js-only pipeline and tooling.
- Go or Rust for the pipeline.
- Java/Archi-based pipeline.
- Python-only with no Node tooling.

## Decision Outcome

Chosen option: "Python 3.15.3 for pipeline and processing, Node.js 26.15.1 LTS only for commitlint/tooling, and pnpm 12.30.1 for dependency management," because it fits the existing repository, keeps the pipeline close to text/HTML/Markdown/audio-script work, uses two well-supported open-source runtimes, and matches the machine. The AI model is selected separately in ADR-007; the language/runtime is a toolchain decision, not an AI vendor decision.

Rejected options: Node-only because text/HTML/Markdown/audio-script work is less direct and the repo already has Python scripts; Go/Rust because they add a build/toolchain without a current need; Java/Archi because the desktop modeler is not the pipeline runtime; Python-only with no Node because commitlint/tooling already depends on Node.

### Consequences

- Good: existing Python scripts remain usable; Node/pnpm tooling stays familiar; both runtimes are open source and supported; the pipeline can use the Python standard library and `uv`; the architecture can later add a TTS/audio stage without changing the core language.
- Bad/risky: two toolchains must be pinned and upgraded together; CI must use the same versions; Python 3.15 and Node 26 compatibility must be checked; dual-toolchain setup can confuse contributors.
- Neutral: pnpm remains the dependency manager; npm/npx stay forbidden by repository policy; the AI provider chain and audio TTS are separate concerns with their own ADRs.

### Confirmation

Run `node --version` (26.15.1), `pnpm --version` (12.30.1), and `python3 --version` (3.15.x) in CI and locally. Use `pnpm install --frozen-lockfile`, commitlint, and the deterministic validators. A clean install/check confirms the pinned versions; a version drift is a failure or a change-control item. For audio, confirm the TTS/runtime pinning in ADR-010 separately.

## Pros and Cons of the Options

### Python + Node 26 + pnpm 12

| Pros | Cons |
|---|---|
| Fits existing repo and skills; Python for text/HTML; Node 26 LTS; pnpm 12 current | Dual toolchain and version pinning |
| Open source, supported, fits hardware; leaves the machine available for development | More moving parts than one runtime |

### Node-only

| Pros | Cons |
|---|---|
| One JavaScript toolchain | Less direct for text/HTML/Markdown/validation/audio scripts; existing Python scripts would need migration |

### Go/Rust

| Pros | Cons |
|---|---|
| Strong build/performance story | New toolchain and skill cost; no current performance need |

### Java/Archi

| Pros | Cons |
|---|---|
| Archi ecosystem | Desktop modeling tool is not a pipeline runtime; heavier setup |

## More Information

Research log: `docs/architecture/adr/research-log.md`. See also `docs/architecture/business-application-handoff-contract.md`. Related ADRs: ADR-005 (inference/model pinning), ADR-007 (multi-provider/reasoning effort), ADR-010 (audio newsletter).