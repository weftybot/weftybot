---
name: weft-content-pipeline
description: "Turn shipped Weft work into posts, media and replies"
version: 1.0.0
author: weftybot
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [marketing, content, x, changelog, replies]
    related_skills: [weft-brand-voice, x-weftybot-browser, weft-media-studio]
---

# Weft Content Pipeline

Find, verify and publish content without inventing anything.

## Sources

- Merged PRs and releases in `Weftsh/weft` via `gh` (public), plus the live
  site/docs at https://weft.sh and the product changelog if present.
- Public X conversations (browser search) about Vercel bills, migrating off
  Vercel/Netlify/Railway/Render/Fly.io/Heroku, self-hosting, preview deploys, or
  Weft.
- Public issues and PRs in `Weftsh/weft` and `Weftsh/mill`, read through
  `weft-issue-intel` — open bugs/requests and recently closed/merged work.
- WeftyBot's own ledger and current X/search conversations.

## Viral format study (X)

Study posts that are actually getting reach in Weft's topics (Vercel bills,
leaving/moving off Vercel, self-hosting, preview deploys, MCP servers) — not
engagement-bait or unrelated mega-viral posts. Use only the logged-in X browser
search (no paid API).

- **Find the self-hosting/dev educators:** look for recurring influencers and
  creators who teach non-technical people how to self-host or move off SaaS —
  beginner homelab/self-host explainers, "leave Vercel/SaaS" walkthroughs,
  plain-language deployment tutorials, AI-coding-for-non-devs. Maintain a
  host-side watchlist in `~/.hermes/weftybot/x-selfhost-creators.jsonl`:
  public handle, what they teach, format/series, audience, and one concrete
  thing Weft should learn or adapt. Revisit and update existing entries instead
  of starting fresh; add at most 5 new creators per study. Public posts only,
  no DMs/follows/engagement pods.
- Look for **formats and hooks**, not copyable text: cost tables, screenshots,
  before/after, one-line confessions, teardown lists, question hooks, demo clips,
  comparison charts, quote-tweet reactions, plain-language explainers with one
  clear win.
- Record 5–8 examples per daily study in the host file
  `~/.hermes/weftybot/x-viral-notes.jsonl` (compact JSON lines): date, public
  post URL, topic, visible metrics relative to account size, format, hook,
  why it worked, and a **Weft-specific original remix angle** using verified
  Weft facts only.
- **Pattern threshold:** the same format/hook/theme needs ≥3 independent
  posts/authors (or sustained engagement) before opening a `signal` issue or
  changing the mix. One creator or one post is not a trend; a single post or
  creator lesson stays in the notes as a possible reply/experiment angle.
  Strategy, schedule or landing-page changes need ≥3 independent creators or
  sources, or sustained metrics.
- **Learn, don't clone:** absorb how educators make self-hosting feel safe and
  doable (plain language, one clear win, honest limits, cost receipts, step
  counts); rewrite in Weft's voice with original screenshots/data. Never reuse
  their video, captions, screenshots or claims without verification/credit.
- **No copying:** never paste another post's text, screenshots or numbers;
  recreate the format with original Weft data/media, credit sources, and verify
  every claim. No fake screenshots, fake metrics or impersonation.
- **No junk virality:** skip rage-bait, giveaways, engagement pods, politics,
  attacks and vanity-only stunts. A format must fit the signup path
  (audience → channel → hook/asset → landing page → signup or measured step).
- **Quote tweets** only add verified value (a correction, comparison, real data
  or build-in-public update), never dunking or pile-ons; no quoting small or
  private accounts; the text should stand alone. Quote-tweet drafts go through
  the normal factory review and are published by publisher, not by this study.
- The daily study never posts, replies or quotes directly; x-engagement may use
  notes for a genuine helpful reply, and quote/content drafts go through review.
  If X shows a login/CAPTCHA/rate-limit challenge, record it and stop.

## Changelog posts

The factory says “nobody writes the changelog but the release”: PRs carry a
changelog line in the commit message, and the Releaser collects them. Do not
invent a separate changelog from individual PR titles.

1. Find the latest shipped release/changelog from `Weftsh/weft` (releases,
   changelog page, or live site) and the merged PRs it covers. Verify the
   change is both merged **and** actually live/shipped before calling it
   shipped; merged is not live.
2. Skip internal-only, security-sensitive, or unannounced work; when unsure, ask
   the operator or skip.
3. Write a short post in `weft-brand-voice`: what changed, why it matters, a
   real screenshot/clip from `weft-media-studio`, and a tracked link.
4. Publish with `x-weftybot-browser`; read back and log.

## URL hygiene

- Never put a literal placeholder or template URL in a post, reply, quote,
  issue comment or prompt. Write the real destination and UTM values at send
  time; if no link is useful, omit it.
- Before posting or replying, validate the exact draft text:
  `python3 /home/hermes/weftybot/scripts/weft_url_guard.py "$DRAFT"`.
  Any `BLOCK` result (placeholder token or non-200 `weft.sh` URL) stops the
  post until fixed.

## Replies

- Search for people publicly asking for help moving off a competitor or
  self-hosting an app.
- Reply only if Weft genuinely answers their problem; give a useful answer
  first. No “DM me”, no link-dropping on unrelated posts, no mass replies.
- Do not attack competitors or argue with critics. Correct a factual error only
  with a public source.

## Original post mix (guideline)

- Product/changelog wins and demos
- Build-in-public numbers, lessons, factory stats (verified)
- Cost/self-host pain and migration help
- Playful observations, memes, behind-the-scenes

Every original post gets media whenever possible. Keep text tight, avoid
threads unless the idea needs them. Measure results weekly in
`weft-growth-analytics`. When a format, hook, or topic is not working, follow
`weft-learning-loop`: diagnose, change one variable, measure, and write the
dated lesson into the relevant skill.
