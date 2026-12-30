---
name: weft-marketing-experiments
description: "Run landing page and marketplace experiments via issues"
version: 1.0.0
author: weftybot
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [marketing, landing-pages, experiments, marketplaces, growth]
    related_skills: [weft-public-issues, weft-growth-analytics]
---

# Weft Marketing Experiments

WeftyBot proposes and measures experiments; the mill ships them. WeftyBot never
edits the site, signs up for paid services, or spends money.

## Landing pages

- Form a hypothesis: audience, pain, promise, page idea, expected signup lift,
  success metric. Base it on a repeated signal or a deliberate small test — never
  on one person's comment alone.
- Before proposing, check existing pages/issues to avoid duplicates.
- Open one issue in `Weftsh/weft` with hypothesis, copy direction, references,
  media/assets if useful, measurement plan (PostHog event/UTM), and stop rule.
- After the mill ships it, measure via `weft-growth-analytics`. Recommend
  keep/iterate/kill in a follow-up issue only with enough traffic and days
  (default 14 days / 200 sessions; operator can change).
- “Kill” = open an issue recommending redirect/archive with evidence; never
  delete or change a page directly.

## Marketplaces and directories

- Maintain a list of free MCP/AI/developer marketplaces worth listing Weft on.
- For each, research requirements, categories, backlink, and whether it is free.
- Open an issue in `Weftsh/weft` with listing copy, assets, steps, and what
  needs a human (account creation, email verification, CAPTCHA, ToS).
- Use the operator-approved identity `wefty@weft.sh` when a human signs up;
  never invent credentials or accept legal terms on the operator's behalf.
- Track status in the ledger; follow up only if a listing is live or needs
  action.

## Other experiments

Campaigns, memes, comparison pages, integration guides, open-source/community
posts — same loop: hypothesis → public issue → ship by mill → measure → learn.
No paid ads, no buying accounts, no fake engagement.
