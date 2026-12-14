# Results

- `leaderboard.json`: the current `val` metrics of `main`, written by
  `scripts/leaderboard.py write` in the pull request that changes a report. The leaderboard page
  (`docs/LEADERBOARD.md`) and the README's results are generated from the same reports.
- `experiments/`: one JSON file per experiment, referenced from `EXPERIMENTS.md`.
- `releases/`: `test_sealed` and `fresh` scores, written exactly once per release by the release
  workflow.

Every number carries a benchmark version, a split, a track, a sample count and a 95% bootstrap
confidence interval.
