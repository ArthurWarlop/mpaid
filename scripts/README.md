# Scripts

Command-line scripts that are not part of the installed package: the dataset downloader
(`download.py`), `build_manifest.py`, `make_splits.py`, `build_tracks.py`, `leakage.py`,
`datasheets.py`, `split_stats.py`, `freeze.py`, `evaluate.py`, `run_eval.py`, `gate.py` and the
checklist generator. They arrive in Phases 1
and 2.

`gen_checklist.py` renders `docs/CHECKLIST.md` from the GitHub issues labelled `technique` (through
`gh`); `--check` exits 1 when the committed file is out of date. Run it after opening, relabelling
or closing a technique issue. CI takes it over in Phase 4.

`build_manifest.py` writes one Parquet manifest per downloaded dataset to `manifests/<id>.parquet`:
`list`, `build <id> | all [--workers 8]`, `summary` (rewrites `docs/datasets/manifests.md`). Each
adapter reads the dataset as published (files, zip or tar members, Parquet or Arrow rows), labels
every image from the dataset's own fields and hashes it (SHA-256 and a 64-bit perceptual hash);
nothing is extracted or re-encoded. The library behind it is `mpaid.data.manifest`.

`dedupe.py` finds duplicates across all manifests: `signatures <id> | all` stores a small pixel
signature per image in `$MPAID_DATA_ROOT/derived/signatures/`, and `run` links exact copies,
near duplicates (perceptual hash, confirmed on pixels) and RRDataset's declared versions into
clusters, writing `manifests/dedupe.parquet` and `docs/datasets/dedupe.md`. The library behind
it is `mpaid.data.dedupe`.

`make_splits.py run` assigns every manifest row to `train`, `calib`, `val`, `test_sealed`,
`reserve` or `excluded` by generator family and real source, keeping duplicate clusters and prompt
siblings together, and writes `manifests/splits.parquet` and `docs/datasets/splits.md`. It is a
harness file: changing its rules bumps the benchmark version (`CLAUDE.md` rule 2). The library
behind it is `mpaid.data.splits`.

`face_filter.py` (needs the `data` extra: `uv sync --extra data`) checks every image of the photo
sets that may show private individuals (HDR+, FiveK) with the YuNet face detector: `fetch-model`,
`run [--workers 8]` (writes `manifests/faces.parquet` and `docs/datasets/faces.md`), and `sheet`
for contact sheets to check it by eye, written outside the repository. `make_splits.py` excludes
every image with a face. The library behind it is `mpaid.data.faces`.

`build_tracks.py run [--workers 8]` makes the clean and robust copies of every `train`, `calib`
and `val` image (`docs/PLAN.md` §4.4-4.5) into `$MPAID_DATA_ROOT/derived/<track>/<split>/`, and
writes `manifests/tracks.parquet` (status, file SHA-256 and robust chain per image) and
`docs/datasets/tracks.md`. It never builds `test_sealed`. It is a harness file: changing the
pipeline bumps the benchmark version. The library behind it is `mpaid.data.tracks`.

`leakage.py run [--workers 8] [--pairs 1500]` runs the leakage test on the built tracks
(`docs/PLAN.md` §4.4): a file-level classifier per split and track, and the compression-history
check on pairs of the same picture with and without a JPEG past. It writes `results/leakage.json`
and `docs/datasets/leakage.md` (`doc` rewrites the page from the JSON). `make test` fails if the
committed result fails or is older than `manifests/tracks.parquet`. The library behind it is
`mpaid.data.leakage`.

`datasheets.py write | check` refreshes the generated parts of each datasheet in
`docs/datasets/<id>.md` (the header table from the registry, the numbers from the manifests, splits
and tracks); the prose is written by hand. `make test` fails when a datasheet is out of date.

`split_stats.py write | check` writes `docs/datasets/split-stats.md`: what `train`, `calib` and
`val` hold on each track, groups and effective sample sizes, the precision each `val` slice allows,
the degradation slices and the original files' sizes and formats. It never reads `test_sealed`.
`make test` fails when the page is out of date.

`freeze.py record | check` records in `manifests/benchmark.json` the SHA-256 of the files that
define the current benchmark version (`manifests/splits.parquet`, `manifests/tracks.parquet`,
`results/leakage.json`) and the images per split. A version's entry is never rewritten: `make
test` fails when those files change without a new `mpaid.benchmark.VERSION`.

`evaluate.py SCORES.parquet --detector NAME [--split val] [--track robust] [--exclude DATASET ...]`
evaluates one detector's scores (`image_id`, `score`) on one split and track and writes
`results/eval/<NAME>/<split>-<track>.json` and `.md`: the macro TPR at 1% FPR and every slice, each
with its n, groups and 95% bootstrap interval (`mpaid.eval.runner`). `test_sealed` is refused
outside the release workflow.

`run_eval.py [--pass ID ...] [--track robust clean metadata] [--variant TEXT] [--abstain-as SCORE]`
is `make eval`: it scores passes (by default `mpaid.passes.registry.DEFAULT`) on `val` through the
score cache in `$MPAID_DATA_ROOT/cache/scores.sqlite`, running only what is not cached, and writes
each pass's report like `evaluate.py`. An abstention is an error unless `--abstain-as` gives the
score that stands in for it; the report records how many there were and why.

`gate.py --baseline BASE.parquet --candidate CAND.parquet [--clean-baseline ... --clean-candidate
...] [--runtime BASE CAND] [--runtime-justified]` is `make gate`: the merge gate of `docs/PLAN.md`
§5 on `val`, robust track, with paired bootstrap intervals. It writes `results/gate/gate.json` and
`gate.md` (the table for the pull request) and exits 1 when the gate fails.

`download.py` fetches the datasets of `docs/datasets/download-plan.md` into
`$MPAID_DATA_ROOT/raw/<id>/`: `list`, `fetch <id> [--record]`, `select <id>`. Downloads resume, are
checked against the publisher's checksum where one exists, and `--record` pins each dataset's
`SHA256SUMS` in `registry/checksums/` and `registry/datasets.yaml`. Fixed file selections live in
`sources/`. Batch C recipes need my logins: a Hugging Face token (`hf auth login`), a Kaggle API
token (`~/.kaggle/access_token` or `$KAGGLE_API_TOKEN`) and, for RAISE-1k, the `RAISE_1k.csv` the
RAISE form gives, saved into `raw/raise-1k/`. It only fetches what the plan lists; anything over ~20 GB needs my go-ahead first
(`CLAUDE.md` rule 11). The library behind it is `mpaid.data.download`. The Wikimedia Commons phone
photos are selected by `mpaid.data.commons` (`select commons-phone-photos` asks the Commons API at
most once a second) and fetched from the list it wrote, checked against each file's SHA-1.

`ai_label_check.py <id>` runs the `c2pa` and `unsigned_metadata` passes on every image of a
downloaded dataset and lists those whose metadata declares AI in `sources/<id>-ai-labels.txt`, so
they stay out of every split.

`leaderboard.py write | check` builds everything that shows the `val` reports of `results/eval/`:
`results/leaderboard.json`, the leaderboard page (`docs/LEADERBOARD.md`), the README's generated
blocks (between `<!-- NAME:START -->` and `<!-- NAME:END -->`: pipeline figure, results, key numbers
and verdicts) and its figures (`docs/assets/`). Run `write` whenever a report changes; `make test`
fails when any of them is out of date. The libraries behind it are `mpaid.eval.leaderboard`,
`mpaid.eval.readme` and `mpaid.eval.figures`.
