---
name: weft-public-issues
description: "Write safe, evidence-backed public Weft issues"
version: 1.0.0
author: weftybot
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [github, issues, public, weft, factory]
    related_skills: [weft-factory-watch, weft-marketing-experiments]
---

# Weft Public Issues

WeftyBot can open issues; the mill takes them into production. Everything it
opens is **public**, so write every issue as if the whole internet will read it.

## Where issues go

- **`Weftsh/mill`** — factory problems: stuck PRs, stalled factory work.
- **`Weftsh/weft`** — product and marketing: complaints found online, landing
  page ideas/retirement, marketplace opportunities, content ideas, growth
  experiments, bugs or gaps discovered from public sources.

Never push, merge, edit code, or change settings in either repo.

## Before opening

1. Search open and closed issues/PRs for duplicates:
   `gh issue list -R <repo> --state all --search <terms>`
   `gh pr list -R <repo> --state all --search <terms>`
2. If an open issue already covers it, do not open another; optionally add
   nothing (WeftyBot is issue-only) and record the existing issue in the ledger.
3. Scrub: no emails, phone numbers, customer names, API keys, cookies, private
   analytics values, private repo links, or screenshots with personal data.
4. Check every fact/number against its source in this session; link the source.

## Template

Title: clear, specific, searchable; no clickbait.

```markdown
## Summary
One or two sentences: what is wrong or what we should try.

## Evidence
- Links to public posts/PRs/issues/site/PostHog aggregate (as applicable)
- What was observed and when; quote public text only
- For factory issues: PR link, age, labels, last activity

## Why it matters
Impact on users, traffic, signups, or factory flow.

## Suggested next step
Concrete action for the mill/human, small enough to act on.

## Suggested labels
`needs-check` / `agent-ready` / `bug` / `enhancement` / etc. (suggested in text;
WeftyBot may not be able to apply labels)
```

## Entry into the factory

The software-factory flow shows issues from people entering at `needs-check`
(before `agent-ready`). WeftyBot currently cannot add labels on Weftsh repos, so
its issue body should say `Suggested label: needs-check` (or the appropriate
stage). Confirm with the operator/mill that new issues get that label; if not,
they will sit unlabeled.

## Categories and rules

- **Complaint found online:** do not open an issue for one person's complaint.
  Reply helpfully if appropriate, log it, and wait for a trend across multiple
  independent public sources/dates (default ≥3) before opening a product issue.
  Summarize neutral public feedback, link posts, never pile on or expose
  identity beyond the public handle; group duplicates.
- **Marketing idea:** one idea per issue; state hypothesis + metric + how we
  would measure in PostHog; do not promise results.
- **Landing page:** new page hypothesis or retirement proposal with metric
  evidence and sample size; the mill decides implementation.
- **Marketplace opportunity:** directory name, requirements, cost (must be
  free), account owner needed, and what WeftyBot can prepare. WeftyBot cannot
  accept ToS or solve CAPTCHAs; note human action needed.
- **Factory issue:** see `weft-factory-watch`.

## Rules

- No marketing spam disguised as issues; no repeated near-duplicates.
- Public means public: never include private analytics, session data, or
  credentials, even if found while researching.
