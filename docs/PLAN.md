# MPAID plan and roadmap

*MPAID: Multi-Pass AI Image Detector. Open, local-first, multi-pass AI-image detection, with honest
benchmarks.*

This file is the source of truth for scope, architecture, data protocol, metrics, CI/CD and the
roadmap. The permanent working rules (session protocol, evaluation integrity, licensing, machine
safety, conventions) are in [`CLAUDE.md`](../CLAUDE.md). The original project brief is archived
unedited at [`archive/PROJECT_PROMPT.md`](archive/PROJECT_PROMPT.md); where it differs from this plan,
the plan wins.

The plan changes through pull requests, like code. Changes of scope, money, licensing or data
storage are my decisions and go in the [decision log](#decision-log).

**Contents:** [1 Mission and scope](#1-mission-and-scope) ·
[2 Environment and compute](#2-environment-and-compute) · [3 Architecture](#3-architecture) ·
[4 Data protocol](#4-data-protocol) · [5 Metrics and the merge gate](#5-metrics-and-the-merge-gate) ·
[6 CI/CD](#6-cicd) · [7 Experiments and the technique checklist](#7-experiments-and-the-technique-checklist) ·
[8 Roadmap](#8-roadmap) · [9 Repository layout](#9-repository-layout) ·
[10 Seed lists](#10-seed-lists) · [11 Definition of "best"](#11-definition-of-best) ·
[Decision log](#decision-log)

---

## 1. Mission and scope

- **Mission.** Given an image, return **AI / real / inconclusive**, with a calibrated probability and
  a human-readable evidence report showing which passes fired, what they found and how confident they
  are.
- **Primary scope (v1).** Fully AI-generated images: text-to-image, image-to-image and AI-upscaled
  outputs presented as photos or art.
- **Secondary scope (later track, separate metrics).** AI-edited or inpainted real photos, and
  localizing *which region* was edited. These never mix into the v1 metrics.
- **Local-first.** Everything runs offline on one laptop (§2). Online checks (for example a
  SynthID API, if access is granted) are optional plugins, off by default, and clearly labelled.
- **Honesty over hype.** A detector that says "inconclusive" is better than one that is confidently
  wrong. Being wrong about a real photo is the most expensive kind of mistake.

## 2. Environment and compute

- **Reference machine** (verified 2026-12-03): MacBook Pro, Apple M5, 24 GB unified memory,
  macOS 26.5. PyTorch runs on the GPU through `mps`.
- All inference runs locally on this machine, including 7B-class vision backbones in bf16 (one at a
  time, ~13.4 GB).
- **No fine-tuning and no paid compute.** MPAID is built from ready-made, already-trained open-weight
  detectors plus our own fusion. Never fine-tune a backbone or detector, and never rent cloud GPUs.
- The only "training" allowed is cheap, local and fast (minutes on the Mac, at no cost): fitting the
  fusion/calibration model on `calib`, and, as an optional checklist item, a tiny linear or MLP head
  on frozen features *only if* no ready-made detector covers a gap (for example a new generator
  family). Prefer a downloaded detector whenever one exists.
- **This Mac first.** Every technique this Mac can run is tried, in order of expected value, before
  any that would need cloud compute (training, or more than 24 GB) (§7).
- Disk is finite. Never download more than ~20 GB in one go without asking. Datasets live outside the
  Git repo (§4.2).
- Python >= 3.11 (development pin: 3.12), managed with `uv`; dependencies pinned in `uv.lock`. Code
  runs on `cpu` and `mps` (and `cuda` when available) through one device helper,
  `mpaid.device.get_device()`.

## 3. Architecture

### 3.1 Passes (plugins)

Every technique is a **pass** with a common interface. Each pass returns a score **or abstains**,
plus the evidence it found. The contract lives in `src/mpaid/passes/base.py`:

- `PassMeta`, declared once per pass: `id`, `version`, `family`, `license`, `needs_network`,
  `min_memory_gb`, and `inputs` (decoded pixels and/or the original file bytes).
- `PassResult`, one per image: `pass_id`, `version` (bump it when weights, logic or preprocessing
  change; it is part of the score-cache key), `family`, `score` (P(AI) in [0, 1], or `None` to
  abstain), `abstain_reason`, `evidence` (JSON-serializable, human-readable findings: manifest
  issuer, carrier SNR, heatmap path, ...) and `runtime_ms`.
- `Pass` protocol: a `meta` attribute and `run(image: LoadedImage) -> PassResult`. `LoadedImage`
  (`src/mpaid/image.py`) carries the original file bytes, their SHA-256 and the decoded RGB pixels.
  It never rotates, resizes or re-encodes; each pass does its own preprocessing.

Pass families, in pipeline order (code identifiers in brackets):

1. **Provenance** [`provenance`]. C2PA manifests (`c2pa-python` / `c2patool`), EXIF/XMP generator
   tags, IPTC "digital source type" / "Made with AI", known vendor signatures. A *positive* is
   near-proof; a *negative* proves nothing.
2. **Open watermarks** [`watermark`]. Stable Diffusion `invisible-watermark` (DWT-DCT), Adobe
   TrustMark, Meta Watermark Anything / Stable Signature where public decoders exist,
   `reverse-SynthID` spectral detection (experimental; Gemini only; resolution-profiled).
3. **Classic forensics** [`forensic`]. JPEG quantization and double-compression, noise residual
   statistics, PRNU-style consistency, error level analysis. Mainly weak features for fusion and
   explanations, not standalone verdicts.
4. **Learned pixel detectors** [`artifact`, `frequency`, `vfm`]. Downloaded, already-trained
   open-weight detectors, preferably ones built on different backbones and families for diversity:
   for example DINOv3-based (SimLBR, RA-Det, FiSeR), CLIP-based (UnivFD, C2P-CLIP, DRCT),
   artifact/frequency-based (NPR, SPAI, AIDE) and multi-generator ensembles (Community Forensics).
   Use multiple scales and crops where it helps. Our own small heads on frozen features are an
   optional last resort (§2).
5. **Optional / heavy** [`reconstruction`, `zero_shot`, `mllm`]. Reconstruction-based detectors,
   zero-shot methods, multimodal-LLM reasoning. Off by default, enabled by the `deep` profile.

### 3.2 Fusion

- A learned stacker (start with logistic regression; try gradient boosting only if it wins on
  validation) fitted on the **calibration** split, followed by explicit calibration
  (temperature/isotonic).
- **Missing values are first-class.** The stacker is trained with realistic abstention patterns, and
  every fusion model is tested with all-missing and single-survivor inputs. All-missing inputs must
  yield "inconclusive", never a confident verdict.
- **Quorum rule.** Saying "AI" from pixel evidence alone requires agreement from at least two passes
  with **different architectures and different preprocessing**. Correlated passes (same backbone,
  same preprocessing) count as one vote.
- **Short-circuits.** A verified provenance or watermark positive can decide "AI" on its own, and the
  evidence report says so. Provenance or watermark negatives never decide "real".
- **Tri-state output.** Thresholds for AI / inconclusive / real are set on calibration data to hit a
  target false-positive rate on real images (default <= 1%).

### 3.3 Profiles

Decided on 2026-12-18: profiles are chosen by **download size**, so that people can trade disk
space for accuracy. A profile is a fusion: the default fusion, or a rung of the size ladder
(`mpaid.fusion.ladder`), each rung adding to the one below the pixel pass that buys the most
accuracy per extra GB on `calib` (`scripts/choose_ladder.py`; rules in `EXPERIMENTS.md`). Every
profile also reads the provenance, watermark and metadata passes. `mpaid profiles` lists them
with their download, what is still to download and their `val` accuracy
(`src/mpaid/fusion/params/profiles.json`, generated from the reports by
`scripts/leaderboard.py write`); `mpaid fetch --profile NAME` and `mpaid scan --profile NAME` use
one. The default profile changes only through the fusion gate (§5). Choosing a profile from the
available memory (the earlier `fast` / `standard` / `deep` idea) is not done.

### 3.4 Interfaces

- CLI: `mpaid scan path/or/folder --profile standard --report out.html --json out.json` (Phase 5).
  Available today: `mpaid info [--check] [--json]`, `mpaid fetch [PASS ...]` and
  `mpaid scan PATH ... [--recursive] [--json FILE] [--report FILE] [--profile NAME]
  [--device D]`. The HTML report (`mpaid.report.html`) is one self-contained file: thumbnails as
  data URIs, no script, and a Content Security Policy that blocks any outside request, since it
  shows strings read from untrusted files.
- Python API: `detect(image, profile=...) -> Verdict`. Available today: `mpaid.detect.detect(image)`
  and `mpaid.detect.Detector`, without profiles.
- Later: a small local web UI. No telemetry, ever.

## 4. Data protocol

### 4.1 Registry (in Git)

`registry/datasets.yaml`, `registry/models.yaml`, `registry/papers.yaml`, `registry/repos.yaml`.
Every entry records: name, URL, version/commit, license, gating, size, SHA-256 (files or manifest),
generators covered, real-image sources, known training contamination ("which public detectors were
trained on this"), and notes. The exact fields per file are documented at the top of each file and
validated by `make test` (`src/mpaid/registry.py`). Each dataset also gets a short datasheet in
`docs/datasets/<name>.md` (template: `docs/datasets/_template.md`).

### 4.2 Storage (not in Git)

Image data lives in a data root outside the repo: `$MPAID_DATA_ROOT`, default `~/mpaid-data`,
resolved by `mpaid.paths.data_root()`. There is no remote mirror for now (decision log); a private
Hugging Face dataset or S3/R2 bucket can be added later, for datasets whose terms allow it, without
changing the layout. The repo stores only **manifests** (Parquet: image id, relative path, SHA-256,
perceptual hash, label, generator, source) and download scripts. Manifests live
in `manifests/<dataset>.parquet`, one per dataset; the columns are `mpaid.data.manifest.COLUMNS`.
Deduplication, splits and tracks are separate files keyed by the same location columns:
`manifests/dedupe.parquet`, `manifests/splits.parquet` and `manifests/tracks.parquet`.
Downloads must be resumable and checksum-verified.

Proposed layout of the data root (Phase 2 finalizes it):

```
~/mpaid-data/
├── raw/<dataset>/      # downloads as published, verified against the registry SHA-256
├── derived/<track>/    # clean and robust copies: <track>/<split>/<dataset>.parquet
├── models/             # downloaded checkpoints
└── cache/              # score cache (§6)
```

### 4.3 Splits

- **train**: kept small. Used only if an optional local head is ever needed; otherwise unused.
- **calib**: for fusion and calibration fitting (disjoint from train).
- **val**: the merge gate.
- **test_sealed**: release-only. Its manifest is in the repo, but evaluation code refuses to score it
  outside the release workflow (it checks an environment flag that only the release job sets).
- **fresh**: a rolling in-the-wild set of newly released generators and recent real photos, added
  quarterly and versioned. Sealed like `test_sealed`: only the release workflow scores it. Its
  datasets (`mpaid.data.splits.FRESH_DATASETS`) go to `fresh` alone, and an image that duplicates
  one of another dataset is left out, so adding a set moves no other image. The first set
  (benchmark 2.2.0) is the public part of WasItAIGenerated's October 2026 benchmark: 261 images
  from 19 generators of late 2026 and 309 Commons photos (`docs/datasets/frontier-2026-10.md`).
- **reserve**: deduplicated images a benchmark version does not use (over a stratum's quota).

The rules below are implemented in `mpaid.data.splits` (`scripts/make_splits.py`); the families
held out, the quotas and the resulting sizes are in `docs/datasets/splits.md`.

Split rules:

- **Hard cases reach `calib` too** (since benchmark 2.0.0). Stackers v3 to v5 all gained on `val` and
  failed the gate on real images of kinds that `calib` did not hold. So some art, phone photos and
  transferred or re-digitized images go to `calib`, and `val` keeps a source of each kind that no fit
  sees (`docs/datasets/splits.md`).
- Split **by generator and by source**, not at random. Hold out entire generators (and some
  real-image sources) from train/calib so that val and test measure generalization to **unseen
  generators**. Report "seen" and "unseen" generator groups separately.
- **Deduplicate across all splits** with perceptual hashes (and exact SHA-256). Remove
  near-duplicates and same-prompt siblings that cross splits.
- **One image per group and generator.** A split takes at most one image of a group (duplicate
  cluster or prompt siblings) per generator or real source; the rest of the group goes to
  `reserve`. Several seeds of one prompt are nearly one measurement, and the bootstrap resamples
  whole groups: without the cap, a few datasets put a family's `val` images on a dozen prompts
  (`docs/datasets/split-stats.md`).
- **Contamination ledger.** For each downloaded detector, mark which datasets it trained on
  (`trained_on` in `registry/models.yaml`). Exclude those images from that detector's reported
  numbers (or report them flagged).
- Balanced real/AI within each slice where possible. Target sizes: 20-40k images each
  for val and test_sealed, about 45,700 each since benchmark 2.0.0, stratified by generator, content
  type and degradation. Training data can be larger.

### 4.4 Removing shortcuts

- Real photos tend to be camera JPEGs and fakes tend to be PNGs. **Normalize format.** Every image in
  the splits exists in a "clean-normalized" version in which both classes went through the same
  re-encoding pipeline, so file format, JPEG tables, EXIF presence and size cannot give away the
  label. In the source data the gap is large: in `train`/`calib`/`val`, seen real photos are almost
  all JPEG with a median short side of 375 px, and seen fakes are 60% PNG with a median short side
  of 1,024 px. The pipeline (`mpaid.data.tracks`, decided 2026-12-07): apply the EXIF orientation,
  put transparency on white, convert to sRGB from the embedded profile, compress once as JPEG
  quality 75 so that both classes have a JPEG past, center-crop the largest square and downscale it
  to 256 x 256 (images with a short side below 288 px are left out, so every image is downscaled by
  at least 8/9 and no earlier JPEG grid stays aligned), drop all metadata and save once as JPEG
  quality 90. The quality-75 step was added after the leakage test: without it, a real photo's own
  low-quality JPEG past stayed faintly visible after the downscale. Sizes and what was left out:
  `docs/datasets/tracks.md`.
- **Leakage test** (`mpaid.data.leakage`, `scripts/leakage.py`, `docs/datasets/leakage.md`). A
  trivial classifier (L2 logistic regression, out-of-fold) on file-level features only (format,
  size, JPEG quantization tables and quality, subsampling, metadata presence) tries to tell real
  from fake on each split and pixels-only track; a second check asks whether a classifier on
  compression-history features can tell which of two copies of the same picture had a JPEG past.
  If either beats chance by more than a few points (out-of-fold ROC-AUC above 0.55), the track is
  leaking and must be fixed. The committed result (`results/leakage.json`) is checked by `make
  test`, which fails when the tracks change without a rerun.

### 4.5 Tracks (every metric is reported per track)

- **pixels-only/robust**: the clean pipeline's 256 x 256 image, then degradations like NTIRE 2026:
  cropping, resizing, color shifts, blur or sharpening, noise, screenshot-like rescaling with a
  border, and one to three JPEG compressions at qualities 50 to 95 (social-media-style chains).
  Each image's chain is drawn from a seed made from its image id and recorded in
  `manifests/tracks.parquet`, so results can be sliced by degradation. **This is the primary
  track:** the merge gate (§5) and "best" (§11) use it.
- **pixels-only/clean**: the normalized 256 x 256 JPEG of §4.4, with no further degradation. The
  headline reference table of every report.
- **with-metadata**: original files, so the provenance passes get credit. Reported separately so they
  don't inflate the pixel numbers.

Both pixels-only tracks are built for `train`, `calib` and `val` by `scripts/build_tracks.py`;
`test_sealed` is built only by the release workflow (`scripts/build_tracks.py sealed`, which
refuses to run without the release flag), with the same code and parameters. Its record stays in
the data root, so the manifests that define a benchmark version do not change; a rehearsal on a
sample of `val` checks that this build gives the committed files byte for byte. The with-metadata track uses the files as
published.

### 4.6 Hard negatives (real images that are easy to mistake for AI)

Include heavily processed smartphone photos (computational photography, portrait mode, night mode),
edited/retouched photos, HDR, digital art and illustrations made by people, renders/CGI (label
decided in the datasheet), screenshots and scanned documents. Report the false-positive rate on
each. Photo sets that may show private individuals (HDR+, FiveK) go through the face filter
(`mpaid.data.faces`, `docs/datasets/faces.md`): an image with a detected face is excluded
(`CLAUDE.md` rule 9).

## 5. Metrics and the merge gate

Report on every run, per track and per slice (generator, seen/unseen, content type, degradation,
real-image source):

- ROC-AUC, **TPR at 1% FPR** (primary operating metric), TPR at 0.1% FPR, balanced accuracy at the
  chosen operating point.
- **False-positive rate on real images** per real-image source.
- Calibration: ECE and Brier score.
- Tri-state: coverage (share not "inconclusive") and accuracy on decided cases.
- Runtime and peak memory per profile.

Every reported number carries a benchmark version, a split, a track, a sample count and a 95%
bootstrap confidence interval.

Definitions (`mpaid.eval.metrics`, `mpaid.eval.bootstrap`; part of benchmark 1.0.0):

- A score is P(AI); label 1 is fake. The operating threshold for a false-positive budget is the
  smallest real score with at most that share of real images strictly above it, and an image is
  called fake when its score is strictly above the threshold: ties count as real, so a saturated
  detector cannot exceed the budget by tying. TPR at x% FPR is the share of fakes above it.
- ROC-AUC counts ties as half; ECE uses 15 equal-width bins; tri-state accuracy is measured on
  decided images only, next to coverage.
- **Confidence intervals** are percentile intervals of 1,000 bootstrap resamples from a fixed
  seed. A resample draws whole groups (duplicate clusters and prompt siblings), real and fake
  groups separately, and recomputes everything, operating thresholds included. **Paired**
  comparisons apply the same resamples to both detectors.
- **One operating threshold per report** (`mpaid.eval.runner`): 1% FPR on the real images of the
  main pool (seen and unseen sources). Every slice is read at it: TPR on fake slices, FPR on real
  ones (hard negatives and reference sets included). The macro-average takes the families with at
  least 100 images in the track; smaller ones are reported as slices only. Reference sets (NTIRE,
  RRDataset, AIGI-26) also get their own ROC-AUC. Every image of the split and track needs a score; a
  missing one is an error, never a silent drop. Datasets a detector trained on are left out of
  its report as a whole (contamination ledger, §4.3).

**Primary metric:** macro-average over generators of TPR@1%FPR on `val`, track `pixels-only/robust`.
**Secondary metric:** the same on `pixels-only/clean`.

**Merge gate (enforced by CI).** A PR that changes detection behaviour may merge only if all of
these hold:

1. The **paired bootstrap 95% CI** of the change in the primary metric is entirely above 0.
2. No slice with >= 500 images loses more than 2.0 points of TPR@1%FPR (or its CI-adjusted
   equivalent).
3. Real-image FPR at the operating threshold stays <= the budget (default 1%) on every real-source
   slice with >= 500 images.
4. Calibration does not get noticeably worse (ECE increase <= 0.01).
5. Runtime of the `standard` profile does not regress by more than 25% without an explicit
   justification in the PR.

As implemented (`mpaid.eval.gate`, `scripts/gate.py`, `make gate`): each detector gets its own
threshold at 1% FPR on the main pool's real images, and every comparison is paired over the same
group resamples. Rule 2 fails a fake slice when it loses more than 2.0 points *and* the interval
of its change lies entirely below 0 (on 500 images, a 2-point change is within the noise of a
single measurement). Rule 3 fails a real slice (source, hard-negative category, reference set)
when its FPR rises significantly *and* ends above the budget: a slice may not cross 1%, and a
slice already above it, as hard negatives often are, may not get worse. Rule 4 compares point
estimates. Rule 5 is checked when both runtimes are given.

**Fusions** (decided on 2026-12-12, benchmark 1.2.0, before any fusion was refitted;
`mpaid.eval.gate.compare_fusion`, `scripts/gate.py --fusion`). A fusion treats small and large
inputs separately, and a version may improve only one of them: small inputs fill the 256 px tracks,
large ones the original files. So a fusion is gated against the system on `main` (its own previous
version, or, for a new fusion, the default pass with the best primary metric) on all three
tracks:

- **gain**: the paired 95% CI of the change in macro TPR at 1% FPR lies entirely above 0 on the
  robust track or on the original files, at least one of them (since benchmark 1.4.0, decided on
  2026-12-14, open question 13). Until 1.3.0 only the original files counted, because no fusion
  could gain on the 256 px tracks, where CuRe was the only pass well above chance;
- all three tracks: rule 1 becomes **non-inferiority**: the paired 95% CI of the change lies above
  -0.5 points;
- robust and clean: rules 2-4 hold on both; rule 5 on the robust track;
- metadata (the original files): rules 2 and 3 hold there too, since benchmark 1.3.0 (decided on
  2026-12-13, open question 10): stacker v3 raised the macro TPR of the original files by 8.4 points
  while calling 18.6% of the real screenshots AI (version 2: none) and losing 12 points on Recraft,
  and nothing in the rule saw it. Rule 4 is reported there, not gated. Version 2, merged under
  1.2.0, would have failed rule 3 there against CuRe; it stays the baseline of the next fusion.

**Recorded exceptions** (decided on 2026-12-18, open question 16). A version change that fails the
gate may still merge when I decide so, for a reason the gate cannot see (for example, a new
version that can be shared where the old one cannot). The decision goes in
`results/gate-exceptions.json`, in the pull request it applies to: the pass, its base and new
versions, the checks it may fail (`"1"` for rule 1, `"robust:3"` for a fusion's rule 3 on the
robust track, `"gain"`), the date and the reason. CI still runs the gate and posts its table; it
passes only when every failed check is one the entry names (`mpaid.eval.ci.GateException`). The
entry is also recorded under the experiment in `EXPERIMENTS.md`.

In every gate, the datasets that either side's reports leave out (contamination, §4.3) are left
out of the comparison (`--exclude`).

The gate's inputs come from `make eval` (`scripts/run_eval.py --scores`): per pass and track, the
scores its report used, abstentions replaced by `--abstain-as`, as
`$MPAID_DATA_ROOT/scores/<split>/<pass>@<version>[+<variant>]/<track>.parquet` (`image_id`,
`score` for every image of the split and track; the pass, version, variant, abstention score,
benchmark version and median runtime in the file's metadata). The baseline side of a pass whose
version the pull request bumped is `--pass <id>@<old version>`: read from the score cache only,
never run, and an error if any image has no cached result (then score it from a checkout of
`main`). For example, DDA version 2 against version 1:

    uv run python scripts/run_eval.py --pass dda dda@1 --variant mps-fp32 --abstain-as 0.5 --scores
    uv run python scripts/gate.py --baseline $S/dda@1+mps-fp32/robust.parquet \
        --candidate $S/dda@2+mps-fp32/robust.parquet --clean-baseline ... --clean-candidate ...

with `S=$MPAID_DATA_ROOT/scores/val` (run on the pull request's branch, where `dda` is version 2).

The gate script prints a table that is posted as a PR comment. "Better on validation" always means
"passes this gate", not "a higher number once".

**Official-benchmark comparisons (releases only).** MPAID's own numbers cannot be set next to
published tables: its splits, tracks and metric differ from every paper's. So at each release,
from v0.1.0 on, the release workflow also scores the released system on public benchmarks'
official test sets, each under that benchmark's own protocol and metric: for example AIGI-26
accuracy as its paper defines it, Chameleon, the NTIRE 2026 challenge metric, and others the
survey supports.

- These reports never run per PR or on `val`, and never drive anything: no threshold, fusion
  weight or model choice is tuned on them. They are treated like `test_sealed`. TPR at 1% FPR on
  the robust track stays the merge gate and the definition of "best" (§11).
- Each benchmark's table puts MPAID next to the best published numbers, with the source paper,
  and every number with its 95% interval where the benchmark's size allows one.
- Contaminated comparisons are flagged: papers that trained on the benchmark, and MPAID passes
  whose `trained_on` overlaps it. So is the fusion, if it was fitted on that benchmark's data
  (NTIRE 2026 may feed `calib`, decision of 2026-12-09).
- Graphs are generated by a script and committed with the release, and kept in sync the way
  `make test` checks the leaderboard. They go in a README section "Official benchmarks", with
  the table and charts, in `results/releases/` and in the release notes. Charts:
  - MPAID against published detectors, per benchmark;
  - MPAID across releases;
  - optionally, results per generator.
- The implementation is harness work, in its own PR (`CLAUDE.md` rule 2). It needs the fusion and
  AIGI-26 (batch C) first.

## 6. CI/CD

- **Score cache.** Every pass writes its outputs to a cache keyed by
  `(pass_id, pass_version, image_sha256, preprocessing_hash)` (Parquet or SQLite in
  `$MPAID_DATA_ROOT/cache`). A fusion-only change is re-evaluated in seconds; only new or changed
  passes need inference. *Since Phase 3 (`mpaid.cache`): one SQLite file, `scores.sqlite`; the
  image hash is that of the exact bytes the pass saw (the track's file, or the original on the
  with-metadata track); the preprocessing id covers the image loader's version
  (`mpaid.image.LOADER_VERSION`) and a variant such as device and precision. `make eval`
  (`scripts/run_eval.py`) scores the default passes on `val` through it, reading only the images
  not yet cached, each checked against its manifest SHA-256.*
- **On every PR (GitHub-hosted runner):** lint (ruff), type checks (pyright), unit tests, the
  file-level-leakage test, and a smoke evaluation on a tiny bundled subset (a few hundred images with
  permissive licenses) to catch crashes. *Since Phase 0, `.github/workflows/ci.yml` runs lint, type
  checks and unit tests on Python 3.11 and 3.12, aggregated into the required check `ci-ok`. The
  leakage test and the smoke evaluation arrive in Phases 2-3.*
- **On every PR that changes detection (self-hosted runner on the reference Mac, label
  `mac-mps`):** full `val` evaluation using the score cache, then the merge gate, then the PR comment
  with the results table. *Since Phase 4 (`ci.yml` jobs `changes` and `detection`,
  `scripts/ci_detection.py`, `mpaid.eval.ci`; runner setup in `docs/ci/mac-runner.md`): a PR
  changes detection when it touches `src/mpaid/passes/`, `src/mpaid/fusion/` or
  `src/mpaid/image.py`, or carries the label `detection`. For each default pass whose version
  differs from the base branch's, the Mac scores `val` (all three tracks) through the score cache,
  checks that the reports committed in the PR are the ones the cache gives (runtime aside), and
  gates it against the base branch's version, read from the cache; a new pass enters ungated, as
  a new baseline. The label `runtime-justified` passes rule 5. `ci-ok` requires the job only
  for such PRs, and only branches of this repository reach the Mac: a fork's detection PR fails.
  Since benchmark 1.1.0 the default fusions (`mpaid.fusion.registry`) are checked the same way:
  a fusion is scored from its components' cached results at the versions and variants it pins
  (`mpaid.eval.scoring.fuse`, `scripts/run_eval.py --pass <fusion id>`), its results are cached
  under its own id and version, and its report adds the tri-state verdicts. Since 1.2.0 a fusion
  gets the fusion rule (§5) on all three tracks; a new fusion is gated against the base
  branch's best default pass instead of entering as a baseline.*
- **On merge to `main`:** update `results/leaderboard.json` and regenerate the README section
  between `<!-- LEADERBOARD:START -->` and `<!-- LEADERBOARD:END -->` (val metrics, benchmark
  version, active pass list and fusion version). *Since 2026-12-14 the full leaderboard is its own
  page, `docs/LEADERBOARD.md`, and the README carries generated blocks instead (the results of
  the fusion and the detectors next to it, the key numbers, the verdicts and two figures in
  `docs/assets/`; `mpaid.eval.readme`, `mpaid.eval.figures`). One command writes all of them,
  and `make test` checks them the same way.* *Decided in Phase 4: no job writes to `main`.
  The PR itself carries its `val` reports (`results/eval/<pass>/val-<track>.json`) and the
  leaderboard built from them (`scripts/leaderboard.py write`); `make test` fails when the
  leaderboard is out of date with the reports, and the Mac job fails when the reports are not
  the score cache's. So `main` is current the moment a PR merges, with no bypass actor and no
  bot PR.*
- **On a release tag (manual approval through a protected GitHub Environment):** score `test_sealed`
  and `fresh` exactly once for that release, publish the results in the release notes and
  `results/releases/`, and attach a model/config bundle. The same run scores the official
  benchmarks' test sets under their own protocols, with their comparison tables and graphs
  (§5, "Official-benchmark comparisons"). *Since 2026-12-20 (`.github/workflows/release.yml`,
  `scripts/release.py`, `docs/release.md`): a `v*` tag starts the job on the Mac, which waits for
  my approval in the protected environment `release` (only `v*` tags deploy to it), sets the
  release flag, scores the default fusion and its passes on every sealed split and track that
  exists, and drafts the GitHub release with the notes and a bundle of the fusion's parameters
  and weight pins. The results reach `main` through a pull request, from the job's artifact.
  Since benchmark 2.1.0 the job first builds `test_sealed`'s clean and robust tracks
  (`scripts/build_tracks.py sealed`), into the data root, outside the manifests; since 2.2.0 it
  does the same for `fresh`. The official benchmarks are not in it yet.*
- Benchmark versions use semantic versioning (`mpaid.benchmark`): **major** when any number could
  change (the images of a split, the pixels of a track, how a metric is computed), **minor** for a
  new metric or slice on the same images, **patch** for changes that alter no number. Old numbers
  are never compared across major versions without re-scoring. `manifests/benchmark.json` records
  the SHA-256 of the files that define each version (`scripts/freeze.py`); `make test` fails when
  they change without a new version.
- Branch protection on `main` (a repository ruleset since Phase 0): PRs only, CI must pass, no
  force-push, no deletion.
- CI installs the `ml` extra, with PyTorch's CPU-only wheels on Linux (from PyTorch's own index,
  pinned in `uv.lock`), so passes are type-checked and unit-tested with random weights; no weights
  are downloaded in CI.
- License check of the locked Python dependencies (rule 8 of `CLAUDE.md`; Phase 4,
  `mpaid.licenses`): every package of `uv.lock`, on every platform and in every extra and group,
  has an entry in `registry/dependencies.yaml` with the license its metadata declares, and a flag
  when that license is not wholly permissive. `make test` fails when the lock, the registry and the
  installed packages' metadata disagree; `scripts/dependency_licenses.py write` updates it.

## 7. Experiments and the technique checklist

- `EXPERIMENTS.md`: newest first. Each entry has a date, hypothesis, technique/issue link, exact
  config, results table with CIs, gate outcome (merged / rejected / inconclusive) and the lesson
  learned.
- Use MLflow (local file store) or plain JSON in `results/experiments/`. Keep it simple.
- **The technique checklist is a set of GitHub Issues on a GitHub Project board**, one issue per
  technique, created from the *Technique* issue form (`.github/ISSUE_TEMPLATE/technique.yml`) with
  these fields: paper, code URL, weights URL, license, family, compute needs, expected gain and why,
  risks, result link and rank. **Status** (`backlog / in-progress / merged / rejected`) is the
  issue's `status:*` label, so it can change without editing the issue body; new issues start as
  `status:backlog`. **Rank** is the issue's place in the order below, set when it joins the
  checklist. `docs/CHECKLIST.md` is generated from the issues by a script and committed by CI, so
  the README can link to a readable list.
- **Order.** Each technique gets three scores from 1 to 5 (defined in `docs/survey/top15.md`): G,
  the likely gain on unseen generators and degraded images; D, the difference from what we already
  have; E, the effort to run it as a pass on the reference Mac, where 5 means it needs training or
  more than 24 GB. **Every technique this Mac can run (E <= 4) comes first**, ordered by expected
  value G x D / E, then by the higher G, then by the more permissive license, then by a family not
  yet in the list. Techniques with E = 5 come after them, since they would need cloud compute.
- **Results.** Every technique tried is tracked through its issue, `EXPERIMENTS.md` and
  `docs/CHECKLIST.md`, whatever the outcome (`CLAUDE.md`, "Tracking techniques").
- **Licenses never rule a technique out** (`CLAUDE.md` rule 8). They decide whether its code and
  weights are copied into the repository or fetched from upstream at install time, and what the
  reports flag.
- When a checklist item is merged or rejected, the next candidate in `docs/survey/top15.md` gets an
  issue.

## 8. Roadmap

Do the phases in order. Each phase ends with a short summary in `STATUS.md` and a check-in with me.

| Phase | Name | Status |
|---|---|---|
| 0 | Bootstrap the repo | done (2026-12-03) |
| 1 | Literature and repository survey -> the checklist | done (2026-12-04) |
| 2 | Datasets | not started |
| 3 | Evaluation harness, score cache and baselines | not started |
| 4 | CI/CD | not started |
| 5 | First detection passes | not started |
| 6 | Iteration loop | not started |
| 7 | Maintenance (quarterly) | not started |

### Phase 0: Bootstrap the repo

- Turn the brief into `CLAUDE.md` (rules and conventions, under ~200 lines) and `docs/PLAN.md`
  (everything else). Move the brief to `docs/archive/`.
- Repo skeleton (§9), `pyproject.toml` with `uv`, ruff, pyright, pytest, pre-commit, `Makefile`
  (`make test`, `make eval`, `make gate`), Apache-2.0 license, `README.md`, `STATUS.md`,
  `EXPERIMENTS.md`, issue templates, PR template.
- Ask me for: the GitHub owner/organization and repo visibility, whether `gh` is
  authenticated, the data root location, and whether a HF/S3 mirror is wanted. *(Answered
  2026-12-03; see the decision log.)*
- **Exit:** `make test` passes on the Mac; the repo is pushed; branch protection is on.

### Phase 1: Literature and repository survey -> the checklist

- Organize by family (§3.1). For each candidate record: core idea, reported results *and on which
  benchmark*, generalization evidence on unseen generators and degraded images, code and weights
  availability, license, and compute needs. Verify every link and license yourself; do not trust the
  seed lists (§10) blindly, because the field moves fast and some details may be outdated.
- Include ensemble and evaluation lessons (negative results matter as much as SOTA claims).
- **Deliverables:** `registry/papers.yaml`, `registry/repos.yaml`, `docs/survey/` (one page per family
  plus a summary of the top 15 candidates), and one GitHub Issue per technique worth trying.
- *Prerequisite:* the GitHub Project board needs the `project` scope on the `gh` token
  (`gh auth refresh -s project`, which I run myself because it is interactive).
- **Exit:** I have reviewed the top-15 list. *(Done on 2026-12-04; the decisions are in the decision
  log.)*

### Phase 2: Datasets

- Inventory candidate datasets (§10), record them in `registry/datasets.yaml` with licenses and
  contamination notes, and present a download plan with sizes **before** downloading.
- Write resumable, checksum-verified downloaders; build manifests; deduplicate; assign splits by the
  rules in §4.3; create the normalized and robust tracks; add hard negatives; write datasheets.
- Make sure val/test contain recent generators (including Gemini/Nano Banana, GPT-Image, Midjourney,
  Flux, Seedream, Qwen-Image, Hunyuan and similar) and the resolutions `reverse-SynthID` has profiles
  for, so that pass can be measured honestly.
- Note: smartphone hard negatives are often HEIC, which Pillow cannot decode without a plugin; record
  the plugin's license in the registry before adding it. `LoadedImage` currently refuses
  high-bit-depth modes rather than guessing a conversion; decide their handling here.
- **Exit:** the leakage test passes; split statistics are documented; benchmark v1.0.0 is frozen.
  *(Done on 2026-12-08 without batch C, which waited on logins and access requests; adding it made
  benchmark 2.0.0.)*

### Phase 3: Evaluation harness, score cache and baselines

- Implement metrics, bootstrap CIs, slicing, the gate script and the score cache.
- Run downloaded baselines as-is, applying the contamination ledger: Community Forensics and DDA
  (AIDE stays a survey reference; decision log, 2026-12-08).
- **Exit:** a baseline leaderboard on val (all tracks) is in the README. This is the number to beat.

### Phase 4: CI/CD

- Set up the workflows in §6, the self-hosted Mac runner (with exact setup steps for me) and the
  leaderboard auto-update. The release workflow and its protected environment moved to the
  v0.1.0 release at the end of Phase 5 (decision log, 2026-12-09).
- **Exit:** a dummy PR shows the full loop working: evaluation, gate, PR comment, merge and README
  update.

### Phase 5: First detection passes

1. Provenance pass (C2PA, EXIF/XMP/IPTC, vendor signatures).
2. Open-watermark pass (SD invisible-watermark, TrustMark, WAM where decodable).
3. `reverse-SynthID` spectral detection pass (experimental flag; abstains on unprofiled
   resolutions). Only its detection files, fetched from upstream at a pinned commit, and its `.npz`
   codebooks, downloaded at install time; never its pickles. Its license is flagged non-commercial.
4. The best one or two downloaded pixel detectors as passes.
5. First fusion with abstention handling, the quorum rule and calibration.

- Each lands in its own PR through the gate.
- Before the release: the release workflow behind a protected GitHub Environment (§6), with the
  `test_sealed` tracks it builds and the first `fresh` set, and the official-benchmark reports
  with their graphs (§5). They come after the fusion and AIGI-26.
- **Exit:** v0.1.0 release, scored once on `test_sealed` and `fresh`.

### Phase 6: Iteration loop (ongoing)

For each checklist issue, in rank order (§7):

1. Write the hypothesis in `EXPERIMENTS.md`.
2. Implement it as a pass (or a fusion change), with unit tests, a license entry and a registry entry.
3. Fit fusion/calibration only on `calib` (and any optional local head only on `train`), then evaluate
   on `val` through the cache.
4. Open a PR. CI runs the gate. Merge only if it passes; otherwise close the PR, label the issue
   `status:rejected` with the reason, and keep the code on a branch.
5. Record the result on the issue and in `docs/CHECKLIST.md`, then open the issue for the next rank
   (`CLAUDE.md`, "Tracking techniques").
6. Every few merged improvements, cut a release.

Expected early wins to test, all using ready-made weights: the DINOv3-based detectors with released
weights (SimLBR, RA-Det, FiSeR), multi-scale crops, adding a detector from a family not yet in the
ensemble (frequency/residual-based, reconstruction-based, zero-shot), and better fusion (quorum
rules, calibration, per-family weighting). Only if a gap remains that no downloadable detector
covers, try a tiny local head on frozen features (§2).

### Phase 7: Maintenance (quarterly)

Add new generators to `fresh`; refresh the hard negatives; re-run the survey for new papers; consider
rotating to a new sealed test set (new benchmark major version) once the old one has been used for
several releases.

## 9. Repository layout

```
.
├── CLAUDE.md               # permanent rules: session protocol, non-negotiables, conventions
├── README.md               # front page: results, passes, quickstart; numbers generated from the reports
├── STATUS.md               # current phase, last session, next steps, open questions
├── EXPERIMENTS.md          # experiment log, newest first
├── LICENSE  NOTICE         # Apache-2.0
├── Makefile  pyproject.toml  uv.lock  .python-version  .pre-commit-config.yaml
├── docs/
│   ├── PLAN.md             # this file
│   ├── CHECKLIST.md        # generated from the technique issues (Phase 1+)
│   ├── survey/             # one page per family + top-15 summary (Phase 1)
│   ├── datasets/           # one datasheet per dataset (Phase 2)
│   └── archive/            # PROJECT_PROMPT.md, the original brief
├── registry/               # datasets.yaml models.yaml papers.yaml repos.yaml
├── manifests/              # one Parquet manifest per dataset (Phase 2)
├── src/mpaid/
│   ├── passes/             # one module per pass + base.py (the pass contract)
│   ├── fusion/             # stacker, calibration, quorum, tri-state
│   ├── data/               # manifests, loaders, normalization, degradations, dedupe
│   ├── eval/               # metrics, bootstrap, slicing, gate, leaderboard
│   ├── cache/              # score cache
│   ├── report/             # HTML/JSON evidence reports
│   ├── image.py            # LoadedImage: original bytes, SHA-256, decoded RGB
│   ├── device.py           # the one device helper (cuda > mps > cpu)
│   ├── paths.py            # data root and cache locations
│   ├── registry.py         # loads and validates registry/*.yaml
│   ├── benchmark.py        # the benchmark version
│   └── cli.py              # the `mpaid` command
├── third_party/            # vendored code at pinned commits, with LICENSE files
├── scripts/                # download.py, build_manifest.py, make_splits.py, build_tracks.py
├── tests/                  # unit tests, leakage test, fusion edge cases, smoke subset
├── results/                # leaderboard.json, experiments/, releases/
└── .github/                # workflows/, ISSUE_TEMPLATE/, pull_request_template.md
```

## 10. Seed lists

Starting points only: verify everything.

**Benchmarks and evaluation papers:** AIGIBench ("Is AI-Generated Image Detection a Solved Problem?",
NeurIPS 2025), the NTIRE 2026 Robust AI-Generated Image Detection in the Wild challenge report and
dataset, Deepfake-Eval-2024 (TrueMedia), the 2026 zero-shot benchmark of 16 open detectors (arXiv
2602.07814), AIGI-26 (arXiv 2611.30236), GenImage, Chameleon (from AIDE), WildFake, Community
Forensics, OpenFake, DF40.

**Ensembles and lessons:** HEDGE (NTIRE 2026, heterogeneous ensemble), FeatDistill (CLIP/SigLIP
ensemble), QUORUM (negative results on ensemble fusion: abstention failures, correlated detectors,
JPEG-table confounds), the 2026 fuzzy decision tree with large models.

**Detectors and methods (check code and weights; prefer ones with released weights):** SimLBR (CVPR
2026, frozen DINOv3 ViT-L/16 + MLP head, weights on Hugging Face `MVRL/SimLBR`), RA-Det (ICML 2026,
DINOv3 + perturbation-robustness cues, `dongdongunique/RA-Det-Checkpoints`), FiSeR (DINOv3 ViT-L/16
backbone, `heyongxin233/FiSeR-DINOv3-ViT-L16`), DINO-Detect (blur-robust), Community Forensics, AIDE,
DRCT, B-Free (bias-free training), DDA (dual data alignment), SPAI (any-resolution spectral
learning), NPR, UnivFD, C2P-CLIP, CoSpy, SAFE, AEROBLADE, Effort (orthogonal subspace decomposition),
LTD, IAPL, PPM-CLIP, RAW-RGB-alignment zero-shot detection, MIRROR (DINOv3 manifold), nonescape v0,
PatchCraft, FreqNet, LGrad, FatFormer, D3.

**Backbones:** DINOv3 (ViT-S ... ViT-7B; custom DINOv3 License), SigLIP2, MetaCLIP2, EVA-CLIP,
C-RADIOv4, DINOv2 (Apache-2.0 fallback).

**Aggregators and toolkits:** DetectZoo (unified interface for many detectors), DeepFake-o-meter
v2.0, TrueMedia.org `ml-models` (archived), Sherloq (GPL-3.0 forensics, inspiration only unless the
licenses are compatible).

**Provenance and watermarks:** `c2pa-python` / `c2patool`, Adobe TrustMark (MIT),
`invisible-watermark` (SD/SDXL), Meta Watermark Anything, `remove-ai-watermarks` (use only its
`identify` logic as reference), `reverse-SynthID` (detection only), the SynthID-Image paper (arXiv
2510.09263) for background, and the Google Content Detection API (optional, needs access).

**Awesome lists to mine:** Awesome-AIGCDetection, nxZhai/Awesome-AI-generated-Image-Detection, and
the related-work sections of the papers above.

## 11. Definition of "best"

We call a version the best open local detector only when it leads, on a *current* benchmark version,
on the **unseen-generator, robust, pixels-only** track at TPR@1%FPR with non-overlapping confidence
intervals, while keeping real-photo false positives within budget on every real-image source.
Anything less is described accurately and modestly in the README.

---

## Decision log

Newest last. Decisions that change scope, money, licensing or data storage are mine.

| Date | Decision | By |
|---|---|---|
| 2026-12-03 | License: **Apache-2.0** | me |
| 2026-12-03 | GitHub repo: **`ArthurWarlop/mpaid`, public** | me |
| 2026-12-03 | Data root: **`~/mpaid-data`**, overridable with `MPAID_DATA_ROOT` (namespaced so it cannot collide with another tool's `DATA_ROOT`) | me (location), Phase 0 (variable name) |
| 2026-12-03 | No remote mirror of the data root for now | me |
| 2026-12-03 | No AI-assistant attribution in commits, PRs or the contributor list (`CLAUDE.md` rule 13) | me |
| 2026-12-03 | PyPI distribution name **`mpaid`** (free on PyPI when checked; not reserved) | Phase 0 |
| 2026-12-03 | Tooling: uv, ruff (lint + format), pyright (strict on `src/`), pytest, pre-commit with tool versions from `uv.lock`; CLI on `argparse`; PyTorch in the optional `ml` extra; dev Python 3.12, CI on 3.11 and 3.12 | Phase 0 |
| 2026-12-03 | Technique status lives in `status:*` issue labels rather than an issue-body field | Phase 0 |
| 2026-12-03 | Branch protection as a repository ruleset on `main`: PR required (0 approvals: one author), required check `ci-ok` (aggregates the CI matrix, branch must be up to date), no force-push, no deletion, no bypass actors | Phase 0 |
| 2026-12-04 | The technique checklist's Project board is public: [MPAID technique checklist](https://github.com/users/ArthurWarlop/projects/3) | me |
| 2026-12-04 | Licenses never rule a technique out: MPAID is non-commercial. Permissively licensed code and weights may be copied into the repo; everything else is fetched from upstream at install time and flagged (`CLAUDE.md` rule 8). No relicensing requests to authors | me |
| 2026-12-04 | Checklist order: E first (cheapest on the reference Mac), then G x D / E (§7); techniques that need training or more than 24 GB come last. *Superseded the same day, below* | me |
| 2026-12-04 | DINOv3 weights may be used: access was granted, and each user downloads them with their own Hugging Face access | me |
| 2026-12-04 | MLLM passes run 8-bit on MLX (`mlx-vlm`), an optional dependency; they abstain where MLX is unavailable | me |
| 2026-12-04 | C2PA camera signatures are reported as evidence but never lower P(AI) | me |
| 2026-12-04 | `reverse-SynthID` stays in Phase 5, as its detection files and `.npz` codebooks only | me |
| 2026-12-04 | A candidate below the checklist gets an issue only when a checklist item is merged or rejected | me |
| 2026-12-04 | Pull requests merge without a manual review once `ci-ok` passes (and the merge gate, for detection changes), as rebase merges (`CLAUDE.md` rule 11) | me |
| 2026-12-04 | Everything in the repository is written in my own voice, with no mention of a maintainer (`CLAUDE.md` rule 14) | me |
| 2026-12-04 | Checklist order: every technique this Mac can run (E <= 4) first, by expected value G x D / E; E = 5 after them (§7). Replaces the E-first order | me |
| 2026-12-04 | Every technique tried is tracked through its issue, `EXPERIMENTS.md` and `docs/CHECKLIST.md` (`CLAUDE.md`, "Tracking techniques") | me |
| 2026-12-04 | All repository work (git, `gh`, issues, the Project board) is done for me; I am asked only for API keys, tokens and logins, and for the items of `CLAUDE.md` rule 11 | me |
| 2026-12-06 | Benchmark versions before the Phase 2 freeze (1.0.0) are 0.x drafts; the first split definition is 0.1.0 (`mpaid.benchmark.VERSION`) | Phase 2 |
| 2026-12-06 | Splits: generator families are model lines; the 2025-26 commercial and video lines (Nano Banana, GPT-Image, Seedream, Recraft, ERNIE-Image, Veo, Sora, Wan and the arena models) are unseen, held out of `train`/`calib`; DOCCI is the unseen real source; hard negatives, NTIRE and RRDataset are `val`/`test_sealed` only (`docs/datasets/splits.md`) | Phase 2 |
| 2026-12-07 | Robust is the primary track: the merge gate and "best" use pixels-only/robust; pixels-only/clean is the headline reference table of every report (§4.5) | me |
| 2026-12-07 | Clean-track normalization: both classes are center-cropped to a square, downscaled to 256 x 256 (short side at least 288 px), converted to sRGB, stripped of metadata and saved once as JPEG quality 90; the with-metadata track keeps the original files at full size (§4.4) | me |
| 2026-12-07 | After the leakage test found a real photo's low-quality JPEG past still faintly visible in the clean track (AUC 0.56-0.58 against 0.55), every image of both classes is compressed once at JPEG quality 75 before the crop (§4.4) | me |
| 2026-12-08 | Splits take at most one image of a group (duplicate cluster or prompt siblings) per generator or real source; the rest goes to `reserve`. The split statistics showed EvalGEN's families at an effective n of 11 in `val` (20 seeds of each prompt); with the cap, 105. `val` shrinks from 39,574 to 33,276 images (§4.3, benchmark 0.6.0) | me |
| 2026-12-08 | Benchmark 1.0.0 frozen at the end of Phase 2, without batch C: from now on any change that could alter a number is a new major version (batch C will make 2.0.0), a new metric or slice on the same images a minor one; `manifests/benchmark.json` records each version's defining files (§6) | Phase 2 |
| 2026-12-08 | Metric definitions (§5): threshold at an FPR budget with ties counted as real, percentile intervals over 1,000 group resamples drawn per label, thresholds recomputed in each resample. They are part of benchmark 1.0.0, since no number had been reported under it; from the first reported number on, changing them is a new major version | Phase 3 |
| 2026-12-08 | Reports (§5): one threshold at 1% FPR on the main pool's real images, used for every slice; macro-average over families with at least 100 images in the track; every image needs a score; contaminated datasets are left out whole | Phase 3 |
| 2026-12-08 | Score cache: SQLite in the data root, keyed by pass id, pass version, SHA-256 of the bytes the pass saw and a preprocessing id (loader version and variant); an image the loader cannot decode is an abstention, and a report must state how abstentions are scored (§6) | Phase 3 |
| 2026-12-08 | Merge gate as implemented (§5): rule 2 fails a slice that loses over 2 points with its paired interval below 0; rule 3 fails a real slice whose FPR rises significantly and ends above 1% (read literally, "stays <= 1%" would block every change, since hard negatives sit above 1% for most detectors) | Phase 3 |
| 2026-12-08 | Phase 3 baselines are Community Forensics and DDA (Apache-2.0, the strongest independent record); AIDE, whose weights have no license and sit near chance on 2025-26 generators, stays a survey reference (open question 3) | me |
| 2026-12-09 | The leaderboard is updated in the PR that changes it, not by a job on `main`: the PR commits its `val` reports and the leaderboard, `make test` checks the leaderboard against the reports and the Mac's detection job checks the reports against the score cache. No ruleset bypass actor or bot PR is needed (§6) | Phase 4 |
| 2026-12-09 | The detection job runs on a self-hosted runner on my Mac only for branches of this repository; fork pull requests that change detection fail `ci-ok` and need a branch here, and fork workflows need my approval in the repository settings (§6, `docs/ci/mac-runner.md`) | Phase 4 |
| 2026-12-09 | The release workflow moves from Phase 4 to the v0.1.0 release (end of Phase 5). It cannot run before then: `test_sealed` has no clean or robust track (they are built for `train`, `calib` and `val` only, and building them changes `manifests/tracks.parquet`, so a benchmark version), `fresh` does not exist yet and there is no fusion to score | Phase 4 |
| 2026-12-09 | The fusion and calibration models may be fitted on evaluation-only data (Deepfake-Eval-2024, "evaluation only"; NTIRE 2026, "research and educational use, no redistribution"). Their images are never redistributed, and their terms stay flagged in `registry/` and in reports | me |
| 2026-12-09 | Reserving the `mpaid` name on PyPI waits until the project works well; it needs my own PyPI account | me |
| 2026-12-09 | Each release, from v0.1.0 on, also scores MPAID on public benchmarks' official test sets under each benchmark's own protocol and metric. The results sit next to the best published numbers, with sources, intervals and contamination flags, and with generated graphs in the README, `results/releases/` and the release notes. These reports are never run per PR or on `val` and never tune anything; the robust TPR at 1% FPR stays the merge gate and "best" (§5, §6) | me |
| 2026-12-11 | Benchmark 1.1.0 (minor): fusion reports add tri-state metrics (coverage, accuracy on decided images, the shares of fakes and real images called AI and of fakes called real), and a fusion is evaluated and gated from its components' cached results. No published number changes; the splits, tracks and leakage result built for 1.0.0 stay valid, since a minor version keeps their files | Phase 5 |
| 2026-12-12 | Benchmark 1.2.0 (minor): a fusion is gated on all three tracks, against its previous version or, if new, the best pass on `main`: non-inferiority on the robust and clean tracks (paired 95% CI of the change above -0.5 points, rules 2-4 on both) and a significant gain on the original files. Every gate leaves out the datasets either side trained on. Decided after the first fusion lost 2.0 points to CuRe on the robust track and gained 17.3 on the original files, and before any refit (open question 9) | me |
| 2026-12-13 | Benchmark 1.3.0 (minor): a fusion's original files are also gated per slice (rules 2 and 3): no fake slice of 500 or more images loses over 2 points of TPR, and no real one rises significantly above the 1% FPR budget. Decided after stacker v3 failed the gate on the robust track only, although it called 18.6% of the real screenshots AI on the original files, and before any further fusion was fitted (open question 10) | me |
| 2026-12-14 | Benchmark 1.4.0 (minor): a fusion's significant gain may be on the robust track or on the original files, with non-inferiority (-0.5 points) on all three tracks and rules 2-4 unchanged. Decided after Smaug gained 6 points on small inputs on `calib`, where only 4.7% of the fakes in `val`'s original files are small, and before the version that uses it was fitted or scored on `val`. The outcomes of stacker v3 and v4 do not change: both failed on other rules (open question 13) | me |
| 2026-12-14 | The README is the project's front page, in a fixed format modelled on similar detection projects: a precise description, the pipeline, results with the metric explained, every pass with its source and license, a quickstart that runs, limits and a roadmap. Its numbers and figures are generated from the `val` reports and checked by `make test`; the full leaderboard moves to `docs/LEADERBOARD.md`. Its hand-written parts are updated in the PR that makes them wrong (`CLAUDE.md`, "README") | me |
| 2026-12-14 | Benchmark 2.0.0 (major), built before the remaining techniques: adds Treasure, AIGI-26's training split, RAISE-1k, SCMI30, the Commons phone photos and WikiArt. `calib` gets hard cases (DomainNet art, SCMI30 phone photos, RRDataset's real and fake images) from groups that the evaluation splits leave over, because stackers v3 to v5 failed the gate on kinds of real images it lacked; WikiArt, the Commons photos, NTIRE and AIGI-26 stay unseen. A hard-negative category from several datasets gets a slice per dataset. Numbers are not comparable with 1.x (§4.3) | me |
| 2026-12-15 | AIGI-26's official test split is used through a fixed random sample: 300 real and 300 AI images from each of its 26 generators (15,600 PNGs, about 19 GB), drawn once and pinned by SHA-256. The whole split (289.6 GB) does not fit on the disk; the release reports say that the numbers come from a sample (open question 12) | me |
| 2026-12-20 | `test_sealed`'s clean and robust tracks are built by the release workflow, with the same code and parameters as the other splits, and recorded in the data root instead of `manifests/tracks.parquet`: the benchmark's defining files stay as they are, and nothing outside the release job reads a sealed image. Benchmark 2.1.0 (minor: no published number changes) | Phase 5 |
| 2026-12-20 | The first `fresh` set is the public part of WasItAIGenerated's October 2026 benchmark (19 generators of late 2026, 261 AI images; 309 Commons photos after the face filter and deduplication). It is small, so its intervals are wide; it is the only open set of these generators with real photos beside them. Fresh datasets go to `fresh` alone and duplicates of known images are dropped, so no other split moves. Benchmark 2.2.0 | Phase 5 |
