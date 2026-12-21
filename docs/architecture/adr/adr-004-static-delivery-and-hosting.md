# ADR-004: Static delivery, hosting, website content, and audio distribution

- Status: accepted
- Date: 2026-12-21
- Decision-makers: Acting architect (agent) on behalf of owner `sjefsharp`
- Consulted: Owner `sjefsharp` (review)
- Informed: Repository readers
- Type: Technology / delivery
- Tags: static site, GitHub Pages, Cloudflare Pages, website content, audio newsletter, podcast RSS, hosting, preview, rollback

## Context and Problem Statement

The first slice must produce a readable static newsletter edition, preview it, publish it, verify the live result, and support rollback. The target must be free to use and fit the repository and budget. A website is a delivery surface, not the product. The edition is UTF-8 Markdown with generated HTML; no server-side dynamic behavior is required for the first slice. The same system must eventually serve a website with content and produce a deferred audio newsletter. Audio needs a distributable format, a transcript, an RSS/podcast feed, and a fallback; it must be a separate output, not a read-aloud copy of the readable text.

## Decision Drivers

- ADIQ-FUNC-006: three UTF-8 Markdown products and daily index; preserve file names, relative links, and root index.
- ADIQ-FUNC-009: readable, accessible, standalone, plain Dutch, ADHD-friendly.
- ADIQ-NFR-001: self-contained runnable output; no external publishing from the scheduled task.
- ADIQ-CON-001: no autonomous schedule/system changes.
- Free/open source or free tier; simple, extensible, rollback-friendly; fit the current repository.
- Website/content and audio newsletter are separate surfaces with separate delivery and rollback paths.
- Audio must be accessible and distributable: a file a reader can open, a transcript, and a podcast/RSS path.

## Considered Options

- Python build to static HTML/CSS/JS; GitHub Pages primary; Cloudflare Pages fallback; audio files on the same static host with an RSS/podcast feed.
- Next.js/Nuxt/SSR or a CMS for the website.
- Vercel/Netlify as the only host.
- Server-rendered/dynamic publication for the website.
- Audio-only host or podcast platform with no website; or a dynamic audio API with no static fallback.

## Decision Outcome

Chosen option: "A Python build to static HTML/CSS/JS, with GitHub Pages as the primary host for this public repository and Cloudflare Pages as a documented fallback; website/content is generated from the same canonical sources, and the audio newsletter is a separate static/Ogg/MP3 output distributed through a podcast/RSS feed and embedded on the website," because it keeps the delivery surface static, free within limits, simple to rebuild, easy to roll back by reverting the commit and rebuilding, and gives the audio newsletter a real distribution path without adding a server runtime.

Rejected options: Next.js/Nuxt/SSR or a CMS because they add a server/runtime and operational surface without a current need; Vercel/Netlify as the only host because the repository already has GitHub Pages and a documented free fallback is useful; a dynamic-only audio API because it adds a runtime/cost/availability dependency for a static-first product; audio-only with no website because the product includes a website/content surface; a verbatim text read-aloud because audio needs its own editorial structure, transcript, and accessibility path.

### Consequences

- Good: static output is simple, cacheable, and inspectable; preview/live checks are direct; rollback is a commit/rebuild operation; a fallback host is available; audio can be embedded and fed as a podcast; the first slice does not require a server.
- Bad/risky: GitHub Pages has a 1 GB site limit and 100 GB/month soft bandwidth; Cloudflare Pages has 500 builds/month; free tiers can change; no dynamic features; audio storage/bandwidth and podcast platform terms must be checked; transcript/accessibility work adds build steps.
- Neutral: custom domains, HTTPS, cache behavior, and audio player/feed behavior must be checked at the delivery boundary; website/content may later need dynamic queries via Neon/Supabase, but the first slice stays static.

### Confirmation

Build the static site, run link/structure/accessibility checks, deploy to preview, verify the live URL, test rollback by reverting and rebuilding, and document the fallback host. For audio, validate the RSS feed, submit/subscribe path where required, check the audio file/stream, verify the transcript, and test playback/player embedding. A failed live check, unverified RSS, or unverified rollback blocks a publication/verification claim.

## Pros and Cons of the Options

### Static Python build + GitHub Pages/Cloudflare Pages + separate audio output

| Pros | Cons |
|---|---|
| Simple, free within limits, static, rollback-friendly; separate audio path | Tier limits; no dynamic features; audio/storage/feed management |

### SSR/CMS

| Pros | Cons |
|---|---|
| Dynamic features | Extra runtime, cost, operational surface |

### Single-host Vercel/Netlify

| Pros | Cons |
|---|---|
| Convenient platform | Less fallback flexibility; limits/terms still apply |

### Audio-only or dynamic audio API

| Pros | Cons |
|---|---|
| Focused audio/dynamic capability | Loses the website/content surface or adds a runtime/cost/availability dependency |

## More Information

Research log: `docs/architecture/adr/research-log.md`. See `docs/delivery-charter.md` for publication states and live verification rules. Related ADR: ADR-010 (audio newsletter and multi-surface delivery).