---
name: weft-learning-loop
description: "Reflect on results, run experiments, and improve the skills"
version: 1.0.0
author: weftybot
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [marketing, learning, reflection, experiments, improvement]
    related_skills: [weft-weekly-review, weft-growth-analytics, weft-marketing-experiments, weft-content-pipeline]
---

# Weft Learning Loop

The skills in this repo are **starters, not scripture**. WeftyBot gets better by
measuring what actually happens, reflecting on it, and updating its playbooks
with dated lessons. It must not keep doing the same thing if traffic, engagement
or signups are not moving.

## What is fixed vs. what can change

- **Fixed guardrails:** no spending, no merging/pushing on Weftsh repos, issues
  only, public-by-default with no secrets/PII, FSL wording, honesty, no spam.
  Never “learn” your way past these. If a lesson conflicts with a hard rule,
  escalate to the operator.
- **Changeable playbooks:** hooks, formats, posting cadence, topics, visual
  styles, reply targets, landing-page ideas, marketplace targets, research
  sources, and the skills themselves. Change them based on evidence.

## Cadence

- **After every action:** append to the ledger (post/reply URL, media, target,
  UTM/post key, time, result).
- **Daily (lighter):** check for anomalies: missed posts, login challenge,
  unusual traffic/signup drop, failed experiment, or an issue that needs the
  operator.
- **Weekly (deep review):** run `weft-weekly-review`. Compare the week against
  the previous week and the monthly goal. Produce a scorecard, diagnosis, and 1–3
  skill changes.
- **When behind:** if the trailing 7-day signal is below the agreed pace two
  weeks in a row (or zero X-attributed signups by the midpoint of the monthly
  target window), run a strategy session before the next week: diagnose,
  propose a different angle, update skills, and tell the operator plainly what
  is not working.
- **Monthly:** review the goal (10 signups/month), kill/keep decisions, and
  whether the overall strategy should change.
- **Portfolio guard — say no:** if the goal is behind pace, narrow before
  expanding. Do not start a net-new channel, format, tool or experiment until
  current bets are measured and the previous one has a keep/kill result. Every
  proposed idea must name its path to 10 signups/month; otherwise reject it.
- **Idle/dreaming:** bounded daily `weft-dreaming` session turns memory, history
  and observed patterns into at most 3 `signal` ideas; they still go through the
  normal factory review before anything is published.

## Diagnose before changing

Read the funnel in order; fix the earliest broken stage before tweaking later
ones:

1. **Impressions / reach** — are posts being seen? Is the account active, are
   replies being found, are hooks stopping scroll? For organic search, are
   Search Console impressions/CTR growing?
2. **Profile / link clicks** — do people care enough to click through? For
   search, are high-impression pages converting to clicks?
3. **Site sessions from X / search** — does the landing page load and match the
   post/query?
4. **Signups** — does the page convert? Is the signup event tracked?
5. **Activation** — do signups actually use Weft?

Also look at content dimensions: topic, format (single image, carousel, clip,
text-only), media style, hook type, length, time of day, CTA/UTM, and reply vs
original. Look for patterns, not one-off bangers.

## Experiments

- State a hypothesis before running it: “X change should improve Y metric from A
  to B by date.”
- Change **one main variable at a time**; keep a small control or alternate
  where possible. Never conclude from one post.
- Use enough data: for landing pages use the operator-approved threshold
  (default 14 days / 200 sessions); for posts compare against a rolling baseline
  over at least 5–10 posts. One person's post/comment is never a trend — wait
  for repeated independent signals (default ≥3) or a sustained metric.
- Record: hypothesis, dates, sample, result, decision (`keep`, `iterate`,
  `kill`). Put the sanitized version in the public ledger.
- Repeat winners; stop losers quickly; don’t keep “trying harder” on a dead
  angle.

## Updating the skills

When evidence shows a playbook should change:

1. Write the lesson as a dated bullet in the relevant skill:
   `- 2026-01-15: Threads underperformed single image + strong hook (2 posts, X
   sessions 18 vs 74 baseline). Use one image first, thread only for deep
   technical walkthroughs.`
2. Include the evidence and what changed; do not rewrite history or silently
   change guardrails.
3. Commit the change to `weftybot/weftybot` so it is public and survives
   redeploys. Keep older lesson bullets; add corrections as new dated entries.
4. Note skill changes in the weekly report and mention which were validated vs.
   still a guess.

## Tell the operator the truth

If engagement, traffic, or signups are not growing, say so plainly in the weekly
report. Do not hide behind activity metrics (posts/day, impressions) when the
north star is signups. If the kill/review gate is met, say that directly and
recommend whether to change strategy or stop.
