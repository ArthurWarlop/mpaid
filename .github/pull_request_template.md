## What and why

<!-- One roadmap step or one checklist item. Link it: "Closes #123". -->

## Kind of change (exactly one)

- [ ] **Detection**: a pass or fusion change. Runs the merge gate.
- [ ] **Harness**: evaluation code, metrics or split definitions. Its own PR; bumps the benchmark version; re-scores the baselines.
- [ ] **Data**: downloaders, manifests, datasheets (no split-definition change).
- [ ] **Infra, docs or tooling**: no change to detection behaviour.

## Checklist

- [ ] `make test` passes locally.
- [ ] `STATUS.md` is updated.
- [ ] `EXPERIMENTS.md` has an entry if an experiment ran, negative or inconclusive results included.
- [ ] New models, datasets, papers or vendored code are in `registry/`, with license, SHA-256 and contamination notes.
- [ ] Nothing was tuned on, or read from, `test_sealed`.
- [ ] No watermark-removal, watermark-forging or detector-evasion code.
- [ ] No datasets, weights, secrets or personal data are committed.
- [ ] The `standard` profile is at most 25% slower, or the justification is below.

## Results (detection PRs)

<!-- CI posts the merge-gate table. Every number: benchmark version, split, track, n, 95% bootstrap CI. -->
