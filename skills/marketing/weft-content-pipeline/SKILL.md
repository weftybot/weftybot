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
