"""Command line entry point: ``python -m repopulse.cli <github-user>``."""
from __future__ import annotations

import argparse
import json
import urllib.request

from .core import parse_repo, render_report


def fetch_repos(user: str) -> list[dict]:
    url = f"https://api.github.com/users/{user}/repos?per_page=100"
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=15) as resp:  # noqa: S310 - fixed https host
        return json.load(resp)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="repopulse", description=__doc__)
    parser.add_argument("user", help="GitHub username")
    parser.add_argument("--min-score", type=int, default=0, help="hide repos scoring below this")
    args = parser.parse_args(argv)
    repos = [parse_repo(d) for d in fetch_repos(args.user)]
    print(render_report(repos, min_score=args.min_score))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
