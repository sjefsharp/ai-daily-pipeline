# Architecture research log

Date: 2026-12-21

## Scope

Research the current options for the AI Daily Intelligence product using the approved StrictDoc requirements, the Business/Application model, the delivery charter, and the current machine. The target is open source or free to use, supported, and simple enough to extend without adding an unnecessary service or dependency. The research now covers multi-provider LLM routing, reasoning effort, self-hosted runner/homelab CI/CD, Neon/Supabase managed data, website/content delivery, and a deferred audio newsletter. The ambition bar is high within the approved model and constraints: do not reduce the architecture to a text-only AI pipeline or a local-inference-only design.

## Current machine

- CPU: 4 vCPU, Intel Core i5-4570S @ 2.90 GHz, x86_64.
- Memory: 7.7 GiB total; 15 GiB swap available.
- Disk: 394 GiB free on the root filesystem.
- No GPU or accelerator is assumed.

Local LLM reasoning is not the default. Local TTS is small and CPU-friendly, but it is evaluated separately and is not a substitute for the machine remaining available for development.

## Research table

| Area | Candidate | Version/date | License | Support/status | Notes |
|---|---|---|---|---|---|
| Node.js | Node.js 26 LTS | 26.15.1, 2026-12-17 | MIT | Active support to 2027-10-27; security to 2029-04-30 | Latest LTS; use for commitlint/tooling, not the main pipeline language |
| pnpm | pnpm 12 | 12.30.1, 2026-12-17 | MIT | Current 12.x; 11.x ends 2027-04-30 | Existing package manager; pin and use frozen lockfile |
| Python | Python 3.15 | 3.15.3, 2026-12-08 | PSF | Bugfix support to 2031-10-31 | Latest stable; best fit for text/HTML/Markdown/validation |
| uv | uv 0.14 | 0.14.0, 2026-12-17 | MIT or Apache-2.0 | Current | Fast Python/package installation; no external service |
| StrictDoc | StrictDoc | 0.33.1, 2026-12-11 | Apache-2.0 | Current | Requirements baseline/export; open source |
| Archi | Archi | 5.12.1, 2026-12-10 | MIT | Current | ArchiMate 3.2 desktop modeler; open source |
| archi-cli | archi-cli | 0.4.0, 2026-10-05 | EUPL-1.2 | Beta | Deterministic ArchiMate model CLI; tooling convenience, not a technology selection |
| OpenRouter | Free/paid gateway | Current | Provider terms | 25+ free models, 20 req/min, 50 free-model req/day (1,000/day after $10 credits), 5.5% standard fee | Primary multi-provider gateway; OpenAI-compatible; models/providers change |
| NVIDIA NIM | Free/paid models | Current | NVIDIA terms | Free Nemotron 3.5 Bolt E4B, Nemotron 3.5 Lightning, Qwen4 35B-A3B variants; paid larger models | Fallback; verify model/provider availability and free-tier limits |
| OpenAI | GPT-6.2 / newer current models | 2026 | OpenAI terms | GPT-5.1 deprecated; shuts down 2027-04-01; new projects start with gpt-6.2-sol | Fallback/high-quality path; pin exact slug; reasoning effort supported |
| Ollama | Ollama | 0.40.25, 2026-12-19 | MIT | Current | Local inference server; free local use; separate model licenses apply; optional/fallback only |
| llama.cpp | llama.cpp | v1.2.0, 2026-12-16 | MIT | Latest stable | Lower-level inference/quantization engine; alternative to Ollama |
| Pocket TTS | Pocket TTS | 1.0, 2026-01 | CC BY 4.0 | 100M; six languages; Dutch support; small | Audio TTS default candidate for Dutch; evaluate quality |
| Piper | Piper | 1.9.1, 2026-12-11 | GPL-3.0 engine; voice licenses vary | Latest stable | Audio TTS fallback; `nl_NL-alex-medium`; CPU-friendly; check voice/engine license |
| Neon Free | Neon | 2026 | Free tier, no card | 1 GB/project, 100 projects, 100 CU-hours/project, 5 GB egress/project, 2 CU/~8 GB, scale to zero | Primary managed Postgres for content/evidence/state; branch/restore limits |
| Supabase Free | Supabase | 2026 | Free tier | 500 MB/project, 2 active projects, 1 GB storage, 5 GB egress, 50k MAU, pause after 1 week | Optional/auth/storage/realtime extension; weaker Postgres storage than Neon |
| GitHub Pages | GitHub Pages | 2026 | Free for public repos | 1 GB site; 100 GB/month soft bandwidth; 10 builds/hour soft; 10-minute deploy timeout | Primary static website/artifact host |
| Cloudflare Pages | Cloudflare Pages | 2026 | Free tier | 500 builds/month; unmetered static bandwidth/requests; 20,000 files; 25 MiB/file | Fallback static host |
| GitHub Actions | GitHub Actions | 2026 | Free for public repos | Standard hosted runners free/unlimited on public repos; larger runners billed | CI/CD and manual validation; scheduled publishing only after approval |
| Self-hosted runner | Homelab Linux x64 | 2026 | Runner license/App | GitHub runner + systemd/Proxmox/ARC; ephemeral runners | Heavy/placement-sensitive CI; security and maintenance required |
| Podcast/audio hosting | RSS.com free, AudioRSS free, Spotify for Creators free | 2026 | Free tiers | RSS/podcast distribution | Audio newsletter distribution; host MP3s and feed |

Model benchmark numbers are public measurements, not guarantees for this repository. Run a local benchmark and quality/format/JSON/evidence/audio tests before selecting a default. Pin the exact model revision, quantization, runtime version, and provider/model slug. Model updates are not automatic; re-evaluate before changing a model or provider.

## Provider and capability notes

- OpenRouter is an OpenAI-compatible gateway with a broad free/paid model catalog and a standard fee. It is a gateway, not a model; pin the exact model slug and provider.
- NVIDIA NIM offers free model variants and paid larger models. It is a strong fallback; verify free-tier limits and availability at runtime.
- OpenAI GPT-5.1 is deprecated and shuts down on 2027-04-01. New projects should start with GPT-6.2. Exact reasoning-effort support must be checked for the selected model/provider.
- The owner authorizes use of the same API keys configured in Hermes and the `.env` file for OpenRouter/NVIDIA/OpenAI. Credentials must stay in the secret store and must never be committed or printed. GitHub Actions needs equivalent secrets for CI validation.
- Reasoning effort is task-based: `none`/`low` for extraction/formatting, `medium` for drafting, `high` for analysis/gate review. Map provider-specific values explicitly; fail if a requested level is unsupported.
- A circuit breaker/backoff should prevent quota/rate-limit hammering. Fallback is allowed only for explicit availability/quota/timeout/quality-policy failures, not for every error.
- Local LLM is not a default on 4-core/7.7 GiB hardware. It remains an optional local engine/test/fallback path.
- Pocket TTS and Piper support Dutch; license/engine/voice terms differ. Audio must be evaluated and its licenses recorded.
- Neon/Supabase free tiers are not unlimited or permanent. Record limits, pauses, backups, egress/storage, and exit paths.
- Self-hosted runner lifecycle is homelab automation, not a GitHub-hosted workflow reaching an offline machine. Ephemeral runners and least privilege are required.

## Source notes

- Node.js release page and end-of-life data: https://nodejs.org/en/blog/release and https://endoflife.date/nodejs
- pnpm releases/end-of-life: https://github.com/pnpm/pnpm/releases and https://endoflife.date/pnpm
- Python releases/status: https://www.python.org/downloads/ and https://devguide.python.org/versions/
- uv release/license: https://pypi.org/project/uv/
- StrictDoc release/license: https://pypi.org/project/strictdoc/ and https://github.com/strictdoc-project/strictdoc/releases
- Archi release/license: https://www.archimatetool.com/download/ and https://github.com/archimatetool/archi
- archi-cli release/license: https://pypi.org/project/archi-cli/
- OpenRouter pricing/models/terms: https://openrouter.ai/models and https://openrouter.ai/terms
- NVIDIA NIM models/pricing/terms: https://build.nvidia.com/models and https://nvidia.com/en-us/nim/
- OpenAI model/release/deprecation pages: https://platform.openai.com/docs/models and https://openai.com/index/gpt-5-1/
- Ollama/llama.cpp releases/licenses: https://github.com/ollama/ollama and https://github.com/ggml-org/llama.cpp
- Pocket TTS release/license: https://github.com/k2-fsa/pocket-tts
- Piper releases/licenses/voices: https://github.com/rhasspy/piper and https://huggingface.co/rhasspy/piper-voices
- Neon free tier/limits: https://neon.com/pricing and https://neon.com/docs
- Supabase free tier/limits: https://supabase.com/pricing and https://supabase.com/docs
- GitHub Pages limits: https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits
- Cloudflare Pages limits/pricing: https://developers.cloudflare.com/pages/platform/limits/ and https://developers.cloudflare.com/pages/pricing/
- GitHub Actions billing: https://docs.github.com/en/billing/concepts/product-billing/github-actions
- MADR template: https://github.com/adr/madr

## Open unknowns

- Exact model quality on the actual Dutch editorial tasks has not been measured. Run an evaluation set before production.
- Exact TTS pronunciation/naturalness in Dutch has not been measured. Run a sample and a transcript/quality check.
- GitHub Pages, Cloudflare Pages, Neon, Supabase, and podcast-host free-tier terms can change; record the date and re-check before a hosting/data change.
- The current machine has no GPU evidence; do not assume GPU acceleration.
- The homelab platform, runner host, network/VPN path, and whether Kubernetes/ARC is actually used are not confirmed. Record them before implementing ADR-008.
- SonarCloud, CodeQL, GitGuardian, and Dependabot coverage are configured in the repository; confirm effective status in CI.
- Exact OpenRouter/NVIDIA/OpenAI free-tier quota values and available model slugs change; verify at the provider boundary and pin the selected model.