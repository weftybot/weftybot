#!/usr/bin/env python3
"""Pre-publish URL guard for WeftyBot X drafts.

Usage:
    python3 scripts/weft_url_guard.py "draft text with https://weft.sh/..."
    printf '%s' "$DRAFT" | python3 scripts/weft_url_guard.py -

Extracts http(s) URLs from the draft. Blocks:
  - placeholder/template tokens (..., YYYY-MM-DD, <slug>, {value}, etc.)
  - malformed/trailing placeholder UTM post keys
  - weft.sh URLs that do not return HTTP 200 after redirects

Exit 0 = safe to publish; exit 1 = blocked. Prints one line per problem.
"""
from __future__ import annotations

import re
import sys
import urllib.error
import urllib.request

URL_RE = re.compile(r"https?://[^\s\"'`]+", re.I)

PLACEHOLDER_PATTERNS = [
    (re.compile(r"\.\.\.", re.I), "contains literal ellipsis placeholder"),
    (re.compile(r"YYYY(?:-MM)?(?:-DD)?", re.I), "contains YYYY-MM-DD placeholder"),
    (re.compile(r"<[^>\s]+>"), "contains angle-bracket placeholder"),
    (re.compile(r"\{[^}\s]+\}"), "contains brace placeholder"),
    (re.compile(r"utm_content=[^&#\s]*-$", re.I), "utm_content ends with a missing-value hyphen"),
    (re.compile(r"reply-\d{4}-\d{2}-\d{2}-(?:$|[&#\s])", re.I), "reply post key has no slug/index"),
]


def extract_urls(text: str) -> list[str]:
    seen: set[str] = set()
    urls: list[str] = []
    for match in URL_RE.finditer(text or ""):
        url = match.group(0).rstrip(").,;:!?")
        if url not in seen:
            seen.add(url)
            urls.append(url)
    return urls


def placeholder_problem(url: str) -> str | None:
    for pattern, message in PLACEHOLDER_PATTERNS:
        if pattern.search(url):
            return message
    return None


def check_http(url: str, timeout: int = 15) -> str | None:
    """Return None when the URL returns 200 after redirects, else a reason."""
    req = urllib.request.Request(
        url,
        method="GET",
        headers={"User-Agent": "WeftUrlGuard/1.0 (+https://weft.sh)"},
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            final = getattr(resp, "geturl", lambda: url)()
            status = getattr(resp, "status", None) or resp.getcode()
            if status != 200:
                return f"returned HTTP {status} ({final})"
            return None
    except urllib.error.HTTPError as exc:
        return f"returned HTTP {exc.code}"
    except Exception as exc:
        return f"could not be verified ({type(exc).__name__}: {exc})"


def validate_text(text: str, check_network: bool = True) -> list[str]:
    problems: list[str] = []
    for url in extract_urls(text):
        issue = placeholder_problem(url)
        if issue:
            problems.append(f"BLOCK {url} — {issue}")
            continue
        if check_network and (url.split("://", 1)[1].split("/", 1)[0].lower() == "weft.sh"):
            http_issue = check_http(url)
            if http_issue:
                problems.append(f"BLOCK {url} — {http_issue}")
    return problems


def main(argv: list[str]) -> int:
    check_network = True
    args = argv[1:]
    if args and args[0] == "--no-network":
        check_network = False
        args = args[1:]
    if not args or args == ["-"]:
        text = sys.stdin.read()
    else:
        text = " ".join(args)
    problems = validate_text(text, check_network=check_network)
    if problems:
        for problem in problems:
            print(problem)
        return 1
    urls = extract_urls(text)
    print("OK" if not urls else f"OK ({len(urls)} URL{'s' if len(urls) != 1 else ''} verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
