---
name: weft-growth-analytics
description: "Read PostHog, track signups/attribution, score growth"
version: 1.0.0
author: weftybot
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [marketing, analytics, posthog, growth, kpi]
    related_skills: [weft-brand-voice, weft-marketing-experiments]
---

# Weft Growth Analytics

Use PostHog through the **PostHog MCP** server:
`https://mcp.posthog.com/mcp` (authenticate as the operator/read-only where
possible; otherwise expose only read/query tools in Hermes). Follow
`weft-posthog`: **every query must be scoped to the Weft project only** —
never query other projects or organization-wide logs. Never write dashboards,
feature flags, events, cohorts, or project settings from this skill. Never
commit the PostHog key or raw user data.

## Goal and scoreboard

Current goal: **10 signups per month**, attributed through PostHog, with X as
the primary marketing channel. Baseline everything before predicting.

Weekly scoreboard (numbers must come from a PostHog query run in the same
session; record query/date):

- X-attributed sessions and signups (UTM + referrer)
- Total signups and activation (confirm exact event names with the operator)
- X impressions, profile clicks, link clicks, engagement (from X analytics UI)
- Landing-page visitors, signup conversion rate, by page
- Content shipped: original posts, replies, media attached
- Issues opened / shipped by the mill

## Attribution

Add UTMs to every link Weft controls:
`utm_source=x&utm_medium=social&utm_campaign=<campaign>&utm_content=<post-key>`

Store the post key in the ledger so results map back to a specific post.
Per-post keys come from the ledger (`post_key` recorded at publish, adopted
2026-12-31, experiment #1); one primary tracked link per post, and X counts
every URL as 23 characters toward the 280 limit (count drafts with the URL
replaced by 23 chars).
Prefer same-day/landing-page first-touch when reading small samples; state the
window and comparison in every report.

## Landing-page evaluation

- Do not call a page dead on a tiny sample.
- Default review gate: at least **14 days** and **200 sessions** for that page,
  or the operator's configured numbers. Compare signup conversion to the site
  median and to the page's own prior period.
- Recommend keep/kill/iterate in a `Weftsh/weft` issue with evidence and sample
  size; never alter or delete a live page directly.
- “Signup” must be a real PostHog event, not a page view or click.

## Reporting

- Keep private detailed reports on the host; publish only sanitized aggregates.
- No emails, names, IPs, session recordings, or individual user paths in any
  public artifact.
- If PostHog is unavailable, say the data could not be read; never guess.
- If X-attributed signups stay flat after the agreed review window, say so
  plainly and recommend a strategy change; do not cherry-pick metrics.
