# Status

_Last updated: 2027-01-01_

## Current phase

**Phase 5 (first detection passes) is in progress.** Steps (`docs/PLAN.md` §8):

- [x] Provenance pass: C2PA manifest validation (issue #12, pass `c2pa`) and the
      unsigned-metadata parser (issue #13, pass `unsigned_metadata`).
- [x] Open-watermark pass: public DWT-DCT watermarks (issue #8, pass `dwt_dct_watermark`).
- [x] `reverse-SynthID` spectral detection pass (issue #79): built, measured and **rejected**
      (2026-12-10). No SynthID signal at the codebook's carriers on Gemini images; the code stays
      on `pass/reverse-synthid` (#80, closed).
- [x] The best one or two downloaded pixel detectors as passes. CuRe (issue #10, pass `cure`,
      2026-12-10): 48.5% macro TPR at 1% FPR on the robust track, about ten times the baselines.
      B-Free (issue #15, pass `bfree`, 2026-12-11): 6.8% on the robust track and 56.7% on the
      original files, below the baselines there and the most correlated with DDA. It enters as a
      baseline; the fusion's ablation decides whether it is used.
- [x] First fusion with abstention handling, the quorum rule and calibration (2026-12-12):
      `stacker` v2, fitted on `calib`, the first default fusion. Small inputs are ranked by
      CuRe alone, large ones by CuRe, Community Forensics and DDA. Against CuRe on `val`:
      level on the robust and clean tracks (48.5%, 60.6%), 85.4% on the original files (+21.7
      points), ECE 0.04 instead of 0.29. It passes the fusion rule (benchmark 1.2.0, open
      question 9); version 1 failed the gate. Its "AI" verdict calls 3.5% of real originals AI,
      over the 1% budget, on real sources `calib` does not have.
- [x] `mpaid fetch` and `mpaid scan` (2026-12-18): detection from the command line, with text
      and JSON output, and `mpaid.detect` for Python. Checked from a fresh clone with an empty data
      root: only the default fusion's weights (4.05 GB) are downloaded, no dataset.
- [ ] Before the release, in this order: the next fusion fitted on benchmark 2.0.0's `calib` (done:
      stacker v7 rejected by the gate, v2 stays), the release workflow (done), the `test_sealed`
      tracks (done, benchmark 2.1.0), the first `fresh` set (done, 2.2.0), and `mpaid scan`'s
      HTML report (done). New
      techniques wait until the v0.1.0 release (decided 2026-12-20).

**Phase 4 (CI/CD) is done (2026-12-09).** Phase 4 steps:

- [x] License check of the locked Python dependencies (`mpaid.licenses`,
      `registry/dependencies.yaml`, `scripts/dependency_licenses.py`, run by `make test`).
- [x] Evaluation and merge gate on the self-hosted Mac runner for detection PRs, with the PR
      comment (`ci.yml` jobs `changes` and `detection`, `scripts/ci_detection.py`,
      `mpaid.eval.ci`), and the runner's setup steps (`docs/ci/mac-runner.md`).
- [x] The runner `mpaid-mac` registered on the Mac (labels `self-hosted`, `macOS`, `ARM64`,
      `mac-mps`; a LaunchAgent that starts at login), and fork workflows set to need my
      approval (2026-12-09, open question 8).
- [x] Leaderboard on merge to `main`: the PR carries it, checked by `make test` and the Mac job,
      so no job writes to `main` (`docs/PLAN.md` §6).
- [x] The loop shown on GitHub: #64 replayed the DDA v2 change, the Mac job posted the gate's
      table and failed `ci-ok` (closed, as planned); #65 touched a pass without changing a
      version, and the Mac job passed and the PR merged.
- Moved to the v0.1.0 release (end of Phase 5): the release workflow behind a protected GitHub
  Environment. `test_sealed` has no clean or robust track yet, `fresh` does not exist and there
  is no fusion to score (`docs/PLAN.md` decision log).

**Phase 3 (evaluation harness, score cache and baselines) is done (2026-12-09).** The baseline
leaderboard on `val`, all three tracks, is in the README: the number to beat. Phase 3 steps:

- [x] Metrics and grouped bootstrap intervals (`mpaid.eval.metrics`, `mpaid.eval.bootstrap`).
- [x] Slicing and the evaluation runner (`mpaid.eval.slices`, `mpaid.eval.runner`,
      `scripts/evaluate.py`): per track and slice, every number with its benchmark version, split,
      track, n and 95% CI. `make eval` follows with the score cache.
- [x] Score cache and `make eval` (`mpaid.cache`, `mpaid.eval.scoring`, `mpaid.passes.registry`,
      `scripts/run_eval.py`).
- [x] Gate script (`mpaid.eval.gate`, `scripts/gate.py`, `make gate`).
- [x] Downloaded baselines on `val`, with the contamination ledger; the leaderboard in the README.
      Community Forensics and DDA (open question 3, decided 2026-12-08), with the weights loader
      (`mpaid.weights`, `scripts/fetch_weights.py`), CPU-only PyTorch in CI and the leaderboard
      generator (`mpaid.eval.leaderboard`, `scripts/leaderboard.py`, checked by `make test`).
      Both baselines sit near 5% macro TPR at 1% FPR on the robust track.

**Phase 2 (datasets) is done: benchmark 1.0.0 is frozen (2026-12-08).** 15 datasets, about
289 GB, are under `~/mpaid-data/raw/` with their checksums pinned in `registry/checksums/`; their
manifests (283,925 images) are in `manifests/`, with duplicates resolved, photos with a face
excluded, splits by generator family and source (`docs/datasets/splits.md`), the clean and robust
tracks of `train`, `calib` and `val` (`docs/datasets/tracks.md`), a passing leakage test
(`docs/datasets/leakage.md`), a datasheet per dataset (`docs/datasets/README.md`) and the split
statistics (`docs/datasets/split-stats.md`). `manifests/benchmark.json` records the files that
define 1.0.0. Batch C (four datasets behind my logins and access requests) and the `phone-photo`
slice were not in it; adding them made benchmark 2.0.0 (2026-12-14).

Phase 2 steps:

- [x] Inventory and download plan (`docs/datasets/download-plan.md`, `registry/datasets.yaml`).
- [x] Resumable, checksum-verified downloader (`mpaid.data.download`, `scripts/download.py`).
- [x] Batches A and B on disk, their SHA256SUMS pinned in `registry/checksums/` (approved
      2026-12-04, downloaded 2026-12-04/05).
- [x] Batch C, after my logins and access requests (see "Open questions"); it made
      benchmark 2.0.0. RAISE-1k, scmi30-iitrpr and 9,600 Treasure images (12 generators) are on
      disk (2026-12-09/10), and so is AIGI-26's official training split (12,660 images,
      2026-12-14). Its test split is kept for the release reports.
- [ ] AIGI-26 test sample (decided 2026-12-15, open question 12): a fixed random sample of 300 real
      and 300 AI images from each of the 26 generators, 15,600 PNGs, about 19 GB, pinned by
      SHA-256. Used by the release reports only, which say that it is a sample.
- [x] Wikimedia Commons phone photos (decided 2026-12-09): 1,500 camera JPEGs of 2023-26 phones on
      disk, with author and license per file in `scripts/sources/` (2026-12-10). With scmi30-iitrpr
      they are the phone photos of benchmark 2.0.0.
- [x] Manifests (Parquet), one per dataset in `manifests/` (`scripts/build_manifest.py`).
- [x] Deduplication across all sets (`scripts/dedupe.py`, `docs/datasets/dedupe.md`).
- [x] Splits by generator family and source (`scripts/make_splits.py`, `docs/datasets/splits.md`);
      redone with batch C for benchmark 2.0.0.
- [x] Clean-normalized and robust tracks (`scripts/build_tracks.py`, `docs/datasets/tracks.md`).
- [x] Hard-negative slices, with the face filter (`scripts/face_filter.py`); every slice is above
      500 per split, `phone-photo` since benchmark 2.0.0.
- [x] Leakage test (`scripts/leakage.py`, `docs/datasets/leakage.md`): passes on every split and
      track; `make test` checks the committed result.
- [x] Datasheets for the 15 downloaded datasets (`docs/datasets/<id>.md`); the numbers in them are
      generated (`scripts/datasheets.py`) and checked by `make test`. Batch C's
      numbers came with 2.0.0.
- [x] Split statistics (`scripts/split_stats.py`, `docs/datasets/split-stats.md`), checked by
      `make test`.
- [x] One image per group and stratum in each split (open question 7; benchmark 0.6.0).
- [x] Benchmark v1.0.0 frozen (`manifests/benchmark.json`, `scripts/freeze.py`; versioning rules in
      `mpaid.benchmark` and `docs/PLAN.md` §6).

Phase 1 (literature and repository survey) is done. I reviewed `docs/survey/top15.md` on
2026-12-04, and the decisions are in the decision log of `docs/PLAN.md`. Phase 1 deliverables:

- [x] One page per family in `docs/survey/`, plus `ensembles.md` (fusion and evaluation lessons,
      negative results included) and an index (`README.md`).
- [x] Registry entries for everything surveyed: 202 papers and 158 repositories, all
      `usage: reference`, validated by `make test`.
- [x] `docs/survey/top15.md`: all 51 candidates this Mac can run, in order of expected value
      (G x D / E), with license flags; plus the candidates that would need cloud compute or have
      no downloadable weights.
- [x] One technique issue per checklist rank, 1 to 22: #7 to #21 and #24 to #30, each with a Rank
      section, labelled `technique` and `status:backlog`.
- [x] The public GitHub Project "MPAID technique checklist"
      (<https://github.com/users/ArthurWarlop/projects/3>). Its Status field mirrors the
      `status:*` labels; it also has Rank, Score, Family and Flag fields.
- [x] `docs/CHECKLIST.md`, generated from the issues in rank order by `scripts/gen_checklist.py`.

## Side effort (2026-12-15 to 2027-01-01, SynthID patterns, issue #125)

- An offline detector for the SynthID image watermark, worked on beside the roadmap. Details and
  numbers in `EXPERIMENTS.md` (2026-12-15 and 2026-12-16).
- Found: SynthID leaves a fixed pattern per deployment, in normalised image coordinates, that
  averaging a few hundred public images reveals. Two Google patterns (Nano Banana 2, Pro, Gemini
  3.1 Flash and Imagen 4; Gemini 2.0 Flash and Imagen 3) and one OpenAI pattern (gpt-image-2 and
  2.5). Google's own detector, checked by hand on 10 images, agrees.
- Decided on 2026-12-16: the detector lives in its own public repository,
  <https://github.com/ArthurWarlop/SynthID-AI-Watermark-Detector> (Apache-2.0), pattern files
  included; MPAID wraps it as a pass. The `pass/synthid` branch is retired; its dataset
  recipes were merged in PR #127.
- Calibrated on 2026-12-16 (design set): at most 1% of 1,150 real photos flagged under each of five
  conditions. App screenshots are flagged up to 10%.
- Held-out test on 2026-12-16 (Qwen-Image-Bench, scored once): level 1 not reached. 91.0% of
  unmodified Nano Banana images found [87.8, 93.4], against 95%. PNGs hold up under every edit;
  images stored as JPEG are lost once cropped or resized. Next: a JPEG-aware statistic with the
  shift and scale search, then another held-out source. The MPAID pass waits for a version that
  reaches a level.
- Version 0.2 (2026-12-17, detector `ff31ec9`): searches Google's native sizes, adds the JPEG
  statistic to the shifted correlation, ignores JPEG's block grid, and is calibrated on real images
  and other generators together. Design set: Nano Banana 87 to 100% under all ten conditions.
- Held-out test of v0.2 on 2026-12-18 (MPAID `val`, 3,403 images, scored once, protocol published
  first): no level reached. 64.9% [61.9, 67.7] of unmodified Nano Banana found; false positives
  within 1% everywhere. Square images at Google's sizes hold at 96 to 97%; wide and large Pro
  images, JPEG 75 on non-square images, and re-encoded images are lost. `val` is now seen for this
  detector. Next: a design set with wide and large Nano Banana Pro images and non-square JPEGs,
  then another held-out source.
- Version 0.3 (2026-12-18): the pattern of wide Nano Banana Pro images is the square one
  stretched to the frame, as assumed; v0.2 already finds wide PNGs as generated
  (kaupane-nano-banana-pro-gen, outside the benchmark). What was missing were Nano Banana 2 and
  Pro's sizes in the unscaled search; v0.3 adds them. JPEG 95 then crop on 1408 x 768 Pro images:
  38% -> 65%, false positives still within 1%. Design numbers only. Next: JPEG 75 on non-square
  images, then a held-out source other than `val`, with 2K and 4K images.
- Version 0.4 (2027-01-01): reads JPEGs of wide images on their own pixel grid, with a filter that
  also holds a part of the pattern that does not stretch. Design set: JPEG 75 on 1408 x 768 Pro
  images 18% -> 91%. Held-out test on saunakss-nano-banana-1500 (528 images, scored once): no level
  reached, 68.8% [64.7, 72.6] as stored and 23.1% [19.7, 26.9] after JPEG 75 (v0.3: 20.5%). Those
  images carry the pattern at a quarter of the strength and lack the fixed part. Next: a JPEG
  filter learned from several public sources, then another held-out source, with 2K and 4K images.
- The remaining 30 images of the manual portal check go in at about 10 a day (portal quota).

## Last session (2026-12-20, AEROBLADE started, then Phase 5 first)

- Rank 19 (issue #29), an autoencoder distance in the style of AEROBLADE, is started and **on
  hold** on branch `pass/aeroblade` (pushed, no PR): the rules entry, written before any score,
  and the pass. Five public autoencoders (SD 1.x, SD 2.x, SDXL, FLUX.1, FLUX.2) and LPIPS's second
  VGG layer, written on `torch.nn.functional`; it matches diffusers and `lpips` within 7e-7 on 20
  `calib` images. The `calib` pilot that picks the crop side (256 or 512 px) was stopped at 1,369
  of 4,000 rows; it resumes from its file. Nothing is scored on `val`.
- Decided 2026-12-20: one heavy job at a time. Never two model-loading or GPU jobs at once,
  pilots included; coding and unit tests beside a job are fine. Two jobs together filled the
  swap and made the Mac unusable.
- Decided 2026-12-20: finish Phase 5 before more techniques (see "Next steps").
- The release workflow (`.github/workflows/release.yml`, `scripts/release.py`, `docs/release.md`):
  a `v*` tag starts a job on the Mac that waits for my approval in the protected environment
  `release` (created, I am its reviewer, only `v*` tags), scores the default fusion and its passes
  once on `test_sealed` (and `fresh` when it exists), and drafts the GitHub release with its notes
  and a bundle of parameters and weight pins. Rehearsed on `val`: all 21 reports equal the
  committed ones.
- The `test_sealed` tracks, benchmark 2.1.0: the release job now builds `test_sealed`'s clean and
  robust tracks first (`scripts/build_tracks.py sealed`, refused without the release flag), with
  the same code and parameters as the other splits, into the data root. Their record stays out of
  the manifests, so the benchmark's defining files are unchanged; a minor version because no
  published number changes. Rehearsed on 500 `val` images (480 in the tracks, 20 too small):
  every status and SHA-256 equals `manifests/tracks.parquet`. The 78 committed `val` reports were
  re-scored from the stored scores: every metric, slice and interval is unchanged, only the
  version moved to 2.1.0.
- The first `fresh` set, benchmark 2.2.0 (`docs/datasets/frontier-2026-10.md`): the public part of
  WasItAIGenerated's October 2026 benchmark, 2.7 GB. 261 AI images from 19 generators of late 2026
  (six new families: Grok Imagine, Kling Image, Krea, Luma Uni, MAI-Image, Muse Image) and 309
  Commons photos: the face filter took 171 of 484, four duplicated Commons phone photos already in
  the benchmark, and two are too large to decode. `fresh` is sealed like `test_sealed`, and its
  datasets go to `fresh` alone, so no image of the other splits moved (all 313,166 rows
  unchanged). The track record and the leakage result, built from `train`, `calib` and `val`,
  were restamped, not rebuilt. With about 15 images per generator its intervals will be wide.
- `mpaid scan --report FILE` (`mpaid.report.html`): an HTML evidence report, one self-contained
  file with a summary table and a card per image (thumbnail, verdict, fused score, the fusion's
  reasons, each pass's score or abstention and evidence). No script, nothing fetched, and a
  Content Security Policy, because it shows strings from untrusted files; `--no-thumbnails`
  leaves the images out. Tried on six `calib` images with the default fusion (33 s, 135 KB).
- The v0.1.0 release (approved 2026-12-20): package version 0.1.0 and the README's status note,
  installation and roadmap; then the tag `v0.1.0`, whose workflow waits for my approval.
- Found while doing it: the 501 Commons phone photos with a detected face are no longer on disk
  (removed on 2026-12-17; no record of it). Nothing reads them, as they are excluded; the face
  filter now reuses earlier results by location instead of reading every image again.
- Stacker v7 (the next fusion), **rejected by the fusion gate**. Rules first (tag
  `rules/stacker-v7-2026-12-20`): `calib`'s unusual real images weighted up in the fit, and a
  design admitted only if they stay as rarely flagged as under v2, each set held out in turn.
  Small inputs kept v2's design (FiSeR and Smaug again flag more human art); large inputs added
  FiSeR and Smaug. On `val`: +9.6 points [+7.5, +10.8] on the original files, level on the
  256 px tracks, but more real images flagged AI on AIGI-26, NTIRE, RRDataset, LAION and Community
  Forensics, DALL-E -2.5 points and 1.86 times the runtime. Stacker v2 stays the default for
  v0.1.0. The fitted code is kept as tag `rejected/stacker-v7-2026-12-20`.

## Earlier session (2026-12-19, Veritas++)

- The `veritaspp` pass (issue #141, rank 18): Veritas++, Qwen3-VL-8B trained for AI-image
  detection, converted locally to 8-bit MLX, its verdict read from one token after a prefilled
  `<answer>`. On `calib`, that reading ranks as well as upstream's reasoning (ROC-AUC 0.912
  against 0.886) at 0.67 s instead of 36 s per image.
- On `val`: 48.2% / 63.2% / 82.4% macro TPR at 1% FPR on the robust, clean and original-files
  tracks, 10 to 18 points above zero-shot Qwen3-VL; third on the robust track after FiSeR and
  CuRe. It flags renders and DomainNet art as AI about 21% of the time at 1% FPR.
- **Next:** `calib` scores of `veritaspp` and `qwen3_vl` (running) for the next fusion; then
  rank 19 of `docs/CHECKLIST.md`.

## Earlier session (2026-12-18, FiSeR v2 and profiles)

- Rebuilt FiSeR's kNN bank from the five `train` sources that allow sharing it (7,123 embeddings),
  published it on Hugging Face (`WarlopA/mpaid-fiser-bank`, CC-BY-NC-SA-4.0, with attribution)
  and made `mpaid fetch fiser` download it pinned by SHA-256: FiSeR v2.
- Scored v2 on `val` and `calib`. It fails the merge gate against v1 (-0.5 [-1.4, +0.2] points on
  the robust track); merged as a recorded exception to rule 1 (open question 16), which CI now
  accepts from `results/gate-exceptions.json`.
- Profiles by download size: five fusions chosen on `calib` by gain per GB (rules written down
  first), each measured once on `val`, listed by `mpaid profiles` and used with `--profile` on
  `fetch` and `scan`. `medium` (0.81 GB, with FiSeR) is above the default on the robust and clean
  tracks; `large` (1.69 GB) and `xlarge` (4.40 GB) are above it on all three tracks, and every
  profile's verdict keeps paintings and phone photos near or under the 1% budget
  (`EXPERIMENTS.md`).
- Gated `large` and `xlarge` against stacker v2 to become the default, by rules written first:
  both **rejected**. They gain 6 to 21 points on every track but flag more unusual real images
  (renders, computational photos, RRDataset's reals, WikiArt) at the shared 1% threshold, and
  lose on DALL-E's originals. Stacker v2 stays the default; both stay profiles.
- CI accepts recorded exceptions to the merge gate (`results/gate-exceptions.json`), and its
  detection check now finds an older version's reports (it crashed on every pass version change).
- **Next:** the gate failures point at unusual real images (renders, computational photos,
  paintings) that `calib` holds too few of; then the next technique of `docs/CHECKLIST.md`.

## Earlier session (2026-12-18, `mpaid scan`)

- Checked that the repository detects AI images without the benchmark's datasets: from a fresh
  clone with an empty data root, `make install-ml`, the weights fetch (4.05 GB, about 2.5 min) and
  a detection worked, and the data root then held only `models/`. The fusion's parameters ship in
  the package.
- Added `mpaid fetch` (the default fusion's weights, or the passes named) and `mpaid scan PATH ...`
  (files or folders, `--recursive`, `--json FILE` or `-`, `--device`), on `mpaid.detect.Detector`,
  which loads the passes once for many images. The README's "Getting started" uses them.
- FiSeR is not usable without the datasets: its kNN bank is built from `train` images. Any fusion
  that reads it needs the bank shipped (open question 15).

## Earlier session (2026-12-18, stacker v6)

- Stacker v6, rules written before fitting: FiSeR (and Smaug) read beside version 2's passes,
  admitted only if they gain on `calib` without raising false positives on its human art, phone
  photos and RRDataset's real photos. FiSeR scored on `calib` (all three tracks).
- **Rejected on `calib`, before `val`.** Every candidate gains a lot (CuRe + FiSeR: +19 points on
  the robust track, +27 on the clean one; FiSeR on large inputs: +3.5 on the original files), and
  every one calls significantly more human art or RRDataset reals AI at its own 1% threshold.
  No version 6 was fitted; stacker v2 stays the default. Details in `EXPERIMENTS.md`.
- Next: either a version 7 whose admission is measured at a threshold that also holds those sets
  to 1% (rules first; the held-out margin code is on tag `wip/stacker-held-out-margin`), or the
  release work (release workflow, `test_sealed` tracks, `fresh` set, AIGI-26 sample).

## Earlier session (2026-12-18, Qwen3-VL)

- The `qwen3_vl` pass (issue #21, rank 18): Qwen3-VL-8B-Instruct, 8-bit on MLX with float32
  activations, asked "Was this image generated by AI? Answer yes or no."; P(AI) comes from the
  first answer token. New optional extra `mllm` (`make install-mllm`, Apple silicon only).
- On `val` at 2.0.0, macro TPR at 1% FPR: robust 30.7% [29.1, 31.9], clean 52.7% [51.0, 54.2],
  original files 72.4% [71.3, 73.4]. Level with Smaug and SimLBR on the robust track, with no
  detection training; it answers "yes" for 56% of real images on that track, so only its ranking
  is useful. It enters outside the fusion. Details in `EXPERIMENTS.md`.
- Next: the next fusion version, with FiSeR, OmniAID and Qwen3-VL among its candidates.

## Earlier session (2026-12-17, FiSeR)

- The `fiser` pass (issue #28, rank 17): FiSeR's contrastively fine-tuned DINOv3 ViT-L/16 encoder
  and a vote among the 25 nearest of 8,263 `train` images (clean track), the authors' kNN rule.
  The bank is the item's only fitted part.
- **The best single detector so far on the robust and clean tracks.** On `val` at 2.0.0, macro
  TPR at 1% FPR: robust 55.5% [53.9, 57.6], clean 82.9% [81.4, 84.1], original files 80.1%
  [78.6, 81.8], against CuRe's 49.3% and 61.9%. But it flags 1.5-2.0% of DOCCI, the unseen real
  source, on every track. It enters outside the fusion. Details in `EXPERIMENTS.md`.
- Next: the next fusion version with FiSeR and OmniAID among its candidates; Qwen3-VL (rank 18,
  issue #21) is being scored on `val`.

## Earlier session (2026-12-17, OmniAID)

- The `omniaid` pass (issue #27, rank 16): OmniAID's v2 checkpoint, a CLIP ViT-L/14 at 336 px
  with routed semantic experts and an always-on artifact expert, run as published (MIT code and
  weights).
- On `val` at 2.0.0, macro TPR at 1% FPR: robust 19.1% [17.3, 20.8], clean 36.5% [34.4, 39.4],
  original files 45.8% [42.6, 47.7]. Fifth on the robust and clean tracks, behind CuRe, SimLBR and
  Smaug; unseen families score as well as seen ones. It enters as a baseline, outside the fusion.
  Details in `EXPERIMENTS.md`.
- Next: FiSeR (rank 17, issue #28) is being scored on `val`; Qwen3-VL (rank 18, issue #21, branch
  `pass/qwen3-vl`) is ready and follows.

## Earlier session (2026-12-16, Aligned Datasets)

- The `aligned` pass (issue #19, rank 15): a ResNet-50 trained on real photos against their
  Stable Diffusion autoencoder reconstructions, with Stay-Positive's clamped last layer, run at
  native resolution (crops of at most 1024 px, in at most four tiles). The weights state no
  license, so they are fetched from Google Drive at install time.
- **A negative result on the robust and clean tracks.** On `val` at 2.0.0, macro TPR at 1% FPR:
  robust 1.9% [1.4, 2.3], clean 7.5% [6.7, 8.4], original files 46.6% [44.8, 47.9]. The
  decoder's traces it detects do not survive JPEG 75. It enters as a baseline, outside the
  fusion. Details in `EXPERIMENTS.md`.
- The pass empties the MPS cache after each image: every image has its own shape, and the first
  run grew past 47 GB.
- Next: OmniAID (rank 16, issue #27) is being scored on `val`, then FiSeR (rank 17, issue #28).

## Earlier session (2026-12-14, benchmark 2.0.0)

- Decided to build benchmark 2.0.0 before the remaining techniques. Harness PR: no detection change.
  - New: Treasure (12 generators, with the unseen families Qwen-Image, HunyuanImage and
    LongCat-Image), AIGI-26's training split, RAISE-1k, SCMI30 and Commons phone photos, and 1,600
    WikiArt images (two shards, 0.97 GB).
  - `calib` now holds hard cases: 1,000 DomainNet artworks, 600 SCMI30 phone photos, and 1,500 real
    and 1,500 fake RRDataset images. They come from groups that `val` and `test_sealed` leave over.
    `val` keeps a source of each kind that no fit sees: WikiArt, the Commons photos, NTIRE and
    AIGI-26.
  - Sizes: `train` 8,782 images, `calib` 30,016, `val` 45,706. The leakage test passes, and the
    tracks of the images shared with 1.x are unchanged, byte for byte.
  - The face filter had missed a portrait stored on its side. It now searches a photo with an EXIF
    orientation both upright and as stored.
- 1.x and 2.0.0 numbers are not comparable: `val` has more images and more generators.
- Every pass re-scored on `val` at 2.0.0 from the score cache (about 20 hours of new images). Macro
  TPR at 1% FPR, n = 28,064 to 30,285 per cell: `stacker` v2 49.3% [47.1, 50.9] on the robust
  track and 87.1% [85.8, 89.4] on the original files; CuRe 49.3% and 67.0%; Smaug 31.6% and 83.1%.
  The fusion still calls 3.4% [3.2, 3.8] of real originals AI, over the 1% budget. CLIDE stays
  near chance (0.2% robust).
- Next: the next fusion version, fitted on the new `calib`, with Smaug as a candidate again.

## Earlier session (2026-12-14, README)

- The README is now the project's front page in a fixed format (decision log, 2026-12-14): what
  MPAID is, the pipeline, results with the metric explained, every pass with its source and
  license, a quickstart that runs today, limits and a roadmap.
- Its numbers and figures are generated from the `val` reports by
  `scripts/leaderboard.py write` (`mpaid.eval.readme`, `mpaid.eval.figures`), and the full
  leaderboard moved to `docs/LEADERBOARD.md`. `make test` fails when a generated part is out of
  date, when a registered pass has no row in the README, or when the quickstart no longer
  matches the default fusion.
- The hand-written parts follow the new "README" rules in `CLAUDE.md`: they change in the PR
  that makes them wrong.

## Earlier session (2026-12-14, CLIDE)

- The `clide` pass (issue #20, rank 14): distance of an image's CLIP embedding to its nearest
  neighbours among 5,000 real COCO photos, with no trained detector. Non-commercial, patent rights
  reserved, so my own code, with the authors' reference set fetched at install time.
- **A negative result.** On `val`, macro TPR at 1% FPR: robust 0.2% [0.1, 0.4], clean 1.0% [0.7,
  1.2], original files 0.9% [0.7, 1.1]; chance is 1%. `calib`'s own photos as references look far
  better on `calib`, but only because they recognize their own dataset. It enters as a baseline,
  outside the fusion. Details in `EXPERIMENTS.md`.
- Issue #122 opens rank 33, RA-Det. `docs/CHECKLIST.md` is regenerated with CLIDE merged.
- Next: benchmark 2.0.0 (its data is built, every pass is being re-scored on it), then the next
  fusion version.

## Earlier session (2026-12-14, stacker v5)

- Stacker v5 (Smaug next to CuRe on small inputs) **failed the fusion gate**. On `val`'s robust track,
  macro TPR at 1% FPR goes from 48.5% to 57.1% (+8.5 [+6.3, +10.1]), and the gain holds without
  OpenFake's fakes (+4.5 [+2.2, +6.5]). But false positives rise on human art (3.1% to 5.1%) and two
  other real slices, and the ECE rises from 0.041 to 0.073. Not merged; version 2 stays the default.
  Details in `EXPERIMENTS.md`.
- Versions 3, 4 and 5 all gained and all failed on kinds of real images that `calib` lacks: its reals
  are ImageNet and LAION photos only. I stop trying fusions until that is fixed.
- Next:
  - Benchmark 2.0.0, with human art, degraded photos and good-quality JPEGs among `calib`'s real
    images, next to batch C's manifests. Then Smaug in the fusion again.
  - CLIDE (rank 14, issue #20).

## Earlier session (2026-12-14, fusion gate: a gain on either track)

- Open question 13 decided (option a). Harness PR, benchmark 1.4.0: a fusion's significant gain may
  be on the robust track or on the original files, with at most 0.5 points lost on any track and
  rules 2 to 4 as they were (`mpaid.eval.gate.compare_fusion`, `docs/PLAN.md` §5). Every committed
  report is re-scored at 1.4.0 from the cache.
- Next: stacker v5, which reads Smaug next to CuRe on small inputs, fitted on `calib` and evaluated
  once on `val`; CLIDE (rank 14, issue #20) in parallel.

## Earlier session (2026-12-14, PROBE)

- The `probe_resnet50` pass (issue #24, rank 13): a ResNet-50 trained on GenImage SD v1.4 and on
  samples chosen to be hard for it, 16 ms per robust image. No license, so my own code and weights
  fetched at install time. Scores match upstream's within 1.9e-6.
- On `val`, GenImage SD v1.4 left out, macro TPR at 1% FPR: robust 5.5% [4.7, 6.6], clean 7.7% [6.6,
  9.2], original files 32.1% [29.9, 34.1], where it is much better on PNG fakes than on JPEG ones. It
  enters as a baseline; no fusion test planned. Details in `EXPERIMENTS.md`.
- Next: the next technique by expected value, CLIDE (rank 14, issue #20), and open question 13.
- Issues #116 (GAPL, rank 32) and #117 (PROBE's DINOv2 detector, not ranked by the survey) opened;
  `docs/CHECKLIST.md` regenerated with PROBE merged and CLIDE in progress.

## Earlier session (2026-12-14, Smaug and nonescape mini in the fusion)

- Two ablations on `calib`, with the rules fixed in each pass's own entry (`EXPERIMENTS.md`):
  - **Smaug on small inputs passes**: next to CuRe, +6.2 points [+4.8, +7.9] of TPR at 1% FPR on the
    robust track and +6.7 [+5.7, +7.9] on the clean one, and it holds without OpenFake's fakes.
  - nonescape mini fails both of its rules and stays a baseline.
- Next: open question 13 (how to gate a fusion that only changes small images), then stacker v5,
  which reads Smaug on small inputs only.

## Earlier session (2026-12-14, AIGI-26)

- AIGI-26 (batch C) is complete upstream: 253,200 PNGs, 303.3 GB. I fetched its official training
  split (6,330 real, 6,330 AI, 13.7 GB), not images of its test split as planned: that split is the
  benchmark of the release reports, so it must stay out of fits, design choices and the merge gate.
  Datasheet: `docs/datasets/aigi-26.md`.
- Batch C is now all on disk. Next for it: the 2.0.0 manifests and splits (step 3 of "Next steps").

## Earlier session (2026-12-14, stacker v4)

- Stacker v4 (Smaug added on large inputs) **failed the fusion gate**. On `val`'s original files,
  macro TPR at 1% FPR goes from 85.4% to 95.8% (+10.4 [+9.0, +11.4]), and the gain holds without
  OpenFake's fakes (+5.8 [+4.7, +6.8]). But false positives rise significantly on two sets of real
  photos: NTIRE 2026 (5.0% to 8.3%) and RRDataset (0.6% to 2.3%). Not merged; version 2 stays the
  default. Details in `EXPERIMENTS.md`.
- It had one try although Smaug missed my own rule on `calib` by 0.1 points (open question 11).
- Next:
  - PROBE's ResNet-50 (rank 13, issue #24): done since, above.
  - Smaug on small inputs: it passes its rule on `calib` (+6.2 points on the robust track, +6.7 on
    the clean one), so the next fusion version, 5, reads it there. How it is gated is open
    question 13.
  - nonescape mini failed both of its fusion rules on `calib` and stays a baseline
    (`EXPERIMENTS.md`).
  - Large degraded real photos in `calib`, which versions 3 and 4 both lacked: part of benchmark
    2.0.0.

## Earlier session (2026-12-14, nonescape mini)

- The `nonescape_mini` pass (issue #18, rank 12): Aedilic's EfficientNetV2-S, Apache-2.0, 34 ms per
  image. Scores match upstream's code within 2.1e-6. Training data not disclosed, so every number is
  flagged in the registry.
- On `val`, macro TPR at 1% FPR: robust 2.5% [2.2, 3.0], clean 32.3% [29.0, 34.3], original files
  28.5% [25.9, 31.0]. It enters as a baseline. Details in `EXPERIMENTS.md`.
- Next:
  - Smaug, then nonescape mini, in the stacker: their `calib` scores are being computed, and the
    rules of both ablations are in `EXPERIMENTS.md`, fixed before any score was read.
  - The next technique by expected value: PROBE's ResNet-50 (rank 13, issue #24).
- Issues #109 (CO-SPY, rank 30) and #110 (FGTS probes on DINOv3-7B, rank 31) opened, since rank 29
  is done (reverse-SynthID, rejected); `docs/CHECKLIST.md` regenerated with RIGID and nonescape mini
  merged and PROBE in progress.

## Earlier session (2026-12-13, RIGID)

- The `rigid` pass (issue #17, rank 11): the shift of DINOv2's embedding under faint noise, with no
  detector trained. My own implementation, matching Deja VAE's within 4.3e-6. Noise level chosen on
  `calib`.
- On `val`, macro TPR at 1% FPR: robust 0.5% [0.3, 0.8], clean 0.2% [0.1, 0.4], original files 1.4%
  [1.0, 2.0]. At chance; it calls 49.7% of real screenshots AI. It adds nothing to the fusion on a
  `calib` sample (0.0 points [-1.5, +0.6]), so it enters as a baseline only. Details in
  `EXPERIMENTS.md`.
- Next: nonescape mini (rank 12, issue #18), drafted on `pass/nonescape-mini` and being scored on
  `val`; then Smaug's ablation in the stacker, below.

## Earlier session (2026-12-13, Smaug)

- The `smaug` pass (issue #16, rank 10): Abacus.AI's detector on EmbeddingGemma 2's image encoder,
  Apache-2.0, 528 px crops, 204 ms per robust image and 571 ms per original file. Its training data
  is not disclosed, so every number is flagged in the registry.
- On `val`, macro TPR at 1% FPR: robust 29.8% [27.1, 33.5], clean 51.1% [49.7, 53.3], metadata 82.3%
  [81.1, 84.2]. The best single pass on the original files, with every hard-negative slice under 1%
  FPR there; third on the 256 px tracks, after CuRe and SimLBR. It enters ungated as a new baseline.
  Details in `EXPERIMENTS.md`.
- Next:
  - Smaug in the stacker: its `calib` scores are being computed. The rules of the ablation are in
    its `EXPERIMENTS.md` entry, fixed before any score was read. If it helps, the next fusion
    version goes through the gate of benchmark 1.3.0, with verdict thresholds that keep a margin
    for unseen sources (below).
  - The next technique by expected value: RIGID (rank 11, issue #17).
  - What SimLBR needs to keep its gain without rules 2-4 failing, and a way to tell where FSD fails.
  - The rest of Phase 5: the release workflow, the `test_sealed` tracks and the first `fresh` set.
- Issue #105 opened for the next rank of `top15.md` (28, ZED); `docs/CHECKLIST.md` regenerated with
  Smaug merged and RIGID in progress.

## Earlier session (2026-12-13, fusion gate per slice on the original files)

- Open question 10 decided (option a). Harness PR, benchmark 1.3.0: rules 2 and 3 of the fusion
  gate also apply to the original files (`mpaid.eval.gate.compare_fusion`, `docs/PLAN.md` §5). Every
  committed report re-scored at 1.3.0 from the cache: no number changed.
- Replayed on the stored `val` scores (GenImage SD v1.4 left out), with no new run:
  - Stacker v3 against v2 now also fails on the original files: Recraft under rule 2 and eight real
    slices under rule 3, screenshots first (0% to 18.6%).
  - **Stacker v2 against CuRe would have failed it too**, under rule 3 only: human art 1.3% to 2.7%,
    renders 0.3% to 2.0%, retouched photos 0.1% to 1.0% and NTIRE's real images 3.1% to 5.0%. It was
    merged under the rule of benchmark 1.2.0 and stays the default, so it is the baseline of the
    next fusion: those slices may not get worse than they are in version 2.

## Earlier session (2026-12-13, stacker v3)

- Stacker v3 (SimLBR with CuRe on small inputs, FSD added on large ones) **failed the fusion gate**.
  Macro TPR at 1% FPR on `val` rises on every track (robust 48.5% to 51.2%, clean 60.6% to 69.1%,
  original files 85.4% to 93.8%), but SimLBR breaks rules 2, 3 and 4 on the robust track, by small
  margins. Not merged; version 2 stays the default. Details in `EXPERIMENTS.md`.
- The gate does not check real-image slices on the original files, where FSD makes the fusion call
  18.6% of real screenshots (0% in version 2) and 13.7% of renders AI. Open question 10.

## Earlier session (2026-12-12, FSD)

- The `fsd` pass (issue #7, rank 1): Forensic Self-Descriptions, a zero-shot detector fitted on real
  photos only. Its license is non-commercial and share-alike, so it is my own reimplementation and
  the weights are fetched at install time. It runs in float64 on the CPU, 219 ms per 256 px image
  and 335 ms per original file, and matches upstream's z-scores within a relative 3.2e-7.
- On `val`, macro TPR at 1% FPR: robust 1.0% [0.8, 1.4] and clean 1.2% [0.9, 1.8], both at chance;
  metadata 50.1% [46.8, 53.9] (ROC-AUC 0.918), below DDA and Community Forensics. It calls 51.5%
  of real screenshots AI. It enters ungated as a new baseline. Details in `EXPERIMENTS.md`.
- Next:
  - FSD and SimLBR in the stacker: ablations on `calib`, with rules fixed beforehand; if one helps,
    a new fusion version through the gate.
  - Stacker v3's verdict thresholds, with a margin for unseen sources (below).
  - The rest of Phase 5: the release workflow, the `test_sealed` tracks and the first `fresh` set.
  - The next technique by expected value: Smaug (rank 10, issue #16), in progress. Its training data
    is not disclosed, so its overlap with the benchmark has to be checked first.
- Issue #100 opened for the next rank of `top15.md` (27, AIDE); `docs/CHECKLIST.md` regenerated with
  FSD and SimLBR merged.

## Earlier session (2026-12-12, SimLBR)

- The `simlbr` pass (issue #11, rank 5): a three-layer MLP on the CLS token of a frozen DINOv3
  ViT-L/16, on the whole image squashed to 256 px. Upstream's code has no license, so this is my
  own implementation; its MIT heads and Meta's gated backbone are fetched at install time, pinned
  by SHA-256. Of the two released heads it uses `genimage`, chosen on `calib`; 73 ms per image.
- On `val`, GenImage SD v1.4 excluded, macro TPR at 1% FPR: robust 32.1% [30.6, 33.9], clean 59.3%
  [57.7, 60.8], metadata 69.5% [68.1, 70.8]. Second to CuRe on the robust track, level with it on
  the clean one, and 5.8 points ahead of it on the original files. It enters ungated as a new
  baseline. Details in `EXPERIMENTS.md`.

## Earlier session (2026-12-12, PatchCraft)

- The `patchcraft` pass (issue #87, rank 25), the first technique after the fusion. It is my own
  reimplementation of PatchCraft's inference: the 64 least and 64 most textured of 192 random
  32 px crops, SRM filters and a 0.1M-parameter CNN. No license is stated upstream, so the
  checkpoint is fetched from ModelScope at install time, pinned by SHA-256. It matches upstream's
  code exactly on CPU and within 2.3e-5 on MPS; crops are seeded per image; about 10 ms per image.
- On `val`, macro TPR at 1% FPR: robust 1.0% [0.7, 1.3], clean 0.6% [0.4, 0.9], metadata 32.0%
  [29.7, 34.3]. At chance on the 256 px tracks (ROC-AUC 0.50 and 0.53) and the weakest pixel pass
  on the original files. It enters ungated as a new baseline. Details in `EXPERIMENTS.md`.
- It stays out of the fusion: on `calib`, out of fold, adding it to stacker v2 gains 0.25 points
  [-0.12, +0.48] on the original files and nothing on the 256 px tracks, below the rules fixed
  beforehand (0.5 points and 1 point).
- Harness fix: evaluations on the with-metadata track now read original files one at a time.
  They used to load every missing file of a dataset first (30.9 GB for FiveK), and macOS stopped
  FSD's `val` run at 77 GB. Same bytes, checked by SHA-256, so the benchmark stays at 1.2.0.
- Next:
  - Stacker v3: verdict thresholds with a margin for unseen sources, by a rule fixed on `calib`
    (below).
  - The rest of Phase 5: the release workflow, the `test_sealed` tracks and the first `fresh` set.
  - The next technique by expected value: the lowest rank still in the backlog of
    `docs/CHECKLIST.md`, which is FSD (rank 1, issue #7), then SimLBR (rank 5, #11) and Smaug
    (rank 10, #16). PatchCraft (rank 25) was run out of order.
  - Issue #95 opened for rank 26, LOTA. Its weights need a Google or Baidu sign-in (checked
    2026-12-12), so it waits behind the others.

## Earlier session (2026-12-12, first fusion)

- Phase 5 step 5 done: the `stacker` fusion. Version 1 was a
  logistic regression per subset of the four pixel passes with Platt scaling, short-circuits
  for signed declarations and watermarks, and a quorum of two independent votes for an AI
  verdict. It is fitted on `calib` in about 10 s (`scripts/fit_fusion.py`), after scoring every
  pass on `calib` (about 10 hours).
- On `val` it fails the gate against CuRe on the robust track (-2.0 points [-3.5, -0.8]) and
  gains 17.3 points [15.2, 19.7] on the original files; ECE falls from 0.29 to 0.04. B-Free adds
  nothing (`EXPERIMENTS.md`, 2026-12-12).
- Open question 9 decided (option b). Harness PR, benchmark 1.2.0: the fusion rule
  (`mpaid.eval.gate.compare_fusion`, `scripts/gate.py --fusion`): non-inferiority within 0.5
  points on the robust and clean tracks, rules 2-4 on both, and a significant gain on the
  original files. The Mac's detection check now gates a new fusion against the best default
  pass on `main` (it used to enter ungated, as a baseline), and every gate leaves out the
  datasets either side trained on. Every committed report re-scored at 1.2.0: no number
  changed.
- Stacker v2, merged as the first default fusion. Separate parameters for small inputs (DDA
  padded them) and large ones; on small inputs it ranks by CuRe alone, and B-Free is out. Both
  choices made on `calib` by rules fixed before reading the numbers. On `val`, evaluated once:
  robust +0.0 [-0.1, +0.1], clean +0.0, original files +21.7 [+19.6, +25.3] points against
  CuRe; passes the fusion rule, with the `runtime-justified` label (about twice CuRe's time).
- Next:
  - The verdict threshold: real originals from sources `calib` lacks get "AI" 3.5% of the time
    (OpenFake 4.6%, Hypersim 19.5%). Set verdict thresholds with a margin for unseen sources,
    by a rule fixed on `calib`, in a stacker v3.
  - The rest of Phase 5: the release workflow, the `test_sealed` tracks and the first `fresh`
    set. Then the next techniques by expected value (issue #87, PatchCraft).

## Earlier session (2026-12-11, fusion harness)

- Harness for Phase 5 step 5, benchmark 1.1.0 (minor). A fusion (`mpaid.fusion.base`) pins its
  component passes by id, version and cache variant, and turns their results on one image into a
  P(AI) and a tri-state verdict (AI, real, inconclusive). `scripts/run_eval.py --pass <fusion
  id>` scores it from the passes' cached results without running any pass
  (`mpaid.eval.scoring.fuse`), caches the fused results under its own id and version, and adds
  tri-state metrics to its report (coverage, accuracy on decided images, fakes and real images
  called AI, fakes called real). The Mac's detection check covers default fusions like passes,
  and the leaderboard gives a fusion's license with its components' flags.
- Every committed report was re-scored from the cache at 1.1.0: no number changed. Files built
  for 1.0.0 (splits, tracks, leakage result) stay valid, since their SHA-256 is unchanged
  (`mpaid.benchmark.same_data`).
- Every pass was scored on `calib` (all three tracks), for fitting the fusion.

## Earlier session (2026-12-11, B-Free)

- Phase 5, step 4 (second detector): the `bfree` pass (issue #15). It is my own reimplementation
  of B-Free's inference: timm's DINOv2 ViT-B/14 with registers at 504 px, five native-resolution
  crops, small images tiled. The GRIP license forbids copying, so the weights archive is fetched
  at install time, pinned by SHA-256, and its checkpoint is read from inside the zip with
  `weights_only=True` (new `mpaid.weights.load_pickle_member`). It reproduces upstream's demo
  logits and matches upstream's code within 4.5e-5 on MPS; 99 ms per 256 px image, 478 ms per
  original file.
- On `val`, macro TPR at 1% FPR: robust 6.8% [6.0, 7.6], clean 12.4% [11.0, 13.4], metadata
  56.7% [55.3, 58.3] (DDA 62.5%, Community Forensics 73.3%). Near chance on the 256 px tracks
  (ROC-AUC 0.56-0.62), every one of whose images it tiles; weak on unseen families of the
  original files (32.0%). Its scores correlate most with DDA's (Spearman 0.70 on the original
  files), and it flags 8.3% of human art. It enters ungated as a new baseline. Details in
  `EXPERIMENTS.md`.
- Issue #87 opened for the next rank of `top15.md` (25, PatchCraft); `docs/CHECKLIST.md`
  regenerated with B-Free merged.

## Earlier session (2026-12-10, CuRe)

- Phase 5, step 4 (first detector): the `cure` pass (issue #10). It is a local port of CuRe: Meta's
  PE-Core L/14 at 336 px with CuRe's LoRA merged into the q and v projections, plus its
  128-dimensional subspace head. Upstream's test preprocessing (PNG to JPEG q96, resize, crop,
  JPEG q70) is reproduced without albumentations. Upstream's code is vendored unchanged in
  `third_party/cure/` for the equivalence test. Its P(AI) matches upstream within 7e-5 on MPS;
  139 ms per image.
- On `val`, with GenImage SD v1.4 excluded (CuRe's training set), macro TPR at 1% FPR:
  - robust track: 48.5% [46.7, 50.4], against 4.9% for DDA and Community Forensics on the same
    images;
  - clean track: 60.6%;
  - metadata track: 63.7%, below Community Forensics' 73.0%.

  Its calibration is poor (ECE 0.25-0.29), and its weakest families are Nano Banana, Ideogram,
  Recraft and FLUX. It enters ungated as a new baseline. Details in `EXPERIMENTS.md`.
- Issue #84 opened for the next rank of `top15.md` (24, SPAI).
- The README leaderboard's track header quotes the top row's image count, which is now CuRe's
  (genimage excluded). A harness PR should state the count per row or for the full pool.

## Earlier session (2026-12-10, reverse-SynthID)

- Phase 5, step 3: the `reverse_synthid` pass (issue #79, PR #80 closed). It calls
  reverse-SynthID's `detect_from_v4_codebook` with the v4 codebook. Both are fetched at install
  time and pinned; the codebook is read without unpickling anything. Rejected: real photos cropped
  to 1024 x 1024 match as often as Nano Banana images (34% against 44-45%). Averaged over 100
  Gemini images, the carrier phase is at chance. The 15.3% macro TPR on the `val` metadata track
  is an image-size shortcut. Details in `EXPERIMENTS.md`.
- Issue #81 opened for the next rank of `top15.md` (23, BusterX++).

## Earlier session (2026-12-09/10)

- Batch C, first part: download recipes for RAISE-1k (the 1,000 TIFFs listed in the form's
  `RAISE_1k.csv`, over plain HTTP, since the server has no HTTPS) and scmi30-iitrpr (50 'Random'
  photos from each of 30 phones, through the Kaggle API at version 2, with retries when it is
  rate-limited). Both are on disk with their SHA256SUMS pinned. They join the benchmark with
  batch C's other sets in benchmark 2.0.0.
- Treasure access was granted on 2026-12-10: 800 PNGs from each of 12 generators (9,600 images,
  25.6 GB, seed 0, `scripts/sources/treasure-2026.txt`) are on disk with their SHA256SUMS pinned.
  Nano-Banana-Pro and Seedream 4.0 files are 3-5 times larger than the plan assumed, so the
  download is about twice the planned 13 GB (open question 6, approved).
- Datasheets for RAISE-1k, scmi30-iitrpr and Treasure; their numbers are generated with the 2.0.0
  manifest.
- Wikimedia Commons phone photos (`mpaid.data.commons`, `docs/datasets/commons-phone-photos.md`):
  500 camera originals each from Apple, Google and Samsung phones of 2023-26, 7.46 GB, kept only
  when the EXIF `Software` tag is the phone's firmware (about 3,100 edited files left out), the
  license is CC0, CC BY or CC BY-SA, and no category suggests AI or people; at most 10 per
  uploader. The list in `scripts/sources/` pins each file by SHA-1 and holds its attribution.
  `scripts/ai_label_check.py` runs the `c2pa` and `unsigned_metadata` passes on every file: 8
  declare an AI edit (4 iPhone XMP, 4 Pixel C2PA) and 10 photos of 200 megapixels cannot be read,
  so 18 are left out of every split and 1,482 remain.

## Earlier session (2026-12-09, watermark)

- Phase 5, step 2: the `dwt_dct_watermark` pass (issue #8). It decodes the public
  `invisible-watermark` dwtDct marks of SDXL, FLUX.1 (diffusers) and Stable Diffusion 1 and 2,
  with a decoder vendored from `invisible-watermark` (MIT, decoding code only). A match scores
  0.97; anything else is an abstention. On `val` it scores only 2 original files, both NTIRE
  fakes with the SDXL mark: macro TPR 0.0% on every track, real FPR 0.0. A negative result, merged
  as a cheap high-precision signal for unedited SDXL and FLUX outputs.

## Earlier session (2026-12-09, unsigned metadata)

- Phase 5, step 1 (second half): the `unsigned_metadata` pass (issue #13). It reads unsigned AI
  labels from metadata fields only: IPTC DigitalSourceType and AI fields in XMP, the GB 45438
  AIGC label, generation parameters (A1111, ComfyUI, InvokeAI, Fooocus, NovelAI) and vendor EXIF.
  It scores fully 0.95, partly 0.80 or suspected 0.65, and abstains on anything else. On `val` it
  abstains on the clean and robust tracks. On the original files it scores 1,277 images, all
  fakes: macro TPR 11.9% [11.4, 12.4], Illustrious 83%, ERNIE 76%, Midjourney 39%, real FPR 0.0.
  NovelAI's signature check is deferred until a NovelAI image is in the benchmark.

## Earlier session (2026-12-09, C2PA)

- Phase 5, step 1 (first half): the `c2pa` pass (issue #12). It validates an embedded C2PA
  manifest offline against the vendored C2PA Trust List and scores only a signer's AI
  declaration (fully generated 0.95-0.99, partly 0.85-0.90); with no manifest, or one that declares
  no AI, it abstains. On `val` it abstains on the clean and robust tracks. On the original files it
  scores 1,040 images, all fakes: macro TPR 5.7% [5.4, 6.1], GPT Image 54%, Firefly 48%, real FPR
  0.0. New optional extra `provenance` (c2pa-python), installed by CI and `make install-ml`.

## Earlier session (2026-12-09)

- Phase 4 is done. With my OK, the GitHub Actions runner `mpaid-mac` (v2.338.2, SHA-256
  checked against the release notes) is registered on the Mac and runs as a LaunchAgent, with
  `MPAID_DATA_ROOT` and `LANG` in `~/actions-runner/.env`; fork pull-request workflows now need my
  approval. On GitHub, the replayed DDA v2 change (#64) got the gate's table from the Mac in 40 s
  and a red `ci-ok`; a pass-file change with no version bump (#65) passed and merged. Detection
  PRs of Phase 5 can now merge through the gate.

## Earlier session (2026-12-09)

- Phase 4, step 2: the detection check on the reference Mac. CI's new `changes` job decides
  whether a PR can change a score (it touches `src/mpaid/passes/`, `src/mpaid/fusion/` or
  `src/mpaid/image.py`, or has the label `detection`); if so, the `detection` job runs on the
  self-hosted runner `mac-mps`. For each default pass whose version changed, it scores `val`
  through the score cache, checks that the committed reports are the cache's, gates the pass
  against the base branch's version and posts the result on the PR; `ci-ok` requires it only for
  those PRs, and fork PRs never reach the Mac. Replaying the DDA v2 change (#57) on this branch
  gave the same verdict in 23 s from the cache. The leaderboard needs no job on `main`: the PR
  carries it (decision log). The runner itself is not registered yet: that is my step
  (`docs/ci/mac-runner.md`).

## Earlier session (2026-12-09)

- Phase 4, step 1: the license check of the locked Python dependencies. Each of the 47 packages
  of `uv.lock` has an entry in `registry/dependencies.yaml` with the license its metadata
  declares; `make test` fails when the lock, the registry and the installed metadata disagree, or
  when a license that is not wholly permissive has no flag. Only tqdm (MPL-2.0 AND MIT, through
  huggingface_hub) is flagged, as a weak copyleft used unmodified. Two packages that only install
  on Windows or Emscripten were entered from their PyPI metadata.

## Earlier session (2026-12-09)

- `make eval` now writes the gate's inputs (`scripts/run_eval.py --scores`): per pass and track,
  `$MPAID_DATA_ROOT/scores/<split>/<pass>@<version>[+<variant>]/<track>.parquet` with `image_id`
  and `score` for every image, the scores the report used with abstentions replaced by
  `--abstain-as`. `--pass <id>@<version>` reads an older version of a pass from the score cache
  only (the baseline side when a pull request bumps a pass) and fails on any cache miss. On the
  real cache, `--pass dda dda@2 --variant mps-fp32 --abstain-as 0.5 --scores` followed by
  `scripts/gate.py` reproduces the issue #57 verdict with no hand-written export. Usage is in
  `docs/PLAN.md` section 5. Infra only: no detection, metric or benchmark change.

## Earlier session (2026-12-09)

- DDA at the input's own size (issue #57) is rejected by the merge gate. Version 2 cropped
  256 px images to 252 x 252 and ran the model on an 18 x 18 patch grid instead of padding them
  with black. On `val`, robust track, macro TPR at 1% FPR is 4.9% for v1 against 4.7% for v2:
  change -0.2 [-0.9, +0.9] points. Stable Diffusion loses 3.5 points, and ECE rises from 0.140 to
  0.298. It helps only on the clean track, which is not gated (+1.8 [+0.5, +3.0]). `main` keeps
  v1. The code is on branch `pass/dda-native` (PR #58, closed), the gate output is in
  `results/experiments/`, and the lesson is in `EXPERIMENTS.md`. This is the first gate run on a
  real change; its inputs were exported from the score cache by hand, since `make eval` does not
  write them yet.

## Earlier session (2026-12-09)

- Phase 3 is done. DDA (DINOv2 ViT-L/14 with LoRA, Apache-2.0) runs as published: its LoRA is
  merged into the linear weights and it runs on timm's DINOv2, matching the upstream model within
  2.5e-5 in logit. On `val`: macro TPR at 1% FPR 4.9% [4.0, 5.7] on the robust track (Community
  Forensics 5.0%), 8.9% [7.8, 10.5] on the clean track (22.4%), 62.5% on the original files
  (`EXPERIMENTS.md`). Every clean and robust image is 256 x 256, which DDA's test transform pads to
  336 x 336 with black; running it at 252 x 252 instead was the next experiment (issue #57).

## Earlier session (2026-12-08)

- Phase 3, baselines: open question 3 decided (Community Forensics and DDA; AIDE stays a survey
  reference). Added the weights loader (`mpaid.weights`: fetched on request by
  `scripts/fetch_weights.py` into `<data root>/models/`, SHA-256 checked on every load; pickles only
  through `load_pickle`, `weights_only=True`), CPU-only PyTorch in CI, and the leaderboard
  generator. Community Forensics ViT-S/384 runs as published (it reproduces the upstream notebook's
  scores to four decimals) and is on the leaderboard: macro TPR at 1% FPR 5.0% [4.1, 5.8] on the
  robust track, 22.4% [20.7, 24.5] on the clean track (seen 32.7%, unseen 8.0%), 73.3% on the
  original files, where format shortcuts remain (`EXPERIMENTS.md`). The robust track's
  degradations defeat it even on GenImage SD 1.4.

## Earlier session (2026-12-08)

- Phase 3, step 4: the merge gate (`mpaid.eval.gate`, `scripts/gate.py`, `make gate BASELINE=...
  CANDIDATE=...`). Baseline and candidate are compared on `val`, robust track, through paired group
  resamples, each at its own 1% FPR threshold. Rules 2 and 3 needed a precise reading (decision
  log): a fake slice of 500+ fails when it loses over 2 points with its interval below 0; a real
  slice of 500+ fails when its FPR rises significantly and ends above 1%, so hard negatives already
  above the budget may not get worse. On the full `val` table the gate takes 1.6 s, and a paired
  +2.2-point change in the primary metric comes out at [+0.8, +3.8].

## Earlier session (2026-12-08)

- Phase 3, step 3: the score cache (`mpaid.cache`: SQLite in `$MPAID_DATA_ROOT/cache`, keyed by
  pass id, pass version, the SHA-256 of the bytes the pass saw, and a preprocessing id made of
  `mpaid.image.LOADER_VERSION` and a variant such as `mps-bf16`). `mpaid.eval.scoring` runs a pass
  over an evaluation table: cached results are found from the manifests' hashes without reading
  any image; misses are read from the derived tracks or the raw downloads, checked against their
  SHA-256, run and cached. An undecodable image is an abstention (`load error`), and a report must
  state the score that stands in for abstentions. `make eval` (`scripts/run_eval.py`) does this
  for the passes in `mpaid.passes.registry.DEFAULT`, which is empty until the baselines.
- Checked on real data with a toy pass: all 31,726 `val` robust images scored in 6 s, and in 0.1 s
  from the cache; with-metadata images read from the raw downloads match their manifest hashes.
  FiveK's 16-bit TIFFs open in Pillow's 8-bit RGB mode, so the loader decodes them (no
  abstention).

## Earlier session (2026-12-08)

- Phase 3, step 2: slicing and the evaluation runner. `mpaid.eval.slices` builds the table of a
  split and track from the manifests (no image read; `test_sealed` refused unless
  `MPAID_RELEASE_WORKFLOW=1`), with slices by family, seen/unseen, dataset, real source,
  hard-negative category, reference set and robust degradation. `mpaid.eval.runner` reads every
  slice at one threshold (1% FPR on the main pool's real images) and reports the primary metric
  (macro TPR at 1% FPR over families with at least 100 images; seen and unseen apart; also at 0.1%
  FPR), ROC-AUC, balanced accuracy, ECE, Brier, the reference sets' own AUC and every slice's TPR
  or FPR, with n, groups and 95% intervals. A random detector on `val` robust gives 1.1% [0.8, 1.4]
  macro TPR and AUC 0.501 [0.494, 0.509], as it should; a full report takes about 2 s.

## Earlier session (2026-12-08)

- Phase 3, step 1: metrics (`mpaid.eval.metrics`: ROC-AUC, operating threshold at an FPR budget,
  TPR at FPR, per-slice rates at one threshold, balanced accuracy, Brier, ECE, tri-state coverage
  and accuracy, all with per-image weights) and grouped bootstrap intervals
  (`mpaid.eval.bootstrap`: whole groups drawn per label, thresholds recomputed per resample,
  paired comparisons through one difference statistic). Ties at the threshold count as real, so a
  saturated detector cannot exceed the FPR budget by tying. 1,000 resamples of every family's TPR
  on a `val`-sized set take about a second. Definitions in `docs/PLAN.md` §5.

## Earlier session (2026-12-08)

- Froze benchmark 1.0.0, the end of Phase 2. The version rules are now in `mpaid.benchmark`: major
  when any number could change (batch C will make 2.0.0), minor for a new metric or slice on the
  same images, patch when no number changes. `scripts/freeze.py` records in
  `manifests/benchmark.json` the SHA-256 of the splits, the tracks and the leakage result, with the
  images per split; `make test` fails when they change without a new version. Rebuilding the tracks
  for the new version stamp reproduced every clean and robust image byte for byte (all 64,505 rows
  identical to 0.6.0); the leakage test was rerun.

## Earlier session (2026-12-08)

- Open question 7 decided: a split takes at most one image of a group (prompt siblings or duplicate
  cluster) per stratum; the rest of the group goes to `reserve` (`GROUP_CAP` in
  `mpaid.data.splits`). Benchmark 0.6.0: `train` 8,024, `calib` 23,205, `val` 33,276, `test_sealed`
  33,044 images. In `val`, the families that came in large groups gain most in effective n (EvalGEN
  families 11 -> 105, FLUX 141 -> 815, Nano Banana 262 -> 722); Stable Diffusion stays lowest for
  its size (303 of 982), from Synthbuster's chained near-duplicate clusters. Nine families have 500
  images or more (Wan, Firefly and ERNIE-Image fell below). Tracks rebuilt (64,505 images, 3,390 too
  small), leakage test rerun (passes: file level 0.50 on every split of both tracks; compression
  history 0.513 clean, 0.492 robust, lossless control 0.951), datasheets and split statistics
  regenerated.

## Earlier session (2026-12-08)

- Split statistics (`scripts/split_stats.py`, `docs/datasets/split-stats.md`, checked by `make
  test`): images per split, role and track; groups and Kish's effective sample size per slice; the
  95% half-width each `val` slice allows for a TPR (at 50%) or an FPR (at 1%); which slices reach
  the 500 images the merge gate checks; degradation slices of the robust track (real and fake
  shares match within a point); the original files' sizes and formats. `test_sealed` is not read.
- Findings. `val`'s main pool has 13,509 pixels-only real images, so TPR at 0.1% FPR rests on
  about 14 of them: reported, not gated on. GLIDE (Synthbuster, 256 px) has no image in the
  pixels-only tracks. Some families sit in a few large groups: EvalGEN has 20 seeds of each prompt
  for each of its five generators, so its four seen families' 260 `val` images each come from 12
  groups (effective n 11), and Synthbuster's near-duplicate clusters chain 14 prompts into one
  group; Stable Diffusion's effective n is 125 of 1,158, FLUX's 141 of 972, Nano Banana's 262 of
  1,848. A cap of one image per prompt and generator per split would fix most of it (open question
  7).

## Earlier session (2026-12-07)

- Datasheets for the 15 downloaded datasets, from `docs/datasets/_template.md`: composition,
  shortcuts and biases, contamination, labels, use in MPAID and personal data, written by hand; the
  header (from the registry) and the numbers (images per generator or source and split, formats and
  sizes per class, exclusions, tracks, checksums) generated by `scripts/datasheets.py` and checked
  by `make test`. Each registry entry links its datasheet. Index: `docs/datasets/README.md`.

## Earlier session (2026-12-07)

- Leakage test (`mpaid.data.leakage`, `scripts/leakage.py`, `results/leakage.json`). File level:
  an out-of-fold logistic regression on format, size, quantization tables, subsampling and
  metadata scores 0.89-0.99 ROC-AUC on the original files and 0.50 on every split of both tracks.
  Compression history: 1,418 pairs of the same never-compressed fake, one copy given a real
  photo's JPEG past (median quality 96, 10th percentile 75) at a real photo's size.
- The first run found a leak: on the clean track as built (benchmark 0.4.0), a classifier told
  which copy had the JPEG past at AUC 0.559 [0.544, 0.576] and 0.576 [0.559, 0.593] on two
  samples, above the 0.55 limit, almost all from earlier JPEGs at quality 85 or below. Changing the
  clean quality or size only nudged it (`EXPERIMENTS.md`). I chose to give every image of both
  classes one JPEG at quality 75 before the crop: 0.511 [0.495, 0.528] on the clean track and
  0.512 on the robust track, with the lossless control at 0.944 (the features do see a JPEG past
  when nothing masks it). Tracks rebuilt; benchmark 0.5.0.
- Fixed a numerical artefact in the classifier along the way: a column of identical values could
  have a tiny non-zero spread and turn rounding noise into a feature (clean train had read 0.472).

## Earlier session (2026-12-07)

- Decided open questions 1 and 4. The robust track is primary (merge gate and "best"); clean is the
  headline reference table. The clean track center-crops every image of both classes to a square,
  downscales it to 256 x 256, converts it to sRGB, drops all metadata and saves it once as JPEG
  quality 90. Images with a short side below 288 px are left out of both pixels-only tracks (so
  every image is downscaled by at least 8/9 and no earlier JPEG grid stays aligned). The source
  gap this closes: seen real photos are almost all JPEG with a median short side of 375 px, seen
  fakes 60% PNG at 1,024 px.
- Built both tracks for `train`, `calib` and `val` (`mpaid.data.tracks`, `scripts/build_tracks.py`):
  77,442 of 81,610 images, 2.5 GB in the data root. The 4,168 left out as too small are mostly small
  real photos (ImageNet- and LAION-sized) plus 779 small Synthbuster fakes; they stay in their split
  for the with-metadata track. Every hard-negative slice in `val` is still above 500 (human art
  drops to 1,006). The robust track adds a seeded chain per image (crop, resize, colour, blur or
  sharpen, noise, screenshot-like border, then one to three JPEGs at quality 50-95), recorded in
  `manifests/tracks.parquet` for slicing by degradation. `test_sealed` is not built; the release
  workflow will build it. Benchmark 0.4.0 (split rows unchanged).
- Resampling misaligns but does not erase the faint blocking of an earlier JPEG, so the clean
  track may still carry a trace of the real photos' compression history (the leakage test, above,
  found it and the quality-75 step fixed it).

## Earlier session (2026-12-07)

- Grew FiveK from 800 to 2,000 expert-C TIFFs (about 62 GB more, approved 2026-12-06; the first
  800 unchanged; now 103.7 GB). The face filter found faces in 419 of the 2,000 (21%), so the
  retouched-photo slice has 775 images in `val` and 806 in `test_sealed`, above the 500 the merge
  gate uses. Contact sheets of the new kept photos show no visible face; a few people seen from
  behind or the side remain. Benchmark 0.3.0. This settles open question 6.

## Earlier session (2026-12-06)

- Face filter for the photo sets that may show private individuals (`mpaid.data.faces`,
  `scripts/face_filter.py`, rule 9): YuNet (MIT, `registry/models.yaml` `yunet-2026may`, fetched
  into the data root and checked by SHA-256) at long sides 2048, 640 and 320 px, score >= 0.6.
  It found faces in 793 of 2,000 HDR+ photos and 163 of 800 FiveK photos. These photos and their
  near duplicates (958 rows) are excluded from every split; the files stay in the data root.
  Contact sheets of the kept photos show no visible face at thumbnail size. People seen from
  behind or far away remain. Many FiveK hits are false positives (animal faces, statues).
- HDR+ grew from 1,000 to 2,000 bursts (4.5 GB more; the first 1,000 are unchanged) so that its
  slice stays above 500 per split after the filter: 607 in `val`, 598 in `test_sealed`. FiveK's
  retouched-photo slice is now 306 and 331, below the 500 the merge gate uses (open question 6).
- Benchmark 0.2.0 (split membership changed). Hard negatives in `val`: 4,607, in six categories.
  `phone-photo` waits on batch C or Wikimedia Commons.
- OpenCV (`opencv-python-headless`, Apache-2.0) is in the new `data` extra, imported only by
  the face filter.


- Assigned splits (`mpaid.data.splits`, `scripts/make_splits.py`), benchmark version 0.1.0
  (`mpaid.benchmark.VERSION`; versions stay 0.x until the Phase 2 freeze at 1.0.0). Generator
  families are model lines. Unseen, so only in `val`/`test_sealed`: Nano Banana, GPT-Image,
  Seedream, Recraft, ERNIE-Image, Veo, Sora, Wan and the arena models (Aurora, Frames, Halfmoon).
  Seen: the 2023-24 generators plus Z-Image, Illustrious, HiDream, Lumina and newer versions of
  seen lines (FLUX.2, Midjourney 7, Imagen 4, Ideogram 3). DOCCI is the unseen real source; hard
  negatives, NTIRE and RRDataset are evaluation-only slices.
- Duplicate clusters and prompt siblings form groups that stay in one split; each group's split
  comes from a salted SHA-256 of its smallest image id, so adding batch C moves no existing group.
  Quotas per generator (or source) and dataset keep large sets from dominating, and real images
  are balanced against fakes.
- Result: `train` 10,609, `calib` 31,427, `val` 39,080, `test_sealed` 39,045, `reserve` 160,970
  (unused by this version), `excluded` 594. `val` has 27 families (11 unseen, 13,361 unseen fakes
  in `val`+`test_sealed`), 4,582 hard negatives and 6,002 reference images.
- Split definitions are a harness change: this PR has no detection code (`CLAUDE.md` rule 2).
  Neither open question 1 (primary track) nor 5 (NTIRE in `calib`) blocked it: NTIRE stays out of
  `calib`, and tracks are a later step.

## Earlier session (2026-12-05)

- Deduplicated the 15 manifests (`mpaid.data.dedupe`, `scripts/dedupe.py`). The perceptual hash
  alone over-matches: on simple pictures (one object on a plain or dark background) unrelated
  images, real and fake, fall within 2-4 bits. Candidate pairs within 10 bits are therefore
  confirmed on a pixel signature (32x32 grayscale correlation >= 0.93, 8x8 colour distance <= 20),
  which none of 12,739 cross-dataset real/fake candidate pairs passes and 66% of RRDataset's
  social-app re-encodes pass. Uniform images (degenerate hash) are dropped.
- Result: 594 rows dropped (578 exact copies, 57 uniform, some both), 281,131 kept; 18,121
  clusters, none mixing real and fake, 20 spanning datasets, the largest 102 copies of one file.
  The split step keeps each cluster in one split; prompt siblings come from `prompt_key`.
- Signatures (327 MB) live in `$MPAID_DATA_ROOT/derived/signatures/`; `manifest.read_images`
  reads images back from any container, which the harness will reuse.

- Built the manifests of the 15 downloaded datasets (`mpaid.data.manifest`,
  `scripts/build_manifest.py`): 281,725 images, one row each with location, label, generator, real
  source, hard-negative category, prompt key, SHA-256 and a 64-bit perceptual hash (bit-identical to
  `imagehash.phash` on the images I compared). Every image decoded; OpenFake's published per-image
  SHA-256 all matched.
- Exact duplicates: 281,147 distinct files; 316 groups of identical bytes, none with conflicting
  labels, 2 across datasets (ImageNet photos in both GenImage and OpenFake). Within datasets:
  Community Forensics 268, OpenFake 255, RRDataset 39, Hypersim 9, Synthbuster 4, DomainNet 1.
  Deduplication is the next step.
- Corrections from the data: RRDataset's test set has 50,999 images (the plan estimated about
  59,000); So-Fake-OOD's three shards hold 2,233 fully synthetic images; EvalGEN's `Flux` folder
  does not say which FLUX model (`flux.1`).
- Added `pyarrow` as a dependency (imported only where manifests are read or written), and exempted
  `manifests/*.parquet` from the 1 MB large-file hook (OpenFake's manifest is 7.4 MB; all 15 are
  19 MB).

- Downloaded batches A and B overnight: 15 datasets, about 222 GB, 3,500+ files. Every file
  matched its publisher's checksum where one is published (Hugging Face SHA-256, Zenodo and
  Google Cloud MD5); DomainNet, FiveK and Hypersim publish none, so their first-download SHA-256
  is what is pinned.
- RRDataset's Zenodo transfer stalled once at 0.5 GB (curl's two-minute low-speed limit tripped);
  rerunning the fetch resumed it from the partial file.
- FiveK's 800 expert-C TIFFs came to 41.5 GB, not the estimated 35 GB; the registry and the plan
  now say so.

## Earlier session (2026-12-04)

- Phase 2, step 1: checked about 40 candidate datasets on their own pages and APIs (Hugging Face
  file lists and Parquet footers, Zenodo records, landing pages). Kept 19: 6 pools of 2025-26
  generators, 4 of 2023-24 generators, 2 robustness references, 7 sources of hard negatives and
  recent phone photos. Plan: batch A 91.8 GB open, batch B about 134 GB over the 20 GB limit,
  batch C about 61 GB behind logins or forms.
- Found that Community Forensics' evaluation set is stored by generator, so its 11 commercial
  generators can be fetched alone (27 GB of 206 GB); that NTIRE 2026 has no per-image generator
  labels (an external robust reference only); and that Qwen-Image and HunyuanImage are only in
  gated sets (Treasure, AIGI-26).

Earlier the same day (Phase 1):


- Surveyed the nine families and the fusion and evaluation literature. Every link was opened and
  every license read on 2026-12-03/04; recorded commits were checked against the GitHub API and
  weights metadata against the Hugging Face API. No weights or datasets were downloaded.
- Found that arXiv 2602.07814, an out-of-the-box benchmark of 16 open detectors, is unreliable: its
  tables duplicate whole columns and its reference list is fabricated. No verdict rests on it.
- Reviewed the top 15 and decided:
  - no license rules a technique out; non-permissive and unlicensed assets are fetched at install
    time and flagged (`CLAUDE.md` rule 8);
  - the checklist is ordered by effort on this Mac first (`docs/PLAN.md` §7), which adds PROBE,
    RINE and ClipDet (#24 to #26) and re-scores the MLLM pass as its zero-shot model (2/4/2);
  - later the same day, replaced that order: every technique this Mac can run comes first, by
    expected value G x D / E. RINE and ClipDet move to ranks 21 and 22, and the four ranks above
    them without issues (OmniAID, FiSeR, an autoencoder-distance pass, Gemma 4) get #27 to #30;
  - DINOv3 may be used with each user's own access; the MLLM pass runs 8-bit on MLX; C2PA camera
    signatures are reported only; reverse-SynthID is used through its detection path only;
  - ranks 23 to 51 get an issue one at a time, as checklist items are merged or rejected;
  - every technique tried is tracked, whatever the result: its issue, an `EXPERIMENTS.md` entry
    and the Result column of `docs/CHECKLIST.md` (`CLAUDE.md`, "Tracking techniques");
  - the agent runs every repository command itself and asks me only for keys and logins
    (`CLAUDE.md` rule 11).
- Wrote the working rules into `CLAUDE.md` (rules 8, 11, 12 and 14, and the Git section).
- Merged #23 (working rules), #22 (checklist generator), the survey PRs #2 to #5, #6 (ranking and
  index) and the value-order PR.

## Next steps

1. ~~Let the `calib` scoring of `veritaspp` finish~~: done (2026-12-20). Its `calib` scores are in
   the score cache (benchmark 2.0.0 `calib`, unchanged since), ready for a later fusion: macro TPR
   at 1% FPR 44.0% [42.3, 46.0] robust, 62.6% [60.2, 64.5] clean (n = 23,885), 87.0%
   [86.0, 87.8] on the original files (n = 25,320). Keep running one heavy job at a time, never
   two model-loading or GPU jobs together, pilots included.
2. Then Phase 5, in this order:
   1. ~~the next fusion version on 2.0.0's `calib`~~: stacker v7 rejected (2026-12-20), stacker v2
      ships with v0.1.0;
   2. ~~the release workflow~~: done (2026-12-20, `docs/release.md`); rehearsed on `val`;
   3. ~~the `test_sealed` tracks~~: done (2026-12-20, benchmark 2.1.0); built by the release job;
   4. ~~the first `fresh` set~~: done (2026-12-20, benchmark 2.2.0, 570 images);
   5. ~~`mpaid scan`'s HTML report~~: done (2026-12-20, `mpaid scan --report FILE`).

   Then ask me before creating the v0.1.0 release (`CLAUDE.md` rule 11): approved 2026-12-20,
   without the official-benchmark comparisons, which come in a later release.
3. After the release, back to the techniques by expected value (`docs/CHECKLIST.md`, lowest backlog
   rank first): first AEROBLADE (rank 19, branch `pass/aeroblade`, its `calib` pilot to resume),
   then rank 20.
4. Track every technique as `CLAUDE.md` "Tracking techniques" says: status label and project
   Status at the start; an `EXPERIMENTS.md` entry for every run; at the end the Result link, the
   merged or rejected label, a closed issue, a regenerated `docs/CHECKLIST.md`
   (`uv run python scripts/gen_checklist.py`) and the issue for the next rank of `top15.md`.

## Blockers

None.

## Open questions

0. **Dataset downloads** (`docs/datasets/download-plan.md`, "Decisions for me" and batch C):
   batches A and B are approved (2026-12-04) and downloaded. Wikimedia Commons phone photos:
   decided on 2026-12-09, yes (about 1,500 recent phone originals, a data checklist item after
   the watermark pass). The images stay under the data root and are never committed or published
   in the repository; the repository gets only the manifest, the download script, the datasheet
   and per-file attribution (author and license, which CC BY and BY-SA require). Downloaded on
   2026-12-10: 1,500 photos (`docs/datasets/commons-phone-photos.md`). Batch C, as of
   2026-12-10: `hf auth login` done; the RAISE form filled in and RAISE-1k downloaded (1,000
   TIFFs); a Kaggle token in place and the 1,500 scmi30-iitrpr phone photos
   downloaded; Treasure access granted on 2026-12-10 and its 9,600 images downloaded (see
   question 6); AIGI-26 access granted on 2026-12-14 and its training split downloaded; of its test split, a
   fixed sample (question 12, decided on 2026-12-15).

1. **Which track is primary?** Decided on 2026-12-07: robust gates merges and defines "best"; clean
   is the headline reference table (`docs/PLAN.md` decision log).
2. **Reserve the PyPI name?** Deferred on 2026-12-09: reserve `mpaid` once the project works well,
   not before. It means publishing a placeholder release from my own PyPI account. (`mpaid` was
   free on 2026-12-03.)
3. **AIDE as a Phase 3 baseline.** Decided on 2026-12-08: Community Forensics and DDA are the
   baselines; AIDE stays a survey reference (`docs/PLAN.md` decision log).
4. **Clean-track normalization.** Decided on 2026-12-07: square crop, 256 x 256, sRGB, no metadata,
   one JPEG at quality 90 (`docs/PLAN.md` §4.4 and decision log).
5. **Evaluation-only data for calibration.** Decided on 2026-12-09: yes, the fusion and
   calibration models may be fitted on Deepfake-Eval-2024 and NTIRE 2026 data. Their images are
   still never redistributed, and their terms stay flagged in `registry/` and in reports
   (`docs/PLAN.md` decision log).

6. **Treasure's Nano-Banana-Pro and Seedream 4.0.** Decided on 2026-12-10: 800 of each, like the
   other 10 generators. Their files average 5.6 and 8.5 MB (the others 1.4-3.8 MB), so Treasure is
   25.6 GB instead of the planned 13 GB, over the 20 GB that needs my approval (`CLAUDE.md`
   rule 11).

7. **One image per prompt and generator in each split?** Decided on 2026-12-08: yes. A split takes
   at most one image of a group per stratum; the rest goes to `reserve` (`docs/PLAN.md` decision
   log, benchmark 0.6.0).

8. **The self-hosted runner on my Mac.** Done on 2026-12-09: the runner `mpaid-mac` is set up
   and fork workflows need my approval. To remove it, see `docs/ci/mac-runner.md`.

9. **How is a fusion gated?** Decided on 2026-12-12: option (b), benchmark 1.2.0 (`docs/PLAN.md`
   §5 and decision log). The question as asked: the gate scores only the robust track
   (question 1). On it, no fusion of the current passes can beat CuRe by a significant margin: CuRe is
   the only pass well above chance on 256 px images, and even a regression fitted on that track
   alone gains 0.2 points on `calib`. On the original files the stacker gains 17 points.
   Options:
   - (a) Keep the gate as it is. The fusion waits until a pass improves the robust track; the
     system's best detector stays CuRe alone.
   - (b) A rule for fusions, fixed before any refit, in a harness PR (benchmark 1.2.0): the
     paired change is above -0.5 points (non-inferiority) on the robust and clean tracks, rules
     2-4 hold on both, and the metadata track improves significantly. A second version then uses
     the passes' input-size evidence (DDA's `padded`, B-Free's `tiled`), so that it does not
     lose on small images, and is evaluated once.
   - (c) Make the original files the primary track. That would undo question 1.

10. **Should the fusion gate also check slices on the original files?** Decided on 2026-12-13: option
    (a), benchmark 1.3.0 (`docs/PLAN.md` §5 and decision log). The question as asked: the gate only
    asks that macro TPR improves there. Stacker v3 showed the gap: FSD raises it from 85.4% to
    93.8%, and raises the false positives on real screenshots from 0% to 18.6%.
    Options:
    - (a) Recommended. Rules 2 and 3 also apply to the original files, in a harness PR (benchmark
      1.3.0): no fake slice of 500 or more loses over 2 points, and no real slice rises
      significantly above the 1% budget. FSD then stays out until the fusion can tell where it
      fails.
    - (b) Keep the gate, and submit a version with FSD alone. It would very likely pass, at the
      price of about one real screenshot in five called AI.
    - (c) Only rule 3 on the original files: protect real images, and let a fusion trade one
      generator for others (Recraft loses 12 points in version 3).

11. **May Smaug get one try at the fusion gate?** Decided on 2026-12-14: yes, option (a); version 4
    then failed the gate on rule 3. The question as asked: on `calib`'s original files Smaug lifts
    stacker v2 by 4.3 points [3.8, 5.0] of TPR at 1% FPR, and by 0.4 [0.2, 0.6] without OpenFake's
    fakes, which it may have been trained on. The rule fixed beforehand asked for 0.5 in both.
    - (a) Recommended. One fusion with Smaug on large inputs, evaluated once on `val`: it must pass
      the gate, and its gain must also be significant without OpenFake's fakes.
    - (b) Keep the rule: Smaug stays out on large inputs.

12. **How much of AIGI-26's official test split to fetch?** Decided on 2026-12-15: option (a), a
    fixed sample (`docs/PLAN.md` decision log), fetched as its own data item. The question as
    asked: it is 240,540
    PNGs, 289.6 GB; about 150 GB are free on the disk. It is used by the release reports only
    (`docs/PLAN.md` §5), so nothing waits for it before the release.
    - (a) Recommended. A fixed random sample of 300 real and 300 AI images from each of the 26
      generators: 15,600 PNGs, about 19 GB. Accuracy would be known within about 4 points per
      generator and 1 point overall. The report would say that it is a sample.
    - (b) The whole split, on an external disk: exact comparability with published numbers, but
      days of scoring for each release.

13. **How is a fusion gated when it only changes small images?** Decided on 2026-12-14: option (a),
    benchmark 1.4.0 (`docs/PLAN.md` §5 and decision log), before the version it concerns is fitted
    or scored on `val`. The question as asked: the fusion gate (question 9) asks for a significant
    gain on the original files, and only for no loss on the two 256 px tracks, because no fusion
    could gain there at the time. Reading Smaug on small inputs gains about 6 points there on
    `calib`, robust track included, which is the primary metric. But only 4.7% of the fakes in
    `val`'s original files are small, so a significant gain there is unlikely whatever its worth.
    Versions 3 and 4 failed on other rules, so no option changes their outcome. Options:
    - (a) Recommended: the significant gain may be on the robust track **or** on the original files,
      with no loss (-0.5 points) on the other tracks, and rules 2 to 4 as they are. A harness PR,
      benchmark 1.4.0, merged before version 5 is scored on `val`.
    - (b) Keep the gate as it is, and give version 5 its one try under it. It will probably fail
      rule 1 on the original files, even if it gains on the primary metric.
    - (c) Wait for a version that also gains on large inputs, after benchmark 2.0.0 adds degraded
      large real photos to `calib`.

14. **Can Google's own SynthID check be used?** Decided on 2026-12-16: only by hand. There is no
    API that reports SynthID: Google Cloud's Verify AI API (allowlist, generally available for
    images since 2026-12-10) returns a general AI likelihood and forbids probing; the SynthID
    Detector portal is manual, with a daily quota, and its terms bar automated use, as does rule
    7. I check a fixed kit of 40 images by hand in the portal, with predictions sealed first
    (issue #125); 10 done, all as predicted.
15. **How does FiSeR's bank reach people who do not have the datasets?** Decided on 2026-12-18:
    option (a); the bank is published and fetched, as FiSeR v2 (open question 16). MPAID
    detects without the benchmark's datasets, but FiSeR votes among 8,263 embeddings of `train`
    images, built on this Mac (36 MB). A fusion that reads FiSeR would need that bank. Its images
    come from eight datasets: five allow redistributing derived data under their own
    non-commercial terms (Community Forensics eval, EvalGEN, OpenFake, So-Fake, Synthbuster); three
    do not or only with conditions (RAISE-1k, Treasure, GenImage SD v1.4 with ImageNet's reals).
    Options: (a) rebuild the bank from the five (a new FiSeR version, re-scored on `calib` and
    `val`) and publish it, with attribution, in a Hugging Face dataset repository of mine, fetched
    by `mpaid fetch` pinned by SHA-256; (b) the same bank as an asset of a GitHub release of this
    repository; (c) keep FiSeR out of the default fusion, as a benchmarked pass that needs the
    datasets. Recommended: (a).
16. **Does FiSeR v2 replace v1 although it fails the merge gate?** Decided on 2026-12-18: option
    (a), recorded in `results/gate-exceptions.json`, which CI reads (`docs/PLAN.md` §5). V2's bank
    (the five shareable sources, 7,123 embeddings) is published; v1's cannot be. On `val` v2
    scores 55.1% / 81.6% / 78.9% (robust / clean / original files) against v1's 55.5% / 82.9% /
    80.1%: -0.5 [-1.4, +0.2] points on the robust track, so it fails rule 1 (a gain is required);
    rules 2 to 5 pass. FiSeR is in no fusion on `main`, so MPAID's default results do not change
    either way. Options: (a) merge v2 as a recorded exception to rule 1, because v1 cannot run
    outside my Mac; (b) keep v1 as the benchmarked pass and add v2 as a separate pass for the
    profiles; (c) do not merge v2, and leave FiSeR out of everything people can download.
    Recommended: (a).

## Environment (verified 2026-12-03)

- MacBook Pro, Apple M5, 24 GB unified memory, macOS 26.5.2; ~632 GiB free on the internal SSD.
- uv 0.13.10; development Python 3.12.16 (3.11 to 3.15 installed); PyTorch 2.15.0 with MPS: a bf16
  matmul runs on `mps` (`uv run mpaid info --check`).
- gh 2.106.0, logged in as ArthurWarlop (scopes: repo, workflow, read:org, gist, project; `project`
  checked 2026-12-04).
- Data root: `~/mpaid-data` (not created yet; Phase 2 creates it). No remote mirror.
