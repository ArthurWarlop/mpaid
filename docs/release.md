# Releases

A release is scored exactly once on the sealed splits (`test_sealed`, and `fresh` once it exists),
by a GitHub Actions workflow that waits for my approval (`docs/PLAN.md` §6). Nothing is tuned on
those scores: the released system is the one on `main`, with the fusion and passes the `val` gate
accepted.

## How a release runs

1. **Preparation pull request.** The package version in `pyproject.toml` becomes the release's
   (for example `0.1.0`), `uv.lock` is refreshed, and the README's status note, "Getting started"
   and "Roadmap" describe the release. It merges like any other pull request.
2. **My go-ahead.** Creating a release needs my approval (`CLAUDE.md` rule 11).
3. **The tag.** An annotated tag on that commit of `main`, pushed to GitHub:

   ```bash
   git tag -a v0.1.0 -m "MPAID v0.1.0"
   git push origin v0.1.0
   ```

4. **Approval.** The tag starts `.github/workflows/release.yml`, whose job waits in the protected
   environment `release`: only `v*` tags may deploy to it, and I am its required reviewer. I
   approve it on the run's page in the Actions tab.
5. **Scoring.** The job runs on the reference Mac (the self-hosted runner `mpaid-mac`, the only
   machine with the data). It is the only place that sets `MPAID_RELEASE_WORKFLOW=1`, without
   which `test_sealed` refuses to load (`mpaid.eval.slices`). `scripts/release.py score`:
   - refuses a tag that is not `v` + the package version, or one that `results/releases/` already
     holds;
   - scores the default fusion and the passes it reads on every sealed split that exists, on
     every track built for it, through the score cache, with each detector's variant,
     abstention score and contamination exclusions taken from its committed `val` reports;
   - writes the usual reports, `summary.json`, `notes.md` and `mpaid-<tag>-bundle.tar.gz`: the
     fusion's parameters, every weight file it needs with its URL and SHA-256, the benchmark
     definition and the summary. The bundle holds no weights: they are fetched from their
     authors, as `mpaid fetch` does.
6. **Draft release.** The job uploads everything as the artifact `release-<tag>` (kept 90 days)
   and creates a draft GitHub release with the notes and the bundle. I publish it.
7. **Results on `main`.** No job writes to `main`. The artifact's reports, `summary.json` and
   `notes.md` go into `results/releases/<tag>/` through an ordinary pull request:

   ```bash
   gh run download <run id> --name release-v0.1.0 --dir results/releases/v0.1.0
   ```

## Rehearsal

`scripts/release.py score --rehearse --out DIR` runs the same steps on `val` instead of the sealed
splits, with the tag `rehearsal` and without the tag check, so the workflow's script can be tested
without reading a sealed image. Its reports must equal the committed `val` reports (runtime
aside). The workflow never passes `--rehearse`.

## Not in it yet

- The pixel tracks of `test_sealed`: until they are built, a release is scored on the original
  files only, and its notes say so.
- `fresh`, which does not exist yet: the notes say it was not scored.
- The official-benchmark comparisons (`docs/PLAN.md` §5): a harness pull request of their own.
