#!/usr/bin/env python3
"""Write GitHub metadata for every listed repo to resources/data/projects.json.

Usage: update_project_data.py [--today YYYY-MM-DD]

Reads the table rows in README.md and EMERGING.md, fetches each linked
GitHub repo from the API (GITHUB_TOKEN is used if set), and writes stars,
forks, last push, creation date, language, license and archived state,
keyed by `owner/repo` as written in the list. index.html reads this file
to sort, filter and size projects. Repos that are not found or blocked are
left out. Any other API error stops the run and leaves the file unchanged.
"""

import argparse
import json
import os
import re
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

OUT = Path("resources/data/projects.json")
LIST_FILES = ("README.md", "EMERGING.md")
ENTRY_REPO = re.compile(
    r"^\|[^|]*\]\(https://github\.com/([^/\s)]+/[^/\s)#?]+)/?\)", re.M
)


def fetch_repo(repo):
    req = urllib.request.Request(f"https://api.github.com/repos/{repo}")
    req.add_header("Accept", "application/vnd.github+json")
    if os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", f"Bearer {os.environ['GITHUB_TOKEN']}")
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        if e.code in (404, 451):  # not found, or blocked for legal reasons
            return None
        raise


def summarize(data):
    license_id = (data["license"] or {}).get("spdx_id")
    return {
        "stars": data["stargazers_count"],
        "forks": data["forks_count"],
        "pushed": (data["pushed_at"] or "")[:10],
        "created": data["created_at"][:10],
        "language": data["language"] or "",
        "license": "" if license_id in (None, "NOASSERTION") else license_id,
        "archived": data["archived"],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--today", help="YYYY-MM-DD; defaults to today")
    today = parser.parse_args().today or date.today().isoformat()

    names = {m for f in LIST_FILES for m in ENTRY_REPO.findall(Path(f).read_text())}
    names = sorted(names, key=str.lower)
    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(fetch_repo, names))
    repos = {}
    for name, data in zip(names, results):
        if data is None:
            print(f"Skipped {name}: not found or blocked")
            continue
        repos[name] = summarize(data)

    # One repo per line, so a weekly diff shows one line per changed repo.
    rows = ",\n".join(f"{json.dumps(k)}:{json.dumps(v)}" for k, v in repos.items())
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(f'{{"updated":"{today}","repos":{{\n{rows}\n}}}}\n')
    print(f"Wrote {len(repos)} of {len(names)} repos to {OUT}.")


if __name__ == "__main__":
    main()
