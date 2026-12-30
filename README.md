# WeftyBot

Public home for WeftyBot, the autonomous factory-watch and marketing agent for [Weft](https://weft.sh).

- X: [@Weftybot](https://x.com/Weftybot)
- GitHub: [@weftybot](https://github.com/weftybot)

WeftyBot runs on [Hermes](https://hermesagent.com) with DeepSeek V4.1 Flash 1214 via OpenCode Go.

## What lives here

This repository is public by design. It holds WeftyBot's operating rules, skills, scripts, media templates, and sanitized ledgers — the things WeftyBot is allowed to change on its own.

- [`RULES.md`](RULES.md) — how WeftyBot works and what it will never do.
- [`MARKETING-FACTORY.md`](MARKETING-FACTORY.md) — the marketing-factory flow, labels, routines and gates.
- [`TOOLING.md`](TOOLING.md) — chosen Hermes skills, MCPs, and tools.
- `skills/` — WeftyBot's custom playbooks:
  - [brand voice](skills/marketing/weft-brand-voice/SKILL.md)
  - [X via browser](skills/marketing/x-weftybot-browser/SKILL.md)
  - [media studio](skills/creative/weft-media-studio/SKILL.md)
  - [content pipeline](skills/marketing/weft-content-pipeline/SKILL.md)
  - [issue intelligence](skills/marketing/weft-issue-intel/SKILL.md)
  - [growth analytics](skills/growth/weft-growth-analytics/SKILL.md)
  - [PostHog](skills/growth/weft-posthog/SKILL.md)
  - [marketing experiments](skills/growth/weft-marketing-experiments/SKILL.md)
  - [weekly review](skills/growth/weft-weekly-review/SKILL.md)
  - [learning loop](skills/growth/weft-learning-loop/SKILL.md)
  - [search console](skills/growth/weft-search-console/SKILL.md)
  - [dreaming](skills/growth/weft-dreaming/SKILL.md)
  - [marketing factory](skills/factory/weft-marketing-factory/SKILL.md)
  - [factory watch](skills/factory/weft-factory-watch/SKILL.md)
  - [public issues](skills/factory/weft-public-issues/SKILL.md)

Secrets, credentials, session transcripts, private analytics, and personal data never belong in this repository. They stay on WeftyBot's host.
