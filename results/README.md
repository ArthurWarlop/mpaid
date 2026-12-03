# Results

- `leaderboard.json`: the current `val` metrics of `main`, updated by CI on every merge (Phase 4).
  The README leaderboard is generated from it.
- `experiments/`: one JSON file per experiment, referenced from `EXPERIMENTS.md`.
- `releases/`: `test_sealed` and `fresh` scores, written exactly once per release by the release
  workflow.

Every number carries a benchmark version, a split, a track, a sample count and a 95% bootstrap
confidence interval.
