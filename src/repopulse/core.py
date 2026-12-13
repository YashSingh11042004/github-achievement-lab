"""Pure-logic helpers for scoring repository health (no network access)."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass(frozen=True)
class Repo:
    name: str
    stars: int
    open_issues: int
    pushed_at: datetime
    has_license: bool
    has_description: bool


def days_since(moment: datetime, now: datetime | None = None) -> int:
    """Whole days elapsed between ``moment`` and ``now`` (default: current UTC)."""
    now = now or datetime.now(timezone.utc)
    return max((now - moment).days, 0)


def health_score(repo: Repo, now: datetime | None = None) -> int:
    """Score a repo 0-100: freshness (50), license (25), description (25)."""
    age = days_since(repo.pushed_at, now)
    if age <= 30:
        fresh = 50
    elif age <= 180:
        fresh = 30
    elif age <= 365:
        fresh = 15
    else:
        fresh = 0
    return fresh + (25 if repo.has_license else 0) + (25 if repo.has_description else 0)


def parse_repo(data: dict) -> Repo:
    """Build a Repo from a GitHub REST API repository payload."""
    return Repo(
        name=data["name"],
        stars=data.get("stargazers_count", 0),
        open_issues=data.get("open_issues_count", 0),
        pushed_at=datetime.fromisoformat(data["pushed_at"].replace("Z", "+00:00")),
        has_license=bool(data.get("license")),
        has_description=bool((data.get("description") or "").strip()),
    )


def render_report(repos: list[Repo], now: datetime | None = None, min_score: int = 0) -> str:
    """Render a plain-text table sorted by score, best first."""
    scored = ((health_score(r, now), r) for r in repos)
    rows = sorted((x for x in scored if x[0] >= min_score), key=lambda x: (-x[0], x[1].name))
    lines = [f"{'REPO':<32}{'SCORE':>6}{'STARS':>7}"]
    lines += [f"{r.name:<32}{s:>6}{r.stars:>7}" for s, r in rows]
    return "\n".join(lines)
