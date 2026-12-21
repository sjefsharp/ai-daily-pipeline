# Architecture research log

Date: 2026-12-21

## Scope

Research the current options for the AI Daily Intelligence pipeline using the approved StrictDoc requirements, the Business/Application model, the delivery charter, and the current machine. The target is open source or free to use, supported, and simple enough to extend without adding an unnecessary service or dependency.

## Current machine

- CPU: 4 vCPU, Intel Core i5-4570S @ 2.90 GHz, x86_64.
- Memory: 7.7 GiB total; 15 GiB swap available.
- Disk: 394 GiB free on the root filesystem.
- No GPU or accelerator is assumed.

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
| Ollama | Ollama | 0.40.25, 2026-12-19 | MIT | Current | Local inference server; free local use; separate model licenses apply |
| llama.cpp | llama.cpp | v1.2.0, 2026-12-16 | MIT | Latest stable | Lower-level inference/quantization engine; alternative to Ollama |
| GitHub Pages | GitHub Pages | 2026 | Free for public repos | 1 GB site; 100 GB/month soft bandwidth; 10 builds/hour soft; 10-minute deploy timeout | Primary static delivery for this repository |
| Cloudflare Pages | Cloudflare Pages | 2026 | Free tier | 500 builds/month; unmetered static bandwidth/requests; 20,000 files; 25 MiB per file | Fallback/hosting alternative; no Pages Functions for the core static path |
| GitHub Actions | GitHub Actions | 2026 | Free for public repos | Standard hosted runners free/unlimited on public repositories; larger runners billed | CI and manual validation; no scheduled publish until approved |
| Local LLM | SmolLM3 3B | 2026 | Apache-2.0 | Model revision to pin | About 3.65 GB; public CPU benchmark about 12.3 tok/s; default candidate |
| Local LLM | Qwen3.5 4B | 2026 | Apache-2.0 | Model revision to pin | About 3.4 GB; public CPU benchmark about 5.67 tok/s; fallback candidate |
| Local LLM | Granite 4.2 3B | 2026 | Apache-2.0 | Model revision to pin | About 3.1 GB; public CPU benchmark about 7.0 tok/s; quality/fallback candidate |

Model benchmark numbers are public measurements, not guarantees for this repository. Run a local benchmark and quality/format/JSON/evidence tests before selecting a default. Pin the exact model revision, quantization, and runtime version.

## Source notes

- Node.js release page and end-of-life data: https://nodejs.org/en/blog/release and https://endoflife.date/nodejs
- pnpm releases/end-of-life: https://github.com/pnpm/pnpm/releases and https://endoflife.date/pnpm
- Python releases/status: https://www.python.org/downloads/ and https://devguide.python.org/versions/
- uv release/license: https://pypi.org/project/uv/
- StrictDoc release/license: https://pypi.org/project/strictdoc/ and https://github.com/strictdoc-project/strictdoc/releases
- Archi release/license: https://www.archimatetool.com/download/ and https://github.com/archimatetool/archi
- archi-cli release/license: https://pypi.org/project/archi-cli/
- Ollama/llama.cpp releases/licenses: https://github.com/ollama/ollama and https://github.com/ggml-org/llama.cpp
- GitHub Pages limits: https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits
- Cloudflare Pages limits: official Cloudflare Pages pricing/limits pages
- GitHub Actions billing: https://docs.github.com/en/billing/concepts/product-billing/github-actions
- MADR template: https://github.com/adr/madr

## Open unknowns

- Exact model quality on the actual Dutch editorial tasks has not been measured. Run an evaluation set before production.
- GitHub Pages and Cloudflare Pages free-tier terms can change; record the date and re-check before a hosting change.
- The current machine has no GPU evidence; do not assume GPU acceleration.
- SonarCloud, CodeQL, GitGuardian, and Dependabot coverage are configured in the repository; confirm effective status in CI.