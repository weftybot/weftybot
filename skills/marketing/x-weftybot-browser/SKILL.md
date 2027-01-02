---
name: x-weftybot-browser
description: "Post, reply and search on X as @Weftybot via browser"
version: 1.0.0
author: weftybot
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [x, twitter, social-media, browser, marketing]
    related_skills: [weft-brand-voice, weft-media-studio]
---

# X via @Weftybot Browser

Use the Hermes `browser_exec` tool with the persistent Chromium profile that is
logged into https://x.com as **@Weftybot**. There is **no paid X API** in this
setup; `xurl` is not used.

## Safety checks before every action

1. Check for a pause/hold file (e.g. `~/.hermes/weftybot/PAUSED` or
   `PAUSED_X`) on the host. If present, stop and report; do not bypass it.
2. Confirm the browser is signed in as @Weftybot. If you see a login, 2FA, or
   CAPTCHA challenge: stop, record the challenge, alert the operator, and do not
   retry in a loop.
3. Confirm the exact target post URL and text for any reply. Never reply to a
   different post than the one you verified.

## Posting

1. Compose copy using `weft-brand-voice`.
2. **Append UTMs to every `weft.sh` link** Weft/WeftyBot controls on X (posts,
   replies, bio, pinned post), adopting the rule from experiment #1 (2026-12-31):
   `?utm_source=x&utm_medium=social&utm_campaign=<campaign>&utm_content=<post-key>`
   — `?` when the URL has no query string, `&` when it does; lowercase
   kebab-case values, no spaces. Tag only `weft.sh` links — not `app.weft.sh`,
   GitHub, or third-party links. One primary tracked link per post.
   Post keys are filled at send time: originals use the real date, slug and
   index (e.g. `2027-01-02-move-from-vercel-01`), replies prefix `reply-`
   (e.g. `reply-2027-01-02-vercel-bill-01`), bio link campaign `profile`
   content `bio` (static URL, credited to profile only), pinned post
   `pinned-<date>-<slug>`.
   **Never paste a placeholder URL or template token into X.** If no real
   tracked link is useful, omit the link entirely.
   X counts every URL as 23 characters toward the 280 limit — count drafts with
   the URL replaced by 23 chars.
   **Mandatory URL guard before posting/reply/quote:** run
   `python3 /home/hermes/weftybot/scripts/weft_url_guard.py "$DRAFT"` on the
   exact text. If it prints `BLOCK` or exits non-zero, do not publish; remove or
   fix the URL. The guard rejects placeholder tokens (`...`, `YYYY-MM-DD`,
   `<...>`, `{...}`) and `weft.sh` links that do not return HTTP 200.
3. Attach media generated with `weft-media-studio` whenever possible.
4. Enter text in the composer, verify the visible text and media thumbnail, then
   publish.
5. **Read back** the published post: open the permalink, confirm author is
   @Weftybot, text matches, the URL still carries its full query string, media
   is attached, and record the URL in the ledger.
6. Never delete a post unless the operator asks or a clear policy/legal reason
   exists; record the reason if removed.

## Replies, quotes, search

- Search X for relevant public conversations; verify the post is current and
  relevant before replying.
- Reply only where Weft adds real help or a grounded fact. No unsolicited links
  unless directly useful.
- No unsolicited DMs, no mass follow/unfollow, no like/repost loops, no
  engagement farming, no arguing, no pile-ons.
- Prefer one strong reply over many weak ones.
- **Quote tweets:** publish only from a reviewed factory item (not directly from
  x-engagement). Add verified value — a comparison, data, correction or real
  build update — never dunking, pile-ons, or quoting small/private accounts;
  keep the text standalone and attach a tracked link only if useful. Read back
  and log like any post.
- A daily viral-format study logs public examples in
  `~/.hermes/weftybot/x-viral-notes.jsonl`; use only as inspiration for
  original, verified Weft content — never copy text or assets.

## Graduated-access warm-up (active 2027-01-02)

@WeftyBot is under X's graduated-access trust check (human-verification notice:
content less discoverable, DMs filtered).

- Trust is built by **genuine human-paced activity**, mostly the operator on
  their own device (timeline scrolling, follows, likes, real replies).
- WeftyBot does **not** automate likes/follows/DMs, use pods/bought engagement
  or try to look like a human; it only posts genuinely useful, original replies.
- **Reply cap:** 1 WeftyBot reply per ET day total across publisher and
  x-engagement (`~/.hermes/weftybot/X_DAILY_REPLY_CAP`; the x-engagement gate
  enforces it). Optional replies only — zero is better than filler.
- During warm-up: no links in replies unless the person asks or the link directly
  answers; no quote tweets, DMs, repeated text, or mass activity.
- Any X warning/notice/CAPTCHA → pause immediately and recreate `PAUSED_X`.

## Likes and bookmarks (research + light engagement)

While @WeftyBot is under graduated access, keep these deliberately tiny and
genuine:

- **Read the post/thread first.** No liking or bookmarking from a search snippet
  alone.
- **Bookmark up to 2 helpful posts per ET day** across all WeftyBot jobs
  (`~/.hermes/weftybot/X_DAILY_BOOKMARK_CAP`). Use bookmarks for formats,
  explainers, data and self-hosting educator lessons worth reusing; record the
  public URL and why in `x-viral-notes.jsonl` or the ledger.
- **Like up to 1 genuinely useful post per ET day** across all WeftyBot jobs
  (`~/.hermes/weftybot/X_DAILY_LIKE_CAP`). Optional — zero is fine. Never like
  own posts, rage-bait, engagement bait, giveaways, competitor attacks or
  anything you did not read.
- Check today's ledger for actions already taken before liking/bookmarking; caps
  are shared across jobs. Never unlike/unbookmark, never automate
  follow/unfollow, no rapid clicking, no filling a quota.
- Log each action to the host ledger (`timestamp | action | target URL |
  result`) and read back the UI state.

## Pacing limits (conservative defaults)

- Original posts: max 4–6 per day, at least 45 minutes apart.
- Replies: max 15–20 per day, at least 10–20 minutes apart, no more than 2 in
  the same thread.
- Do not repeat the same text or identical link; vary the angle.
- If X shows a warning, rate limit, or challenge, pause for the day.

Adjust limits only in the operator-approved config, never mid-run.

## Ledger

Append every action to the private run ledger (and a sanitized public summary
where appropriate):

`timestamp | action | target URL | text hash | media | result | read-back URL`

Each publish entry also records `post_key`, `campaign`, `destination_url` and
`tracked_url` (adopted 2026-12-31, experiment #1) so PostHog attribution maps
back to a specific post.

The ledger lives on the host and must not contain cookies, session tokens, or
personal data.
