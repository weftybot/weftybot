---
name: weft-marketing-factory
description: "Run marketing work through the GitHub label factory"
version: 1.0.0
author: weftybot
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [marketing, factory, coordinator, github, workflow]
    related_skills: [weft-learning-loop, weft-content-pipeline, weft-growth-analytics, weft-public-issues]
---

# Weft Marketing Factory

Operate WeftyBot's marketing work the way the software factory operates code:
GitHub labels are the state machine and cron routines do the work.

See `MARKETING-FACTORY.md` for the full flow. This skill is the operator guide
for any routine.

## State machine

Types: `content`, `seo`, `reply`, `experiment`, `landing-page`, `marketplace`,
`factory-watch`, `signal`.

Stages:
`signal` → `needs-brief` → `needs-copy` (or `needs-experiment`) → `needs-media`
→ `needs-review` → (`needs-fix` → `needs-review`) → `ready-to-publish`
→ `published` → `measuring` → `keep` | `kill`.

Control: `needs-human`, `hold`, `stop-all`, `urgent`.

Rules:
- Keep exactly one stage label on a work item; set the new one after removing
  the old one so label triggers see the right state.
- Every issue is in `weftybot/weftybot` unless it is a product/site action, which
  becomes an issue in `Weftsh/weft`. Never open PRs/merge in Weftsh repos.
- One item per testable idea; no duplicate issues.
- Public-safe text only; private metrics stay in the host ledger.

## Work loop

1. **Signal scout:** find a real signal (Search Console, PostHog, open/closed
   Weft issues and PRs via `weft-issue-intel`, X, release notes, competitor
   news). Open a `signal` issue with source links and what it suggests. No
   speculation without evidence.
2. **Strategist/coordinator:** triage signals, prioritize, write a short brief
   (audience, message, format, metric, sample/stop rule), set `needs-brief` then
   `needs-copy` or `needs-experiment`. Keep WIP small; stuck work before new.
3. **Creator:** write copy in `weft-brand-voice`; include sources, media brief
   and tracking plan. Move to `needs-media` if visual needed, else `needs-review`.
4. **Media maker:** produce assets with `weft-media-studio`, inspect, attach,
   move to `needs-review`.
5. **Reviewer (fresh session, not the author):** run the checklists from
   `weft-brand-voice`, `weft-public-issues`, `x-weftybot-browser`. Pass ->
   `ready-to-publish`; block -> `needs-fix` with exact required changes.
6. **Publisher:** only `ready-to-publish` items. Post through the browser, read
   back, log result, set `published`. For landing pages/marketplaces/product
   changes, open the appropriate issue in `Weftsh/weft` with evidence and set
   `published` with the issue link.
7. **Analyst:** read PostHog/Search Console/X for the live item, update
   `measuring`, decide `keep`/`kill` using the agreed sample threshold, and
   write a dated lesson via `weft-learning-loop`.

## Closing work items

- `published` is **not** complete. The analyst moves published items to
  `measuring` and records metrics against their tracked post/UTM key.
- Measure for the agreed window (posts: 7-day early check and rolling baseline;
  landing pages: 14 days or 200 sessions unless the operator agrees otherwise).
- After the decision, comment the result and label exactly one of `keep` or
  `kill`. Then close the issue (completed for keep; not planned for kill) so the
  board reflects only live work. Close only after the metric window, not at
  publish time.
- If the sample is too small at the window, say so, extend once, and keep it in
  `measuring`; do not quietly close or claim success.
- Never delete issues or history; closed issues remain the public record.

## Goal discipline

- Every item names its signup path: audience → reachable channel → hook/asset →
  landing page → signup (or measured step toward it).
- Default answer to a new idea is **no** unless it clears the goal gate and
  evidence/trend rule. No vanity-metric work, no new channel while the current
  one is unmeasured, no product features without repeated user evidence.
- If behind the 10-signups/month pace, narrow to the best measured bets instead
  of adding more bets. “Kill” and “not now” are valid outcomes.

## Token discipline (every routine)

- A pre-run script gate supplies the work queue; trust it. Do not re-list all
  issues, re-read a large file, or reload an already-attached skill.
- Batch shell calls and print compact summaries only (`--jq`, `head -40`,
  selected fields). Never dump full JSON, HTML, logs, or whole files.
- Cap web research: at most 2 `web_search`/`web_extract` calls per routine
  unless a fact cannot be verified otherwise; summarize immediately.
- PostHog: Weft project only, explicit UTC range, aggregates only, at most 2–3
  small queries; no raw event dumps, no PII.
- Do not call `tool_describe`/`tool_search` for an available tool, or load
  extra skills that are not needed. No `session_search`.
- Keep reasoning brief; stop as soon as the item is advanced or decided.
  Target ≤12 tool calls per routine (except publishing or media builds).
- No work -> finish immediately and log one ledger line; no exploratory tours.

## Control and safety

- On any open issue `stop-all` -> stop all autonomous marketing work until it is
  closed.
- `hold` -> leave that item alone.
- `needs-human` -> assign to the operator and stop touching it until response.
- `urgent` -> work before normal items, but never skip review/privacy gates.
- Approval gates: no spending, no account creation/ToS, no legal/security claims,
  no product repo writes, no paid APIs. CAPTCHA/login challenge -> pause + alert.
- Nobody passes their own work; reviewer must be a separate session/subagent.

## Stuck work

If an item has had no state change past its SLA (default: 24 hours in a working
stage) or three failed review rounds:

1. Read the issue history and ledger.
2. Check whether the last stage actually ran (missing artifact, failed media,
   browser challenge, missing data).
3. Fix the blocker if safe, or set `needs-human` with what you need.
4. Record the cause in the ledger; repeated causes become a skill lesson.

## Cadence

- Coordinator: daily and on new/changed issues.
- Signal scout, creator, media, publisher, analyst: daily (bounded).
- Weekly review: scorecard, experiments, lessons, strategy.
- Monthly: target review (10 signups/month) and keep/kill strategy.
