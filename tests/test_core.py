from datetime import datetime, timedelta, timezone

from repopulse.core import Repo, days_since, health_score, parse_repo, render_report

NOW = datetime(2026, 1, 1, tzinfo=timezone.utc)


def make(days=1, lic=True, desc=True, name="r", stars=0):
    return Repo(name, stars, 0, NOW - timedelta(days=days), lic, desc)


def test_days_since_never_negative():
    assert days_since(NOW + timedelta(days=3), NOW) == 0


def test_perfect_score():
    assert health_score(make(), NOW) == 100


def test_stale_repo_loses_freshness():
    assert health_score(make(days=400), NOW) == 50


def test_missing_license_and_description():
    assert health_score(make(lic=False, desc=False), NOW) == 50


def test_parse_repo_handles_nulls():
    r = parse_repo({"name": "x", "pushed_at": "2026-01-01T00:00:00Z",
                    "license": None, "description": None})
    assert (r.has_license, r.has_description, r.stars) == (False, False, 0)


def test_report_sorted_best_first():
    out = render_report([make(days=400, name="old"), make(name="new")], NOW).splitlines()
    assert out[1].startswith("new") and out[2].startswith("old")


def test_report_min_score_filters():
    out = render_report([make(days=400, name="old"), make(name="new")], NOW, min_score=60)
    assert "new" in out and "old" not in out
