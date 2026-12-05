#!/usr/bin/env python3
"""Generate profile/README.md from live public repositories in the zerocgo org."""

from __future__ import annotations

import base64
import json
import os
import re
import urllib.error
import urllib.request
from pathlib import Path

ORG = os.environ.get("ZEROCGO_ORG", "zerocgo")
ROOT = Path(__file__).resolve().parent.parent
CATALOG_PATH = ROOT / "profile" / "catalog.json"
OUT_PATH = ROOT / "profile" / "README.md"
START_MARKER = "<!-- ZEROCGO_REPOS:START -->"
END_MARKER = "<!-- ZEROCGO_REPOS:END -->"

LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^)]+)\)")


def gh_get(url: str) -> object:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "zerocgo-profile-generator",
    }
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_org_repos() -> list[dict]:
    repos: list[dict] = []
    page = 1
    while True:
        batch = gh_get(
            f"https://api.github.com/orgs/{ORG}/repos?type=public&per_page=100&page={page}"
        )
        assert isinstance(batch, list)
        if not batch:
            break
        repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    return [
        r
        for r in repos
        if not r.get("archived") and not r.get("private") and r["name"] != ".github"
    ]


def infer_upstream_from_readme(repo_name: str) -> list[list[str]]:
    try:
        payload = gh_get(f"https://api.github.com/repos/{ORG}/{repo_name}/readme")
    except urllib.error.URLError:
        return []
    if not isinstance(payload, dict) or not payload.get("content"):
        return []
    text = base64.b64decode(payload["content"]).decode("utf-8", errors="replace")
    for line in text.splitlines():
        if "powered by" in line and ("scarf" in line or "c0" in line):
            before_powered = line.split("powered by", 1)[0]
            links = [
                [label, url]
                for label, url in LINK_RE.findall(before_powered)
                if "github.com/ekesti/scarf" not in url and "github.com/ekesti/c0" not in url
            ]
            if links:
                return links
    return []


def clean_description(desc: str | None) -> str:
    if not desc:
        return "Zero-cgo Go bindings"
    s = desc.strip()
    s = re.sub(r"\s+powered by (?:scarf|c0)\.?$", "", s, flags=re.IGNORECASE)
    s = re.sub(r"^Zero-cgo Go bindings for\s+", "", s, flags=re.IGNORECASE)
    return s.rstrip(".") or "Zero-cgo Go bindings"


def format_repo_line(name: str, html_url: str, entry: dict) -> str:
    summary = entry["summary"]
    upstream = entry.get("upstream") or []
    sep = entry.get("upstream_sep", " + ")
    if upstream:
        links = sep.join(f"[{label}]({url})" for label, url in upstream)
        return f"- [`{name}`]({html_url}): {summary} ({links})"
    return f"- [`{name}`]({html_url}): {summary}"


def main() -> None:
    catalog = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    categories: list[str] = list(catalog.get("categories", []))
    catalog_repos: dict[str, dict] = catalog.get("repos", {})
    catalog_order = {name: idx for idx, name in enumerate(catalog_repos)}

    live_repos = fetch_org_repos()
    grouped: dict[str, list[tuple[int, str, str]]] = {cat: [] for cat in categories}
    other: list[tuple[str, str]] = []

    for repo in live_repos:
        name = repo["name"]
        html_url = repo["html_url"]
        if name in catalog_repos:
            meta = catalog_repos[name]
            cat = meta.get("category", "Other")
            line = format_repo_line(name, html_url, meta)
            if cat in grouped:
                grouped[cat].append((catalog_order[name], name, line))
            else:
                other.append((name, line))
        else:
            meta = {
                "summary": clean_description(repo.get("description")),
                "upstream": infer_upstream_from_readme(name),
            }
            other.append((name, format_repo_line(name, html_url, meta)))

    lines: list[str] = []

    for cat in categories:
        items = sorted(grouped[cat], key=lambda item: (item[0], item[1]))
        if not items:
            continue
        lines.append(f"#### {cat}")
        for _, _, line in items:
            lines.append(line)
        lines.append("")

    if other:
        lines.append("#### Other")
        for _, line in sorted(other, key=lambda item: item[0]):
            lines.append(line)
        lines.append("")

    generated = "\n".join(lines).rstrip()
    existing = OUT_PATH.read_text(encoding="utf-8")
    start_idx = existing.find(START_MARKER)
    end_idx = existing.find(END_MARKER)
    if start_idx == -1 or end_idx == -1 or end_idx < start_idx:
        raise SystemExit(
            f"Missing or malformed markers ({START_MARKER} ... {END_MARKER}) in {OUT_PATH}"
        )

    before = existing[: start_idx + len(START_MARKER)]
    after = existing[end_idx:]
    updated = f"{before}\n{generated}\n{after}"
    OUT_PATH.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    main()
