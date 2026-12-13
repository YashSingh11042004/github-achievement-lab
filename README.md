# github-achievement-lab

A small lab repo for practising a real GitHub workflow (branches, PRs, CI, reviews).
It contains **repopulse**, a dependency-free CLI that scores the health of a user's repos.

```bash
PYTHONPATH=src python -m repopulse.cli YashSingh11042004
PYTHONPATH=src pytest -q
```

Score = freshness (50) + license (25) + description (25).

## Scoring details

| Repo age since last push | Freshness points |
|---|---|
| <= 30 days | 50 |
| <= 180 days | 30 |
| <= 365 days | 15 |
| older | 0 |

Use `--min-score N` to hide repos scoring below `N`.
