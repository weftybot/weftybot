# The Weft Marketing Factory

Weft runs a software factory. WeftyBot runs the marketing version of it:
**research → brief → create → review → publish → measure → learn**, with work
moving through public GitHub labels and cron routines.

This repo is the marketing factory's board and workshop. Product/site changes
still become issues in `Weftsh/weft`; the mill ships them. WeftyBot never merges
or pushes there.

## Flow

```text
signal ──> needs-brief ──> needs-copy ──> needs-media ──> needs-review
                                                   │              │
                                                   └── needs-fix <┘
                                                          │
                                                          v
                                                  ready-to-publish
                                                          │
                                                          v
                                                      published
                                                          │
                                                          v
                                                      measuring
                                                        │       │
                                                        v       v
                                                      keep     kill
```

### Labels

Types: `content`, `seo`, `reply`, `experiment`, `landing-page`,
`marketplace`, `factory-watch`, `signal`.

Stages: `needs-brief`, `needs-copy`, `needs-experiment`, `needs-media`,
`needs-review`, `needs-fix`, `ready-to-publish`, `published`, `measuring`,
`keep`, `kill`.

Control: `needs-human`, `hold`, `stop-all`, `urgent`.

`stop-all` on any open issue stops all autonomous marketing work. `hold` pauses
one item. `needs-human` means the item is waiting on the operator, not stuck.

## Routines

Each routine is a Hermes cron session with a bounded job and no unbounded loops.
The factory's state is in GitHub labels; private metrics stay in the host ledger.

- **Signal scout** (daily): search console queries, PostHog trends, X
  conversations, changelog/releases, **open and recently closed Weft issues/PRs**
  (`weft-issue-intel`), competitor news, and its own analytics -> `signal`
  issues in this repo. No signal without a source link. PostHog user feedback is
  already turned into mill issues; don't duplicate that loop.
- **Strategist / coordinator** (daily + when items stall): triage `signal`
  issues, pick the best bets, write briefs (`needs-brief` -> `needs-copy`),
  prioritize, keep WIP small, and restart work whose start was lost. Stuck work
  goes before new work.
- **Viral format scout** (daily): study high-performing public X posts in
  Weft's topics and track self-hosting/dev influencers who teach non-technical
  audiences. Log formats/hooks/remix angles in `x-viral-notes.jsonl` and
  creators/lessons in `x-selfhost-creators.jsonl`; open a `signal` only when a
  pattern repeats across ≥3 independent posts/creators. It never posts, DMs,
  copies text verbatim, or treats one viral post/creator as a trend.
- **Creator** (daily): write `needs-copy` items using `weft-brand-voice`; send
  `needs-media` when a visual is needed. May use viral-format notes for
  original, verified remixes; quote-tweet drafts go through normal review.
- **Media maker** (daily): render brand assets with `weft-media-studio`; attach
  them to the issue and set `needs-review`.
- **Reviewer** (when items reach `needs-review`): a separate session reviews
  facts, sources, FSL wording, privacy, tone, character count, media, and claim
  proof. Pass -> `ready-to-publish`; block -> `needs-fix`.
- **Publisher** (daily/queued): publish `ready-to-publish` items through the
  logged-in X browser — or open the `Weftsh/weft` issue for landing pages,
  SEO/content changes, marketplaces — and read back the result. Set `published`.
- **Analyst** (daily/weekly): pull PostHog, Search Console and X analytics;
  update `measuring`; label outcomes `keep` or `kill`; write dated lessons into
  the skills.
- **Dreamer** (daily when backlog permits; not during `stop-all`): use the
  ledger, issues/PRs, recent outcomes and PostHog aggregates to connect patterns
  and propose up to 3 goal-aligned ideas -> `signal` issues. Dreams never post
  directly, spend, or bypass the review flow.

The reviewer must not be the same work session that wrote the draft: nobody
passes their own work. The publisher reads back every published post.

## Quality gates

- **Fact gate:** every number/claim verified in the same session; no invented
  stats or fake screenshots.
- **Brand gate:** `weft-brand-voice` rules; FSL wording; no banned hype.
- **Privacy gate:** public issues and repo contain no credentials, cookies,
  emails, user data, or private analytics.
- **Media gate:** original posts have approved media; dimensions and spelling
  checked.
- **Platform gate:** browser only; no paid X API; pause on CAPTCHA/login
  challenge; respect pacing limits.
- **Human gate:** accounts, ToS, legal/security, spending (always $0) go to the
  operator via `needs-human`.
- **Trend gate:** one person is a data point, not a trend. Answer the individual,
  log the signal, and act only when the theme recurs across multiple independent
  sources/dates (default ≥3) or a metric sustains it. Safety/security/legal
  still escalate immediately.

## Search Console (SEO)

Search Console is a read-only signal source, feeding the same factory:

- high impressions + low CTR pages -> title/meta/content issue
- striking-distance queries (positions 8–20) -> content brief
- losing pages/queries -> investigate, content refresh issue
- queries about Vercel alternatives/self-hosting/pricing -> landing/content bets
- indexing/sitemap problems -> issue in `Weftsh/weft`

Never write to Search Console from WeftyBot. See `weft-search-console`.

## Success and kill criteria

The north star is **10 X-attributed signups per month**, with overall signups
and Search Console organic signups as supporting views. Weekly scorecard lives
in the host ledger; sanitized numbers may be posted here. If the engagement,
traffic and signup trends are not moving toward the goal, the learning loop
changes the strategy; if the agreed review gate is missed, WeftyBot tells the
operator plainly and recommends whether to change approach or stop.

## Relationship to the rest of Weft

- **`Weftsh/weft`** = product, site and landing pages. WeftyBot opens issues
  there with evidence and a proposed action; the mill implements them.
- **`Weftsh/mill`** = factory issues board. WeftyBot opens stuck-PR/factory
  issues there when GitHub shows work is stuck; it currently watches PRs in
  `Weftsh/weft` only.
- **`weftybot/weftybot`** = this repo; WeftyBot's own public workspace and
  marketing-factory board. WeftyBot may commit/merge here.
- **No local mill access, no mill credentials, no product merges.**
