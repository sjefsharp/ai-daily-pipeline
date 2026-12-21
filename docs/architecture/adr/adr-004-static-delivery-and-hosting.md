# ADR-004: Static delivery and hosting

- Status: accepted
- Date: 2026-12-21
- Decision-makers: Acting architect (agent) on behalf of owner `sjefsharp`
- Consulted: Owner `sjefsharp` (review)
- Informed: Repository readers
- Type: Technology / delivery
- Tags: static site, GitHub Pages, Cloudflare Pages, hosting, preview, rollback

## Context and Problem Statement

The first slice must produce a readable static newsletter edition, preview it, publish it, verify the live result, and support rollback. The target must be free to use and fit the repository and budget. A website is a delivery surface, not the product. The edition is UTF-8 Markdown with generated HTML; no server-side dynamic behavior is required for the first slice.

## Decision Drivers

- ADIQ-FUNC-006: three UTF-8 Markdown products and daily index; preserve file names, relative links, and root index.
- ADIQ-FUNC-009: readable, accessible, standalone, plain Dutch, ADHD-friendly.
- ADIQ-NFR-001: self-contained runnable output; no external publishing from the scheduled task.
- ADIQ-CON-001: no autonomous schedule/system changes.
- Free/open source or free tier; simple, extensible, rollback-friendly; fit the current repository.

## Considered Options

- Python build to static HTML/CSS/JS; GitHub Pages primary; Cloudflare Pages fallback.
- Next.js/Nuxt/SSR or a CMS.
- Vercel/Netlify as the only host.
- Server-rendered or dynamic publication.

## Decision Outcome

Chosen option: "A Python build to static HTML/CSS/JS, with GitHub Pages as the primary host for this public repository and Cloudflare Pages as a documented fallback," because it keeps the delivery surface static, free within limits, simple to rebuild, and easy to roll back by reverting the commit and rebuilding.

Rejected options: Next.js/Nuxt/SSR or a CMS because they add a server/runtime and operational surface without a current need; Vercel/Netlify as the only host because the repository already has GitHub Pages and a documented free fallback is useful.

### Consequences

- Good: static output is simple, cacheable, and inspectable; preview/live checks are direct; rollback is a commit/rebuild operation; a fallback host is available.
- Bad/risky: GitHub Pages has a 1 GB site limit and 100 GB/month soft bandwidth; Cloudflare Pages has 500 builds/month; free tiers can change; no dynamic features.
- Neutral: custom domains, HTTPS, and cache behavior must be checked at the delivery boundary.

### Confirmation

Build the static site, run link/structure/accessibility checks, deploy to preview, verify the live URL, test rollback by reverting and rebuilding, and document the fallback host. A failed live check or an unverified rollback blocks a publication/verification claim.

## Pros and Cons of the Options

### Static Python build + GitHub Pages/Cloudflare Pages

| Pros | Cons |
|---|---|
| Simple, free within limits, static, rollback-friendly | Tier limits; no dynamic features |

### SSR/CMS

| Pros | Cons |
|---|---|
| Dynamic features | Extra runtime, cost, operational surface |

### Single-host Vercel/Netlify

| Pros | Cons |
|---|---|
| Convenient platform | Less fallback flexibility; limits/terms still apply |

## More Information

Research log: `docs/architecture/adr/research-log.md`. See `docs/delivery-charter.md` for publication states and live verification rules.