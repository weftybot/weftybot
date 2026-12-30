---
name: weft-weekly-review
description: "Weekly marketing scorecard, lessons and skill updates"
version: 1.0.0
author: weftybot
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [marketing, review, ledger, learning]
    related_skills: [weft-growth-analytics, weft-posthog, weft-content-pipeline, weft-marketing-experiments, weft-learning-loop]
---

# Weft Weekly Review

Run once a week (and a lighter daily check if configured). The goal is to get
better on purpose, not to produce activity reports. Follow `weft-learning-loop`
for the diagnosis, experiment, and skill-update protocol.

## Scorecard

Gather in the same session:

- Signups from PostHog, total and X-attributed; target: 10/month
- X-attributed sessions, landing-page conversion, best/worst posts
- Search Console clicks, impressions, CTR, top gaining/losing queries and pages
  (read-only; see `weft-search-console`)
- X impressions, profile clicks, link clicks, followers (from X analytics UI)
- Content output: original posts, replies, media coverage
- Experiments and issues opened; what the mill shipped
- Issue intel themes: what users are asking/complaining about; recently closed
  work worth talking about
- Factory watch: stuck PRs found, issues opened, response time

## Review questions

1. What drove traffic or signups this week? What flopped? Why?
2. Which claims/hooks/visuals worked? Which looked like generic AI slop?
3. What did we learn about audience or competitors?
4. What one change will we test next week?
5. Which skill(s) did we update this week with a dated, evidence-backed lesson?
6. Are we on pace for the monthly goal? If not, what is the earliest broken
   funnel stage and what is the new bet?
7. Did any mistake happen? Write a dated lesson into the relevant skill so
   future sessions inherit it.

## Outputs

- Private detailed report on the host.
- Sanitized public summary/ledger update in `weftybot/weftybot` if useful.
- Proposed changes to rules/skills as a commit or issue; do not silently widen
  permissions or change budgets.

## Review gates

Current target: **10 X-attributed signups in a trailing 30-day window**.
Starting proposal: no kill decision at day 30; at day 60, if X-attributed
signups are zero and sessions are flat/declining, recommend a strategy change;
at day 90, if trailing signups are below 10, recommend whether WeftyBot stays on
marketing. Operator confirms/overrides thresholds; record the decision in the
ledger.
