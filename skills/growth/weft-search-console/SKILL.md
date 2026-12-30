---
name: weft-search-console
description: "Read-only Search Console signals for content and SEO"
version: 1.0.0
author: weftybot
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [seo, search-console, analytics, growth, content]
    related_skills: [weft-growth-analytics, weft-content-pipeline, weft-marketing-factory]
---

# Weft Search Console

Use Google Search Console **read-only** through the Search Console MCP/API to
feed SEO signals into the marketing factory. Never modify properties, sitemaps,
URL inspection state, or settings. Never expose OAuth tokens/service account
keys in chat, repo, or issues.

## MCP connection

Google's experimental endpoint `https://searchconsole.googleapis.com/mcp`
circulated in December 2026, but it is **undocumented and reported to be
temporary/taken down**. Do not make it the only path.

Preferred durable setup on the droplet:

1. In Google Cloud, enable the **Search Console API**.
2. Create a service account and grant it **Restricted** (read-only) access to
   the Weft property in Search Console (`Settings → Users and permissions`).
3. Store the service-account JSON on the host with `0600`, outside this repo.
4. Run a reviewed read-only Search Console MCP (local stdio) with the
   `webmasters.readonly` scope, or use a thin read-only script against the
   official Search Console API.

If the experimental Google endpoint is offered by the operator and works, use
it only read-only and keep the API fallback ready. Never write credentials here.

## What to pull

- `sites` — confirm the verified `sc-domain:weft.sh` / `https://weft.sh/`
  property and site URL format.
- Search analytics: clicks, impressions, CTR, position by query/page/country/
  device; last 7 and 28 days vs previous period.
- Query buckets: “vercel alternative”, “self hosted vercel”, “vercel pricing”,
  “deploy on own server”, “free vercel alternative”, “preview deployments”,
  “self-hosting”, plus branded “weft” queries.
- High impressions + low CTR pages → title/meta/content opportunity.
- Striking-distance queries (positions 8–20) → content brief.
- Pages losing clicks/impressions → refresh or investigate.
- Indexing coverage/sitemap status if available → issue in `Weftsh/weft` only if
  something is actually broken.

## Output into the factory

- Open a `signal` issue in `weftybot/weftybot` with source, date range, query/
  page evidence, and proposed SEO/content action; use `seo` type.
- Product/site changes (meta titles, new landing pages, redirects, schema,
  content fixes) become issues in `Weftsh/weft` with the evidence and expected
  metric; the mill ships them.
- After shipping, measure the same query/page in GSC at 14/28 days and write the
  result into the issue/ledger and weekly review.

## Privacy and honesty

- Do not publish raw account identifiers or tokens; aggregated query/page data
  is okay to summarize publicly.
- If the API/MCP is unavailable, say so and skip the SEO signal; never guess
  metrics. Do not mix branded and non-branded traffic without saying so.
- Search Console ≠ signups: pair with PostHog landing-page conversion before
  claiming traffic success.
