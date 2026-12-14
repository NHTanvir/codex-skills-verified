"""Verify every entry through the GitHub API and write data/status.json.

Usage: python scripts/verify.py [--no-write] [--only owner/repo ...] [--report PATH]
       [--now YYYY-MM-DD]
Exit codes: 0 all verified, 1 broken entries, 3 rate limited (nothing written).
Set GITHUB_TOKEN to raise the API limit.
"""

from __future__ import annotations

import base64
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from collections.abc import Callable
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from typing import Any

from common import ROOT, key, load_skills
from frontmatter import check_frontmatter, parse_frontmatter

STALE_AFTER = timedelta(days=365)
Fetch = Callable[[str], tuple[int, Any]]


class RateLimitedError(Exception):
    """The API or the network refused; no verdict can be given."""


def api_fetch(path: str) -> tuple[int, Any]:
    headers = {"User-Agent": "codex-skills-verified", "Accept": "application/vnd.github+json"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(f"https://api.github.com{path}", headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=25) as response:
            return response.status, json.loads(response.read())
    except urllib.error.HTTPError as exc:
        if exc.code == 429 or (exc.code == 403 and exc.headers.get("X-RateLimit-Remaining") == "0"):
            raise RateLimitedError(path) from exc
        return exc.code, {}
    except (urllib.error.URLError, TimeoutError) as exc:
        raise RateLimitedError(f"network error for {path}: {exc}") from exc


def _broken(note: str, **extra: Any) -> dict[str, Any]:
    return {"verified": False, "state": "broken", "note": note, "flags": [], **extra}


def verify_skill(skill: dict[str, Any], fetch: Fetch, today: date) -> dict[str, Any]:
    repo, path = str(skill["repo"]), str(skill["path"])
    status, meta = fetch(f"/repos/{repo}")
    if status == 404:
        return _broken("repository not found")
    if status != 200:
        return _broken(f"unexpected HTTP {status} for the repository")
    if str(meta.get("full_name", repo)).lower() != repo.lower():
        return _broken(f"repository moved to {meta['full_name']}; update the entry")
    if meta.get("archived"):
        return _broken("repository is archived")
    quoted = urllib.parse.quote(path)
    status, content = fetch(f"/repos/{repo}/contents/{quoted}")
    if status == 404:
        return _broken(f"{path} not found")
    if status != 200 or not isinstance(content, dict) or "content" not in content:
        return _broken(f"could not read {path} (HTTP {status})")
    text = base64.b64decode(content["content"]).decode("utf-8", errors="replace")
    front = parse_frontmatter(text)
    if front is None:
        return _broken("SKILL.md has no valid frontmatter")
    problems, flags = check_frontmatter(front, path, repo)
    license_id = (meta.get("license") or {}).get("spdx_id")
    declared = front.get("license")
    license_value = license_id if license_id not in (None, "NOASSERTION") else declared
    if isinstance(license_value, str) and not re.fullmatch(r"[A-Za-z0-9.+-]+", license_value):
        license_value = "custom"
    if not license_value:
        flags.append("unknown-license")
    result: dict[str, Any] = {"license": license_value, "flags": sorted(set(flags))}
    status, commits = fetch(f"/repos/{repo}/commits?path={quoted}&per_page=1")
    last = None
    if status == 200 and isinstance(commits, list) and commits:
        last = str(commits[0]["commit"]["committer"]["date"])[:10]
        result["last_commit"] = last
    if problems:
        return {**result, "verified": False, "state": "broken", "note": "; ".join(problems)}
    if last and today - date.fromisoformat(last) > STALE_AFTER:
        return {**result, "verified": True, "state": "stale", "note": f"last commit {last}"}
    return {**result, "verified": True, "state": "ok"}


def verify_all(
    skills: list[dict[str, Any]], fetch: Fetch, today: date, only: list[str] | None = None
) -> dict[str, Any]:
    chosen = [s for s in skills if not only or s["repo"] in only]
    results = {key(s): verify_skill(s, fetch, today) for s in chosen}
    return {"checked": today.isoformat(), "skills": dict(sorted(results.items()))}


def report(status: dict[str, Any]) -> str:
    items = status["skills"]
    broken = {k: v for k, v in items.items() if v["state"] == "broken"}
    stale = {k: v for k, v in items.items() if v["state"] == "stale"}
    if not broken and not stale:
        return f"All {len(items)} entries verified (checked {status['checked']}).\n"
    lines = [f"Entries needing attention, checked {status['checked']}:", ""]
    lines += [f"- broken: {k} ({v['note']})" for k, v in broken.items()]
    lines += [f"- stale: {k} ({v['note']})" for k, v in stale.items()]
    return "\n".join(lines) + "\n"


def main(argv: list[str], root: Path = ROOT, fetch: Fetch = api_fetch) -> int:
    today = (
        date.fromisoformat(argv[argv.index("--now") + 1])
        if "--now" in argv
        else datetime.now(UTC).date()
    )
    only = [argv[i + 1] for i, a in enumerate(argv) if a == "--only"] or None
    try:
        status = verify_all(load_skills(root), fetch, today, only)
    except RateLimitedError as exc:
        print(f"rate limited or offline ({exc}); no entry was marked broken", file=sys.stderr)
        return 3
    text = report(status)
    print(text, end="")
    if "--report" in argv:
        Path(argv[argv.index("--report") + 1]).write_text(text, encoding="utf-8")
    if "--no-write" not in argv and only is None:
        (root / "data" / "status.json").write_text(
            json.dumps(status, indent=2) + "\n", encoding="utf-8"
        )
    return 1 if any(v["state"] == "broken" for v in status["skills"].values()) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
