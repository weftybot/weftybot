#!/usr/bin/env python3
"""Pre-run cron gates for WeftyBot.

Each gate performs a read-only GitHub check. It prints a compact work queue
when the agent should run, and prints nothing (exit 0) to skip the LLM call
entirely. Errors are logged to the host ledger directory and fail closed so a
broken check never burns tokens.
"""
from __future__ import annotations

import datetime as dt
import json
import pathlib
import subprocess
import sys

REPO = "weftybot/weftybot"
ERRLOG = pathlib.Path("/home/hermes/.hermes/weftybot/gate-errors.log")
PAUSED = pathlib.Path("/home/hermes/.hermes/weftybot/FACTORY_PAUSED")
PAUSED_X = pathlib.Path("/home/hermes/.hermes/weftybot/PAUSED_X")
PAUSED_ANY = pathlib.Path("/home/hermes/.hermes/weftybot/PAUSED")
STAGES = {
    "needs-brief", "needs-copy", "needs-experiment", "needs-media",
    "needs-review", "needs-fix", "ready-to-publish",
}
ACTIVE = {
    "needs-copy", "needs-experiment", "needs-media", "needs-review",
    "needs-fix", "ready-to-publish",
}
SKIP = {"hold", "needs-human"}


def _actionable(issue: dict) -> bool:
    return not (issue["labels"] & SKIP)


def _run(cmd: list[str], timeout: int = 30) -> str:
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    if res.returncode != 0:
        raise RuntimeError((res.stderr or res.stdout).strip()[:300])
    return res.stdout


def _issues() -> list[dict]:
    raw = _run([
        "gh", "issue", "list", "-R", REPO, "--state", "open", "--limit", "100",
        "--json", "number,title,labels,updatedAt",
    ])
    data = json.loads(raw or "[]")
    out = []
    for item in data:
        labels = {
            str(lbl.get("name"))
            for lbl in (item.get("labels") or [])
            if isinstance(lbl, dict)
        }
        out.append({
            "number": item.get("number"),
            "title": " ".join(str(item.get("title") or "").split()),
            "labels": labels,
            "updated_at": str(item.get("updatedAt") or ""),
        })
    return out


def _fmt(item: dict, with_time: bool = False) -> str:
    labels = ",".join(sorted(item["labels"]))
    line = f'#{item["number"]} [{labels}] {item["title"][:120]}'
    if with_time and item["updated_at"]:
        line += f' (updated {item["updated_at"]})'
    return line


def _older_than_24h(ts: str) -> bool:
    if not ts:
        return False
    try:
        when = dt.datetime.fromisoformat(ts.replace("Z", "+00:00"))
        return (dt.datetime.now(dt.timezone.utc) - when) >= dt.timedelta(hours=24)
    except Exception:
        return False


def _stop_all(issues: list[dict]) -> bool:
    return any("stop-all" in item["labels"] for item in issues)


def _emit(lines: list[str]) -> None:
    if lines:
        sys.stdout.write("\n".join(lines).rstrip() + "\n")


def _gate(job: str) -> None:
    if job == "factory-watch":
        if PAUSED.exists():
            return
        issues = _issues()
        if _stop_all(issues):
            return
        raw = _run([
            "gh", "pr", "list", "-R", "Weftsh/weft", "--state", "open",
            "--limit", "50", "--json", "number,title,labels,updatedAt",
        ])
        prs = json.loads(raw or "[]")
        if not prs:
            return
        lines = [
            "factory-watch gate: RUN (factory sentinel absent)",
            "Open Weftsh/weft PRs:",
        ]
        for pr in prs:
            labels = ",".join(sorted(
                str(lbl.get("name")) for lbl in (pr.get("labels") or []) if isinstance(lbl, dict)
            ))
            title = " ".join(str(pr.get("title") or "").split())[:120]
            lines.append(f'- #{pr.get("number")} [{labels}] {title} (updated {pr.get("updatedAt")})')
        _emit(lines)
        return

    if job in {"publisher", "x-engagement", "viral-scout"} and (PAUSED_X.exists() or PAUSED_ANY.exists()):
        return

    issues = _issues()
    if _stop_all(issues):
        return

    if job == "signal-scout":
        signals = sorted(
            [i for i in issues if "signal" in i["labels"]], key=lambda x: x["number"]
        )
        lines = [
            "signal-scout gate: RUN",
            "Open signal issues (dedupe; leave hold/needs-human alone):",
        ]
        if signals:
            lines += ["- " + _fmt(i) for i in signals[:20]]
        else:
            lines.append("- none")
        _emit(lines)
    elif job == "strategist-coordinator":
        signals = sorted(
            [
                i for i in issues
                if "signal" in i["labels"] and _actionable(i)
            ],
            key=lambda x: x["number"],
        )
        stalled = [
            i for i in issues
            if _actionable(i) and (i["labels"] & STAGES) and _older_than_24h(i["updated_at"])
        ]
        if not signals and not stalled:
            return
        lines = ["strategist-coordinator gate: RUN"]
        if signals:
            lines.append("Signal issues to triage:")
            lines += ["- " + _fmt(i) for i in signals[:20]]
        if stalled:
            lines.append("Stalled >24h in working stages:")
            lines += ["- " + _fmt(i, with_time=True) for i in stalled[:20]]
        _emit(lines)
    elif job == "creator":
        targets = sorted(
            [
                i for i in issues
                if _actionable(i) and (i["labels"] & {"needs-copy", "needs-experiment"})
            ],
            key=lambda x: x["number"],
        )
        if targets:
            _emit(["creator gate: RUN"] + ["- " + _fmt(i) for i in targets[:10]])
    elif job in {"media-maker", "reviewer", "publisher"}:
        label = {
            "media-maker": "needs-media",
            "reviewer": "needs-review",
            "publisher": "ready-to-publish",
        }[job]
        targets = sorted(
            [i for i in issues if _actionable(i) and label in i["labels"]],
            key=lambda x: x["number"],
        )
        if targets:
            _emit([f"{job} gate: RUN"] + ["- " + _fmt(i) for i in targets[:10]])
    elif job == "analyst":
        published = sorted(
            [i for i in issues if _actionable(i) and "published" in i["labels"]],
            key=lambda x: x["number"],
        )
        measuring = sorted(
            [i for i in issues if _actionable(i) and "measuring" in i["labels"]],
            key=lambda x: x["number"],
        )
        if not published and not measuring:
            return
        lines = ["analyst gate: RUN"]
        if published:
            lines.append("Published (move to measuring):")
            lines += ["- " + _fmt(i) for i in published[:20]]
        if measuring:
            lines.append("Measuring (update + decide):")
            lines += ["- " + _fmt(i) for i in measuring[:20]]
        _emit(lines)
    elif job == "dreamer":
        signals = [
            i for i in issues if _actionable(i) and "signal" in i["labels"]
        ]
        active = [
            i for i in issues if _actionable(i) and (i["labels"] & ACTIVE)
        ]
        if len(signals) >= 3 or len(active) >= 4:
            return
        _emit([f"dreamer gate: RUN (open signals={len(signals)}, active WIP={len(active)})"])
    elif job == "weekly-review":
        _emit(["weekly-review gate: RUN"])
    elif job == "x-engagement":
        _emit(["x-engagement gate: RUN"])
    elif job == "viral-scout":
        if pathlib.Path("/home/hermes/.hermes/weftybot/X_VIRAL_PAUSED").exists():
            return
        backlog = [i for i in issues if _actionable(i) and "signal" in i["labels"]]
        if len(backlog) >= 3:
            return
        _emit([f"viral-scout gate: RUN (actionable signal backlog={len(backlog)})"])
    else:
        raise ValueError("unknown gate: " + job)


def run_gate(job: str) -> None:
    try:
        _gate(job)
    except Exception as exc:  # fail closed, record locally, do not wake the LLM
        try:
            ERRLOG.parent.mkdir(parents=True, exist_ok=True)
            with ERRLOG.open("a") as fh:
                fh.write(
                    dt.datetime.now(dt.timezone.utc).isoformat()
                    + " " + job + " " + repr(exc)[:500] + "\n"
                )
        except Exception:
            pass
        return
