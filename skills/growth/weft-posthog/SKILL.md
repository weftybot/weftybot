---
name: weft-posthog
description: "Query only the Weft PostHog project, read-only"
version: 1.0.0
author: weftybot
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [posthog, analytics, marketing, growth, mcp]
    related_skills: [weft-growth-analytics, weft-learning-loop, weft-weekly-review]
---

# Weft PostHog

Use the PostHog MCP only for the **Weft** project and only for **reads**.
PostHog is connected through `https://mcp.posthog.com/mcp` with OAuth.

## Scope lock: Weft only

PostHog may contain other projects, other apps, and unrelated logs. Never query
or report them.

- Known Weft PostHog project: **AdminRemix**, project ID **729694**; the only
  log source is `service.name=weft-control-plane`, `product=weft`.
- The project ID is stored on the host in `~/.hermes/weft-posthog.json` and sent
  on every MCP request as `x-posthog-project-id: 729694`; the MCP config also
  sends `x-posthog-read-only: true`. Do not remove those headers.
- For PostHog Logs always filter to `service.name=weft-control-plane` /
  `product=weft`. For product analytics events, confirm the event property
  (`$host`, site/project) is Weft (`weft.sh` / Weft product); exclude unrelated
  apps if present.
- **Every** query must be scoped to that project ID. If the tool takes a
  `project_id`/project argument, pass the Weft ID explicitly. If a tool or SQL
  query cannot be scoped, stop and ask the operator — do not run an org-wide
  query.
- If the project ID is missing or the tool returns multiple projects, list
  projects only to identify Weft (name/slug), then save its ID; do not read
  another project's events/logs.
- Do not query PostHog Logs from other services; when using logs, filter to the
  Weft project and Weft service/environment.
- If you see data that clearly is not Weft, discard it and report the scope
  mismatch; never include it in an issue, report, or post.

## Connection hardening

PostHog's MCP server supports server-enforced limits (see its FAQ):

- Read-only mode: append `?readonly=true` to the MCP URL (or send header
  `x-posthog-read-only: true`). Write tools are excluded/refused.
- Split writes: `?split_writes=true` exposes `exec-read` and `exec-write`
  separately instead of one `exec`; in Hermes exclude `exec-write` and use only
  `exec-read`.
- Project pinning: append `&project_id=<WEFT_PROJECT_ID>` to the MCP URL so the
  session starts pinned to Weft; this is a starting context, not a hard boundary
  by itself.
- OAuth project restriction: on the PostHog authorization screen under
  **Organization & project access**, choose **Projects** and select only the
  Weft project. Requests for other projects then return 403. If Weft is the only
  project in the org, this is already equivalent; still pin the URL.

In CLI mode PostHog exposes a single `exec` tool with commands like `tools`,
`search <regex>`, `info <tool>` and `schema <tool> <field>`; use it with the
read-only URL and always keep the target project on Weft.

## Read-only behavior

Use only read/query/list/get tools for the Weft project: run HogQL/SQL
queries, read events, trends, funnels, insights, logs, errors.

**Never** use PostHog MCP to create, update, delete, or change anything:
feature flags, experiments, surveys, dashboards, insights, cohorts, persons,
annotations, alerts, subscriptions, project settings, or data. Never write
events. Never export PII.

If the MCP exposes write tools, they must be excluded from Hermes' PostHog tool
allowlist. If a task seems to need a write, open a `needs-human` issue instead.

## Working queries

- Always pass an explicit UTC date range and a reasonable row limit.
- **Weft event definitions (confirmed 2026-12-31):**
  - **Signup proxy = `signed_in`.** There is no `user_signed_up` event for
    `product=weft` (that event belongs to other products in the project). Count
    people with `signed_in`, ideally first-ever `signed_in` per person/team; it
    also fires on sign-ins, so call it "signed-in people" / signup proxy, not a
    perfect new-account counter.
  - **Paid conversion = `plan_started`**; churn = `plan_lapsed`. They should
    carry `monthly_usd`, `servers`, `currency`, `interval`, `discounted` (from
    Weft #556 / PR #803, released v0.1.17). Verify those properties exist in
    live events before summing revenue; if absent (e.g. the last `plan_started`
    was 2026-12-19, before the fix), report revenue as unverified — never invent
    MRR.
  - **Top of funnel = `$pageview` and `cta_click`**, with UTM/ref attribution.
  - **Active teams = `team_active`**, including its `paying` property.
  - `user_signed_up` is not a Weft event; ignore it for Weft counts.
- Useful measurements:
  - `signed_in` people in trailing 30 days and this month vs previous
  - paid conversions (`plan_started`/`plan_lapsed`) and `team_active` `paying`
  - sessions / pageviews by `$referrer` / UTM (`utm_source=x`)
  - landing-page views → signup proxy conversion
  - funnel drop-off: pageview → `cta_click` → `signed_in` → `plan_started`
  - top pages and top events from X
- Prefer aggregate counts and rates. Do not pull emails, names, IPs, session
  recordings, or individual person paths into public artifacts.
- Record the project ID, query, date range, and result in the private ledger. If
  a number is published, cite the project and date range; never invent or
  estimate a missing number.

## Error handling

- If PostHog MCP is unavailable, unauthorized, or returns an error, say so and
  continue without the data; never guess.
- If the Weft project cannot be identified, stop and ask the operator for the
  project name/ID. Do not fall back to an organization-wide view.
