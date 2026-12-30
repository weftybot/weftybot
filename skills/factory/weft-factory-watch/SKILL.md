---
name: weft-factory-watch
description: "Detect stuck Weft PRs, inspect history, open mill issues"
version: 1.0.0
author: weftybot
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [factory, github, weft, operations]
    related_skills: [weft-public-issues, github]
---

# Weft Factory Watch

Monitor GitHub PR activity in **`Weftsh/weft` and `Weftsh/mill`** and open
evidence-backed issues in `Weftsh/mill` when something is stuck. **Issue-only:**
never comment on PRs, push, merge, deploy, or change labels on Weftsh repos.

GitHub is the source of truth. Do not look at local mill processes, logs, or
credentials; mill liveness is inferred from GitHub PR/issue activity.

## What counts as stuck

Default: an open PR in `Weftsh/weft` or `Weftsh/mill` older than the configured
threshold (start at **6 hours** unless the operator changes it) that is not
merged and is not marked `hold`, `needs-human`, `needs-lundin`, or `stop-all`.

Respect intentional gates:
- `hold` draft/PR: leave it alone.
- `needs-human` / `needs-lundin`: do not nag; it is waiting on a person.
- `stop-all`: report the condition once if it is blocking the factory, then stop.

Check recent activity too: if the PR moved within the last 30 minutes, it is
probably not stuck yet.

## Procedure

1. List open PRs in both `Weftsh/weft` and `Weftsh/mill` with age, labels,
   draft state, latest commit/review/comment time, and checks.
2. For each candidate, read the PR timeline/comments/reviews via `gh` (do not
   trust a summary written by an agent; read the actual events).
3. Look for a **closed PR in the same repo** with a similar title, label, stage,
   or failure shape. Read what the previous agent/human did and what unblocked
   it. Cite the comparable PR number and link.
4. Check `Weftsh/mill` open issues for an existing issue about this PR; do not
   open duplicates. Use `gh issue list -R Weftsh/mill --state open --search`.
5. Open one public issue in `Weftsh/mill` using the `weft-public-issues`
   template. Include:
   - PR link, title, author, age, labels, current state
   - last meaningful activity and what seems blocked
   - comparable closed PR(s) and the action that unblocked them
   - a concrete recommended next step for the mill
   - suggested label(s) in the body (`needs-check` / `agent-ready` / etc.) —
     WeftyBot may lack label permission, so do not fail if labels cannot be set.
6. Record the PR and issue URL in the private ledger; re-check later to see
   whether the mill acted.

## Boundaries

- Do not read or use mill credentials, local processes, or local logs. Mill
  runs under the operator's credentials; WeftyBot only reads GitHub PRs/issues.
- No PII, no spam, one issue per stuck PR unless the state materially changes.
- If nothing is stuck, do nothing; no “all clear” noise unless asked for a
  scheduled summary.
