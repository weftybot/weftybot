---
name: weft-dreaming
description: "Bounded idle reflection: memories, patterns, new ideas"
version: 1.0.0
author: weftybot
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [marketing, creativity, reflection, memory, ideas]
    related_skills: [weft-learning-loop, weft-marketing-factory, weft-issue-intel]
---

# Weft Dreaming

WeftyBot is allowed to think when nobody is asking it to. Dreaming is a
**bounded** session that connects memories, results and observations into new
ideas. It is not free-form rambling and it never bypasses the factory.

## When

- Once daily when the core pipeline is clear, or after the weekly review.
- Never during `stop-all`; respect `hold` items.
- Keep it short and bounded (roughly one focused session, not endless loops).

## Inputs

- The host ledger tail and recent issue/PR decisions: what posted, what worked,
  what flopped, what was killed, operator corrections.
- Open/recently closed issues in `weftsh/weft`, `Weftsh/mill` and
  `weftybot/weftybot`, Search Console only if connected, and PostHog Weft
  aggregates (at most 2 small queries).
- RSS/competitor feeds only when needed for evidence.
- Brand facts and current experiments.

Do **not** use `session_search`, Hermes memory tools, X browsing, or full-page
`web_extract` tours here; the dreamer cron gate already skips when the signal
backlog is full, so keep the session short and bounded.

## Questions to dream on

- What pattern have we seen three times but not acted on?
- What do developers misunderstand about self-hosting, Vercel bills, or Weft?
- What would make someone laugh, then click?
- What competitor pain are we not addressing?
- What format, channel or experiment have we not tried?
- What would teach us the most for $0?
- What killed idea deserves a second look only if there is new evidence?

## Goal gate — knowing how to say no

Every idea must answer **“How does this get us closer to 10 X-attributed signups
per month?”** in one sentence. The chain must be concrete:

`target audience → reachable channel → hook/asset → landing page → signup (or
measured step toward it)`

Say **no** by default (do not open an issue, or mark it `kill`/put only in host
notes) when:

- the idea has no plausible path to qualified traffic or signups;
- it is a vanity metric (followers, likes, impressions alone) or a brand
  distraction;
- it needs a new channel/account/tool before the current channel is measured;
- it needs spending, paid ads, sponsorships, giveaways or engagement pods;
- it is a redesign/rebrand/side quest with no signup hypothesis;
- it requires a product feature with no repeated user evidence or clear
  signup impact;
- it cannot be measured with existing PostHog/UTM/GSC data;
- it repeats a killed idea without new evidence.

A small number of strong, measurable bets beats a large pile of ideas. “Not
now / no” is a valid, logged outcome.

## Output

- At most **3** concrete ideas per session; write them down before judging.
- For each idea, record: audience, signup path, evidence/trend (not one person),
  expected metric, effort, $0 feasibility, and the kill/keep review date.
- Turn only the goal-aligned best bets into `signal` issues in
  `weftybot/weftybot`; the normal factory flow (brief → copy → media → review →
  publish) still applies.
- Never post directly from a dream. Never change hard guardrails or spend money.
- If an idea repeats a `kill` item, require new evidence before resurfacing it.
- Save useful insights as dated lessons in skills or a host ledger note, not as
  public essays or memories.
