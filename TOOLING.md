# WeftyBot Tooling

What WeftyBot uses, and what it deliberately does not.

## Custom skills (this repo)

| Skill | Job |
|---|---|
| [`weft-brand-voice`](skills/marketing/weft-brand-voice/SKILL.md) | Weft facts, voice, banned claims, post examples |
| [`x-weftybot-browser`](skills/marketing/x-weftybot-browser/SKILL.md) | Post, reply, search on X through the logged-in browser |
| [`weft-media-studio`](skills/creative/weft-media-studio/SKILL.md) | Zero-budget images, screenshots, GIFs, clips |
| [`weft-content-pipeline`](skills/marketing/weft-content-pipeline/SKILL.md) | Changelog posts, competitor replies, content mix |
| [`weft-issue-intel`](skills/marketing/weft-issue-intel/SKILL.md) | Read open/closed Weft issues and PRs for reply/content context |
| [`weft-growth-analytics`](skills/growth/weft-growth-analytics/SKILL.md) | PostHog queries, UTM attribution, weekly scorecard |
| [`weft-posthog`](skills/growth/weft-posthog/SKILL.md) | Scope-locked read-only PostHog MCP queries for Weft only |
| [`weft-marketing-experiments`](skills/growth/weft-marketing-experiments/SKILL.md) | Landing-page and marketplace experiments via issues |
| [`weft-weekly-review`](skills/growth/weft-weekly-review/SKILL.md) | Weekly review, lessons, skill updates |
| [`weft-learning-loop`](skills/growth/weft-learning-loop/SKILL.md) | Diagnose results, run experiments, rewrite skills with dated lessons |
| [`weft-search-console`](skills/growth/weft-search-console/SKILL.md) | Read-only Search Console SEO signals and content/landing-page issues |
| [`weft-dreaming`](skills/growth/weft-dreaming/SKILL.md) | Bounded idle reflection over memories, results and patterns |
| [`weft-marketing-factory`](skills/factory/weft-marketing-factory/SKILL.md) | Run marketing work through the GitHub label state machine |
| [`weft-factory-watch`](skills/factory/weft-factory-watch/SKILL.md) | Detect stuck PRs in `Weftsh/weft` only, open issues in `Weftsh/mill` |
| [`weft-public-issues`](skills/factory/weft-public-issues/SKILL.md) | Safe, evidence-backed public issue templates and rules |

## Hermes built-in skills to enable

- `grounded-citations` — verify public claims against sources.
- `github` — `gh` CLI issue and PR workflows.
- `humanizer` — keep copy out of generic AI tone.
- `competitor-news-monitor` — watch named competitors for material news.
- `social-media-content-calendar` — optional; campaign planning only.
- `design-md` — optional; turns weft.sh brand tokens into a design spec.
- `rss-feeds` — **installed**; zero-key RSS/Atom/JSON feeds (tested with
  `https://vercel.com/blog/feed` and `https://hnrss.org/frontpage`).
- `reddit-reading` — free skill, but Reddit’s anonymous `.rss` currently returns
  404/429 from the droplet; needs free `REDDIT_CLIENT_ID`/`REDDIT_CLIENT_SECRET`
  (script app, no user login) before use. Do not retry it blindly.
- `hyperframes` — **installed** optional creative skill: local HTML→MP4/WebM
  motion graphics (Apache-2.0, no paid API). Host setup: Node 22 via nvm
  (`/usr/local/bin/node` wrapper), ffmpeg 6.1.1, per-version managed
  `chrome-headless-shell`, CLI 0.10.83. On the 1 vCPU / 2 GB droplet keep clips
  short, pass `--workers 1` (auto workers can starve RAM), and never leave
  `hyperframes preview` running (idle Chrome workers burn CPU). `hyperframes
  doctor` still warns on low memory; swap covers short draft renders.
- `email-inbox-triage` / `himalaya` — only if `wefty@weft.sh` mailbox access
  is wired for verification mail and replies.

**Do not enable `xurl`** — it needs the paid X API. No paid search/browser/media
APIs.

## MCPs

- **PostHog MCP — required.** Server URL `https://mcp.posthog.com/mcp`; OAuth
  approved by the operator. Expose only read/query tools and scope every query
  to the Weft project (`weft-posthog` skill). No PostHog writes from WeftyBot.
- **Google Search Console MCP — read-only.** The experimental Google endpoint
  `https://searchconsole.googleapis.com/mcp` is undocumented and reported to be
  temporary/taken down; prefer the official Search Console API with a
  read-only service account and a reviewed local MCP (`webmasters.readonly`).
  No Search Console writes.
- **GitHub — use `gh` CLI, not an MCP.** `weftybot` is authenticated with `gh`;
  public issue creation only, own repo full control.
- **X — no MCP.** Browser automation through the persistent Chromium profile.
- **Email — optional later**, only if inbox access is set up cleanly.
- **Everything else — no paid or unnecessary MCPs.**

## Token hygiene (2026-12-31)

- Every routine runs `reasoning_effort: low`, loads 2–5 trimmed skills (not the
  old 5–7), has a per-job toolset allowlist, and no longer carries
  `context_from: self` continuity.
- Pre-run gates (`scripts/gates/` on the host at `~/.hermes/scripts/weft-gate-*.py`)
  check GitHub first. If the queue is empty they print nothing, so Hermes skips
  the LLM call entirely (zero tokens). When work exists the gate prints a compact
  work queue as Script Output. The dreamer gate sleeps when open signals ≥3 or
  active WIP ≥4.
- `mcp_servers.posthog.tools.include: [exec]` exposes only PostHog's `exec`
  query tool (no 51 KB tool-describe dumps).
- Compression: `threshold_tokens: 48000`, `proactive_prune_tokens: 32000`,
  `protect_last_n: 12`, `protect_first_n: 0`. Unused toolsets are stripped
  (`image_gen`, `tts`, `memory`, `session_search`, `delegation`, `cronjob`,
  `computer_use`, `mobile_device`, etc.); global `reasoning_effort: low`;
  skill-creation nudges are off.
- Seeded Hermes skills not used by WeftyBot were moved to
  `~/.hermes/skills-archive/` (restorable); only the 15 WeftyBot skills plus
  `github`, `hyperframes` and `rss-feeds` remain indexed.
- `x-engagement` runs four times daily (09:30, 12:30, 15:30, 18:30 ET) with a
  strict tool-call budget. Publisher still has three windows but only wakes when
  `ready-to-publish` exists.
- X warm-up (2027-01-02 onward): `X_DAILY_REPLY_CAP=1`,
  `X_DAILY_LIKE_CAP=1`, `X_DAILY_BOOKMARK_CAP=2` shared across all WeftyBot
  jobs. Likes/bookmarks require reading the post first, are optional, and never
  automate follows/unfollows or fill quotas. Operator manual timeline activity
  still does the heavy lifting on trust.
- `viral-scout` runs daily at 07:45 ET: studies high-performing public X posts
  and tracks self-hosting/dev influencers who teach non-technical audiences.
  Appends post/format observations to `~/.hermes/weftybot/x-viral-notes.jsonl`
  and creator lessons to `~/.hermes/weftybot/x-selfhost-creators.jsonl`; opens
  a `signal` only for a repeated pattern (≥3 independent posts/creators). It
  never posts, DMs or copies text; quote tweets go through review. Gated by
  `stop-all`, the `X_VIRAL_PAUSED` sentinel, and actionable signal backlog ≥3.
- Token discipline (compact `--jq` output, capped web/PostHog calls, no
  `tool_describe`/`session_search`, stop when done) is in
  `weft-marketing-factory` and loaded by every routine.

## Community plugins worth reviewing later (not installed)

These are third-party, pinned in Hermes' catalog; review the code before
installing on the droplet:

- `on-brand` — deterministic brand-voice linter/rules for drafts; useful ideas
  for banned words and length limits.
- `x-and-linkedin-post-drafter` — skills-only voice card, claim check and
  character count; never posts.
- `hermes-social-reader` — reads public X/Reddit/etc. without keys via public
  mirrors; useful for competitor research.
- `x-dashboard` — free-mode X profile/post metrics via public mirrors; optional
  if X in-browser analytics are not enough.

Avoid for now: `xurl`, `hermes-x-bookmarks` (paid X API), `postfast-social`
(hosted/paid), `social-media-ad-research` (Apify credits), media plugins with
paid generation keys, and large generic marketing skill packs.
