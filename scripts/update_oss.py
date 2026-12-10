#!/usr/bin/env python3
"""Regenerate the open source section of README.md from GitHub data.

Finds the pull requests the user opened in other people's repositories
(merged and still open) with the GitHub search API, then rewrites the block
between <!-- oss:start --> and <!-- oss:end --> in README.md.

Hand-written text (the featured repo's intro and highlights, and short notes
per repo or PR) lives in scripts/oss.config.json. Everything else (counts,
repos, recent PRs, "in review") comes from GitHub.

Uses only the standard library. Set GITHUB_TOKEN for a higher rate limit.
Exits 0 whether or not the file changed; prints what it did.
"""
from __future__ import annotations

import html
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "README.md"
CONFIG = Path(__file__).resolve().parent / "oss.config.json"
START, END = "<!-- oss:start -->", "<!-- oss:end -->"
API = "https://api.github.com/search/issues"


def search(query: str) -> list[dict]:
    """Return every item for a search query, following pagination."""
    items: list[dict] = []
    page = 1
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "homepage-oss-updater",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    while True:
        url = f"{API}?{urllib.parse.urlencode({'q': query, 'per_page': 100, 'page': page, 'sort': 'created', 'order': 'desc'})}"
        req = urllib.request.Request(url, headers=headers)
        for attempt in range(3):
            try:
                with urllib.request.urlopen(req, timeout=30) as resp:
                    data = json.load(resp)
                break
            except urllib.error.HTTPError as err:
                if err.code in (403, 429) and attempt < 2:
                    time.sleep(30)
                    continue
                raise
        if data.get("incomplete_results"):
            raise SystemExit(f"GitHub returned incomplete results for {query!r}; not updating.")
        items.extend(data["items"])
        if len(items) >= data["total_count"] or not data["items"]:
            return items
        page += 1


def repo_of(item: dict) -> str:
    # repository_url looks like https://api.github.com/repos/<owner>/<name>
    return "/".join(item["repository_url"].rsplit("/", 2)[-2:])


def clean_title(title: str) -> str:
    # Drop leading emoji or symbol runs some repos' PR templates add.
    return re.sub(r"^[^\w(\[]+", "", title).strip()


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def pr_search_url(repo: str, user: str, state: str = "is%3Amerged") -> str:
    return f"https://github.com/{repo}/pulls?q=is%3Apr+{state}+author%3A{user}"


def join_and(parts: list[str]) -> str:
    if len(parts) <= 1:
        return "".join(parts)
    return ", ".join(parts[:-1]) + " and " + parts[-1]


def md(text: str) -> str:
    """Escape characters that would break Markdown link text."""
    return text.replace("[", "\\[").replace("]", "\\]").replace("|", "\\|")


def render(cfg: dict, merged: list[dict], open_prs: list[dict]) -> str:
    user = cfg["user"]
    feat = cfg["featured"]
    notes = cfg.get("notes", {})

    by_repo: dict[str, list[dict]] = defaultdict(list)
    for pr in merged:
        by_repo[repo_of(pr)].append(pr)
    for prs in by_repo.values():
        prs.sort(key=lambda p: p["pull_request"].get("merged_at") or p["closed_at"], reverse=True)

    featured = by_repo.pop(feat["repo"], [])
    count = len(featured)
    out: list[str] = []

    if featured:
        out.append(
            f"**{count} merged pull request{'s' if count != 1 else ''}** to "
            f"[{feat['repo']}](https://github.com/{feat['repo']}), {feat['intro']}"
        )
        out.append("")
        out += [f"- {h}" for h in feat.get("highlights", [])]
        recent = featured[: feat.get("recent", 5)]
        if recent:
            out += ["", "| Merged | Latest pull requests |", "| --- | --- |"]
            for pr in recent:
                when = (pr["pull_request"].get("merged_at") or pr["closed_at"])[:10]
                out.append(f"| {when} | [{md(clean_title(pr['title']))}]({pr['html_url']}) |")
        out += ["", f"[All {count} merged PRs]({pr_search_url(feat['repo'], user)})"]

    others = sorted(by_repo.items(), key=lambda kv: (-len(kv[1]), kv[1][0]["closed_at"]))
    parts = []
    for repo, prs in others:
        if len(prs) == 1:
            note = notes.get(f"{repo}#{prs[0]['number']}") or notes.get(repo) or md(clean_title(prs[0]["title"]))
            parts.append(f"[{repo} #{prs[0]['number']}]({prs[0]['html_url']}) ({note})")
        else:
            note = notes.get(repo)
            label = f"{len(prs)} PRs" + (f": {note}" if note else "")
            parts.append(f"[{repo}]({pr_search_url(repo, user)}) ({label})")
    if parts:
        out += ["", f"Also merged: {join_and(parts)}."]

    review = []
    for pr in sorted(open_prs, key=lambda p: p["created_at"], reverse=True):
        repo = repo_of(pr)
        note = notes.get(f"{repo}#{pr['number']}") or md(clean_title(pr["title"]))
        review.append(f"[{repo} #{pr['number']}]({pr['html_url']}) ({note})")
    if review:
        out += ["", f"In review: {join_and(review)}."]

    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    out += ["", f'<sub class="synced">Updated from GitHub on {stamp}.</sub>']
    return "\n".join(out)


def main() -> int:
    cfg = json.loads(CONFIG.read_text())
    user = cfg["user"]
    excluded = set(cfg.get("exclude_repos", []))
    base = f"type:pr author:{user} -user:{user}"

    merged = [p for p in search(f"{base} is:merged") if repo_of(p) not in excluded]
    open_prs = [
        p for p in search(f"{base} is:open")
        if repo_of(p) not in excluded and not p.get("draft")
    ]

    page = INDEX.read_text()
    if START not in page or END not in page:
        print(f"Markers {START} / {END} not found in {INDEX}", file=sys.stderr)
        return 1

    block = render(cfg, merged, open_prs)
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    new_page = pattern.sub(lambda _: f"{START}\n{block}\n{END}", page, count=1)

    def strip_stamp(s: str) -> str:
        return re.sub(r'<sub class="synced">.*?</sub>', "", s)

    if strip_stamp(new_page) == strip_stamp(page):
        print(f"No change: {len(merged)} merged, {len(open_prs)} open.")
        return 0
    INDEX.write_text(new_page)
    print(f"Updated README.md: {len(merged)} merged, {len(open_prs)} open.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
