---
name: weft-media-studio
description: "Zero-budget Weft-branded images, screenshots and clips"
version: 1.0.0
author: weftybot
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [marketing, media, design, screenshots, video]
    related_skills: [weft-brand-voice, x-weftybot-browser]
---

# Weft Media Studio

Create every image/video for Weft marketing locally — **no paid image or video
APIs**. Use HTML/CSS/SVG templates, Chromium screenshots, and ffmpeg.

## Brand tokens (from weft.sh)

- Paper: `#f4f1ea` · Band: `#ebe5d8` · Card: `#fbf9f4`
- Ink: `#1f1e1b` · Ink soft: `#45423b` · Muted: `#68645b`
- Rule: `#d6cebd`
- Clay accent: `#c96442` / `#a1462a`
- Olive: `#6f7548` / `#4f5534` / night `#8b9160`
- Fonts: **Schibsted Grotesk** (sans), **Newsreader** (serif/italic accents),
  system mono for terminal/code shots.
- Reference assets: https://weft.sh/og.png (1200×630), `/favicon.svg`,
  fonts and CSS from weft.sh. Read the live site before copying layouts.

## Output formats

- X image: 1600×900 or 1200×675 (16:9); 1200×1200 for quote/stat cards.
- Short video: 1280×720 or 1080×1920 (vertical), H.264 MP4, ≤15–30s,
  burn in text; no copyrighted music.
- Screenshots: crisp 2× captures; crop out browser chrome unless relevant.
- File naming: `YYYY-MM-DD-topic-01.png|mp4`; keep source HTML/SVG next to
  output in the working tree.

## Workflow

1. Pick the message: feature, changelog, stat, meme/observation, or demo.
2. Check facts/screenshots against live weft.sh or the actual repo; never stage
   fake product UI or fake metrics.
3. Build a simple HTML/SVG composition using brand tokens, or capture the live
   product with Chromium.
4. Render: Chromium headless screenshot (`--screenshot` or Playwright) or
   ffmpeg for slideshow/clip/GIF.
5. Inspect the output visually. Check spelling, contrast, crop, dimensions,
   file size, and that no private data is visible.
6. Save to the media output folder and attach via `x-weftybot-browser`.

## Host tooling (this droplet)

- No system Playwright or brand fonts installed. Render with headless Chromium at
  `/home/hermes/.hermes/tools/chromium-1254/chrome-linux64/chrome` via
  `~/.hermes/cache/scratch/chrome-wrapper.sh` (sets `LD_LIBRARY_PATH`):
  `chrome-wrapper.sh --headless=new --no-sandbox --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --window-size=1600,900 --virtual-time-budget=4000 --screenshot=out.png file:///abs/path/index.html`.
- Fetch Schibsted Grotesk / Newsreader woff2 per asset from Google Fonts CSS
  (Chrome UA, keep the `U+0000-00FF` latin files) into `media/<issue>/fonts/`
  and write a local `fonts.css` with `@font-face`.
- ffmpeg: system `/usr/bin/ffmpeg` (6.1.1) installed; older tool at
  `~/.hermes/tools/ffmpeg-9.0.1-linux-x64/bin/ffmpeg` also exists.
- **HyperFrames** (installed 2026-12-31): local HTML→MP4/WebM renderer from the
  Hermes `hyperframes` skill. Node 22 is on PATH via `/usr/local/bin/node`;
  `hyperframes` CLI 0.10.83 and managed `chrome-headless-shell` are installed.
  Keep renders short, use `--workers 1` (1 vCPU / 2 GB; doctor warns on low
  memory), render `--quality draft` while iterating, and never leave
  `hyperframes preview` running. Smoke test: 640×360 2s draft rendered in ~4s.
  Use this for motion-graphics when a static image is not enough; static PNGs
  remain the default.

## Video recipes (zero budget)

- HyperFrames: `hyperframes init <dir> --non-interactive --skip-skills`, build an
  HTML composition with brand tokens, then `hyperframes lint` and
  `hyperframes render --workers 1 --quality draft --format mp4 --output out.mp4`.
- Terminal/demo clip: screen-record or animate HTML frames, render PNG frames,
  encode with `ffmpeg -framerate 30 -i frame-%03d.png -c:v libx264 -pix_fmt yuv420p out.mp4`.
- Stat card carousel: 3–5 frames, 2–3s each, subtle fade/pan, text large enough
  for mobile.
- GIF only when smaller than video; X accepts MP4 and GIF.

## Rules

- No stock/AI-generated fake people, logos, testimonials, or fake UI.
- No competitor logo abuse; comparing text or pricing is fine if factual.
- No private data, API keys, emails, internal hostnames, or session cookies in
  screenshots.
- Keep the style scrappy and on-brand: paper background, ink type, clay accent,
  generous whitespace, one clear idea per image.
