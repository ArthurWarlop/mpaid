# Experiments

Newest first. Every experiment gets an entry, negative and inconclusive ones included (`CLAUDE.md`
rule 5). Every number carries a benchmark version, a split, a track, a sample count and a 95%
bootstrap confidence interval (rule 4). Machine-readable results go in `results/experiments/`.

## Template

### YYYY-MM-DD: short title

- **Hypothesis:** what should improve, on which slices, and why.
- **Technique / issue:** issue and PR links.
- **Config:** passes and versions, fusion version, profile, benchmark version, commit.
- **Results** (`val`):

  | Metric | Track | Slice | n | Before [95% CI] | After [95% CI] | Change [paired 95% CI] |
  |---|---|---|---|---|---|---|

- **Gate:** merged / rejected / inconclusive, and which gate condition decided it.
- **Lesson:** what we learned, especially when it failed.

---

_No experiments yet. The first entries arrive with the Phase 3 baselines._
