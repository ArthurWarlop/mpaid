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

### 2027-01-01: SynthID detector v0.4, JPEG on wide images, and its held-out test (issue #125)

- **Hypothesis:** v0.3 finds over 90% of square design images after JPEG 75 but 14 to 18% of wide
  ones, because its JPEG filter was learned on square images only. A filter that fits wide images
  should close most of that gap.
- **Technique / issue:** [#125](https://github.com/ArthurWarlop/mpaid/issues/125);
  [detector PR #8](https://github.com/ArthurWarlop/SynthID-AI-Watermark-Detector/pull/8).
- **Config:** outside the benchmark; nothing from `val` or `test_sealed` was used to design or tune.
  Learned from the looking half of kaupane-nano-banana-pro-gen (537 PNGs at 1408 x 768), measured
  on its scoring half. Thresholds by the same fixed rule on the same 1,450 real and 320 other
  images. Held-out test: saunakss-nano-banana-1500, new to this work, 528 of its 1,044 unique
  images; negatives are 300 real photos and 112 images of three other generators from the v0.2
  held-out test (`val`, seen), cropped to 1376 x 768 or 1408 x 768. The protocol was committed with
  the frozen detector (`3323d45`) before any score.
- **Found in design:** the `google-b` pattern has two parts. One stretches with the image. The other
  sits at fixed pixels from the top-left corner at any size: between the square and the 1408 x 768
  JPEG averages (RGB), the unstretched match is the stronger (PCE 2,772 against 715).
- **Variants,** JPEG 75, share above z 3.95 (%; 1408 x 768, n = 200 / other wide sizes, n = 63):

  | Variant | 1408 x 768 | Other wide |
  |---|---:|---:|
  | v0.3 | 17 | 13 |
  | Square filter stretched, read on the native pixel grid | 28 | 16 |
  | Same, with the noise measured at 1408 x 768 | 27 | - |
  | Filter learned at 1408 x 768 only | 84 to 86 | 11 |
  | Square filter in both placements | 53 | 46 |
  | Parts separated with 2048 px averages | 43 | 38 |
  | Parts separated by joint least squares | 85 | 8 |
  | **Both averages in both placements (v0.4)** | **92** | **60** |

  Both placements in the phase-only search as well was **negative** at other wide sizes (JPEG 95
  then crop 57 -> 44), so that search keeps the stretched placement only. Chosen on the looking
  half, confirmed once on the scoring half.
- **Results, design** (Wilson 95% intervals, %): JPEG 75 at 1408 x 768 (n = 150) 18.0 -> 91.3
  [85.7, 94.9]; other wide sizes (n = 63) 14.3 -> 57.1 [44.9, 68.6]; Pro images stored as JPEG, as
  they are (n = 39) 38.5 -> 87.2 [73.3, 94.4]. JPEG 95 then crop at 1408 x 768 65.3 -> 91.3. Every
  condition at most 0.8% of real images and 0.9% of other generators. Thresholds: z 3.95 -> 4.05,
  PCE unchanged.
- **Results, held out** (Wilson 95% intervals, %; v0.3 on the same images in brackets):

  | Images | n | none | crop | JPEG 75 | half | screenshot | JPEG 95 |
  |---|---:|---:|---:|---:|---:|---:|---:|
  | All watermarked | 528 | 68.8 [64.7, 72.6] (68.4) | 50.2 [45.9, 54.4] (49.4) | 23.1 [19.7, 26.9] (20.5) | 69.7 [65.6, 73.5] (69.3) | 59.3 [55.0, 63.4] (58.1) | 39.6 [35.5, 43.8] (39.6) |
  | Wide PNG | 132 | 95.5 [90.4, 97.9] (93.2) | 87.9 [81.2, 92.4] (85.6) | 21.2 [15.1, 28.9] (6.8) | 92.4 [86.6, 95.8] (91.7) | 93.9 [88.5, 96.9] (91.7) | 47.7 [39.4, 56.2] (40.9) |
  | Wide JPEG | 150 | 86.0 [79.5, 90.7] (84.7) | 83.3 [76.6, 88.4] (82.7) | 5.3 [2.7, 10.2] (3.3) | 85.3 [78.8, 90.1] (84.0) | 85.3 [78.8, 90.1] (84.0) | 24.0 [17.9, 31.4] (28.0) |
  | Square JPEG | 150 | 66.0 [58.1, 73.1] (67.3) | 14.7 [9.9, 21.2] (14.7) | 54.0 [46.0, 61.8] (58.7) | 72.0 [64.3, 78.6] (72.7) | 37.3 [30.0, 45.3] (36.7) | 69.3 [61.5, 76.2] (71.3) |
  | Other sizes | 96 | 9.4 [5.0, 16.9] (10.4) | 2.1 [0.6, 7.3] (2.1) | 5.2 [2.2, 11.6] (6.2) | 10.4 [5.8, 18.1] (10.4) | 5.2 [2.2, 11.6] (5.2) | 6.2 [2.9, 13.0] (6.2) |
  | Real photos | 300 | 0.0 [0.0, 1.3] | 0.3 [0.1, 1.9] | 0.3 [0.1, 1.9] | 0.0 [0.0, 1.3] | 1.0 [0.3, 2.9] | 0.0 [0.0, 1.3] |
  | Other generators | 112 | 0.0 [0.0, 3.3] | 0.9 [0.2, 4.9] | 0.0 [0.0, 3.3] | 0.0 [0.0, 3.3] | 0.0 [0.0, 3.3] | 1.8 [0.5, 6.3] |

  Paired against v0.3 (sign test): JPEG 75 gains 31 and loses 17 (p = 0.06); on wide PNGs 24 and 5
  (p = 0.0005). JPEG 95 then half gets worse: 3 gained, 17 lost (p = 0.003). Square JPEGs lose 7 of
  150 at JPEG 75, from the higher z threshold.
- **Why it did not carry over** (looked at after scoring, nothing changed): the average of 119 of
  the new 1408 x 768 PNGs matches the stretched part (PCE 29,377) at about 0.24 of the design
  strength, and shows no fixed part (PCE 31, against 39,566 for 119 design images).
- **Gate:** **no level reached** (level 1 needs 95% as stored, level 2 needs 80% after each edit;
  level 3 cannot be tested on this set). MPAID does not wrap it as a pass yet.
- **Lesson:** a second part of a pattern learned from two sources can belong to those models, or to
  how they were served, and not to the watermark. Check that every part of a template shows up in
  the average of an independent source before building on it. This set is now seen.

---

### 2026-12-20: Stacker v7, unusual real images weighted up and held out (rejected by the fusion gate)

- **Hypothesis, rules:** the entry below, written and tagged (`rules/stacker-v7-2026-12-20`)
  before any fit.
- **Config:** `scripts/choose_stacker_v7.py` on 2.0.0's `calib` (80,005 rows over the three
  tracks, GenImage SD v1.4 left out; measures:
  `results/experiments/2026-12-20-stacker-v7-calib.json`); the chosen design fitted by
  `scripts/fit_fusion.py`, evaluated once on `val` (three tracks), and gated against stacker v2
  with `scripts/gate.py --fusion --exclude genimage-sd14-test --runtime 291.802 543.043`
  (`results/experiments/2026-12-20-stacker-v7-gate.json`). Benchmark 2.0.0; paired 95% intervals
  from 500 (`calib`) and 1,000 (`val`) group resamples. The fitted code, parameters and reports
  are kept as tag `rejected/stacker-v7-2026-12-20`, not merged.
- **Choice on `calib`** (out of fold; TPR over all fakes at each design's own 1% FPR threshold,
  version 2's design 48.1% robust, 64.1% clean, 90.3% on the original files):
  - **Small inputs: no change.** Every candidate with FiSeR or Smaug gained (CuRe + FiSeR +19.3
    points robust [17.9, 20.6]; CuRe + Smaug +7.0 [5.2, 8.3]) and failed rule 2 on human art,
    in sample and held out (version 2 3.3%; CuRe + FiSeR 7.5% at m = 1, 7.3% at m = 16; CuRe +
    FiSeR + Smaug 9.8%); FiSeR's candidates also on RRDataset's reals (3.3% to 6.3-6.6%).
    Weighting the hard real sets up (m = 4, 16) moved those rates by half a point at most.
  - **Large inputs:** FiSeR alone failed on RRDataset's reals held out (4.5% to 6.4-9.1%); every
    Smaug design was admitted. Chosen by the rules: version 2's passes + FiSeR + Smaug, m = 1,
    96.1% (+5.8 [5.2, 6.4]; +2.7 [2.4, 3.3] with OpenFake's fakes left out). Version 2's passes
    + Smaug reached 95.1%, more than 0.5 points below.
- **Results** (`val`; stacker v7 against v2, GenImage SD v1.4 left out; n = 42,683 / 42,683 /
  44,419):

  | Track | Stacker v2, % | Stacker v7, % | Change [paired 95% CI], points | Failed checks |
  |---|---|---|---|---|
  | Robust | 49.3 | 49.4 | +0.1 [+0.0, +0.5] | rule 5 (543 against 292 ms, x1.86) |
  | Clean | 61.9 | 61.9 | +0.0 [+0.0, +0.0] | none |
  | Original files | 87.1 | 96.7 | +9.6 [+7.5, +10.8] | rules 2 and 3 |

  - Its own reports: 49.5% [47.6, 51.2] robust, 62.1% [60.5, 63.6] clean, 96.8% [96.2, 97.2] on
    the original files.
  - Original files, real slices that rose above the budget (rule 3): AIGI-26's reals 3.7% to
    10.1% (+6.3 [+4.3, +7.9], n = 1,500), NTIRE 2026's 5.5% to 9.0%, RRDataset's 0.8% to 3.0%,
    LAION's and Community Forensics' 0.4% to 1.0% (n = 2,301). Fake slice lost (rule 2):
    DALL-E 96.8% to 94.4% (-2.5 [-4.3, -1.0], n = 726).
  - Better than v2 on the original files: WikiArt 28.0% to 23.3%, phone photos 2.8% to 1.0%,
    retouched photos 1.2% to 0.3%, DOCCI 2.0% to 1.6%; Recraft +12.4 points.
- **Gate:** **rejected** (rules 2 and 3 on the original files, rule 5 on the robust track; the
  rules accepted Smaug's extra time only with a 2-point gain on the primary metric, which stays
  level since small inputs did not change). Stacker v2 stays the default for v0.1.0. By the rules,
  no variant of this version is tried on `val`.
- **Lesson:**
  - Weighting the unusual real images up does not work with this design: a logistic regression
    on two to five logits cannot push down the images one pass is confidently wrong about
    without giving up that pass. A design that could would need a non-linear combination or a
    feature that tells those images apart.
  - Holding a real set out of the fit did not predict `val`. On `calib`, RRDataset's reals held
    out were not flagged more by the chosen design; on `val`, RRDataset's reals rose from 0.8%
    to 3.0%, and AIGI-26's and NTIRE's reals, never in a fit, rose most. The large-input gain of
    Smaug and FiSeR comes with false positives on real sources `calib` does not have, as with
    versions 4 and the ladder's `large` and `xlarge`.
  - Four fusions in a row (versions 4 and 7, the `large` and `xlarge` rungs) gained on the original
    files and failed on the same kinds of real images. Stacker v2 ships with v0.1.0; the next
    fusion attempt comes after the release, and needs real images from more sources in `calib`
    or a design that is not a weighted sum.

---

### 2026-12-20: Stacker v7, unusual real images weighted up and held out (rules only)

- **Hypothesis:** every stronger fusion so far (versions 3 to 6, the `large` and `xlarge`
  profiles) gained on fakes but ranked unusual real images (paintings, renders, computational
  photos, RRDataset's real photos) above the 1% threshold more often than version 2, and failed
  on them. Two changes target that directly. First, the fit gives `calib`'s unusual real images
  (human art, phone photos, RRDataset's reals) more weight, so the regression learns to keep them
  low. Second, a design is admitted only if the real sets it was not fitted on stay as rarely
  flagged as under version 2: each set is held out of a refit in turn, a stand-in for a real source
  `calib` does not have. Part of FiSeR's and Smaug's gain should survive both.
- **Technique / issue:** roadmap step (Phase 5, the fusion before the release), no technique
  issue. Follows the lessons of version 6 (rejected on `calib`) and of the ladder-rung gate
  (rejected on `val`), both 2026-12-18.
- **Written before** any fit of this version. FiSeR's and Smaug's `calib` scores were read for
  version 6 and the ladder (entries below); weighted and held-out fits were never run.
- **Rules:**
  - **Fit** on 2.0.0's `calib` only, GenImage SD v1.4 left out, all three tracks, with version 2's
    regression, folds, class balance, regimes (small and large inputs, routed by DDA) and Platt
    scaling. Every number below is read on `calib`, out of fold.
  - **Hard real sets:** `calib`'s human art, phone photos and RRDataset's real images (on the
    robust track 756, 600 and 1,496 images; on the original files 1,000, 600 and 1,500).
  - **Candidates**, per regime: a pass set and a weight m in {1, 4, 16} for the hard real sets.
    Each hard real image weighs m times an ordinary real image of its track, and the real class is
    then rescaled so that it weighs as much as the fakes, as in version 2.
    - Small inputs: CuRe (version 2); CuRe + FiSeR; CuRe + Smaug; CuRe + FiSeR + Smaug.
    - Large inputs: Community Forensics + CuRe + DDA (version 2); the same + FiSeR; + Smaug;
      + FiSeR + Smaug.
    - Version 2's design is the version 2 set with m = 1. FiSeR is version 2.
    - Not candidates: Veritas++ (a 27 GB download that runs only on Apple silicon; it may join a
      larger profile later), Qwen3-VL and OmniAID (no `calib` scores), and B-Free, nonescape mini
      and PatchCraft (they added nothing to the ladder once FiSeR was in).
  - **Measures**, each against version 2's design in the same regime, with paired 95% intervals
    from 500 group resamples; the operating threshold is each design's own 1% FPR on the main
    pool's real images of the track:
    - **TPR** over all fakes;
    - **in-sample FPR** of each hard real set;
    - **held-out FPR** of each hard real set: the design is refitted without that set, which is
      then scored by the refit and read at the refit's own threshold. Version 2's design gets the
      same treatment.
  - **Admission:**
    1. gain: small inputs at least +1 point of TPR on both 256 px tracks, intervals above 0;
       large inputs at least +0.5 points on the original files, interval above 0;
    2. for each hard real set, neither its in-sample nor its held-out FPR change has an interval
       entirely above 0, on the robust track for small inputs and on the original files for large
       ones;
    3. a design that reads Smaug also passes rule 1 with OpenFake's fakes left out of fit and
       measure.
  - **Choice:** per regime, the admitted design with the highest TPR on the robust track (small)
    or the original files (large). Within 0.5 points, fewer passes first, then the smaller m. No
    design admitted: version 2's design for that regime. If neither regime changes, there is no
    version 7.
  - **Verdict threshold with a margin for unseen sources:** as the ladder's (each hard real set
    held out of a refit in turn; the AI threshold is the highest of their 1% thresholds and the
    usual one). It changes verdicts, not the ranking the gate reads.
  - **One evaluation on `val`**, of one version. It becomes the default only if the fusion gate
    passes (`docs/PLAN.md` section 5) against stacker v2 at benchmark 2.0.0, GenImage SD v1.4
    left out on both sides, and, if it reads Smaug, the robust-track gain is also significant with
    OpenFake's fakes left out. Rule 5 (runtime): if Smaug is chosen, its extra time is accepted
    beforehand only if the primary metric gains at least 2 points.
  - If it fails, version 2 stays the default for v0.1.0, and no variant of this version is tried
    on `val`.
  - WikiArt, DomainNet art, renders, computational photos, the Commons phone photos, DOCCI, NTIRE
    and AIGI-26 are in no fit: `val`'s answer on them is the one that counts for new sources.

---

### 2026-12-19: Veritas++ on `val`, its verdict read without its reasoning (issue #141)

- **Hypothesis:** Qwen3-VL-8B trained for AI-image detection ranks AI images far better than the
  same model zero-shot (`qwen3_vl`), even when its verdict is read without its reasoning.
- **Technique / issue:** [#141](https://github.com/ArthurWarlop/mpaid/issues/141), checklist
  rank 18 (variant of #21); PR: the Veritas++ pass. Rules: the design entry below, written first.
- **Config:**
  - Pass `veritaspp` v1 (variant `mlx-fp32act`): `EricTan7/VeritasPP` at `22ba6c6` (Apache-2.0),
    converted locally to 8-bit MLX with float32 activations; upstream's system prompt and
    question; the assistant turn prefilled with `<answer>`; P(AI) is P("fake") against P("real")
    in the next token. Image area clamped to [256 x 256, 512 x 512], as `qwen3_vl`.
  - The upstream config is in transformers 5's layout; the conversion reads it rewritten to
    mlx-vlm 0.8.5's (same values). Two conversions were byte-identical; their SHA-256 are pinned.
    The bf16 comparison was dropped before any score (it needs 18 GB, which did not fit).
  - Median 0.67 s per clean image; the original-files track ran at 0.8 to 1.0 image/s.
  - Benchmark 2.0.0, `val`, all three tracks, evaluated once; no fusion. Training data (Qwen3-VL
    pretraining; SynthScars, HydraFake and others for Veritas++) cannot be matched to MPAID's
    sources: nothing is excluded, and every number is flagged.
- **Reasoning check** (`calib`, clean track, main pool, 100 real and 100 AI images, seed 0;
  `results/experiments/2026-12-18-veritaspp-reasoning-check.json`):

  | Reading | ROC-AUC [95% CI] | Real called real | AI called AI | Median time |
  |---|---|---|---|---|
  | Verdict token after a prefilled `<answer>` (the pass) | 0.912 [0.865, 0.952] | 99% | 53% | 0.67 s |
  | Greedy reasoning (480 tokens on median), then the verdict token | 0.886 [0.835, 0.930] | 100% | 55% | 36 s |

  The two agree on 96.5% of the images at 0.5; the paired difference in ROC-AUC is +0.026
  [-0.009, +0.062] (2,000 resamples within each label). Every reasoning ended with an answer
  tag, in at most 636 tokens.
- **Results** (`val`; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main
  pool's real images, per track):

  | Metric | Robust [95% CI] | Clean [95% CI] | Original files [95% CI] |
  |---|---|---|---|
  | **Macro TPR at 1% FPR**, % (n = 29,175 / 29,175 / 30,144) | 48.2 [46.7, 49.7] | 63.2 [61.5, 65.7] | 82.4 [81.0, 83.6] |
  | Same, `qwen3_vl` (zero-shot, same backbone), % | 30.7 [29.1, 31.9] | 52.7 [51.0, 54.2] | 72.4 [71.3, 73.4] |
  | Macro TPR, unseen families, % (n = 22,910 / 22,910 / 23,696) | 50.0 [48.2, 51.9] | 64.4 [62.5, 67.1] | 81.2 [79.3, 82.8] |
  | Macro TPR at 0.1% FPR, % (same n) | 33.4 [31.2, 38.2] | 44.9 [41.1, 49.6] | 63.7 [59.8, 68.2] |
  | ROC-AUC (n = 29,316 / 29,316 / 30,285) | 0.845 [0.840, 0.850] | 0.903 [0.899, 0.907] | 0.974 [0.973, 0.976] |
  | ROC-AUC, NTIRE 2026 (n = 2,735 / 2,735 / 3,000) | 0.667 [0.647, 0.687] | 0.783 [0.767, 0.800] | 0.836 [0.821, 0.849] |
  | ROC-AUC, RRDataset (n = 2,740 / 2,740 / 3,000) | 0.753 [0.734, 0.772] | 0.848 [0.834, 0.862] | 0.882 [0.870, 0.894] |
  | ROC-AUC, AIGI-26 (n = 3,000 each) | 0.731 [0.711, 0.751] | 0.808 [0.792, 0.825] | 0.877 [0.863, 0.889] |
  | Threshold at 1% FPR (P(fake)) | 0.488 | 0.590 | 0.606 |
  | ECE | 0.193 | 0.128 | 0.067 |

  - Third single detector on the robust track, after FiSeR (55.1%) and CuRe (49.3%); second on
    the clean track, after FiSeR (81.6%); second on the original files, after Smaug (83.1%), level
    within the intervals. 17.5, 10.5 and 10.0 points above the zero-shot model with the same
    backbone.
  - Unlike the zero-shot model, its own answer is nearly calibrated on real images: the 1% FPR
    threshold sits at P(fake) = 0.49 on the robust track (0.996 for `qwen3_vl`).
  - Unusual real images at that threshold, robust track: renders 22.2% [18.7, 25.9] and DomainNet
    art 20.9% [17.7, 24.8] (n = 743, 1,123); computational photos 0.5%, phone photos 0.9%,
    WikiArt 1.6%.
  - Stable Diffusion is its worst family (15.4%, 27.4% and 81.1%, n = 982), as for `qwen3_vl`;
    Illustrious (94.0% robust) and Wan (76.2%) are its best.
  - By degradation on the robust track: one JPEG 47.2%, three JPEGs 38.9%, resize 38.2%, crop
    34.3% (n = 4,451 to 5,911).
- **Gate:** not applicable: a new pass, with no version on `main` to compare it with. It enters
  outside the fusion; its `calib` scores are being computed for the next fusion's ablation. It
  needs 13 GB of memory, Apple silicon and 27 GB of disk (the bf16 weights and their 8-bit
  conversion), so it would be for a profile beyond `xlarge`.
- **Lesson:**
  - Detection training of an MLLM is worth 10 to 18 points over the same backbone zero-shot, and
    the verdict does not need the reasoning: reading one token after a prefilled `<answer>` ranks
    as well as 480 tokens of reasoning, 54 times faster.
  - Its errors on real images are renders and stylized art, the same unusual reals that kept the
    profiles out of the default; a fusion that adds it must be checked on those slices first.

---

### 2026-12-18: Veritas++ (Qwen3-VL-8B tuned for detection), design (rules only)

- **Hypothesis:** the same Qwen3-VL-8B as the zero-shot `qwen3_vl` pass, trained for AI-image
  detection (on-policy distillation and RL), should rank AI images far better than the zero-shot
  model (30.7% macro TPR at 1% FPR on the robust track), if its verdict survives being read
  without its reasoning.
- **Technique / issue:** [#141](https://github.com/ArthurWarlop/mpaid/issues/141), checklist
  rank 18 (variant of #21). <https://github.com/EricTan7/VeritasPP> at `9a1f00b` (Apache-2.0,
  nothing copied); weights `EricTan7/VeritasPP` at `22ba6c6` (Apache-2.0, bf16, 17.5 GB), pinned
  by SHA-256.
- **Written before** any image was scored by Veritas++.
- **Rules:**
  - **Pass `veritaspp` v1** (variant `mlx-fp32act`): the weights converted locally to 8-bit MLX
    (mlx-vlm `convert`, affine, groups of 64), activations in float32, as `qwen3_vl`; the same
    image cap (area between 256 x 256 and 512 x 512) and abstention below a 32 px side. Prompt:
    upstream's system prompt and question ("Is this image real or fake?") verbatim, through the
    model's chat template (identical to `qwen3_vl`'s).
  - **Score, read without reasoning:** the assistant turn is prefilled with `<answer>`, and P(AI)
    is the probability of "fake" against "real" in the next token (`fake`, `Fake`, ` fake`
    against `real`, `Real`, ` real`), from its logits; nothing is generated.
  - **Conversion check** (24 `calib` images): the 8-bit model with float32 activations against
    the unconverted bf16 weights in MLX; reported, not tuned on. **Dropped the same day, before
    any score was read:** the bf16 model takes 18 GB, which does not fit beside the open
    applications (swap filled up after 17 minutes, and I stopped it). The same conversion code
    on the same architecture was checked on Qwen3-VL-2B (`qwen3_vl`, 2026-12-16: within 0.016 of
    transformers in fp32), and two conversions of these weights are byte-identical; the reasoning
    check below also shows whether the converted model still works.
  - **Reasoning check** (a fixed sample of `calib`'s clean track, main pool: 100 real and 100 AI
    images, seed 0): the score above against upstream's way, greedy generation of up to 2,048
    tokens, then P(fake) read at the token after the generated `<answer>` (no tag: abstention).
    ROC-AUC of both on the sample, and the time per image. `val` is scored the first way whatever
    this shows: reasoning would take days to weeks per track. The check says what that costs.
  - **Evaluation:** `val`, all three tracks, once; then `calib`, for the fusions. No fusion
    here. Qwen3-VL's pretraining data and Veritas++'s training images are not disclosed in a
    form MPAID can match: nothing can be excluded, and every number is flagged.
  - Veritas++ and `qwen3_vl` share a backbone: in a fusion they count as one quorum vote.

---

### 2026-12-18: A ladder rung as the default fusion (rejected by the fusion gate)

- **Hypothesis, rules:** the entry below, written before the gates ran.
- **Config:** `large` (`ladder_4` v1) and `xlarge` (`ladder_5` v1) each against stacker v2,
  `scripts/gate.py --fusion`, on the scores of the committed `val` reports (stacker v2's
  re-fused from the cache, identical to its reports), GenImage SD v1.4 left out on both sides;
  runtimes 292 / 310 / 450 ms. Benchmark 2.0.0, `val`, 43,935 / 43,935 / 45,706 images per track
  before the exclusion; paired 95% intervals from 1,000 group resamples. Gate tables:
  `results/experiments/2026-12-18-ladder-default-gate.json`.
- **Results** (change against stacker v2, points [paired 95% CI]):

  | | Robust | Clean | Original files | Failed checks |
  |---|---|---|---|---|
  | `large` | +13.6 [+11.6, +16.4] | +17.6 [+15.5, +20.0] | +5.6 [+3.4, +7.2] | rules 2 and 3 on every track, rule 4 (robust ECE +0.021) |
  | `xlarge` | +18.9 [+17.3, +21.1] | +21.2 [+19.8, +23.3] | +7.0 [+4.8, +8.3] | rule 3 on every track, rule 2 (originals), rule 4 (robust ECE +0.017), rule 5 (1.54x) |

  - Both gain on every track, by far more than the gain condition asks. Both fail on real
    images: at the threshold that flags 1% of the main pool's reals, they flag more of the
    unusual ones than stacker v2. On the original files, `large`: computational photos 0.8% ->
    8.5% (n = 603), RRDataset's reals 0.8% -> 5.1% (n = 1,500), renders 2.3% -> 6.1% (n = 743);
    `xlarge`: RRDataset's reals 0.8% -> 5.0%, renders 2.3% -> 6.5%. On the robust track, WikiArt
    3.1% -> 6.6% and 8.1% (n = 700).
  - Fake slices lost: DALL-E on the original files, 96.8% -> 83.9% (`large`) and 91.6%
    (`xlarge`, n = 726); Stable Diffusion on the robust track with `large`, 70.1% -> 54.2%
    (n = 732).
- **Gate:** **rejected** for both: stacker v2 stays the default (rules). `large` and `xlarge`
  stay profiles, unchanged.
- **Lesson:**
  - The rungs' verdicts call almost no real image AI (entry below) because their held-out margin
    puts the AI threshold high; their ranking, which the gate reads at a shared 1% threshold,
    still places paintings, renders and computational photos above more fakes than stacker v2
    does. A low verdict false-positive rate is not the same as a safer ranking.
  - A likely cause, not tested here: FiSeR and Smaug carry most of the rungs' gain, and their
    bank and training data hold few renders, paintings or computational photos. A default built
    on them may need those kinds of real images in what it is fitted on.
  - `xlarge` would also need a runtime justification (1.54x).

---

### 2026-12-18: A ladder rung as the default fusion (rules only)

- **Hypothesis:** `large` (ladder rung 4, 1.69 GB) or `xlarge` (rung 5, 4.40 GB) is a better
  default than stacker v2: higher macro TPR on all three tracks and far fewer real images called
  AI (entry below).
- **Written before** any gate was run between them and stacker v2. The two candidates were picked
  after their `val` reports were read: they are the only rungs above stacker v2 on all three
  tracks. The gate below is the decision, as for every merge.
- **Rules:**
  - Each candidate is gated once against stacker v2 with the fusion rule (`docs/PLAN.md` §5:
    a gain on the robust track or the original files, non-inferiority and rules 2 to 4 on all
    tracks, rules 2 and 3 on the original files, rule 5 on the robust track), on the scores of
    their committed `val` reports, GenImage SD v1.4 left out on both sides (stacker v2's
    contamination). Runtimes are the reports' medians; no runtime justification is claimed.
  - Neither passes: stacker v2 stays the default. One passes: it becomes the default. Both pass:
    `xlarge` is gated against `large` with the same rule and becomes the default only if it
    passes (its extra 2.7 GB must buy a significant gain); otherwise `large` does.
  - Nothing is refitted or changed after a gate. The new default keeps its fitted parameters and
    its fusion id; `mpaid scan` and `mpaid fetch` use it when no profile is named.

---

### 2026-12-18: The fusion size ladder on `calib` and `val` (profiles)

- **Hypothesis:** as in the rules (entry below): a ladder of fusions, each adding the pixel pass
  that buys the most accuracy per extra GB, lets people trade disk space for accuracy.
- **Technique / issue:** roadmap step (profiles, `docs/PLAN.md` §3.3); PR: the size ladder and
  `mpaid profiles`. Rules written down first (tag `ladder-rules-2026-12-18`, commit `a0dbfd3`).
- **Config:**
  - Candidates and measure exactly as in the rules; `scripts/choose_ladder.py` (all `calib`
    measures: `results/experiments/2026-12-18-ladder-calib.json`). FiSeR is version 2.
  - Each rung is stacker v2's design on its passes (`mpaid.fusion.ladder`, version 1), with one
    set of parameters (no rung reads DDA) and the held-out margin, fitted on `calib` by
    `scripts/fit_fusion.py --fusion ladder_K` and committed before any `val` run.
  - Benchmark 2.0.0, `val`, all three tracks, each rung evaluated once. Rung 5 contains CuRe and
    leaves out GenImage SD v1.4 (contamination), as stacker v2 does; rungs 1 to 4 keep it.
- **Choice on `calib`** (mean over the three tracks of TPR at 1% FPR, out of fold, GenImage SD v1.4
  left out; gains with paired 95% intervals from 500 group resamples):

  | Rung | Profile | Adds | Download | `calib` measure, % | Gain, points |
  |---|---|---|---|---|---|
  | 1 | `tiny` | nonescape mini + PatchCraft | 0.087 GB | 21.8 | (best pair per GB) |
  | 2 | `small` | Community Forensics | 0.174 GB | 41.1 | +19.3 [18.0, 20.4] |
  | 3 | `medium` | FiSeR v2 | 0.812 GB | 80.3 | +39.2 [37.9, 40.4] |
  | 4 | `large` | Smaug | 1.690 GB | 83.3 | +3.0 [2.3, 3.9] |
  | 5 | `xlarge` | CuRe | 4.401 GB | 85.5 | +2.2 [1.5, 2.9] |

  - After rung 5, DDA adds 0.5 points and B-Free -0.1: the ladder stops. DDA never qualified
    after rung 3 (+0.0, then +0.9), nor B-Free (-0.4, -0.1), so no rung routes by size.
- **Results** (`val`; macro TPR at 1% FPR, threshold at 1% FPR on the main pool's real images per
  track; n = 29,175 / 29,175 / 30,144 images for rungs 1 to 4, 27,923 / 27,923 / 28,857 for rung 5
  and stacker v2):

  | Profile | Download | Robust [95% CI] | Clean [95% CI] | Original files [95% CI] | ECE, robust | Runtime, robust |
  |---|---|---|---|---|---|---|
  | `tiny` | 0.09 GB | 2.5 [2.1, 2.9] | 27.3 [25.2, 29.6] | 49.3 [47.3, 51.3] | 0.081 | 29 ms |
  | `small` | 0.17 GB | 5.2 [4.4, 5.9] | 36.7 [35.2, 38.3] | 84.3 [83.1, 85.4] | 0.135 | 45 ms |
  | `medium` | 0.81 GB | 57.7 [56.1, 59.2] | 78.6 [76.5, 81.0] | 86.6 [85.5, 87.8] | 0.064 | 97 ms |
  | `large` | 1.69 GB | 63.7 [61.8, 65.3] | 80.0 [78.3, 81.8] | 92.9 [92.1, 93.6] | 0.063 | 310 ms |
  | `xlarge` | 4.40 GB | 68.2 [66.8, 69.7] | 83.1 [81.9, 84.4] | 94.1 [93.5, 94.7] | 0.065 | 450 ms |
  | `default` (stacker v2) | 4.05 GB | 49.3 [47.1, 50.9] | 61.9 [59.9, 63.3] | 87.1 [85.8, 89.4] | 0.047 | 292 ms |

  - Runtimes are medians of the sum of the passes' cached runtimes on this Mac (fp32 on MPS).
  - **Verdicts on the original files** (tri-state, n = 15,141 AI and 15,144 real images for rungs
    1 to 4; 14,891 and 14,107 for rung 5 and stacker v2): AI images called AI, and real images
    called AI, in %:
    `tiny` 25.2 and 0.1; `small` 50.1 and 0.0; `medium` 61.6 and 0.1; `large` 77.4 and 0.0;
    `xlarge` 79.0 and 0.0; `default` 90.2 [89.7, 90.7] and 3.4 [3.2, 3.8]. Coverage (decided
    images): 13.7, 28.7, 56.0, 68.7, 70.5 and 62.7%.
  - **Real images called AI, per real slice of 500 or more** (original files; GenImage SD v1.4
    left out for all; `results/experiments/2026-12-18-ladder-verdict-rates.json`): the highest
    slice is 1.1% for `tiny`, 1.1% for `small`, 1.2% for `medium` (renders), 1.8% for `large`
    and 2.5% for `xlarge` (both NTIRE 2026's reals), against stacker v2's 47.7% on WikiArt
    paintings, 20.3% on human art, 19.5% on renders and 11.1% on AIGI-26's reals.
- **Gate:** not applicable: new fusions offered as profiles, with stacker v2 still the default
  (rules). `large` and `xlarge` are above stacker v2 on all three tracks, by intervals that do
  not overlap; making one of them the default needs the fusion gate against v2, as its own step.
- **Lesson:**
  - FiSeR is what makes a small download accurate: `medium` (0.81 GB) is above the 4.05 GB
    default on the robust and clean tracks. Without it the two smallest rungs catch almost
    nothing on small degraded copies, though `small` already does well on original files.
  - The held-out margin works on the verdicts: every rung's "AI" verdict keeps every real slice,
    paintings and phone photos included, near or under the 1% budget, where stacker v2 (fitted
    before the margin existed) calls nearly half of WikiArt AI. The price is a higher AI
    threshold: fewer AI originals get a firm "AI". (The rungs' scores rank some unusual reals
    higher than stacker v2's: see the gate entry above.)
  - DDA and B-Free add nothing once FiSeR and Smaug are in.

---

### 2026-12-18: A ladder of fusion sizes, from a few MB to all candidates (rules only)

- **Hypothesis:** people should be able to trade disk space for accuracy. A ladder of fusions, each
  rung adding one pixel pass to the one below, chosen on `calib` by gain per downloaded GB and
  measured once on `val`, lets them pick a size knowing what it buys. Small detectors such as
  Community Forensics (87 MB) and nonescape mini (87 MB) may carry much of the accuracy for a
  fraction of the default fusion's 3.8 GB.
- **Technique / issue:** roadmap step (Phase 5, the profiles of `docs/PLAN.md` section 3.3, now by
  size rather than by hardware), asked for on 2026-12-18; no technique issue.
- **Written before** FiSeR version 2 (the published bank) or the completed nonescape mini, B-Free
  and PatchCraft scores were read on `calib`.
- **Rules:**
  - **Candidates:** the pixel passes with `calib` scores at 2.0.0, or missing only the images
    2.0.0 added: Community Forensics, CuRe, DDA, Smaug, FiSeR (version 2), nonescape mini, B-Free
    and PatchCraft. Their missing `calib` scores are completed first. The others have no `calib`
    scores at all (OmniAID: about 8 h; Qwen3-VL: about 25 h and Apple silicon only); they can join
    a later ladder.
  - **Every rung** also reads the provenance, watermark and metadata passes (`c2pa`,
    `dwt_dct_watermark`, `unsigned_metadata`), which download nothing, as stacker v2 does.
  - **Size** is the download of a rung's distinct weight files.
  - **Measure,** on `calib`, out of fold, GenImage SD v1.4 left out: the mean over the three
    tracks of the TPR over all fakes at the 1% FPR threshold of the main pool's real images, with
    paired 95% intervals from 500 group resamples.
  - **Rung 1:** the pair of candidates from two independent groups (the quorum needs two) with the
    highest measure per GB, among pairs where each pass adds at least 1 point to the other alone.
  - **Each next rung** adds the candidate with the highest gain per added GB among those that add
    at least 1 point with an interval above 0. The ladder stops when none does, or at six rungs.
  - **Fusion of a rung:** stacker v2's design (a logistic regression per subset of the passes that
    scored, Platt scaling, out-of-fold thresholds, the two-group quorum, the provenance and
    watermark short-circuits) on the rung's passes. Small and large inputs get separate parameters
    when DDA is in the rung (it reports whether it padded the image), otherwise one set. The AI
    threshold has the held-out margin: refit without human art, phone photos and RRDataset's reals
    in turn, and take the highest of their 1% thresholds and the usual one.
  - **Evaluation:** each rung once on `val`, all three tracks, with its size, runtime and the
    FPR of its "AI" verdict on `val`'s real sources. No rung, order, weight or threshold changes
    after `val`.
  - **Default:** stacker v2 stays the default. The rungs are options (`--profile`). Making one the
    default is a later step, through the fusion gate against v2.

---

### 2026-12-18: FiSeR v2, a bank that can be shared, on `val` (issue #28)

- **Hypothesis:** none about accuracy. FiSeR v1 votes among 8,263 embeddings of `train` images
  built on my Mac, three of whose eight sources do not allow sharing derived data (open question
  15), so nobody else can run it. A bank from the five sources that allow it (option (a), decided
  on 2026-12-18) should cost little: those five hold 86% of v1's bank.
- **Technique / issue:** [#28](https://github.com/ArthurWarlop/mpaid/issues/28); PR: FiSeR v2.
  The bank is published at
  <https://huggingface.co/datasets/WarlopA/mpaid-fiser-bank> (revision `0688a32c`, CC-BY-NC-SA-4.0,
  with attribution to each source) and fetched by `mpaid fetch fiser`, pinned by SHA-256.
- **Config:**
  - Pass `fiser` v2: v1's encoder, inference and kNN rule (k = 25, temperature 0.05); fp32 on MPS
    (`mps-fp32`). Median 46 / 56 / 50 ms per robust / clean / original image.
  - Bank: the `train` split's clean track, restricted to Community Forensics eval, EvalGEN,
    OpenFake, So-Fake and Synthbuster: 7,123 embeddings (3,681 AI, 3,442 real), SHA-256
    `5f7ebea7...`, 31.7 MB. RAISE-1k, Treasure 2026 and GenImage SD v1.4 (with its ImageNet
    reals) are left out. Built before any v2 score was read; `val` and `test_sealed` never enter
    it.
  - Benchmark 2.0.0, `val`, all three tracks, evaluated once; the gate against v1 from the score
    cache, paired over the same 1,000 group resamples. Gate tables:
    `results/experiments/2026-12-18-fiser-v2-gate.json`.
- **Results** (`val`; threshold at 1% FPR on the main pool's real images, per track):

  | Metric | Track | n | v1 [95% CI] | v2 [95% CI] | Change [paired 95% CI] |
  |---|---|---|---|---|---|
  | **Macro TPR at 1% FPR**, % | robust | 29,175 | 55.5 [53.9, 57.6] | 55.1 [53.4, 56.9] | -0.5 [-1.4, +0.2] |
  | Macro TPR at 1% FPR, % | clean | 29,175 | 82.9 [81.4, 84.1] | 81.6 [80.0, 82.9] | -1.3 [-2.1, -0.3] |
  | Macro TPR at 1% FPR, % | original files | 30,144 | 80.1 [78.6, 81.8] | 78.9 [77.5, 80.6] | -1.2 [-2.3, -0.1] |
  | Macro TPR, unseen families, % | robust | 22,910 | 57.0 [55.1, 59.0] | 56.7 [54.8, 58.4] | |
  | ROC-AUC | robust | 29,316 | 0.923 [0.920, 0.926] | 0.922 [0.919, 0.925] | |
  | ECE | robust | 29,316 | 0.179 | 0.184 | +0.006 [+0.004, +0.007] |
  | FPR on DOCCI, the unseen real source, % | robust | 6,390 | 1.7 [1.5, 1.9] | 1.7 [1.5, 1.9] | +0.0 [-0.1, +0.1] |
  | TPR on Treasure 2026's fakes, % | robust | 4,027 | 54.5 | 53.2 | -1.3 [-2.2, -0.4] |

  - (The gate's point estimates on the original files, 80.5% and 79.4%, differ slightly from the
    reports' because the gate macro-averages over its own family list; the paired change is the
    gate's.)
  - No slice of 500 or more images loses more than 2 points or crosses the FPR budget on any
    track. The largest loss is on Treasure 2026, a source the new bank no longer holds.
  - FiSeR v2 is still the best single detector on the robust track (CuRe: 49.3%) and on the
    clean track (CuRe: 61.9%).
- **Gate:** **fails rule 1** (no gain on the robust track: -0.5 [-1.4, +0.2]); rules 2 to 5 pass.
  The change was never meant to gain: its point is that the pass runs outside my Mac. **Merged as
  a recorded exception to rule 1** (`results/gate-exceptions.json`; open question 16, decided on
  2026-12-18).
- **Lesson:** removing 14% of the bank, including a whole real source (RAISE) and a fake source
  (Treasure 2026), costs about one point on each track. The kNN vote depends on the bank, but
  mostly on its larger sources; a bank from shareable data is nearly as good.

---

### 2026-12-18: SynthID detector v0.3, Nano Banana 2 and Pro sizes (issue #125)

- **Hypothesis:** the held-out test of v0.2 found 23% of Treasure's 1408 x 768 Nano Banana Pro
  images. Every watermarked design image was square, so wide images might carry the pattern
  somewhere else (unstretched, cropped or tiled), which a wide design set would show.
- **Technique / issue:** [#125](https://github.com/ArthurWarlop/mpaid/issues/125);
  [detector PR #6](https://github.com/ArthurWarlop/SynthID-AI-Watermark-Detector/pull/6).
- **Config:** outside the benchmark. Watermarked: kaupane-nano-banana-pro-gen (1,250 Pro images,
  no licence stated, flagged in the registry), split by a hash of the row into a half to look at
  the pattern (657) and a half to score (593, of which 252 scored: 150 PNGs at 1408 x 768 in hash
  order, all 63 other PNGs, all 39 JPEGs). Treasure's Pro images exist only in `val` and
  `test_sealed`, so they were not used. New negatives: 300 real images (75 each from
  openfake-core-v2, scmi30-iitrpr, raise-1k and community-forensics-eval) and 120 images from six
  other generators (openfake-core-v2, community-forensics-eval), all from `reserve` or `train`,
  centre-cropped to one of the new sizes. Nothing from `val` or `test_sealed`. Ten conditions as
  for v0.2.
- **Results** (design numbers, Wilson 95% intervals, %):
  - **The wide pattern is not different (negative for the hypothesis).** The average of 537
    1408 x 768 PNGs matches the square `google-b` pattern stretched to the frame (PCE 175,576 at
    zero shift); unstretched, cropped, tiled and rescaled versions score 18 to 44,470. v0.2
    already found 491 of 491 of the scoring half's 1408 x 768 PNGs as they are. Treasure's copies
    of the same size must differ in some way I can't see without looking at `val` again.
  - **The real gap was the native sizes.** v0.2 searched only the first Nano Banana's 13 sizes.
    v0.3 adds 13 sizes of Nano Banana 2 and Pro from Google's image generation docs, plus
    1408 x 768. On 1408 x 768 PNGs (n = 150), first saved as JPEG 95: then cropped 38.0
    [30.6, 46.0] -> 65.3 [57.4, 72.5]; then screenshotted 74.7 -> 90.0; as is 88.0 -> 94.7. Other
    wide PNGs (n = 63), JPEG 95 then crop: 30.2 -> 57.1. As generated, cropped, halved and
    screenshotted: 99 to 100 at both versions. JPEG 75: 14 to 18 (was 8 to 16). The 39 JPEGs as
    stored: 25.6 -> 38.5.
  - **Thresholds,** same fixed rule on 1,450 real and 320 other images: google-a 47.5 -> 45.5,
    google-b 47 -> 46.5, z 4.1 -> 3.95. Every condition at most 0.8% of real images and 0.9% of
    other generators; none of the 420 new negatives is flagged by `google-b`. No watermarked
    design row loses an image. App screenshots (RICO) up to 10% (was 7%).
  - Check: a direct v0.3 run on 20 sample images (200 cases) matched the merged scores exactly.
- **Gate:** no level claimed. These are design numbers; v0.3 needs a held-out source that is
  neither `val` nor `test_sealed`, with 2K and 4K Pro images (kaupane has none).
- **Lesson:** look at the pattern before assuming it moved: the geometry was right, the search
  list was short. A held-out gap on one source can come from that source's copies, not from the
  model.

---

### 2026-12-18: Stacker v6, with FiSeR (rejected on `calib`, no `val` run)

- **Hypothesis:** FiSeR is the strongest single detector on the 256 px tracks (55.5% robust, 82.9%
  clean on `val`), where the fusion still reads CuRe alone. Read next to CuRe on small inputs, and
  next to version 2's passes on large ones, it should lift the primary metric. Benchmark 2.0.0's
  `calib` now holds human art, phone photos and RRDataset's real images, the kinds of real image
  on which versions 3 to 5 failed, so a rule on `calib` can see those false positives.
- **Technique / issue:** roadmap step (Phase 5, the fusion before the release), no technique issue;
  FiSeR is from [#28](https://github.com/ArthurWarlop/mpaid/issues/28), Smaug from
  [#16](https://github.com/ArthurWarlop/mpaid/issues/16).
- **These rules replace the ones written on 2026-12-14** (commit `6a53d24`, kept as tag
  `rules/stacker-v6-2026-12-14`, never merged): version 5's design (Smaug on small inputs) refitted on
  2.0.0's `calib`. That version was never fitted, scored or evaluated; FiSeR, merged since, is a
  stronger candidate, so it joins the candidates and Smaug stays one of them. Written before any
  FiSeR score on `calib` was read.
- **Rules:**
  - **Fit** on 2.0.0's `calib` only, GenImage SD v1.4 left out, with version 2's regression,
    folds, class weights and regimes. Every number below is read on `calib`, out of fold.
  - **Candidates.** Small inputs: CuRe alone (version 2), CuRe + Smaug, CuRe + FiSeR, CuRe + FiSeR
    + Smaug. Large inputs: CuRe, Community Forensics and DDA (version 2), and the same with FiSeR.
    Smaug is not a large-input candidate (version 4 failed the gate there). OmniAID and Qwen3-VL
    are not candidates: neither has `calib` scores (about 8 h and 25 h to compute), and Qwen3-VL
    runs only on Apple silicon. They wait for a later version.
  - **Admission**, against version 2's design in the same regime, with paired 95% intervals from
    500 group resamples, TPR at 1% FPR over all fakes (as in the earlier ablations):
    1. small inputs: at least +1 point on both 256 px tracks, intervals above 0; large inputs: at
       least +0.5 points on the original files, interval above 0;
    2. at the candidate's own 1% FPR threshold, its FPR on `calib`'s human art, phone photos and
       RRDataset's real images is not significantly above version 2's (paired interval not
       entirely above 0), on the robust track for small inputs and on the original files for
       large ones;
    3. a candidate that reads Smaug also passes rule 1 with OpenFake's fakes left out of fit and
       measure.
  - **Choice.** Small inputs: of the admitted candidates, the highest TPR on the robust track (the
    one with fewer passes if two are within 0.5 points). Large inputs: with FiSeR if admitted.
    Otherwise version 2's design. If neither regime changes, there is no version 6.
  - **Verdict threshold with a margin for unseen sources** (from the 2026-12-14 rules): per
    regime, refit without human art, phone photos and RRDataset's reals in turn, and find the
    threshold at which 1% of the set left out is called AI. The AI threshold is the highest of
    those three and the usual one. It changes verdicts, not the ranking the gate reads.
  - **One evaluation on `val`**, of one version. It becomes the default only if the fusion gate
    passes (`docs/PLAN.md` section 5) against stacker v2 at benchmark 2.0.0, and, if it reads
    Smaug, the robust-track gain is also significant with OpenFake's fakes left out.
  - Rule 5 (runtime): FiSeR adds about 60 ms per image. If Smaug is chosen, the extra time is
    accepted beforehand only if the primary metric gains at least 2 points.
  - If it fails, version 2 stays, and no variant of this version is tried on `val`.
  - WikiArt, the Commons phone photos, DOCCI, NTIRE and AIGI-26 are in no fit: `val`'s answer on
    them is the one that counts for new sources. FiSeR's kNN bank holds `train` images only.
- **Results** (`calib` at 2.0.0, out of fold, GenImage SD v1.4 left out; TPR over all fakes at
  the 1% FPR threshold of the main pool's real images; paired 95% intervals from 500 group
  resamples; script and log kept outside the repository). FiSeR, Smaug and version 2's passes
  scored every row. Rule 1, against version 2's design:

  | Candidate | Track | n | Version 2, % | Candidate, % | Change [paired 95% CI] | Rule 1 |
  |---|---|---|---|---|---|---|
  | S1: CuRe + Smaug | robust | 26,038 | 48.1 | 55.1 | +7.0 [5.4, 8.3] | pass |
  | S1: CuRe + Smaug | clean | 26,038 | 64.1 | 71.4 | +7.3 [6.2, 8.4] | pass |
  | S2: CuRe + FiSeR | robust | 26,038 | 48.1 | 67.2 | +19.1 [17.8, 20.7] | pass |
  | S2: CuRe + FiSeR | clean | 26,038 | 64.1 | 91.3 | +27.1 [25.8, 28.3] | pass |
  | S3: CuRe + FiSeR + Smaug | robust | 26,038 | 48.1 | 68.7 | +20.6 [19.2, 22.3] | pass |
  | S3: CuRe + FiSeR + Smaug | clean | 26,038 | 64.1 | 92.6 | +28.5 [27.1, 29.6] | pass |
  | L1: version 2's + FiSeR | original files | 27,929 | 89.3 | 92.8 | +3.5 [2.9, 4.1] | pass |

  Rule 2, FPR on the hard real sets at each design's own threshold, version 2 to candidate, in %,
  with the paired interval of the change (n = 756, 600 and 1,496 on the robust track; 1,000, 600
  and 1,500 on the original files):

  | Candidate | Track | Human art | Phone photos | RRDataset reals | Rule 2 |
  |---|---|---|---|---|---|
  | S1 | robust | 3.3 to 6.3 [+1.5, +4.6] | 0.7 to 1.3 [-0.2, +1.5] | 3.3 to 2.5 [-1.7, -0.03] | fail |
  | S2 | robust | 3.3 to 7.8 [+2.7, +6.9] | 0.7 to 0.3 [-1.0, +0.6] | 3.3 to 6.2 [+1.7, +4.5] | fail |
  | S3 | robust | 3.3 to 9.5 [+4.3, +9.3] | 0.7 to 0.8 [-0.5, +0.9] | 3.3 to 5.1 [+0.9, +3.1] | fail |
  | L1 | original files | 9.7 to 8.2 [-3.4, +0.8] | 8.2 to 4.0 [-7.3, -2.1] | 3.9 to 7.9 [+2.4, +5.6] | fail |

  On the clean track (not a rule) the rise is larger: S2 calls 12.3% of human art AI (5.7% for
  version 2) and 11.6% of RRDataset's reals (3.7%). Rule 3 was not run: both Smaug candidates had
  already failed rule 2.
- **Gate:** rejected on `calib`, before `val`. Every candidate failed admission rule 2, so neither
  regime changes and, by the rules, there is no version 6: no fit, no `val` run. Stacker v2 stays
  the default. The held-out margin written for this version (commit `f5a7aac`) is not merged; it
  is kept as tag `wip/stacker-held-out-margin`.
- **Read after the decision, deciding nothing** (in-sample, no intervals): TPR at a threshold that
  also holds each of the three hard sets to 1%, the highest of the four 1% thresholds. Robust:
  version 2 35.0%, S1 36.0%, S2 41.0%, S3 40.4%. Clean: 48.3%, 56.7%, 60.1%, 64.1%. Original
  files: version 2 78.0%, L1 81.1%. Every design calls more than 1% of these sets AI at the main
  pool's threshold, version 2 included.
- **Lesson:** FiSeR's gain on `calib` is large, but it ranks human art and RRDataset's real photos
  closer to the fakes than CuRe does, the kind of false positive that sank versions 3 to 5 on
  `val`'s unseen real sources. Rule 2 caught that on `calib`, before any `val` run, which is what
  it was written for. The diagnostic suggests that part of FiSeR's gain survives a threshold that
  bounds these sets too, so a next version could state its admission at such a threshold (the
  held-out margin), with its rules written before it is fitted.

---

### 2026-12-18: Qwen3-VL-8B zero-shot on `val` (issue #21)

- **Hypothesis:** an open multimodal LLM asked one fixed question ("Was this image generated by AI?
  Answer yes or no.") judges content and style rather than pixel traces, so it should keep part of
  its signal on degraded images and on unseen families, and add a view no pixel detector has.
- **Technique / issue:** [#21](https://github.com/ArthurWarlop/mpaid/issues/21), checklist rank 18;
  PR: the Qwen3-VL pass. Qwen/Qwen3-VL-8B-Instruct (Apache-2.0) as mlx-community's 8-bit MLX port
  at `a0093b9`, pinned by SHA-256, run with mlx-vlm (MIT), the new optional `mllm` extra (Apple
  silicon only; elsewhere the pass abstains).
- **Config:**
  - Pass `qwen3_vl` v1 (variant `mlx-fp32act`): 8-bit weights with float32 activations. P(AI) is
    the probability of "Yes" against "No" (both capitalizations) in the first answer token, so
    nothing is generated. The prompt and preprocessing are transformers' `Qwen3VLProcessor`; the
    image area is clamped to [256 x 256, 512 x 512]. Median 373 ms per robust image, 365 ms per
    clean image and 852 ms per original file; 13 GB of MLX memory at peak.
  - Parity, checked on official Qwen3-VL-2B-Instruct (same architecture; the 8B in bf16 does not fit
    beside an evaluation), 24 `calib` images, against transformers in fp32 on CPU: the 8-bit
    conversion with float32 activations is within 0.016 in P(yes) (Spearman 0.999); with bf16
    activations within 0.064, which is why the pass runs float32.
  - The cap was 1 MP until a timing check on 16 `calib` original files: 24.6 s per image, about 13
    days for the original-files track; 512 x 512 took 1.7 s. Decided before any `val` image.
  - Benchmark 2.0.0, `val`, all three tracks, evaluated once; no fusion. Qwen3-VL's pretraining
    data are undisclosed: public benchmark images may have been seen, nothing can be excluded, and
    every number is flagged.
- **Results** (`val`; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main
  pool's real images, per track):

  | Metric | Robust [95% CI] | Clean [95% CI] | Original files [95% CI] |
  |---|---|---|---|
  | **Macro TPR at 1% FPR**, % (n = 29,175 / 29,175 / 30,144) | 30.7 [29.1, 31.9] | 52.7 [51.0, 54.2] | 72.4 [71.3, 73.4] |
  | Macro TPR, unseen families, % (n = 22,910 / 22,910 / 23,696) | 32.3 [30.3, 33.7] | 54.5 [52.6, 56.1] | 71.6 [70.1, 73.0] |
  | Macro TPR at 0.1% FPR, % (same n) | 22.1 [18.9, 24.2] | 41.9 [39.2, 44.2] | 60.9 [59.3, 63.9] |
  | ROC-AUC (n = 29,316 / 29,316 / 30,285) | 0.725 [0.718, 0.731] | 0.817 [0.811, 0.822] | 0.924 [0.921, 0.927] |
  | ROC-AUC, NTIRE 2026 (n = 2,735 / 2,735 / 3,000) | 0.586 [0.566, 0.607] | 0.674 [0.654, 0.694] | 0.755 [0.738, 0.772] |
  | ROC-AUC, RRDataset (n = 2,740 / 2,740 / 3,000) | 0.612 [0.590, 0.634] | 0.715 [0.694, 0.734] | 0.855 [0.841, 0.868] |
  | ROC-AUC, AIGI-26 (n = 3,000 each) | 0.659 [0.640, 0.679] | 0.725 [0.706, 0.745] | 0.782 [0.764, 0.799] |
  | FPR on DOCCI, the unseen real source, % (n = 6,390) | 1.3 [1.1, 1.5] | 1.3 [1.1, 1.5] | 1.1 [0.9, 1.3] |

  - Sixth on the robust and clean tracks, level with Smaug and SimLBR on the robust track (31.6%,
    32.6%) and below FiSeR (55.5%) and CuRe (49.3%); fourth on the original files, after the
    stacker (87.1%), Smaug (83.1%) and FiSeR (80.1%).
  - It answers "yes" too often on degraded images: P(yes) > 0.5 for 56% of the real images on the
    robust track, 31% on the clean track and 11% on the original files (main pool, n = 14,360 to
    15,144 real images), so the threshold at 1% FPR sits at P = 0.996 on the robust track. The
    ranking, not the answer, is what carries the signal.
  - At 0.1% FPR it keeps 72% of its TPR at 1% on the robust track (22.1% against 30.7%), more
    than Smaug (11.5% against 31.6%) or CuRe (28.0% against 49.3%).
  - Stable Diffusion is its worst family (5.7%, 13.2% and 42.4%, n = 982); GPT-Image (31.3%,
    54.2%, 70.7%, n = 2,034) is among its best.
- **Gate:** not applicable: a new pass, with no version on `main` to compare it with. It enters
  outside the fusion; the next fusion's ablation on `calib` decides whether it is used. It needs
  13 GB and Apple silicon, so it would be for a profile beyond `standard`.
- **Lesson:**
  - A zero-shot MLLM with no detection training ranks AI images as well as the trained detectors
    Smaug and SimLBR on the robust track, and its errors look different from theirs: it is weakest
    on Stable Diffusion, of which FiSeR finds 49.9% on the robust track.
  - Its raw yes/no answer is badly biased toward "yes" on small, degraded images; only a
    threshold fitted on real images makes it usable.
  - float32 activations matter: bf16 rounds the decisive logits to steps of 0.125 and ties many
    images.

---

### 2026-12-18: SynthID detector v0.2, held-out test on `val` (issue #125, negative)

- **Hypothesis:** the frozen v0.2 detector (SynthID-AI-Watermark-Detector `ff31ec9`) reaches level 1
  of #125 (at least 95% of unmodified Nano Banana images found) and level 2 (at least 80% after a
  crop, JPEG 75, half size and a screenshot), with real images and other generators at or under
  1% in every condition, on images it never saw.
- **Technique / issue:** [#125](https://github.com/ArthurWarlop/mpaid/issues/125). Protocol
  published before scoring
  ([comment](https://github.com/ArthurWarlop/mpaid/issues/125#issuecomment-7807292269)). Report:
  [detector PR #2](https://github.com/ArthurWarlop/SynthID-AI-Watermark-Detector/pull/2).
- **Config:** benchmark 2.0.0, `val`, original files, 3,403 images copied byte for byte, sampled by
  a seeded hash fixed before scoring: 1,025 Nano Banana (Treasure, OpenFake, So-Fake), 388 Imagen
  (Treasure, So-Fake, Community Forensics), 150 gpt-image, 640 from eight other generators and
  1,200 real images from seven sources. Ten conditions: five edits on the files as stored, and the
  same five after a JPEG q95 4:2:0 save (`src95+`). Scored once; 34,030 cases. Nano Banana and the
  other Google families are held out in the benchmark: the detector was fitted outside the
  benchmark, so these numbers are a fair held-out test, but from now on `val` counts as seen for
  this detector. `test_sealed` not touched.
- **Results** (Wilson 95% intervals, %):

  | Images | n | none | crop | JPEG 75 | half | screenshot |
  |---|---:|---:|---:|---:|---:|---:|
  | **Nano Banana, pooled** | 1,025 | 64.9 [61.9, 67.7] | 50.9 [47.9, 54.0] | 19.7 [17.4, 22.3] | 63.8 [60.8, 66.7] | 58.2 [55.2, 61.2] |
  | Treasure, unversioned folder (first Nano Banana sizes) | 405 | 97.0 [94.9, 98.3] | 96.0 [93.7, 97.6] | 14.3 [11.2, 18.1] | 96.8 [94.6, 98.1] | 97.0 [94.9, 98.3] |
  | Treasure, Pro folder (wide, 1408 to 5632 px) | 376 | 50.8 [45.8, 55.8] | 14.9 [11.7, 18.8] | 27.4 [23.1, 32.1] | 48.9 [43.9, 54.0] | 33.8 [29.2, 38.7] |
  | So-Fake (1024 x 1024) | 63 | 96.8 [89.1, 99.1] | 92.1 [82.7, 96.6] | 42.9 [31.4, 55.1] | 93.7 [84.8, 97.5] | 93.7 [84.8, 97.5] |
  | OpenFake (156 of 181 re-encoded JPEGs) | 181 | 11.0 [7.3, 16.5] | 10.5 [6.8, 15.8] | 7.7 [4.7, 12.6] | 10.5 [6.8, 15.8] | 9.9 [6.4, 15.2] |
  | Imagen, pooled | 388 | 8.0 [5.7, 11.1] | 7.2 [5.0, 10.2] | 1.5 [0.7, 3.3] | 8.2 [5.9, 11.4] | 8.2 [5.9, 11.4] |
  | gpt-image (Treasure) | 150 | 0.7 [0.1, 3.7] | 0.0 [0.0, 2.5] | 0.0 [0.0, 2.5] | 0.0 [0.0, 2.5] | 0.7 [0.1, 3.7] |
  | Other generators, pooled | 640 | 0.2 [0.0, 0.9] | 0.0 [0.0, 0.6] | 0.2 [0.0, 0.9] | 0.5 [0.2, 1.4] | 0.5 [0.2, 1.4] |
  | Real images, pooled | 1,200 | 0.8 [0.4, 1.4] | 0.4 [0.2, 1.0] | 0.3 [0.1, 0.9] | 0.8 [0.5, 1.5] | 0.4 [0.2, 1.0] |

  - `src95+` conditions: Nano Banana 52.1% unmodified, 25.2% after a crop and 42.6% after a
    screenshot. Real images at most 0.7% and other generators at most 0.9% in any of the ten
    conditions. The detector abstained on 1.2% of the cases (too small); they count as not
    flagged.
  - Pro folder by size, unmodified: 1408 x 768, 23% (n = 137); 2816 x 1536, 63% (n = 111);
    5632 x 3072, 71% (n = 125).
  - JPEG 75 on the unversioned folder: 37 of 47 square images, 21 of 358 non-square ones.
- **Gate:** no level reached (Nano Banana 64.9%, upper bound 67.7%, against 95%). The false-positive
  side holds on unseen sources. No level is claimed; the MPAID pass still waits.
- **Lesson:**
  - The `google-b` pattern also marks the first Nano Banana (Gemini 2.5 Flash Image): its native
    sizes are found at 96 to 97% under crop, half and screenshot.
  - The design set had square watermarked images only. Wide and very large Pro images, and the
    JPEG statistic on any non-square image, fall apart outside it. The next design needs wide and
    large Nano Banana Pro images and non-square JPEGs from a design-allowed source.
  - Images resized and re-encoded before collection (OpenFake) carry almost nothing this detector
    can read.
  - Treasure's Imagen 4 and Community Forensics' Imagen show no pattern at any size; whether they
    were watermarked is unknown. Treasure's gpt-image is most likely gpt-image-1, from before
    OpenAI adopted SynthID.
  - `val` is now seen for this detector; the next claim needs another held-out source.

---

### 2026-12-17: SynthID detector v0.2, JPEG-robust design (issue #125)

- **Hypothesis:** v0.1 lost Nano Banana images stored as JPEG once they were cropped or resized
  (2.8% after a crop on Qwen-Image-Bench). Searching Google's native sizes unscaled, and adding
  the JPEG matched filter to the shifted correlation map, should keep them, at the same 1% budget.
- **Technique / issue:** [#125](https://github.com/ArthurWarlop/mpaid/issues/125);
  [detector PR #1](https://github.com/ArthurWarlop/SynthID-AI-Watermark-Detector/pull/1), frozen
  at `ff31ec9`.
- **Config:** design set only (T2I-CoReBench, synthid-research-2026, So-Fake Imagen 3, FLUX.2 and
  Qwen-Image-2.1, 1,150 real images from `reserve`/`train` and outside the benchmark), ten
  conditions as above; nothing from `val` or `test_sealed`. Changes, one at a time on design
  images:
  - native-size search: crops placed unscaled on 13 Google sizes, four pixel phases; and
    screenshots trimmed of flat borders and resized back when their shape matches a size within
    1.5%;
  - the JPEG matched filter added to the phase-only map (`google-b` only);
  - frequencies of the 8 x 8 block grid removed from the JPEG filters, and the matched-filter map
    standardised per block-grid position;
  - one PCE threshold per pattern.
- **Results** (design set, Wilson 95% intervals, %):
  - Nano Banana 2/Pro (n = 100): 87 to 100 in every condition; first stored as JPEG then cropped,
    87.0 [79.0, 92.2] (first v0.2 draft: 62); then screenshotted, 94.0 [87.5, 97.2] (first draft:
    31).
  - Gemini 3.1 Flash Image 87 to 98; gpt-image-2 84 to 89; Gemini 2.0 Flash after JPEG at most
    20.
  - Real images (n = 1,150) 0.2 to 0.7 per condition; other generators (n = 200) 0 to 1.0; RICO app
    screenshots 2.9 to 7.1.
  - Block-grid fix, measured on design images: the JPEG z threshold that real images impose fell
    from 5.59 to 4.18, and the `google-b` PCE threshold from 72 to 46; Qwen-Image false positives
    after JPEG 75 fell from 3% to 0%.
- **Negative results:** weighting frequency bands of the template did not separate Nano Banana
  from real images better; notching the block grid in the phase-only template as well left the
  Qwen-Image false positives and cost Nano Banana crops (78 to 76%). Thresholds set on real images
  only flagged 2.0% [0.8, 5.0] of other generators after JPEG 75, so the calibration rule now
  keeps real images and other generators each at or under 1% (JPEG threshold 3.9 to 4.1, Nano
  Banana at most one point lower).
- **Gate:** design numbers only; the held-out test above decides (no level reached).
- **Lesson:** JPEG's block grid makes any JPEG correlate with a filter learned on JPEGs; removing
  its frequencies, and comparing scores only within the same block-grid position, fixes it.

---

### 2026-12-17: FiSeR on `val` (issue #28)

- **Hypothesis:** FiSeR's DINOv3 ViT-L/16, fine-tuned with contrastive losses between real and
  generated images and between generators, places an image near others from the same source. A
  vote among its nearest labelled neighbours should then find unseen families that resemble seen
  ones, and the embedding, trained with augmentations, should hold up on degraded images.
- **Technique / issue:** [#28](https://github.com/ArthurWarlop/mpaid/issues/28), checklist rank 17;
  PR: the FiSeR pass. <https://github.com/heyongxin233/FiSeR> at `ad2637c` (MIT, nothing copied);
  the encoder `heyongxin233/FiSeR-DINOv3-ViT-L16` at `0c7bac7` (DINOv3 License, custom; not
  gated), pinned by SHA-256.
- **Config:**
  - Pass `fiser` v1, fp32 on MPS (variant `mps-fp32`); upstream's inference: 224 px resize, CLS
    token of hidden state 18, upstream's "legacy" kNN rule with k = 25 and temperature 0.05. Median
    56 ms per robust and clean image and 59 ms per original file. Embeddings match upstream within
    2.7e-6 and kNN probabilities within 1.2e-7 on 24 `calib` images.
  - The authors release no head and their neighbours are WildFake's training images, which MPAID
    does not hold. The bank here is MPAID's own `train` split, clean track: 8,263 embeddings
    (4,260 AI, 4,003 real), SHA-256 `e4f8e1d1...`, built before any `val` image was scored. It is
    the item's only fitted part (rule 12); `val` and `test_sealed` never enter it.
  - Benchmark 2.0.0, `val`, all three tracks, evaluated once; no fusion; no design choice made on
    `val`. WildFake is not in the benchmark, so nothing is excluded.
- **Results** (`val`; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main
  pool's real images, per track):

  | Metric | Robust [95% CI] | Clean [95% CI] | Original files [95% CI] |
  |---|---|---|---|
  | **Macro TPR at 1% FPR**, % (n = 29,175 / 29,175 / 30,144) | 55.5 [53.9, 57.6] | 82.9 [81.4, 84.1] | 80.1 [78.6, 81.8] |
  | Macro TPR, seen families, % (n = 20,625 / 20,625 / 21,592) | 54.2 [52.0, 56.9] | 85.7 [84.3, 87.0] | 81.8 [80.0, 83.6] |
  | Macro TPR, unseen families, % (n = 22,910 / 22,910 / 23,696) | 57.0 [55.1, 59.0] | 79.8 [77.9, 81.3] | 78.1 [76.3, 79.9] |
  | ROC-AUC (n = 29,316 / 29,316 / 30,285) | 0.923 [0.920, 0.926] | 0.976 [0.975, 0.978] | 0.977 [0.975, 0.978] |
  | ROC-AUC, NTIRE 2026 (n = 2,735 / 2,735 / 3,000) | 0.820 [0.804, 0.836] | 0.912 [0.901, 0.922] | 0.900 [0.888, 0.911] |
  | ROC-AUC, RRDataset (n = 2,740 / 2,740 / 3,000) | 0.858 [0.843, 0.872] | 0.934 [0.924, 0.944] | 0.868 [0.854, 0.882] |
  | ROC-AUC, AIGI-26 (n = 3,000 each) | 0.892 [0.882, 0.904] | 0.946 [0.938, 0.954] | 0.921 [0.911, 0.931] |
  | FPR on DOCCI, the unseen real source, % (n = 6,390) | 1.7 [1.5, 1.9] | 2.0 [1.9, 2.1] | 1.5 [1.3, 1.7] |
  | FPR on the seen real sources, % (n = 7,970 / 7,970 / 8,754) | 0.4 [0.3, 0.6] | 0.2 [0.1, 0.3] | 0.6 [0.5, 0.8] |

  - The best single detector on the robust and clean tracks: CuRe, the previous best, scores
    49.3% [47.0, 50.9] and 61.9% [59.9, 63.3], and the stacker the same. On the original files it
    is third, below the stacker (87.1%) and Smaug (83.1%).
  - Unseen families score as well as seen ones on the robust track (57.0% against 54.2%), and 4
    to 6 points lower on the other two. GPT-Image reaches 62.7% [60.6, 65.7] on the robust track
    (n = 2,034), Nano Banana 37.7% [34.8, 40.3] (n = 2,079).
  - Phone photos (hard negatives, n = 572) are flagged at 3.0% [1.4, 4.4], 2.4% and 0.9%.
- **Gate:** not applicable: a new pass, with no version on `main` to compare it with. It enters
  outside the fusion; the next fusion version is fitted with it on `calib`.
- **Lesson:**
  - A kNN vote among a contrastively trained encoder's embeddings works here even with a bank of
    only 8,263 `train` images, and holds up on the robust track better than any head-based
    detector so far.
  - The threshold is set on the main pool's real images, most of which come from the sources the
    bank holds (ImageNet, LAION). Those are flagged at 0.1-1.3%, while DOCCI, a real source the
    bank has never seen, is flagged at 1.5-2.0%, over the 1% budget on every track. Some of the
    TPR comes from the bank knowing the real sources; a verdict threshold needs a margin for
    unseen real sources, as for the stacker.
  - Every number depends on the bank: a different bank is a new pass version.

---

### 2026-12-17: OmniAID on `val` (issue #27)

- **Hypothesis:** a CLIP ViT-L/14 whose attention carries routed semantic experts (human, animal,
  object, scene, anime) and an always-on artifact expert, trained on recent generators, should
  generalize to unseen families better than a single detector head, and its semantic experts should
  keep some of that signal through JPEG and resizing.
- **Technique / issue:** [#27](https://github.com/ArthurWarlop/mpaid/issues/27), checklist rank 16;
  PR: the OmniAID pass. <https://github.com/yunncheng/OmniAID> at `5217acb` (MIT; the inference
  model vendored in `third_party/omniaid/`); the v2 CLIP checkpoint of `Yunncheng/OmniAID` at
  `279cae7` (MIT), pinned by SHA-256.
- **Config:**
  - Pass `omniaid` v1, fp32 on MPS (variant `mps-fp32`); upstream's evaluation transform (a resize
    to 336 x 336 without keeping the aspect ratio); median 315 ms per robust image, 347 ms per
    clean image and 356 ms per original file. Scores match upstream's model within 1.1e-5 on 20
    `calib` images, with the same experts chosen.
  - Benchmark 2.0.0, `val`, all three tracks, evaluated once; no fusion; no design choice made on
    `val`. GenImage SD v1.4 is in the authors' expert training data, so `genimage-sd14-test` is
    excluded from its reports, as for CuRe.
- **Results** (`val`; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main
  pool's real images, per track):

  | Metric | Robust [95% CI] | Clean [95% CI] | Original files [95% CI] |
  |---|---|---|---|
  | **Macro TPR at 1% FPR**, % (n = 27,923 / 27,923 / 28,857) | 19.1 [17.3, 20.8] | 36.5 [34.4, 39.4] | 45.8 [42.6, 47.7] |
  | Macro TPR, unseen families, % (n = 21,908 / 21,908 / 22,659) | 21.6 [19.4, 23.7] | 38.0 [35.9, 40.8] | 46.4 [43.5, 48.5] |
  | ROC-AUC (n = 28,064 / 28,064 / 28,998) | 0.746 [0.740, 0.753] | 0.851 [0.846, 0.856] | 0.910 [0.906, 0.913] |
  | ROC-AUC, NTIRE 2026 (n = 2,735 / 2,735 / 3,000) | 0.590 [0.566, 0.610] | 0.669 [0.649, 0.690] | 0.739 [0.723, 0.756] |
  | ROC-AUC, RRDataset (n = 2,740 / 2,740 / 3,000) | 0.677 [0.659, 0.698] | 0.717 [0.699, 0.738] | 0.803 [0.787, 0.817] |
  | ROC-AUC, AIGI-26 (n = 3,000 each) | 0.693 [0.674, 0.710] | 0.770 [0.753, 0.788] | 0.794 [0.778, 0.811] |

  - It ranks fifth of 18 on the robust and clean tracks, below CuRe (49.3%, 61.9%), SimLBR
    (32.6%, 58.9%) and Smaug (31.6%, 53.4%), and far above the other baselines (at most 6.0% on the
    robust track). On the original files it ranks after FSD (48.4%), below Smaug (83.1%) and the
    stacker (87.1%).
  - Unseen families score as well as seen ones, or better: 21.6% against 16.8% [14.8, 18.5] on the
    robust track. Wan (42.1%, n = 261) and Illustrious (43.6%, n = 250) are its best families on
    the robust track; Stable Diffusion (7.4%, n = 732), Ideogram (7.5%) and Aurora (7.5%) its
    worst.
  - Real photos flagged: DOCCI, the unseen real source, at 0.7% [0.5, 0.8], 0.6% and 0.1% on the
    three tracks (n = 6,390), within the budget; LAION at 2.7% [2.2, 3.3], 3.2% and 4.8%
    (n = 2,096 to 2,301), above it.
- **Gate:** not applicable: a new pass, with no version on `main` to compare it with. It enters as a
  baseline, outside the fusion; the next fusion's ablation on `calib` decides whether it is used.
- **Lesson:**
  - Routed experts on CLIP give a mid-table detector here: well above the older baselines on
    compressed images, but at less than half of CuRe on the robust track. Its fixed 336 px resize
    throws away the resolution that the original-files track rewards.
  - Its seen/unseen gap goes the other way from CuRe's (54.5% against 43.7% on the robust track),
    so it may add something to a fusion on unseen families; that is for the fusion's ablation.
  - LAION's web images are its main source of false positives on all three tracks.

---

### 2026-12-16: Aligned Datasets with Stay-Positive on `val` (issue #19)

- **Hypothesis:** a ResNet-50 trained on real photos against the same photos passed through the
  Stable Diffusion autoencoder learns the decoder's traces and nothing about the content, so it
  should find any latent-diffusion image, including unseen families. Stay-Positive's clamped last
  layer should keep real photos with unusual features from being flagged.
- **Technique / issue:** [#19](https://github.com/ArthurWarlop/mpaid/issues/19), checklist rank 15;
  PR: the Aligned pass. <https://github.com/AniSundar18/AlignedForensics> at `e4cc011` (Apache-2.0
  code, nothing copied); the "Rajan/Ours +" checkpoint from Google Drive, **no license stated**,
  fetched at install time and pinned by SHA-256.
- **Config:**
  - Pass `aligned` v1, fp32 on MPS (variant `mps-fp32`); median 64 ms per robust image, 80 ms per
    clean image and 1.35 s per original file.
  - Upstream's evaluation: native resolution, no resizing. Images larger than 1024 px are
    centre-cropped to 1024 px and cut into at most four tiles of at most 512 px, whose logits are
    averaged by area. One tile matches upstream within 2e-7 (34 `calib` images).
  - Benchmark 2.0.0, `val`, all three tracks, evaluated once; no fusion; no design choice made on
    `val`. No dataset of the benchmark is in its training data, so nothing is excluded.
  - The first original-files run grew past 47 GB of memory: MPS keeps a cache for every input shape
    it sees, and every image here has its own. The pass now empties that cache after each image
    (scores unchanged, version kept), and the footprint stayed near 3 GB.
- **Results** (`val`; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main
  pool's real images, per track):

  | Metric | Robust [95% CI] | Clean [95% CI] | Original files [95% CI] |
  |---|---|---|---|
  | **Macro TPR at 1% FPR**, % (n = 29,175 / 29,175 / 30,144) | 1.9 [1.4, 2.3] | 7.5 [6.7, 8.4] | 46.6 [44.8, 47.9] |
  | Macro TPR, unseen families, % (n = 22,910 / 22,910 / 23,696) | 2.1 [1.5, 2.6] | 8.3 [7.2, 9.4] | 44.1 [42.7, 45.3] |
  | ROC-AUC (n = 29,316 / 29,316 / 30,285) | 0.566 [0.560, 0.573] | 0.655 [0.649, 0.661] | 0.878 [0.874, 0.882] |
  | ROC-AUC, NTIRE 2026 (n = 2,735 / 2,735 / 3,000) | 0.557 [0.536, 0.581] | 0.593 [0.572, 0.613] | 0.767 [0.748, 0.783] |
  | ROC-AUC, RRDataset (n = 2,740 / 2,740 / 3,000) | 0.514 [0.492, 0.536] | 0.563 [0.542, 0.584] | 0.807 [0.790, 0.822] |
  | ROC-AUC, AIGI-26 (n = 3,000 each) | 0.643 [0.623, 0.663] | 0.722 [0.702, 0.739] | 0.762 [0.745, 0.778] |

  - Stable Diffusion, the autoencoder it was trained against: 99.7% [99.3, 100.0] on the original
    files, 58.2% [56.6, 60.5] on the clean track and 12.7% [10.4, 14.5] on the robust track
    (n = 982). HunyuanImage falls from 100% to 2.0% [0.7, 3.6] and 0.2% (n = 410).
  - On the original files it ranks between FSD (48.4%) and PatchCraft (33.0%), far below Smaug
    (83.1%) and the stacker (87.1%). On the robust track it is near chance (1% at 1% FPR).
  - Real photos flagged on the original files: 0.4% of the seen sources and 1.8% [1.7, 2.0] of
    DOCCI (n = 6,390), the unseen real source.
- **Gate:** not applicable: a new pass, with no version on `main` to compare it with. It enters as a
  baseline, a negative result on the robust and clean tracks, and is not in the fusion.
- **Lesson:**
  - The decoder's traces are what the network finds, and they do not survive the JPEG 75 pass that
    every clean and robust image goes through. The original files keep them, which is why this
    detector looks reasonable there and nowhere else.
  - Stay-Positive did not stop false positives on an unseen real source: DOCCI is flagged at almost
    twice the 1% budget on the original files.
  - Any native-resolution pass must release the MPS cache per image: one shape per image is a leak
    of about 27 MB per shape (measured on a random ResNet-50 stem, 60 shapes).

---

### 2026-12-16: SynthID detector, held-out test on Qwen-Image-Bench (issue #125, negative)

- **Hypothesis:** the frozen detector (SynthID-AI-Watermark-Detector `7efa643`, thresholds PCE 72,
  z 4.35) reaches level 1 of #125 (at least 95% of unmodified Nano Banana images found) and level 2
  (at least 80% under each condition) on Google images from a source it never saw.
- **Technique / issue:** [#125](https://github.com/ArthurWarlop/mpaid/issues/125). Protocol
  published before scoring
  ([comment](https://github.com/ArthurWarlop/mpaid/issues/125#issuecomment-7781564465)).
- **Config:** Qwen-Image-Bench (`d2493de`), the four Google folders, every image whose ID is
  divisible by 5: 200 each from Nano Banana 2.0, Nano Banana Pro, Imagen 4.0 and Imagen 4.0 Ultra,
  all 1024 x 1024. Five conditions as in the design set. Scored once. Outside the benchmark: no
  `val`, no `test_sealed`.
- **Results** (Wilson 95% intervals):

  | Images | n | none | crop | JPEG 75 | half | screenshot |
  |---|---:|---:|---:|---:|---:|---:|
  | Nano Banana, pooled | 400 | 91.0 [87.8, 93.4] | 59.0 [54.1, 63.7] | 67.0 [62.2, 71.4] | 91.5 [88.4, 93.9] | 75.8 [71.3, 79.7] |
  | Nano Banana Pro (PNG) | 200 | 97.0 [93.6, 98.6] | 92.5 [88.0, 95.4] | 70.0 [63.3, 75.9] | 97.0 [93.6, 98.6] | 97.0 [93.6, 98.6] |
  | Nano Banana 2, PNG | 58 | 93.1 [83.6, 97.3] | 81.0 [69.1, 89.1] | 62.1 [49.2, 73.4] | 93.1 [83.6, 97.3] | 91.4 [81.4, 96.3] |
  | Nano Banana 2, stored as JPEG | 142 | 81.7 [74.5, 87.2] | 2.8 [1.1, 7.0] | 64.8 [56.6, 72.2] | 83.1 [76.1, 88.4] | 39.4 [31.8, 47.7] |
  | Imagen 4 and 4 Ultra, PNG | 306 | 96.1 | 92.2 | 47.7 | 95.8 | 96.1 |
  | Imagen 4 and 4 Ultra, stored as JPEG | 94 | 54.3 | 0.0 | 40.4 | 57.4 | 5.3 |

  - The source JPEGs are high quality (first quantisation step 2). Every hit is the `google-b`
    pattern.
- **Gate:** level 1 not reached (91.0%, upper bound 93.4%); level 2 not reached (crop 59%, JPEG
  75 67%). No level is claimed. Nano Banana Pro alone would meet both levels except at JPEG 75.
- **Lesson:**
  - The patterns carry over to a new source: unmodified PNGs are found in 93 to 97% of cases,
    also after a crop, a resize or a screenshot.
  - The design set was all PNG, so it missed the commonest real case: an image saved as JPEG and
    then cropped or resized. The JPEG statistic reads only the unshifted, unscaled position, and
    the correlation search does not survive JPEG. The JPEG templates also generalise less well
    than the patterns (JPEG 75: 44 to 70% here, against 93% on the design set).
  - Next design: a JPEG-aware statistic with the same shift and scale search, designed on
    JPEG-stored design images. Qwen-Image-Bench is now seen; the next claim needs another
    held-out source.

### 2026-12-16: SynthID patterns of Google and OpenAI, and a standalone detector (issue #125)

- **Hypothesis:** the two Google patterns of the 2026-12-15 entry are SynthID. One detector with a
  template per pattern, a scale search and a JPEG statistic can reach the level-2 target of issue
  #125 (at least 80% after a crop, JPEG 75, half size and a screenshot, at 1% false positives on
  real photos). And since OpenAI also uses SynthID, the same method should learn its pattern.
- **Technique / issue:** [#125](https://github.com/ArthurWarlop/mpaid/issues/125). The detector
  now lives in its own repository,
  [SynthID-AI-Watermark-Detector](https://github.com/ArthurWarlop/SynthID-AI-Watermark-Detector)
  (Apache-2.0, commit `eb13fe1`), which MPAID will wrap as a pass.
- **Config:**
  - Data outside the benchmark, plus images that are `reserve`, `train` or `calib` under both 1.x
    and 2.0.0. No `val`, no `test_sealed`, and Qwen-Image-Bench (held out for the final numbers)
    unopened.
  - Detector: stretch to 1024 x 1024; half-resolution chroma residual (Google patterns) or RGB
    residual (OpenAI); phase-only correlation over every shift; scales from 0.55 to 1 (crops) and
    one-axis stretches to 1.075 (screenshot borders). JPEG: a whitened matched filter learned on
    JPEG-compressed fit images, read at zero shift.
  - Conditions: the benchmark's own operations (crop, JPEG 75 with 4:2:0, half size, screenshot).
    A threshold pair pooled over all conditions at the 99.5th percentile of real crops.
- **Results:**
  1. **Prototype v2** (2,150 real crop-conditions; Wilson 95% intervals in brackets where given):

     | Condition | Real crops (n = 430) | Nano Banana (n = 100) | Gemini 3.1 Flash, 2048 px (n = 40) | Gemini 2.0 Flash (n = 60) | So-Fake Imagen 3 (n = 40) |
     |---|---:|---:|---:|---:|---:|
     | none | 1.2% | 100% | 100% | 98.3% | 65.0% |
     | crop | 0.5% | 100% | 100% | 96.7% | 60.0% |
     | JPEG 75 | 1.9% | 95.0% [88.8, 97.8] | 95.0% | 13.3% | 2.5% |
     | half | 0.7% | 100% | 100% | 93.3% | 65.0% |
     | screenshot | 0.9% | 100% | 100% | 98.3% | 65.0% |

     - Screenshots failed at first (78%) because the border makes the content larger than the
       frame along one axis; adding one-axis stretches to the search fixed it.
     - The JPEG statistic catches 85-86% of Nano Banana at JPEG 75 on its own (n = 200, 320 reals).
     - Two conditions exceed 1% on real photos (1.2% and 1.9%), so the thresholds were calibrated
       (result 4).
     - So-Fake Imagen 3's 65% is a dataset property: about a third of its images carry no pattern.
  2. **Google's detector.** I uploaded 10 of 40 prepared images by hand to the SynthID Detector
     portal (no automation, rule 7); predictions were sealed first (key SHA-256 `76392492...`,
     posted on #125). All 10 answers match the prediction. My detector agrees with the portal on
     9 of 9 Google images and controls (Wilson 95%: 70 to 100%): both pattern families are
     SynthID, and the Imagen 4 sets without the pattern carry no watermark. The portal also found
     SynthID in a gpt-image-2 image that the Google templates miss.
  3. **OpenAI** (synthid-research-2026, design ids only): a template from 200 gpt-image-2 images
     finds 96% of 100 held-out-prompt images at full resolution (median PCE 8,409) and 92% at
     half resolution, and 100% of 20 gpt-image-2.5 images; 0% of Nano Banana. A Nano Banana
     template finds 2% of gpt-image-2. Negatives: FLUX.2 1-3%, Qwen-Image-2.1 0-2%, real crops
     0.3-0.7% (n = 100, 100, 300; threshold at their pooled 99th percentile). Control: 141 real
     photos cut to 1254 px and resized the same way never pass (maximum PCE 41.6).
  4. **Calibration** (new repository, commit `7efa643`; design set, not `val`). A fixed rule: the
     threshold pair with the best mean detection rate among those that flag at most 1% of 1,150 real
     photos (1,000 centre crops from eight sources, 150 full-size) under every condition. Result:
     PCE 72, z 4.35. Real photos flagged: 0.7 to 1.0% per condition (upper 95% bound 1.7%). Nano
     Banana (n = 100): 100, 100, 93.0 [86.3, 96.6], 100, 100% (none, crop, JPEG 75, half,
     screenshot); Gemini 3.1 Flash (n = 60) 91.7 to 100%; gpt-image-2 (n = 100) 84 to 89%; Gemini
     2.0 Flash (n = 60) 92 to 98% but 16.7% at JPEG 75; So-Fake Imagen 3 (n = 90) 58 to 66%, 1.1%
     at JPEG 75; FLUX.2 and Qwen-Image-2.1 0 to 2%. Negative: app screenshots (RICO, n = 70) are
     flagged 4.3 to 10.0%, the only real source well over 1%.
  5. **Other detectors.** Of GitHub's SynthID image detectors, reverse-SynthID matches real photos
     as often as Gemini images (2026-12-10 entry), Rinne414's template matcher reports 0 of 33
     held-out images itself (templates from 10 to 30 images), and newideas99's CNNs are trained
     against regenerated copies and checked on their own pairs only.
- **Gate:** none yet: no pass in MPAID. On design data, Nano Banana meets the level-2 target of
  #125; levels 1 to 3 need the held-out test (Qwen-Image-Bench, then `val` once), next, before a
  pass wraps the package.
- **Lesson:**
  - SynthID's image watermark has a fixed part per deployment that 200 public images reveal. Each
    company and model generation has its own pattern (two Google, one OpenAI so far), so a
    detector needs one template per pattern and a new one whenever a model changes it.
  - Google's portal, used by hand, is the only check that the pattern is the watermark; it agreed.
  - JPEG 75 is handled only when the image was not also moved or resized, and only for the newer
    Google pattern and OpenAI's.
  - Flat interfaces (app screenshots) are the main source of false positives.

### 2026-12-15: A fixed chroma pattern in Google images (issue #125)

- **Hypothesis:** Gemini images carry a fixed, content-independent pattern that a template averaged
  over many images can find. If the same pattern appears in other Google models of other
  architectures, and not in other generators or real photos, it is more likely the SynthID watermark
  than a generator's fingerprint.
- **Technique / issue:** [#125](https://github.com/ArthurWarlop/mpaid/issues/125), branch
  `pass/synthid`. My own code. Learned templates stay under the data root
  (`derived/synthid/`), not in the repository.
- **Data rules:**
  - Design uses only images that are `reserve`, `train` or `calib` under both benchmark 1.4.0 and
    the 2.0.0 splits of `data/benchmark-2`, which put every Treasure Nano Banana image in `val` or
    `test_sealed`.
  - Also used: two new sets outside the benchmark, `synthid-research-2026` (bigdatamark, design part
    only: ids not divisible by 4) and `t2i-corebench-google`.
  - No `val`, no `test_sealed`.
  - Learning images: T2I-CoReBench Nano Banana 2 and Pro (`reserve`, 1024 x 1024 PNG) and Gemini
    2.0 Flash, each split in two halves by prompt (SHA-256 of the prompt key). Templates are fitted
    on one half and tested on the other.
- **Config:**
  - Residual: image minus a Gaussian blur (sigma 1).
  - Template: the mean residual of the fit half, minus its 16-px (RGB) or 8-px (chroma) periodic
    part.
  - Score: phase-only correlation (the image's spectrum divided by its magnitude) with the template,
    over every shift. The statistic is the peak-to-correlation energy (PCE).
  - Thresholds: 99th percentile of the same score on real centre crops (RAISE, DOCCI, SCMI30,
    AIGI-26, LAION, RRDataset, NTIRE and RICO screenshots), under the same condition.
  - Numbers are shares of images above that threshold, with n. 95% intervals are Wilson intervals
    where given.
- **Results:**

  1. **Fixed pattern at 1024 px (method 1).** The template of 3,312 Nano Banana 2 and Pro images
     (RGB, aperiodic part) flags 100% of 300 Nano Banana 2 and 300 Nano Banana Pro images of other
     prompts, at 1% FPR on 2,170 real crops.

     | Images | n | Flagged |
     |---|---:|---:|
     | Imagen 3 (CFE) | 300 | 1.0% |
     | So-Fake Imagen | 211 | 0.9% |
     | Firefly, Midjourney | 40 each | 2.5-7.5% |

  2. **Position, colour and scale (method 2).**
     - The pattern is tied to the image frame: a search over shifts finds it after a crop.
     - It lives mostly in the chroma planes. A half-resolution Cb/Cr template gives a median PCE of
       12,500 on Nano Banana, against 30 at the real 99th percentile.
     - It is defined in **normalised image coordinates**:
       - Gemini 3.1 Flash Image files at 2048 px (bigdatamark, quality-100 JPEG) match after
         downscaling to 1024 (40 of 40, minimum PCE 55, median 1,256).
       - Google's own 1024 px re-downloads match too (40 of 40).
       - Gemini 2.0 Flash's non-square images match their own template after a stretch to 1024 x
         1024 (97.6% of 3,204). Square crops of them match under 1%.
     - OpenFake's 10 `reserve` Nano Banana Pro JPEGs match under no hypothesis. Their odd sizes
       (1928 x 1076 and others) suggest they are not original files.

  3. **Robustness at the true scale** (100 Nano Banana 2 + 100 Pro, held-out prompts; 480 real
     crops; phase-only correlation):

     | Condition | RGB template | Half-res chroma template |
     |---|---:|---:|
     | none | 100% | 100% |
     | crop, 60-95% of each side, any position | 100% | - |
     | half size | 59.5% (template learned after halving: 97.0%) | 100% |
     | screenshot (benchmark op, true scale) | 93.0% | - |
     | JPEG 75, 4:2:0 | 19.5% | 2.0% |

     The ceiling for JPEG 75 is low. Even with a whitened matched filter at the known alignment
     (template learned on JPEG-compressed images), it flags 54-65% (z median about 7).

  4. **One pattern or many (method 3).** Templates were learned per model and tested across
     models (chroma, PCE above about 30):

     | Images | n | Gen B (Nano Banana template) | Gen A (Gemini 2.0 Flash template) |
     |---|---:|---:|---:|
     | Nano Banana 2 and Pro, held-out prompts | 200 | 100% | - |
     | Gemini 3.1 Flash Image (bigdatamark, design part) | 40 | 100% | - |
     | T2I-CoReBench Imagen 4 | 4,320 | 71.8%, bimodal | - |
     | T2I-CoReBench Gemini 2.0 Flash | 4,320 | 0.5% | 92.1% square, 97.6% non-square |
     | So-Fake Imagen 3 | 90 | 0% | 65.6% |
     | So-Fake Imagen 4 | 121 | 0.8% | 0% |
     | Treasure Imagen 4 (native sizes) | 332 | 0.6% | 3.3% |
     | CFE Imagen 3 (own template too: 2.5%) | 926 | 1.2% | - |
     | FLUX.2, Qwen-Image-2.1, gpt-image-2 (same prompts) | 60 | 0% | - |

     Correlation of learned templates: Gen B vs Imagen 4's own template 0.465; Gen A vs Gen B 0.004.

- **Gate:** none yet. This entry records methods 1 to 3. No pass is built or merged.
- **Lesson:**
  - Google images carry at least two families of fixed chroma pattern, each shared by models of
    different architectures (Gen B: Nano Banana 2, Nano Banana Pro, Gemini 3.1 Flash Image and
    Imagen 4; Gen A: Gemini 2.0 Flash and Imagen 3).
  - The same model carries it in one dataset and not in another. That fits a watermark, which
    Vertex AI lets Imagen users disable. A generator's fingerprint would always be there.
  - It is not proof. I cannot check which images Google's own detector calls watermarked, and the
    rules keep that detector out of the pipeline.
  - JPEG 75 removes most of the pattern. That is the hard part of Level 2.
  - Two negative side results. AIGI-26's 3,330 `reserve` fakes carry no generator labels; 19 of
    them pass the real 99th percentile, as chance predicts, so it is no source of Google images.
    reverse-SynthID's v4 codebook still does not match these images (its 2026-12-10 entry).

### 2026-12-14: CLIDE on `val` (issue #20)

- **Hypothesis:** a generated image's CLIP embedding lies further from the real photos around it
  than a real photo's does. No detector is trained, so unseen generators should cost nothing.
- **Technique / issue:** [#20](https://github.com/ArthurWarlop/mpaid/issues/20), checklist rank 14;
  PR: the CLIDE pass. <https://github.com/FujitsuResearch/domain-adaptive-image-detection> at
  `9ce640e`, **CC BY-NC 4.0 with patent rights reserved**: the pass is my own code for the published
  formula, and the authors' 5,000 COCO embeddings are fetched at install time, pinned by SHA-256.
- **Config:**
  - Pass `clide` v1, fp32 on MPS (variant `mps-fp32`), median 88 ms per robust image and 97 ms per
    original file, with other work on the machine.
  - The paper's k = 500 neighbours and m = 400 directions. The squared distances match upstream's
    whitening function within 3e-6 (relative) on 50 `calib` images.
  - Benchmark 1.4.0, `val`, all three tracks, evaluated once; no fusion; no design choice made on
    `val`.
- **Choice of the reference set, on `calib`** (GenImage SD v1.4 left out). My rule, written before
  scoring: keep upstream's COCO photos unless `calib`'s own real photos give a higher ROC-AUC on the
  robust track, each image scored with references from other groups only.

  | Reference set | Robust, ROC-AUC [95% CI] (n = 19,940) | Original files, ROC-AUC [95% CI] (n = 21,231) |
  |---|---|---|
  | Upstream's COCO photos | 0.304 [0.295, 0.313] | 0.292 [0.283, 0.301] |
  | `calib`'s real photos | 0.818 [0.812, 0.825] | 0.857 [0.852, 0.863] |

  - **I did not follow my rule**, which picks `calib`'s photos. A second check, made after seeing
    these numbers, showed that they win by recognizing their own dataset. With references from
    OpenFake's reals only, the ROC-AUC against the fakes is 0.994 on OpenFake's reals and 0.314 on
    Community Forensics'; with Community Forensics' reals as references, 0.299 and 0.479 (robust
    track, 1,500 reals of each and 2,000 fakes; descriptive, no interval).
  - The pass therefore keeps upstream's references, and I ran `val` expecting it to fail.
- **Results** (`val`; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main
  pool's real images, per track):

  | Metric | Robust [95% CI] | Clean [95% CI] | Original files [95% CI] |
  |---|---|---|---|
  | **Macro TPR at 1% FPR**, % (n = 21,355 / 21,355 / 22,114) | 0.2 [0.1, 0.4] | 1.0 [0.7, 1.2] | 0.9 [0.7, 1.1] |
  | Macro TPR, unseen families, % (n = 15,959 / 15,959 / 16,535) | 0.5 [0.2, 0.8] | 1.4 [0.9, 1.9] | 1.5 [1.1, 2.0] |
  | ROC-AUC (n = 21,496 / 21,496 / 22,255) | 0.478 [0.468, 0.486] | 0.461 [0.451, 0.470] | 0.437 [0.428, 0.447] |
  | ROC-AUC, NTIRE 2026 (n = 2,735 / 2,735 / 3,000) | 0.510 [0.488, 0.532] | 0.505 [0.482, 0.526] | 0.480 [0.460, 0.501] |
  | ROC-AUC, RRDataset (n = 2,740 / 2,740 / 3,000) | 0.682 [0.662, 0.701] | 0.701 [0.680, 0.720] | 0.698 [0.678, 0.717] |
  | FPR on screenshots, % (n = 652) | 1.1 [0.3, 2.0] | 2.8 [1.4, 4.2] | 2.8 [1.2, 4.4] |

  - No better than chance: a random score has a TPR of 1% at 1% FPR. The main pool's ROC-AUC is
    below 0.5 on every track, so the real photos lie slightly further from the references than the
    fakes.
  - The best family is Seedream, at 3.7% [1.6, 6.2] on the clean track (n = 269). RRDataset is the
    only set where the fakes rank higher, and its TPR there is still at most 0.2% on every track.
  - Rank correlation (Spearman) with CuRe, SimLBR, Smaug, B-Free, PatchCraft, FSD and PROBE is
    between -0.14 and 0.11 on every track. It is different from them, but because it carries no
    signal here.

- **Gate:** not applicable: a new pass, with no version on `main` to compare it with. It enters as a
  baseline, a negative result, and is not in the fusion.
- **Lesson:**
  - The distance measures how much a photo looks like the reference photos, not whether it is real.
    That may be why the paper's numbers are high: COCO-like real photos close to a COCO reference. I
    did not test that.
  - A reference set from my own data would have looked excellent on `calib` and failed on any new
    source of photos. Before I trust a fit on real images, I test it on a real source it has not
    seen. That is the point of the sources benchmark 2.0.0 keeps out of `calib`.
  - Flipping the sign is no way out: the direction changes with the set (RRDataset against the main
    pool).

---

### 2026-12-14: Stacker v5, Smaug on small inputs, on `val` (rejected)

- **Hypothesis:** Smaug catches small images that CuRe misses, so ranking small inputs by both should
  raise the two 256 px tracks and leave the original files, nearly all large, as they are.
- **Technique / issue:** roadmap step, no technique issue; the pass is from
  [#16](https://github.com/ArthurWarlop/mpaid/issues/16). Code on branch `fusion/stacker-v5` at
  `9dbbf56`, not merged.
- **Rules, written down (commit `e33dfa5`) before this version was fitted or scored on `val`:**
  - The design follows Smaug's ablation on `calib` (below), whose rule it passed. Nothing else
    changes from version 2: large inputs do not read Smaug.
  - One evaluation on `val`, of one version. It becomes the default only if **both** hold: the fusion
    gate of benchmark 1.4.0 passes against stacker v2, and on the robust track the gain is also
    significant with OpenFake's fakes left out of the measure.
  - Rule 5 (runtime) is accepted beforehand if the primary metric gains at least 2 points.
  - If it fails, version 2 stays, and no variant of this version is tried on `val`.
- **Config:**
  - Fitted on `calib` only, GenImage SD v1.4 left out (small regime: 22,017 real and 21,608 fake
    images). Small thresholds: AI above 0.839, real below 0.072. The large regime's parameters come
    out identical to version 2's.
  - Benchmark 1.4.0, `val`, all three tracks, evaluated once. Gate: `scripts/gate.py --fusion`,
    stacker v2 against v5, GenImage SD v1.4 left out on both sides. Outputs in
    `results/experiments/2026-12-14-stacker-v5-gate.json` and `-no-openfake.json`.
- **Results** (`val`, GenImage SD v1.4 excluded; 95% intervals from 1,000 group resamples, paired
  for the changes; each at its own 1% FPR threshold on the main pool's real images; n = 30,736
  images on the robust and clean tracks and 32,258 on the original files):

  | Metric | Track | Stacker v2 [95% CI] | Stacker v5 [95% CI] | Change [paired 95% CI] |
  |---|---|---|---|---|
  | **Macro TPR at 1% FPR**, % | robust | 48.5 [46.7, 50.4] | 57.1 [54.6, 59.1] | **+8.5 [+6.3, +10.1]** |
  | The same without OpenFake's fakes (n = 25,494), % | robust | 50.0 | 54.5 | **+4.5 [+2.2, +6.5]** |
  | Macro TPR at 1% FPR, % | clean | 60.6 [58.3, 62.3] | 64.9 [61.4, 67.5] | +4.3 [+2.0, +6.1] |
  | Macro TPR at 1% FPR, % | metadata | 85.4 [84.1, 86.9] | 85.7 [84.4, 87.0] | +0.3 [-0.2, +0.8] |
  | Macro TPR, unseen families, % | robust | 39.6 [37.4, 42.0] | 51.0 [47.9, 53.6] | |
  | ROC-AUC | robust | 0.835 [0.829, 0.841] | 0.891 [0.887, 0.896] | |
  | ECE | robust | 0.041 | 0.073 | **+0.033 [+0.030, +0.034]** |
  | ECE | clean | 0.050 | 0.061 | **+0.011 [+0.005, +0.021]** |

  - What the gate rejects, besides the ECE (rule 4) on both 256 px tracks, is three real slices
    (rule 3):

    | Slice (FPR) | Track | n | Stacker v2, % | Stacker v5, % | Change [paired 95% CI] |
    |---|---|---|---|---|---|
    | Human art | robust | 1,006 | 3.1 | 5.1 | **+2.0 [+0.7, +3.4]** |
    | Real images last saved as JPEG at quality 80-95 | robust | 3,408 | 1.5 | 2.0 | **+0.5 [+0.2, +0.7]** |
    | NTIRE 2026 real | metadata | 1,500 | 5.0 | 5.6 | **+0.6 [+0.1, +1.3]** |

  - No fake slice loses over 2 points. On the robust track, GPT Image gains most among the large
    families (52.7% to 66.0%, n = 1,253), then Veo (41.4% to 51.6%, n = 558) and Nano Banana (20.7%
    to 30.1%, n = 1,310).
  - Verdicts on the robust track (main pool, n = 20,506): 26.8% [26.1, 27.4] of the images decided
    (v2: 8.1%), 34.5% [33.5, 35.4] of the fakes called AI (15.0%), 0.5% [0.3, 0.6] of the reals
    called AI (0.4%). On the clean track (same n), 2.2% [1.9, 2.5] of the reals are called AI
    (0.4%).
  - Median runtime from the cache: 496 ms per robust image (v2: 292 ms), 1.7 times as long. Accepted
    by the rule above, so rule 5 is not a reason for the rejection.
- **Gate:** **rejected**: rule 3 fails on the robust track and the original files, rule 4 on the
  robust and clean tracks. The gain and the extra check pass. Version 2 stays the default fusion.
- **Lesson:**
  - The largest gain so far on the primary metric, and it reaches unseen families (+11 points). As
    for versions 3 and 4, what fails is what `calib` does not hold: its real images are ImageNet and
    LAION photos, with no artwork. No rule on `calib` can warn about human art.
  - The ECE fails because the fused score is too low on `val`: on the robust track, images scored
    0.2 to 0.4 are fake 44% of the time (n = 2,910). Version 2 had 30% there (n = 5,241).
  - Three fusions in a row gain a lot and fail on real images. The next step is not another fusion
    but real images in `calib` that look like these: human art, degraded photos, JPEGs of good
    quality. That changes the splits, so it belongs to benchmark 2.0.0, whose `val` changes too.

---

### 2026-12-14: PROBE's ResNet-50 on `val` (issue #24)

- **Hypothesis:** a plain ResNet-50 refined on samples chosen to be hard for it might generalize
  further than its training set, GenImage SD v1.4, for 16 ms per image.
- **Technique / issue:** [#24](https://github.com/ArthurWarlop/mpaid/issues/24), checklist rank 13;
  PR: the PROBE pass. <https://github.com/Amamiya-C/PROBE-AIGI-Detection> at `b145f71`. No license
  for the code or the weights: the pass is my own code, and the weights are fetched from ModelScope
  at install time, pinned by SHA-256.
- **Config:**
  - Pass `probe_resnet50` v1, fp32 on MPS (variant `mps-fp32`), median 16 ms per robust image and
    115 ms per original file, with other work on the machine.
  - The published evaluation: no resizing, 224 px tiles without overlap, mean logit over the tiles.
    Scores match upstream's code within 1.9e-6 on 50 `calib` images.
  - Contamination: trained on GenImage SD v1.4, so `genimage-sd14-test` is left out of its reports,
    as for CuRe and SimLBR.
  - Benchmark 1.3.0, `val`, all three tracks, evaluated once; no fusion; no design choice made on
    `val`.
- **Results** (`val`, GenImage SD v1.4 excluded; 95% intervals from 1,000 group resamples; threshold
  at 1% FPR on the main pool's real images, per track):

  | Metric | Robust [95% CI] | Clean [95% CI] | Original files [95% CI] |
  |---|---|---|---|
  | **Macro TPR at 1% FPR**, % (n = 20,365 / 20,365 / 21,096) | 5.5 [4.7, 6.6] | 7.7 [6.6, 9.2] | 32.1 [29.9, 34.1] |
  | Macro TPR, unseen families, % (n = 15,219 / 15,219 / 15,767) | 2.7 [2.0, 3.6] | 4.0 [3.0, 5.1] | 19.6 [17.7, 21.4] |
  | ROC-AUC (n = 20,506 / 20,506 / 21,237) | 0.561 [0.553, 0.569] | 0.677 [0.669, 0.685] | 0.798 [0.792, 0.804] |
  | TPR, NTIRE 2026 fakes, % (n = 1,369 / 1,369 / 1,500) | 4.2 [3.2, 5.8] | 6.4 [5.0, 8.1] | 20.7 [18.2, 24.0] |
  | FPR, NTIRE 2026 reals, % (n = 1,366 / 1,366 / 1,500) | 2.0 [1.3, 3.1] | 1.9 [1.2, 2.8] | 3.0 [2.1, 3.9] |
  | FPR on screenshots, % (n = 652) | 0.3 [0.0, 0.9] | 0.3 [0.0, 0.8] | 0.0 [0.0, 0.0] |
  | FPR on renders, % (n = 743) | 1.2 [0.5, 2.1] | 2.8 [1.6, 4.2] | 3.0 [1.7, 4.4] |

  - Robust track: level with the first baselines, Community Forensics (5.0% [4.1, 5.8]) and DDA
    (4.9% [4.0, 5.7]), far below CuRe (48.5%), which learned from the same set.
  - Original files: level with PatchCraft (32.0% [29.7, 34.3]) and below the other trained pixel
    passes except nonescape mini. It knows Stable Diffusion (92.6% [90.9, 94.8], n = 732) and
    Ideogram (73.3% [69.9, 77.3], n = 574), and misses the newest generators: GPT Image 4.7% [3.5,
    5.9] (n = 1,253), Veo 6.6% [4.3, 8.6] (n = 560), Sora 2.4% [0.8, 4.4] (n = 255).
  - **Part of that is the file format.** On the original files of the main pool it catches 41.3% of
    the PNG fakes (n = 6,400) and 14.3% of the JPEG ones (n = 4,287), while 99% of the real images
    are JPEGs (10,227 of 10,361). Fakes in JPEG are also other generators, so the two effects are
    not separated; these two rates are descriptive and have no interval.
  - Rank correlation (Spearman) with the other pixel passes, every image of the track (n = 31,726
    robust and clean, 33,276 metadata):

    | Track | CuRe | SimLBR | Smaug | B-Free | PatchCraft | FSD |
    |---|---|---|---|---|---|---|
    | robust | 0.07 | 0.16 | -0.05 | -0.01 | -0.05 | 0.56 |
    | clean | 0.30 | 0.38 | 0.39 | 0.13 | 0.07 | 0.01 |
    | metadata | 0.52 | 0.54 | 0.57 | 0.53 | 0.36 | 0.45 |

- **Gate:** not applicable: a new pass, with no version on `main` to compare it with. It enters as a
  baseline (checked by the Mac's detection job) and is not in the fusion.
- **Lesson:**
  - Hard samples did not buy a ResNet-50 much reach: unseen families stay at 2.7% on the robust
    track. CuRe learned from the same generator and reaches 39.7% there, so the backbone and the
    training matter more than the data here.
  - I do not plan a fusion test. nonescape mini, about as good on the original files and better on
    clean images, added nothing on large inputs, and this pass is weaker on small ones.
  - The authors also publish a DINOv2 detector, 15.8 points of mean balanced accuracy better by
    their own numbers (93.9% against 78.1%). It is a separate technique and gets its own issue.

---

### 2026-12-14: Smaug on small inputs, an ablation on `calib` (issue #16)

- **Hypothesis:** stacker v2 ranks small inputs by CuRe alone. Smaug is the third-best pass on the
  256 px tracks and learned from other data than CuRe, so reading both should catch more there.
- **Technique / issue:** [#16](https://github.com/ArthurWarlop/mpaid/issues/16), checklist rank 10.
- **Config:**
  - Stacker v2's setup (benchmark 1.3.0, GenImage SD v1.4 left out, same folds, weights and
    regimes), with `smaug` v1 read next to CuRe in the small regime. Large inputs as in version 2.
    Out-of-fold scores on `calib` only; `val` was not read.
  - Rule fixed in the pass's entry, before its `calib` scores were read: at least 1 point on both
    256 px tracks, also without OpenFake's fakes in fit and measure, with paired intervals above 0.
- **Results** (`calib`, out of fold; TPR at 1% FPR over all fakes, not the macro-average; change
  with its paired 95% interval from 500 group resamples):

  | Track | OpenFake's fakes | n | Stacker v2, % | With Smaug, % | Change | Rule |
  |---|---|---|---|---|---|---|
  | robust | in | 19,940 | 49.36 | 55.58 | +6.22 [+4.76, +7.87] | passes |
  | robust | out | 17,428 | 53.43 | 57.67 | +4.24 [+2.96, +5.89] | passes |
  | clean | in | 19,940 | 65.72 | 72.42 | +6.70 [+5.69, +7.86] | passes |
  | clean | out | 17,428 | 71.53 | 76.70 | +5.17 [+4.22, +6.19] | passes |
  | metadata | in | 21,231 | 92.71 | 92.96 | +0.25 [-0.18, +0.54] | not in the rule |
  | metadata | out | 18,719 | 98.12 | 98.22 | +0.11 [-0.04, +0.32] | not in the rule |

  - After the rule passed, a check per dataset, OpenFake's fakes included, each side at its own 1%
    FPR threshold: neither of `calib`'s two real datasets gets significantly more false positives on
    any track (robust: 1.21% to 1.27% on Community Forensics' reals, n = 2,903, and 0.89% to 0.86%
    on OpenFake's, n = 6,396), and no fake dataset loses significantly. Synthbuster does not move on
    the robust track (58.8% to 58.6%, n = 2,888); the other four gain 6.0 to 12.2 points.
- **Gate:** not run yet. The rule passes, so the next fusion version reads CuRe and Smaug on small
  inputs. But the fusion gate also asks for a significant gain on the original files, where only
  4.7% of `val`'s fakes are small (656 of 13,876): this version can hardly show one. That is open
  question 13, asked before the version is fitted or scored on `val`.
- **Lesson:**
  - About what SimLBR gave there (+6.4 and +8.8). SimLBR then failed rules 2 to 4 on `val`, so a
    gain on `calib` promises nothing about the gate.
  - The fusion gate was written when no fusion could gain on the 256 px tracks, and has no case for
    one that gains only there.

---

### 2026-12-14: nonescape mini in the stacker, an ablation on `calib` (issue #18)

- **Hypothesis:** nonescape mini is cheap (34 ms) and of a family the fusion does not have, so even
  a small gain would pay for itself.
- **Technique / issue:** [#18](https://github.com/ArthurWarlop/mpaid/issues/18), checklist rank 12.
- **Config:**
  - Stacker v2's setup (benchmark 1.3.0, GenImage SD v1.4 left out, same folds, weights and
    regimes), with `nonescape_mini` v1 added to one regime at a time. Tested against version 2,
    since Smaug did not enter (entry below). Out-of-fold scores on `calib` only; `val` was not read.
  - Rules fixed in the pass's entry, before its `calib` scores were read. Large inputs: at least 0.5
    points on the original files. Small inputs: at least 1 point on both 256 px tracks. Each gain
    must also hold without OpenFake's fakes, in fit and measure, with paired intervals above 0.
- **Results** (`calib`, out of fold; TPR at 1% FPR over all fakes, not the macro-average; change
  with its paired 95% interval from 500 group resamples):

  | Regime | Track | OpenFake's fakes | n | Stacker v2, % | With nonescape mini, % | Change | Rule |
  |---|---|---|---|---|---|---|---|
  | Large | metadata | in | 21,231 | 92.71 | 92.71 | +0.00 [-0.27, +0.25] | fails |
  | Large | metadata | out | 18,719 | 98.12 | 98.10 | -0.01 [-0.10, +0.16] | fails |
  | Small | robust | in | 19,940 | 49.36 | 49.28 | -0.08 [-1.16, +0.35] | fails |
  | Small | robust | out | 17,428 | 53.43 | 53.22 | -0.21 [-1.08, +0.38] | fails |
  | Small | clean | in | 19,940 | 65.72 | 66.66 | +0.94 [+0.37, +1.51] | fails |
  | Small | clean | out | 17,428 | 71.53 | 72.63 | +1.09 [+0.39, +1.64] | passes |

- **Gate:** not run: both rules say no, so there is no new fusion version. nonescape mini stays a
  baseline, out of the fusion.
- **Lesson:** it adds about a point on clean small images, and nothing once they are degraded or on
  the original files. What it sees there, version 2 already catches.

---

### 2026-12-14: Stacker v4, Smaug on large inputs, on `val` (rejected)

- **Hypothesis:** Smaug is strong on the original files where stacker v2 is weak (GPT Image, FLUX,
  Sora) and weak where it is strong, so reading it on large inputs should raise the original files
  without touching the 256 px tracks, which hold almost no large input.
- **Technique / issue:** roadmap step, no technique issue; the pass is from
  [#16](https://github.com/ArthurWarlop/mpaid/issues/16). Code on branch `fusion/stacker-v4` at
  `9bf1d69`, not merged.
- **Rules, written down (commit `7ca9721`) before this version was fitted or scored on `val`:**
  - **This version relaxes a rule of mine after its result was seen.** The Smaug entry asked for at
    least 0.5 points of TPR at 1% FPR on `calib`'s original files, both with OpenFake's fakes and
    without them, because Smaug may have been trained on them. Out of fold, GenImage SD v1.4 left
    out, 500 paired group resamples:

    | Smaug on large inputs | n | Stacker v2, % | With Smaug, % | Change [paired 95% CI] | 0.5 reached |
    |---|---|---|---|---|---|
    | All fakes | 21,231 | 93.20 | 97.51 | +4.31 [3.79, 5.00] | yes |
    | Without OpenFake's fakes, in fit and measure | 18,719 | 98.47 | 98.88 | +0.41 [0.22, 0.61] | **no** |

    Read strictly, Smaug stays out. But at 98.5% there is little room left for 0.5 points, and the
    gain is significant. On 2026-12-14 I decided to give it one try at the gate, with an extra
    check.
  - One evaluation on `val`, of one version. It becomes the default only if **both** hold:
    1. the fusion gate passes (`docs/PLAN.md` section 5), against stacker v2;
    2. on the original files, the change in macro TPR at 1% FPR is also significantly above 0
       with OpenFake's fakes left out of the measure (rule 1 of the gate, same resamples; OpenFake's
       real images stay, since they set the threshold).
  - If either fails, version 2 stays and Smaug stays out on large inputs; no variant of this
    version is tried on `val`.
- **Config:**
  - Stacker v2 plus `smaug` v1 (variant `mps-fp32`) in the large regime, with a vote of its own in
    the quorum. On small inputs Smaug neither scores nor votes, and the parameters are v2's,
    unchanged.
  - Fitted on `calib` only, GenImage SD v1.4 left out (large regime: 6,810 real and 10,676 fake
    images). Large thresholds: AI above 0.733, real below 0.200.
  - Benchmark 1.3.0, `val`, all three tracks, evaluated once. Gate: `scripts/gate.py --fusion`,
    stacker v2 against v4, GenImage SD v1.4 left out on both sides. Outputs in
    `results/experiments/2026-12-14-stacker-v4-gate.json` and `-no-openfake.json`.
- **Results** (`val`, GenImage SD v1.4 excluded; 95% intervals from 1,000 group resamples, paired
  for the changes; each at its own 1% FPR threshold on the main pool's real images; n = 30,736
  images on the robust and clean tracks and 32,258 on the original files):

  | Metric | Track | Stacker v2 [95% CI] | Stacker v4 [95% CI] | Change [paired 95% CI] |
  |---|---|---|---|---|
  | **Macro TPR at 1% FPR**, % | robust | 48.5 [46.7, 50.4] | 48.6 [46.8, 50.5] | +0.1 [-0.0, +0.5] |
  | Macro TPR at 1% FPR, % | clean | 60.6 [58.3, 62.3] | 60.6 [58.3, 62.3] | +0.0 [+0.0, +0.0] |
  | Macro TPR at 1% FPR, % | metadata | 85.4 [84.1, 86.9] | 95.8 [94.7, 96.5] | **+10.4 [+9.0, +11.4]** |
  | The same without OpenFake's fakes (n = 27,014), % | metadata | 90.9 | 96.7 | **+5.8 [+4.7, +6.8]** |
  | Macro TPR, unseen families, % | metadata | 78.5 [76.7, 81.1] | 94.5 [93.1, 95.4] | |
  | Macro TPR at 0.1% FPR, % | metadata | 67.4 [65.9, 72.2] | 82.7 [80.9, 85.6] | |
  | ECE | robust | 0.041 | 0.041 | +0.000 [+0.000, +0.001] |
  | ECE | metadata | 0.065 | 0.044 | -0.022 [-0.023, -0.020] |

  - What the gate rejects: two of the 15 real slices of the original files (rule 3).

    | Original files, slice | n | Stacker v2, % | Stacker v4, % | Change [paired 95% CI] |
    |---|---|---|---|---|
    | NTIRE 2026 real (FPR) | 1,500 | 5.0 | 8.3 | **+3.3 [+1.8, +4.9]** |
    | RRDataset real (FPR) | 1,500 | 0.6 | 2.3 | **+1.7 [+1.0, +2.5]** |
    | Screenshots (FPR) | 652 | 0.0 | 0.9 | +0.9 [+0.2, +2.1] |
    | Renders (FPR) | 743 | 2.0 | 2.8 | +0.8 [-0.6, +2.0] |
    | Human art (FPR) | 1,272 | 2.7 | 2.8 | +0.1 [-1.0, +1.1] |
    | DOCCI, unseen (FPR) | 4,733 | 2.0 | 1.8 | -0.2 [-0.4, -0.1] |
    | NTIRE 2026 fake (TPR) | 1,500 | 64.4 | 80.6 | +16.2 [+13.1, +18.5] |
    | RRDataset fake (TPR) | 1,500 | 57.0 | 74.1 | +17.1 [+13.8, +19.4] |
    | GPT Image (TPR) | 1,253 | 70.3 | 98.2 | +27.9 [+24.0, +30.7] |
    | FLUX (TPR) | 817 | 66.1 | 90.0 | +23.9 [+20.5, +27.1] |
    | Nano Banana (TPR) | 1,310 | 73.7 | 95.7 | +22.0 [+17.9, +25.6] |
    | Recraft (TPR) | 752 | 70.5 | 77.9 | +7.4 [+3.5, +10.5] |

  - No fake slice of 500 or more loses significantly. Of the small families, Sora goes from 53.7%
    [47.1, 61.7] to 93.3% [89.8, 96.4] (n = 255) and Z-Image from 63.6% [57.9, 70.0] to 94.0%
    [90.3, 96.7] (n = 250).
  - Verdicts on the original files (main pool): 84.9% of the images decided (v2: 63.7%), 96.0% of
    the fakes called AI (91.6%), 2.1% [1.9, 2.4] of the reals called AI (3.5% [3.1, 3.9]).
  - Median runtime from the cache: 496 ms per robust image and 928 ms per original file (v2: 292 ms
    and 356 ms). Rule 5 was not checked, since the gate already fails.
- **Gate:** **rejected**: rule 3 fails on the original files. Every other rule passes, and so does
  the extra check. Version 2 stays the default fusion, and Smaug stays out on large inputs.
- **Lesson:**
  - The largest gain of any fusion so far, and not an OpenFake effect. What blocks it is narrow:
    real photos of two reference sets, NTIRE 2026 and RRDataset, whose images went through
    compression, transmission or re-capture. Smaug alone is already weak on NTIRE's (9.4%), as its
    own entry says.
  - The same blind spot as version 3's: `calib`'s large images are nearly all original files, so the
    fit and my rule on `calib` see almost no large, degraded real photo. A sample of such images in
    `calib` is what I would try before another fusion of large inputs. That changes the benchmark,
    so it goes through a harness PR.
  - Relaxing my 0.5-point rule did not change what `main` holds: the gate decided.

---

### 2026-12-14: nonescape mini (EfficientNetV2-S) on `val` (issue #18)

- **Hypothesis:** a small CNN distilled from a larger industrial detector is cheap and, trained on
  other data than the academic detectors, might catch different images. There is no paper and no
  independent number for the mini model.
- **Technique / issue:** [#18](https://github.com/ArthurWarlop/mpaid/issues/18), checklist rank 12;
  PR: the nonescape mini pass. <https://github.com/e3ntity/nonescape> at `52619d5` (Apache-2.0); the
  weights are on the project's CDN, at a URL without a version, pinned by SHA-256.
- **Config:**
  - Pass `nonescape_mini` v1, fp32 on MPS (variant `mps-fp32`), median 34 ms per robust image and
    33 ms per original file, with other work on the machine.
  - Upstream's preprocessing: short side resized to 256 px, 224 px centre crop, JPEG at quality 100.
    Scores match upstream's code within 2.1e-6 on 60 `calib` images.
  - **Contamination cannot be ruled out:** the training data is not disclosed. No dataset is
    excluded from its report, since none is stated; "unseen" families are unseen to the benchmark
    only.
  - Benchmark 1.3.0, `val`, all three tracks, evaluated once; no fusion; no design choice made on
    `val`.
- **Results** (`val`; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main
  pool's real images, per track):

  | Metric | Robust [95% CI] | Clean [95% CI] | Original files [95% CI] |
  |---|---|---|---|
  | **Macro TPR at 1% FPR**, % (n = 21,355 / 21,355 / 22,114) | 2.5 [2.2, 3.0] | 32.3 [29.0, 34.3] | 28.5 [25.9, 31.0] |
  | Macro TPR, unseen families, % (n = 15,959 / 15,959 / 16,535) | 2.2 [1.7, 2.7] | 25.4 [22.2, 27.5] | 24.1 [21.6, 26.7] |
  | ROC-AUC (n = 21,496 / 21,496 / 22,255) | 0.591 [0.583, 0.598] | 0.813 [0.807, 0.820] | 0.872 [0.867, 0.877] |
  | TPR, NTIRE 2026 fakes, % (n = 1,369 / 1,369 / 1,500) | 0.9 [0.4, 1.5] | 23.2 [19.3, 25.8] | 20.8 [17.8, 23.9] |
  | FPR, NTIRE 2026 reals, % (n = 1,366 / 1,366 / 1,500) | 0.5 [0.1, 1.0] | 4.5 [3.1, 5.7] | 4.2 [2.8, 5.6] |
  | FPR on screenshots, % (n = 652) | 0.0 [0.0, 0.0] | 2.3 [1.2, 3.6] | 1.1 [0.3, 2.1] |
  | FPR on human art, % (n = 1,006 / 1,006 / 1,272) | 0.0 [0.0, 0.0] | 2.2 [1.2, 3.3] | 0.9 [0.4, 1.5] |

  - Clean track: above Community Forensics (22.4% [20.7, 24.5]) and B-Free (12.4% [11.0, 13.4]),
    well below Smaug (51.1%), SimLBR and CuRe (60.6%). Original files: below every other trained
    pixel pass; its interval overlaps only PatchCraft's (32.0% [29.7, 34.3]).
  - On the original files, over families of 250 images or more, it does best on Wan (46.0% [39.5,
    52.6], n = 261), Illustrious (39.6% [32.4, 46.9], n = 250) and FLUX (37.2% [33.0, 40.8], n =
    817), and worst on Stable Diffusion (8.0% [6.3, 10.0], n = 982) and Nano Banana (13.0% [10.8,
    15.2], n = 1,310).
  - Rank correlation (Spearman) with the other pixel passes, every image of the track (n = 31,726
    robust and clean, 33,276 metadata):

    | Track | CuRe | SimLBR | Smaug | B-Free | PatchCraft | FSD |
    |---|---|---|---|---|---|---|
    | robust | 0.22 | 0.13 | 0.23 | 0.11 | 0.12 | -0.29 |
    | clean | 0.41 | 0.43 | 0.40 | 0.25 | 0.11 | 0.03 |
    | metadata | 0.54 | 0.53 | 0.56 | 0.38 | 0.34 | 0.42 |

- **Gate:** not applicable: a new pass, with no version on `main` to compare it with. It enters as a
  baseline (checked by the Mac's detection job) and is not in the fusion. Merged.
- **Lesson:**
  - A real signal on clean images, for 34 ms, that the robust track's re-compression and resizing
    remove almost entirely: 32.3% to 2.5%. It was probably not trained on degraded images.
  - It is careful with real images: on the original files, no hard-negative slice is above 1.1% FPR
    (screenshots and renders).
  - It is cheap enough to test in the fusion. Rules fixed now, before any of its `calib` scores is
    read, the same as Smaug's (out of fold, GenImage SD v1.4 left out): on large inputs it enters if
    it adds at least 0.5 points of TPR at 1% FPR on the original files; on small inputs, at least 1
    point on both 256 px tracks; each gain must also hold with OpenFake's fakes left out of the fit
    and the measure, with paired intervals above 0. If Smaug enters first, it is tested on top of
    Smaug.

---

### 2026-12-13: RIGID (DINOv2 embedding shift under faint noise) on `val` (issue #17)

- **Hypothesis:** generated images move more than real ones in DINOv2's embedding space when faint
  noise is added, with no detector trained. I expected little at 1% FPR: one independent study gives
  4.6-32.1% TPR at 5% FPR, and another finds that the direction flips with the noise level.
- **Technique / issue:** [#17](https://github.com/ArthurWarlop/mpaid/issues/17), checklist rank 11;
  PR: the RIGID pass. No official code: my own implementation, checked against Deja VAE's
  (<https://github.com/iamsaugatpandey/deja-vae> at `6cf130e`, MIT).
- **Config:**
  - Pass `rigid` v1, fp32 on MPS (variant `mps-fp32`): DINOv2 ViT-L/14 (Apache-2.0), short side
    resized to 256 px, 224 px centre crop, one seeded noise pattern for every image. The score is
    the cosine distance between the CLS embeddings of the image and of its noisy copy. Median
    188 ms per robust image and 195 ms per original file, with other work on the machine.
  - Scores match Deja VAE's within 4.3e-6 on 20 `calib` images, at the paper's noise level.
  - The noise level, where the noise is added and the score's direction were chosen on `calib`:
    2,000 real and 2,000 fake images per track, by a rule fixed before any score (highest mean TPR
    at 1% FPR over the robust track and the original files; ties within 0.5 points go to the higher
    ROC-AUC). The paper uses 0.05 on the pixels. Point estimates, paper's direction; the opposite
    direction had a ROC-AUC below 0.5 for every setting:

    | Noise | Robust TPR, % | Robust ROC-AUC | Originals TPR, % | Originals ROC-AUC | Mean TPR, % |
    |---|---|---|---|---|---|
    | **pixels, 0.01** | 1.5 | 0.578 | 1.7 | 0.776 | **1.60** |
    | pixels, 0.02 | 0.9 | 0.595 | 1.2 | 0.782 | 1.05 |
    | pixels, 0.05 | 0.9 | 0.609 | 1.1 | 0.748 | 1.00 |
    | pixels, 0.1 | 0.5 | 0.584 | 0.7 | 0.692 | 0.60 |
    | pixels, 0.2 | 0.1 | 0.505 | 0.2 | 0.591 | 0.15 |
    | normalized, 0.01 | 0.3 | 0.559 | 0.4 | 0.718 | 0.35 |
    | normalized, 0.02 | 1.1 | 0.566 | 0.7 | 0.743 | 0.90 |
    | normalized, 0.05 | 1.4 | 0.577 | 1.2 | 0.775 | 1.30 |
    | normalized, 0.1 | 0.7 | 0.595 | 0.9 | 0.773 | 0.80 |
    | normalized, 0.2 | 0.6 | 0.607 | 0.5 | 0.746 | 0.55 |

  - Benchmark 1.3.0, `val`, all three tracks, evaluated once; nothing excluded, since no detector
    was trained; no fusion; no design choice made on `val`.
- **Results** (`val`; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main
  pool's real images, per track):

  | Metric | Robust [95% CI] | Clean [95% CI] | Original files [95% CI] |
  |---|---|---|---|
  | **Macro TPR at 1% FPR**, % (n = 21,355 / 21,355 / 22,114) | 0.5 [0.3, 0.8] | 0.2 [0.1, 0.4] | 1.4 [1.0, 2.0] |
  | Macro TPR, unseen families, % (n = 15,959 / 15,959 / 16,535) | 0.4 [0.2, 0.7] | 0.3 [0.1, 0.5] | 0.4 [0.2, 0.6] |
  | ROC-AUC (n = 21,496 / 21,496 / 22,255) | 0.476 [0.468, 0.484] | 0.519 [0.511, 0.527] | 0.651 [0.644, 0.659] |
  | ROC-AUC, NTIRE 2026 (n = 2,735 / 2,735 / 3,000) | 0.456 [0.433, 0.477] | 0.464 [0.443, 0.485] | 0.510 [0.490, 0.530] |
  | ROC-AUC, RRDataset (n = 2,740 / 2,740 / 3,000) | 0.235 [0.219, 0.255] | 0.223 [0.206, 0.241] | 0.351 [0.331, 0.370] |
  | FPR on screenshots, % (n = 652) | 17.8 [14.8, 22.5] | 40.5 [34.6, 46.0] | 49.7 [42.4, 56.5] |
  | FPR on scanned documents, % (n = 976) | 7.5 [5.8, 9.5] | 7.3 [5.4, 9.1] | 14.9 [12.0, 18.5] |
  | FPR on renders, % (n = 743) | 5.9 [4.1, 7.7] | 5.2 [3.6, 6.9] | 17.0 [13.1, 21.2] |

  - Only GLIDE stands out, on the original files: 19.1% TPR [13.0, 28.0] (n = 183).
  - On RRDataset the direction is reversed on every track: its real images move more than its fakes.
  - Rank correlation (Spearman) with the other pixel passes on the original files (n = 33,276): CuRe
    0.07, Smaug 0.13, PatchCraft 0.13, SimLBR 0.26, FSD 0.29, B-Free 0.35.
- **Fusion check** (`calib`, original files; the screening's images without GenImage SD v1.4, large
  inputs only, n = 3,013; out of fold, TPR at 1% FPR over all fakes): CuRe, Community Forensics and
  DDA give 93.2%, and adding RIGID 93.2%, a paired change of 0.0 points [-1.5, +0.6]. The rule,
  fixed beforehand, asked for at least +0.5 points with the interval above 0. The noise level was
  picked on these same images, which can only flatter it, so I did not score all of `calib`.
- **Gate:** not applicable: a new pass, with no version on `main` to compare it with. It enters as a
  baseline (checked by the Mac's detection job) and stays out of the fusion. Merged.
- **Lesson:**
  - A negative result: at or below chance at 1% FPR on the 256 px tracks, and barely above it on the
    original files.
  - The signal seems to follow the kind of image more than its origin: real images with flat,
    graphic content (screenshots, renders, scans) move a lot. RRDataset's reversed direction agrees
    with the audit that found the direction unstable, so no fixed sign would work everywhere.
  - The other training-free perturbation variants of issue #17 (WePe, ConV, DEnD, WaRPAD) rest on
    the same quantity. I do not expect one to change the picture, so they are not tried for now.

---

### 2026-12-13: Smaug AI Image Detector (EmbeddingGemma 2 image encoder) on `val` (issue #16)

- **Hypothesis:** a fully fine-tuned multimodal encoder, reading 528 px crops, adds a backbone
  family the project does not have and catches recent generators. There is no paper, and the card's
  numbers are self-reported, on test sets MPAID also uses, so I expected part of any lead to be
  contamination.
- **Technique / issue:** [#16](https://github.com/ArthurWarlop/mpaid/issues/16), checklist rank 10;
  PR: the Smaug pass. <https://huggingface.co/abacusai/Smaug-AI-Image-Detector> at `c7c9595`
  (Apache-2.0, safetensors).
- **Config:**
  - Pass `smaug` v1, fp32 on MPS (variant `mps-fp32`), median 204 ms per robust image and 571 ms per
    original file, with other work on the machine for part of the run.
  - Upstream's preprocessing: short side reduced to at most 576 px or enlarged to 528, then 528 px
    crops at the start, centre and end of the long side (one if the image is square and small). The
    score is the sigmoid of the mean logit. Logits match upstream's script within 5.6e-5 on 40
    `calib` images.
  - **Contamination cannot be ruled out.** The training data is not disclosed, and the card names
    generators that OpenFake holds out for the test split MPAID uses. No dataset is excluded from
    its report, since none is stated; "unseen" families are unseen to the benchmark, not to Smaug.
  - Benchmark 1.3.0, `val`, all three tracks, evaluated once; no fusion; no design choice made on
    `val`.
- **Results** (`val`; GenImage SD v1.4 left out of this table, so that every detector is measured on
  the same images; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's
  real images, per track; macro TPR over 20,365 images on the robust and clean tracks and 21,096
  original files, ROC-AUC over 20,506 and 21,237). With GenImage, as in the leaderboard, Smaug's
  macro TPR is 29.8%, 51.1% and 82.3%:

  | Metric | Track | Smaug [95% CI] | CuRe [95% CI] | SimLBR [95% CI] | Stacker v2 [95% CI] |
  |---|---|---|---|---|---|
  | **Macro TPR at 1% FPR**, % | robust | 29.4 [26.3, 32.8] | **48.5 [46.7, 50.4]** | 32.1 [30.6, 33.9] | 48.5 [46.7, 50.4] |
  | Macro TPR at 1% FPR, % | clean | 50.9 [49.4, 53.0] | **60.6 [58.3, 62.3]** | 59.3 [57.7, 60.8] | 60.6 [58.3, 62.3] |
  | Macro TPR at 1% FPR, % | metadata | 82.5 [81.3, 84.3] | 63.7 [59.9, 66.1] | 69.5 [68.1, 70.8] | **85.4 [84.1, 86.9]** |
  | Macro TPR, unseen families, % | metadata | **81.6 [79.9, 83.8]** | 53.6 [48.9, 56.6] | 61.5 [59.6, 63.5] | 78.5 [76.7, 81.1] |
  | ROC-AUC | robust | 0.857 [0.852, 0.863] | 0.835 [0.829, 0.841] | 0.779 [0.773, 0.786] | |

  - Paired change against CuRe: robust -19.1 points [-22.4, -15.7], clean -9.7 [-11.8, -6.8],
    original files +18.9 [+16.3, +22.9]. Against stacker v2 on the original files: -2.8 [-4.6,
    -0.9]. Community Forensics, the best single pass there until now, is at 73.0% [71.2, 74.5].
  - On the robust track it has a higher ROC-AUC than CuRe but a much lower TPR at 1% FPR: some real
    images get very high scores. Its FPR is 2.9% on images whose last JPEG is of quality 80-95
    (n = 3,408) and 0.0% at 50-79.
  - Original files, against stacker v2 (n of 500 or more, except Firefly and Sora):

    | Slice | n | Smaug [95% CI], % | Stacker v2 [95% CI], % |
    |---|---|---|---|
    | GPT Image (TPR) | 1,253 | **89.5 [87.6, 91.3]** | 70.3 [67.2, 74.2] |
    | FLUX (TPR) | 817 | **91.6 [89.6, 93.6]** | 66.1 [62.7, 69.6] |
    | Nano Banana (TPR) | 1,310 | **82.5 [79.9, 86.0]** | 73.7 [69.9, 78.3] |
    | Sora (TPR) | 255 | **88.2 [84.0, 93.0]** | 53.7 [47.1, 61.7] |
    | DALL-E (TPR) | 726 | 69.3 [66.7, 72.0] | **96.7 [95.3, 98.1]** |
    | Ideogram (TPR) | 574 | 71.6 [67.8, 76.0] | **92.9 [90.5, 95.4]** |
    | Recraft (TPR) | 752 | 44.0 [40.8, 49.3] | **70.5 [66.9, 74.5]** |
    | Firefly (TPR) | 383 | 36.0 [31.0, 42.3] | **90.9 [87.7, 93.7]** |
    | NTIRE 2026 fake (TPR) | 1,500 | **73.5 [70.7, 76.8]** | 64.4 [61.9, 68.0] |
    | RRDataset fake (TPR) | 1,500 | **73.0 [70.6, 75.6]** | 57.0 [54.2, 60.5] |
    | Screenshots (FPR) | 652 | 0.8 [0.1, 1.4] | 0.0 [0.0, 0.0] |
    | Renders (FPR) | 743 | 0.4 [0.0, 1.4] | 2.0 [1.1, 3.4] |
    | Human art (FPR) | 1,272 | 0.6 [0.2, 1.2] | 2.7 [1.8, 3.7] |
    | Retouched photos (FPR) | 775 | 0.1 [0.0, 0.4] | 1.0 [0.4, 1.8] |
    | NTIRE 2026 real (FPR) | 1,500 | **9.4 [7.6, 11.1]** | 5.0 [4.0, 6.3] |
    | RRDataset real (FPR) | 1,500 | 2.2 [1.4, 3.2] | 0.6 [0.3, 1.2] |

  - Contamination check: the same generator inside OpenFake and in the other datasets, original
    files, each detector at its own threshold (stacker v2 as a control). Point estimates only, and
    the datasets also differ in file format, size and prompts:

    | Generator | n, OpenFake / others | Smaug TPR, % | Stacker v2 TPR, % |
    |---|---|---|---|
    | GPT Image | 1,030 / 223 | 93.5 / 70.4 | 66.4 / 96.4 |
    | Seedream | 117 / 152 | 96.6 / 71.1 | 88.0 / 74.3 |
    | Nano Banana | 181 / 1,129 | 90.1 / 80.9 | 76.2 / 75.2 |
    | FLUX | 250 / 567 | 80.8 / 95.9 | 7.2 / 92.4 |
    | Midjourney | 250 / 407 | 81.2 / 89.2 | 83.2 / 98.0 |
    | Ideogram | 147 / 427 | 63.3 / 73.5 | 98.6 / 91.8 |
    | Recraft | 658 / 94 | 41.9 / 56.4 | 69.9 / 80.9 |

    Smaug does better inside OpenFake on three of the seven, and worse on the other four. GPT Image
    is the suspicious one: 23 points better inside, where the control is 30 worse. On the clean
    track that gap is 53.1% against 41.3% (control: 55.7% and 54.3%).
  - Rank correlation (Spearman) with the other pixel passes, every image of the track (n = 31,726
    robust and clean, 33,276 metadata):

    | Track | CuRe | SimLBR | B-Free | PatchCraft | FSD |
    |---|---|---|---|---|---|
    | robust | 0.49 | 0.49 | 0.11 | -0.02 | -0.17 |
    | clean | 0.58 | 0.65 | 0.13 | 0.06 | -0.01 |
    | metadata | 0.69 | 0.71 | 0.54 | 0.35 | 0.57 |

- **Gate:** not applicable: a new pass, with no version on `main` to compare it with. It enters as a
  baseline (checked by the Mac's detection job) and is not in the fusion yet. Merged.
- **Lesson:**
  - The best single pass on the original files, and the only strong one there that keeps every
    hard-negative slice under 1% FPR. NTIRE's real images are its weak point.
  - It also leads on NTIRE's and RRDataset's fakes, which its card does not mention, so its lead is
    not only an OpenFake effect. Part of its GPT Image number may be, and nothing here proves that
    any dataset is clean.
  - It is strong where stacker v2 is weak and the reverse, so it is a candidate for the fusion.
    Rules fixed now, before any of its `calib` scores is read (out of fold, GenImage SD v1.4 left
    out): on large inputs it enters if it adds at least 0.5 points of TPR at 1% FPR on the original
    files; on small inputs, at least 1 point on both 256 px tracks. Each gain must also hold with
    OpenFake's fakes left out of both the fit and the measure. The paired intervals must lie above
    0.

---

### 2026-12-13: Stacker v3, SimLBR on small inputs and FSD on large ones, on `val` (rejected)

- **Hypothesis:** the two newest passes each bring a signal stacker v2 lacks. SimLBR is the only
  pass besides CuRe that is well above chance on 256 px images; FSD is fitted on real photos only,
  so its errors on original files should differ from those of the trained detectors.
- **Technique / issue:** roadmap step, no technique issue; passes from
  [#11](https://github.com/ArthurWarlop/mpaid/issues/11) (SimLBR) and
  [#7](https://github.com/ArthurWarlop/mpaid/issues/7) (FSD). Code on branch `fusion/stacker-v3` at
  `71edf73`, not merged.
- **Config:**
  - Design choices on `calib` (GenImage SD v1.4 left out, out of fold, TPR at 1% FPR over all fakes;
    intervals from 500 paired group resamples), each with its rule written down before its numbers
    were read:

    | Candidate | Rule | Robust, % (n = 19,940) | Clean, % (n = 19,940) | Original files, % (n = 21,231) | Passed |
    |---|---|---|---|---|---|
    | Stacker v2 | | 49.4 | 65.7 | 92.7 | |
    | + SimLBR on small inputs | at least +1 point on both 256 px tracks | 55.7 (+6.4 [5.0, 8.2]) | 74.5 (+8.8 [7.7, 9.9]) | 92.7 | yes |
    | + SimLBR on large inputs | at least +0.5 points on the original files | 49.3 | 65.7 | 92.9 (+0.2 [-0.2, 0.5]) | no |
    | + FSD on large inputs | at least +0.5 points on the original files | | | 96.4 (+3.7 [3.1, 4.2]) | yes |

  - So small inputs are ranked by CuRe and SimLBR, large ones by CuRe, Community Forensics, DDA and
    FSD. FSD is ignored on small inputs. SimLBR and DDA share one vote in the quorum (both read DINO
    features). Everything else is as in version 2.
  - FSD's gain on `calib` is not a file-format shortcut: on its JPEG files alone (6,602 real, 3,790
    fake) the fusion goes from 83.1% to 91.3%. But `calib`'s large real images come from two
    datasets only, with no screenshot, scan or render.
  - Benchmark 1.2.0, `val`, all three tracks, evaluated once. Gate: `scripts/gate.py --fusion`,
    stacker v2 against v3, GenImage SD v1.4 left out on both sides. Output in
    `results/experiments/2026-12-13-stacker-v3-gate.json`.
- **Results** (`val`, GenImage SD v1.4 excluded; 95% intervals from 1,000 group resamples, paired
  for the changes; each at its own 1% FPR threshold on the main pool's real images; n = 30,736
  images on the robust and clean tracks and 32,258 on the original files, macro TPR over 20,506 and
  21,237 main-pool images):

  | Metric | Track | Stacker v2 [95% CI] | Stacker v3 [95% CI] | Change [paired 95% CI] |
  |---|---|---|---|---|
  | **Macro TPR at 1% FPR**, % | robust | 48.5 [46.7, 50.4] | 51.2 [49.2, 53.0] | **+2.7 [+1.0, +4.2]** |
  | Macro TPR at 1% FPR, % | clean | 60.6 [58.3, 62.3] | 69.1 [67.6, 71.0] | +8.5 [+7.3, +10.4] |
  | Macro TPR at 1% FPR, % | metadata | 85.4 [84.1, 86.9] | 93.8 [93.1, 94.5] | +8.4 [+6.9, +9.7] |
  | Macro TPR, unseen families, % | robust | 39.6 [37.4, 42.0] | 44.1 [41.7, 46.2] | |
  | Macro TPR, unseen families, % | clean | 49.5 [46.4, 52.2] | 61.8 [59.8, 64.2] | |
  | Macro TPR, unseen families, % | metadata | 78.5 [76.7, 81.1] | 88.9 [87.4, 90.3] | |
  | ECE | robust | 0.041 | 0.051 | +0.011 [+0.006, +0.017] |
  | ECE | clean | 0.050 | 0.043 | -0.007 [-0.014, +0.000] |

  - What the gate rejects, all on the robust track and all from SimLBR (nearly every image there is
    small, and FSD is not read on small ones): EvalGEN's fakes 69.5% to 66.1% (-3.4 [-6.8, -0.5],
    n = 525; rule 2), real images with a crop in their degradations 0.8% to 1.3% FPR (+0.5
    [+0.2, +0.8], n = 3,024; rule 3), and the ECE, 0.001 over its margin (rule 4).
  - What the gate does not look at: the real slices of the original files. FSD breaks them there:

    | Original files, slice | n | Stacker v2 [95% CI], % | Stacker v3 [95% CI], % |
    |---|---|---|---|
    | Screenshots (FPR) | 652 | 0.0 [0.0, 0.0] | **18.6 [14.5, 24.9]** |
    | Renders (FPR) | 743 | 2.0 [1.1, 3.4] | **13.7 [10.8, 17.0]** |
    | RRDataset real (FPR) | 1,500 | 0.6 [0.3, 1.2] | 6.7 [5.2, 8.4] |
    | NTIRE 2026 real (FPR) | 1,500 | 5.0 [4.0, 6.3] | 7.7 [6.2, 9.4] |
    | Human art (FPR) | 1,272 | 2.7 [1.8, 3.7] | 3.9 [2.8, 5.3] |
    | DOCCI, unseen (FPR) | 4,733 | 2.0 [1.8, 2.1] | 1.6 [1.4, 1.8] |
    | GPT Image (TPR) | 1,253 | 70.3 [67.2, 74.2] | 96.5 [95.4, 97.5] |
    | Nano Banana (TPR) | 1,310 | 73.7 [69.9, 78.3] | 95.7 [94.4, 97.0] |
    | Recraft (TPR) | 752 | 70.5 [66.9, 74.5] | **58.4 [53.8, 62.6]** |

  - Real originals called AI by the verdict (main pool, which has no screenshots or renders): 1.6%
    [1.4, 1.8], from 3.5% [3.1, 3.9].
  - Median runtime from the cache: 585 ms per robust image (v2: 292 ms) and 775 ms per original file
    (v2: 356 ms).
- **Gate:** **rejected**: rules 2, 3 and 4 fail on the robust track. Rule 1 holds on all three
  tracks. Version 2 stays the default fusion.
- **Lesson:**
  - The macro gains are the largest since version 2, and both passes are worth keeping in view. But
    each one fails on images `calib` does not represent: a rule on `calib` only protects against
    what `calib` contains.
  - The fusion gate has a blind spot. It asks only for a gain on the original files, so a version
    with FSD alone, which should leave the robust track as it is, would very likely pass while
    calling about one real screenshot in five AI. I did not run that version. Whether rules 2 and 3
    should also cover the original files is open question 10 in `STATUS.md`.

---

### 2026-12-12: Forensic Self-Descriptions (FSD) on `val` (issue #7)

- **Hypothesis:** a detector fitted on real photos only needs no knowledge of any generator, so it
  should lose less than the others on unseen families, and it should add a signal no other pass
  has (how an image's filter residuals follow from their neighbours). Its own paper reports an
  average AUC of 0.960 over 24 generators; the one independent re-run gives 0.683. Such residuals
  are fragile, so I expected much less on the 256 px tracks than on the original files.
- **Technique / issue:** [#7](https://github.com/ArthurWarlop/mpaid/issues/7), checklist rank 1;
  PR: the FSD pass. "Forensic Self-Descriptions Are All You Need for Zero-Shot Detection, Open-Set
  Source Attribution, and Clustering of AI-generated Images" (CVPR 2025),
  <https://github.com/ductai199x/Forensic-Self-Descriptions-CVPR25> at `50f2eae`, release v1.2.0
  (CC BY-NC-SA 4.0; flagged non-commercial).
- **Config:**
  - Pass `fsd` v1, float64 on the CPU (variant `cpu-fp64`; MPS has no float64), median 219 ms per
    robust image, 224 ms per clean image and 335 ms per original file.
  - My own reimplementation of upstream's scoring: eight 15 x 15 prediction-error filters; their
    residuals resized so that the short side is 1,024 px and cropped to 1,024 x 1,024; one
    least-squares problem per image and scale (960 numbers in all); a Gaussian mixture fitted on
    real photos. P(AI) is a monotone function of upstream's z-score, 0.5 at its threshold. It
    abstains below a minimum size (no `val` image).
  - Nothing of upstream is copied. The three weight files (57 MB, pickles) are fetched at install
    time, pinned by SHA-256 and read with `weights_only=True`.
  - Equivalence with upstream's own code on 40 `calib` images: z-scores within a relative 3.2e-7.
    The least-squares sums are computed from their shift structure, about 0.3 s instead of 4.5 s.
  - The first run was stopped by macOS at 77 GB, 7,500 images into the original files. Two causes:
    PyTorch unrolls a float64 convolution in memory (now done in strips of 64 rows, which re-scored
    135 cached images exactly the same), and the harness loaded a dataset's missing originals all
    at once (#97). The run resumed from the score cache.
  - Contamination: no generated image was used in training. The release does not say which real
    photos it was fitted on; the paper's include ImageNet and COCO. Nothing is excluded, and the
    FPR on ImageNet is flagged as possibly optimistic.
  - Benchmark 1.2.0, `val`, all three tracks, evaluated once; no fusion; no design choice made on
    `val`.
- **Results** (`val`, 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main
  pool's real images, per track; macro TPR over the 21,355 main-pool images of the robust and
  clean tracks and the 22,114 original files of the metadata track; ROC-AUC and ECE over 21,496
  and 22,255; the other passes from their committed reports, on the same images):

  | Metric | Track | FSD [95% CI] | PatchCraft [95% CI] | DDA [95% CI] | Community Forensics [95% CI] |
  |---|---|---|---|---|---|
  | **Macro TPR at 1% FPR**, % | robust | **1.0 [0.8, 1.4]** | 1.0 [0.7, 1.3] | 4.9 [4.0, 5.7] | 5.0 [4.1, 5.8] |
  | Macro TPR, unseen families, % | robust | 1.0 [0.6, 1.6] | 0.8 [0.6, 1.1] | 2.4 [1.6, 3.3] | 1.6 [1.1, 2.2] |
  | ROC-AUC | robust | 0.500 [0.492, 0.507] | 0.495 [0.487, 0.503] | 0.606 [0.598, 0.614] | 0.563 [0.555, 0.571] |
  | **Macro TPR at 1% FPR**, % | clean | **1.2 [0.9, 1.8]** | 0.6 [0.4, 0.9] | 8.9 [7.8, 10.5] | 22.4 [20.7, 24.5] |
  | ROC-AUC | clean | 0.516 [0.508, 0.523] | 0.529 [0.521, 0.538] | 0.664 [0.656, 0.673] | 0.734 [0.727, 0.742] |
  | **Macro TPR at 1% FPR**, % | metadata | **50.1 [46.8, 53.9]** | 32.0 [29.7, 34.3] | 62.5 [59.6, 64.5] | 73.3 [71.7, 74.7] |
  | Macro TPR, unseen families, % | metadata | 32.9 [29.7, 35.9] | 21.3 [19.4, 23.1] | 50.8 [47.4, 53.0] | 54.1 [51.7, 56.8] |
  | ROC-AUC | metadata | 0.918 [0.914, 0.922] | 0.804 [0.798, 0.809] | 0.928 [0.924, 0.932] | 0.957 [0.954, 0.960] |

  - ECE: robust 0.300, clean 0.392, metadata 0.108. Macro TPR at 0.1% FPR on the metadata track:
    12.4% [3.4, 15.2].
  - Metadata track:
    - seen families 61.5% [58.0, 65.7]. Strongest: GLIDE 97.8% (n = 183), Frames 95.5% (n = 132),
      OmniGen 87.6% and GoT 86.7% (n = 105 each). Weakest: Wan 11.1% (n = 261), Recraft 12.1%
      (n = 752), Veo 12.7% (n = 560) and Seedream 13.4% (n = 269);
    - real images: it calls **51.5% [47.0, 57.0] of screenshots** AI, and 9.9% [7.9, 12.4] of
      scanned documents, 6.3% [4.5, 8.8] of renders and 3.7% [2.9, 4.1] of LAION's photos. It
      calls 0.5% of computational photos and no retouched photo AI;
    - ImageNet 0.2% against 0.8% on DOCCI. The order is the same for CuRe and SimLBR, so this does
      not show that ImageNet was in its fit, nor rule it out;
    - the reference sets: ROC-AUC 0.539 on NTIRE 2026 and 0.711 on RRDataset.
  - Robust and clean tracks: no family above 4.8%, and the same FPR on ImageNet and DOCCI
    (0.9-1.0%).
  - Rank correlation (Spearman) with the other pixel passes, every image of the track (n = 31,726
    robust and clean, 33,276 metadata):

    | Track | CuRe | DDA | Community Forensics | B-Free | PatchCraft | SimLBR |
    |---|---|---|---|---|---|---|
    | robust | -0.04 | -0.32 | 0.19 | -0.13 | -0.06 | 0.01 |
    | clean | 0.04 | 0.03 | -0.02 | -0.02 | -0.01 | 0.00 |
    | metadata | 0.45 | 0.55 | 0.53 | 0.45 | 0.37 | 0.53 |

- **Gate:** not applicable: a new pass, with no version on `main` to compare it with. It enters
  as a baseline (checked by the Mac's detection job) and is not in the fusion. Merged.
- **Lesson:**
  - Its top rank did not hold. On the 256 px tracks it is at chance, like PatchCraft, the other
    pass that reads only local pixel statistics. The equivalence check rules out the port as the
    cause. Two such passes failing the same way suggest that those tracks' resizing and
    re-compression remove what they read; neither run tests that on its own.
  - On the original files it ranks well (ROC-AUC 0.918, close to DDA's), but below DDA and
    Community Forensics at 1% FPR. Having seen no generator did not help on unseen families: its
    gap between seen and unseen is 29 points, more than CuRe's.
  - Fitted on photos, it takes whatever is not a photo for AI: half the screenshots. "Unusual"
    is not "generated", so on its own it is not usable on such images.
  - The survey's score counted difference from the other passes heavily. Difference without
    strength on degraded images has now bought nothing twice; that should count when ranking the
    remaining candidates.
  - Next: whether the stacker gains from it on large inputs, on `calib`, with a rule fixed
    beforehand, as for PatchCraft.

---

### 2026-12-12: SimLBR (MLP head on frozen DINOv3 ViT-L/16) on `val` (issue #11)

- **Hypothesis:** a head trained with latent blending, which is meant to fit real images closely
  instead of one generator's traces, carries over to unseen generators, and a frozen DINOv3
  backbone makes errors unlike those of CuRe (PE-Core), DDA (DINOv2) and Community Forensics
  (ViT-S). SimLBR's own numbers are self-reported, and a frozen-DINOv3 probe does poorly in
  SynthScope's tests, so I expected a useful but not a leading detector.
- **Technique / issue:** [#11](https://github.com/ArthurWarlop/mpaid/issues/11), checklist rank 5;
  PR: the SimLBR pass. "SimLBR: Learning to Detect Fake Images by Learning to Detect Real Images"
  (CVPR 2026, arXiv 2602.20412), <https://github.com/mvrl/SimLBR> at `ac90f86` (no license),
  heads on Hugging Face `MVRL/SimLBR` (MIT).
- **Config:**
  - Pass `simlbr` v1, fp32 on MPS (variant `mps-fp32`), median 73 ms per 256 px image and 75 ms
    per original file, measured while FSD's evaluation ran on the CPU.
  - The whole image is squashed to 256 x 256 (bilinear) and normalized as upstream does; a frozen
    DINOv3 ViT-L/16 gives its CLS token, and a three-layer MLP gives one logit. The score is its
    sigmoid. It abstains below 32 px on the short side (no `val` image).
  - Nothing of upstream is copied. The heads (2.6 MB each) and Meta's gated backbone (1.21 GB,
    DINOv3 License) are safetensors fetched at install time, pinned by SHA-256. The backbone runs
    on timm, so no code is fetched.
  - Equivalence on 40 `calib` images with upstream's transform and heads on transformers' DINOv3
    port: robust-track logits within 1.7e-5; original files within 0.027, because the resized
    pixels differ by at most one level of 255; MPS within 4.1e-5 of the CPU.
  - Choice of the head, on `calib`'s robust track (n = 19,844, GenImage SD v1.4 left out), by a
    rule fixed before scoring: take the higher macro TPR at 1% FPR. `genimage` (trained on
    GenImage SD v1.4) gives 40.7% [38.0, 42.6], ROC-AUC 0.858; `aigc` (trained on ProGAN) gives
    16.8% [14.9, 18.4], ROC-AUC 0.700.
  - Contamination: GenImage SD v1.4 is the head's training set, so `genimage-sd14-test` is
    excluded from every number below, as for CuRe. DDA's and Community Forensics' numbers are
    those on the same images, from the CuRe entry (2026-12-10).
  - Benchmark 1.2.0, `val`, all three tracks, evaluated once; no fusion; no design choice made on
    `val`.
- **Results** (`val`, 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main
  pool's real images, per track; macro TPR over the 20,365 main-pool images of the robust and
  clean tracks and the 21,096 original files of the metadata track; ROC-AUC and ECE over 20,506
  and 21,237):

  | Metric | Track | SimLBR [95% CI] | CuRe [95% CI] | DDA [95% CI] | Community Forensics [95% CI] |
  |---|---|---|---|---|---|
  | **Macro TPR at 1% FPR**, % | robust | 32.1 [30.6, 33.9] | **48.5 [46.7, 50.4]** | 4.9 [4.0, 5.7] | 4.9 [4.0, 5.7] |
  | Macro TPR, unseen families, % | robust | 29.7 [28.0, 31.6] | 39.7 [37.5, 42.1] | 2.3 [1.5, 3.2] | 1.6 [1.1, 2.2] |
  | ROC-AUC | robust | 0.779 [0.773, 0.786] | 0.835 [0.829, 0.841] | 0.601 [0.593, 0.609] | 0.556 [0.547, 0.564] |
  | **Macro TPR at 1% FPR**, % | clean | 59.3 [57.7, 60.8] | **60.6 [58.3, 62.3]** | 8.9 [7.9, 10.3] | 22.3 [20.5, 24.4] |
  | Macro TPR, unseen families, % | clean | 55.4 [53.5, 57.3] | 49.5 [46.4, 52.2] | 4.3 [3.4, 5.7] | 8.1 [6.7, 9.7] |
  | ROC-AUC | clean | 0.863 [0.857, 0.868] | 0.863 [0.857, 0.869] | 0.653 [0.645, 0.662] | 0.725 [0.717, 0.733] |
  | **Macro TPR at 1% FPR**, % | metadata | 69.5 [68.1, 70.8] | 63.7 [59.9, 66.1] | 61.9 [58.9, 63.9] | **73.0 [71.2, 74.5]** |
  | Macro TPR, unseen families, % | metadata | 61.5 [59.6, 63.5] | 53.6 [48.9, 56.6] | 50.0 [46.7, 52.4] | 53.7 [50.7, 56.3] |
  | ROC-AUC | metadata | 0.912 [0.908, 0.916] | 0.929 [0.925, 0.933] | 0.923 [0.919, 0.927] | 0.954 [0.951, 0.957] |

  - Paired change against CuRe on the same images: robust -16.4 points [-18.4, -14.3], clean -1.3
    [-3.4, +1.3], metadata +5.8 [+3.4, +9.7].
  - ECE: robust 0.185, clean 0.089, metadata 0.064 (CuRe 0.293, 0.249 and 0.134).
  - At 0.1% FPR it holds up better than CuRe away from the robust track: macro TPR 24.7% [21.7,
    27.1] robust, 46.0% [38.6, 51.8] clean and 61.5% [59.8, 63.9] metadata, against 28.1%, 35.0%
    and 26.0%.
  - Robust track: weakest on Ideogram 11.3% (n = 574), Frames 12.9% (n = 132), Nano Banana 16.2%
    (n = 1,310), Infinity 16.2% (n = 105), Recraft 18.1% (n = 752) and FLUX 19.1% (n = 817). The
    degradations cost it most on screenshots (22.7%), last JPEG q50-64 (24.7%), blur (25.3%) and
    resize (25.6%).
  - Real images: FPR is higher on DOCCI, the unseen real source (1.6% robust and clean, 1.8%
    metadata), than on ImageNet and LAION (0.1-0.9%). It is highest on computational photos: 3.0%
    robust, 4.0% clean and 5.6% [3.6, 7.6] on the original files.
  - Rank correlation (Spearman) with the other pixel passes, every image of the track (n = 31,726
    robust and clean, 33,276 metadata):

    | Track | CuRe | DDA | Community Forensics | B-Free | PatchCraft |
    |---|---|---|---|---|---|
    | robust | 0.44 | 0.17 | 0.18 | 0.16 | -0.03 |
    | clean | 0.56 | 0.33 | 0.42 | 0.23 | 0.01 |
    | metadata | 0.64 | 0.62 | 0.68 | 0.56 | 0.34 |

- **Gate:** not applicable: a new pass, with no version on `main` to compare it with. It enters
  as a baseline (checked by the Mac's detection job) and is not in the fusion yet. Merged.
- **Lesson:**
  - The second pixel detector that works on the 256 px tracks, after CuRe. It is well behind CuRe
    on degraded images, level with it on clean ones, and ahead of it on the original files.
  - It has the smallest gap between seen and unseen families of the detectors that work, and the
    highest unseen-family TPR of the four on the clean and metadata tracks. That fits the claim
    behind latent blending, but this run cannot separate the head's training from the backbone.
  - Both detectors that work on the 256 px tracks learned from GenImage SD v1.4 alone, on a large
    backbone that is frozen or lightly adapted. Community Forensics saw far more generators and
    does not work there, so many training generators are not enough on their own.
  - Its correlation with CuRe on the robust track is 0.44, so the two make partly different
    errors there. Next: an ablation in the stacker on `calib`, with rules fixed beforehand. On
    small inputs the fusion uses CuRe alone today.

---

### 2026-12-12: PatchCraft in the stacker, an ablation on `calib` (issue #87)

- **Hypothesis:** PatchCraft's scores correlate only moderately with the other pixel passes on
  the original files (Spearman 0.31-0.46 on `val`), so the stacker could gain from it on large
  inputs, although it is the weakest pass alone.
- **Technique / issue:** [#87](https://github.com/ArthurWarlop/mpaid/issues/87), checklist rank 25.
- **Config:**
  - `stacker` v2's setup (benchmark 1.2.0, GenImage SD v1.4 left out, same folds, weights and
    regimes), with `patchcraft` v1 added to one regime at a time. Out-of-fold scores on `calib`
    only; `val` was not read.
  - Rules fixed before the numbers were read. Large inputs: add PatchCraft if it gains at least
    0.5 points on the original files (the rule that dropped B-Free, mirrored). Small inputs: add
    it to CuRe if it gains at least 1 point on both 256 px tracks (version 2's rule).
- **Results** (`calib`, out of fold; TPR at 1% FPR over all fakes, not the macro-average; change
  with its paired 95% interval from 500 group resamples; a dash where the ranking cannot change):

  | Fusion | robust, % (n = 19,940) | clean, % (n = 19,940) | metadata, % (n = 21,231) |
  |---|---|---|---|
  | stacker v2 | 49.4 | 65.7 | 92.7 |
  | PatchCraft added on large inputs | - | - | 93.0 (+0.25 [-0.12, +0.48]) |
  | PatchCraft added on small inputs | 49.3 (-0.07 [-0.32, +0.18]) | 65.8 (+0.04 [-0.16, +0.10]) | 92.7 |

- **Gate:** not run: both rules say no, so there is no new fusion version. PatchCraft stays a
  baseline, out of the fusion, like B-Free.
- **Lesson:** a moderate correlation is not enough. What PatchCraft catches on the original files,
  CuRe, Community Forensics and DDA together already catch. `calib` also leaves little room there
  (92.7%), since it holds only the seen families and sources, so it cannot show a gain on unseen
  ones.

---

### 2026-12-12: PatchCraft (rich and poor texture contrast) on `val` (issue #87)

- **Hypothesis:** PatchCraft adds a pixel signal unlike the other passes: a tiny CNN on the
  contrast between an image's richest and poorest textures, with no backbone and no resize. It is
  trained on ProGAN, so I expected weak numbers on 2025-26 generators, and weaker ones on the
  256 px tracks; the question was whether it has a signal at all, and how far it overlaps with the
  other passes.
- **Technique / issue:** [#87](https://github.com/ArthurWarlop/mpaid/issues/87), checklist rank 25;
  PR: the PatchCraft pass. "PatchCraft: Exploring Texture Patch for Efficient AI-generated Image
  Detection" (2023), code and weights in the `PatchCraft/` folder of the ModelScope dataset
  `aemilia/AIGCDetectionBenchmark` (no license stated for them; flagged unlicensed).
- **Config:**
  - Pass `patchcraft` v1, fp32 on MPS (variant `mps-fp32`), median 9 ms per image on the 256 px
    tracks and 12 ms on the original files: the fastest pixel pass so far.
  - My own reimplementation of upstream's test path: 192 random 32 px crops at native resolution;
    the 64 with the least texture and the 64 with the most fill two 256 px mosaics; 30 fixed SRM
    filters per colour channel; a CNN of about 0.1M parameters on their difference. The score is
    the sigmoid of its logit. It abstains below 32 px on the short side (no `val` image).
  - Upstream draws the crops from one seed per run. The pass seeds every image (42), so that a
    cached score is reproducible. One draw per image; averaging several was not tried.
  - Nothing of upstream is copied. The checkpoint (`RPTC.pth`, 512.7 kB) is fetched from
    ModelScope at install time, pinned by SHA-256 and read with `weights_only=True`.
  - Equivalence with upstream's own code on 40 `calib` images (20 original files, 20 robust-track
    files), seeded alike: equal mosaics, and equal logits on CPU, within 2.3e-5 on MPS.
  - Contamination: trained on ProGAN fakes and LSUN reals. Neither is in the benchmark's
    manifests, so nothing is excluded.
  - Benchmark 1.2.0, `val`, all three tracks, evaluated once; no fusion; no design choice made on
    `val`.
- **Results** (`val`, 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main
  pool's real images, per track; macro TPR over the 21,355 main-pool images of the robust and
  clean tracks and the 22,114 original files of the metadata track; ROC-AUC and ECE over 21,496
  and 22,255; the other passes from their committed reports, on the same images):

  | Metric | Track | PatchCraft [95% CI] | B-Free [95% CI] | DDA [95% CI] | Community Forensics [95% CI] |
  |---|---|---|---|---|---|
  | **Macro TPR at 1% FPR**, % | robust | **1.0 [0.7, 1.3]** | 6.8 [6.0, 7.6] | 4.9 [4.0, 5.7] | 5.0 [4.1, 5.8] |
  | Macro TPR, unseen families, % | robust | 0.8 [0.6, 1.1] | 2.8 [2.1, 3.4] | 2.4 [1.6, 3.3] | 1.6 [1.1, 2.2] |
  | ROC-AUC | robust | 0.495 [0.487, 0.503] | 0.561 [0.552, 0.569] | 0.606 [0.598, 0.614] | 0.563 [0.555, 0.571] |
  | **Macro TPR at 1% FPR**, % | clean | **0.6 [0.4, 0.9]** | 12.4 [11.0, 13.4] | 8.9 [7.8, 10.5] | 22.4 [20.7, 24.5] |
  | ROC-AUC | clean | 0.529 [0.521, 0.538] | 0.621 [0.612, 0.629] | 0.664 [0.656, 0.673] | 0.734 [0.727, 0.742] |
  | **Macro TPR at 1% FPR**, % | metadata | **32.0 [29.7, 34.3]** | 56.7 [55.3, 58.3] | 62.5 [59.6, 64.5] | 73.3 [71.7, 74.7] |
  | Macro TPR, unseen families, % | metadata | 21.3 [19.4, 23.1] | 32.0 [30.1, 34.2] | 50.8 [47.4, 53.0] | 54.1 [51.7, 56.8] |
  | ROC-AUC | metadata | 0.804 [0.798, 0.809] | 0.850 [0.843, 0.856] | 0.928 [0.924, 0.932] | 0.957 [0.954, 0.960] |

  - CuRe, on its own pool (GenImage SD v1.4 excluded): 48.5% robust, 60.6% clean and 63.7%
    metadata.
  - Metadata track:
    - seen families 39.2% [36.3, 42.0]; macro TPR at 0.1% FPR 12.7% [7.5, 19.1]; ECE 0.160;
    - very uneven: Frames 94.7% (n = 132), Ideogram 90.4% (n = 574), Stable Diffusion 85.4%
      (n = 982) and Imagen 71.8% (n = 142), but Recraft (n = 752) and OmniGen (n = 105) 0.0%,
      Veo 0.2% (n = 560), Wan 0.4% (n = 261) and GoT 1.0% (n = 105);
    - real images: FPR 10.3% [7.3, 14.8] on computational photos, 9.8% [7.1, 12.5] on retouched
      photos and 6.6% [4.5, 8.8] on renders;
    - the reference sets: ROC-AUC 0.535 on NTIRE 2026 and 0.693 on RRDataset.
  - Robust track: every degradation leaves TPR between 0.1% (blur) and 3.3% (sharpen, where the
    FPR is 3.4% too).
  - Rank correlation (Spearman) of PatchCraft's scores with the other pixel passes, every image
    of the track (n = 31,726 robust and clean, 33,276 metadata):

    | Track | CuRe | DDA | Community Forensics | B-Free |
    |---|---|---|---|---|
    | robust | 0.12 | 0.09 | 0.07 | 0.00 |
    | clean | 0.06 | 0.09 | 0.16 | 0.06 |
    | metadata | 0.36 | 0.41 | 0.46 | 0.31 |

- **Gate:** not applicable: a new pass, with no version on `main` to compare it with. It enters
  as a baseline (checked by the Mac's detection job) and is not in the fusion. Merged.
- **Lesson:**
  - A negative result. On the robust and clean tracks PatchCraft is at chance (ROC-AUC 0.50 and
    0.53), the first pixel pass with no usable signal there. The equivalence check rules out the
    port as the cause. Those tracks resize and re-compress every image, which plausibly destroys
    the native pixel statistics it reads; this run does not test that on its own.
  - On the original files it has a signal but is the weakest of the five pixel passes, with near
    total blind spots and a high FPR on phone and retouched photos.
  - Its low correlation with the others on the original files (0.31-0.46) is the one thing in its
    favour, and at 12 ms it is almost free. Whether the stacker gains from it on large inputs is
    untested: that takes scores on `calib` and an ablation there, with the stacker's next version.
  - Detectors trained on GANs alone look like poor value for this benchmark. That should count
    when ranking the remaining candidates.

---

### 2026-12-12: Stacker v2, small inputs ranked by CuRe alone, on `val` (PLAN Phase 5, step 5)

- **Hypothesis:** version 1 lost on the 256 px tracks because one regression served images of
  every size, giving DDA, Community Forensics and B-Free weight they only earn on large images.
  Fitting separate parameters for small and large inputs keeps CuRe's ranking on small images
  (so the robust and clean tracks stay level) and keeps the gain on the original files. Judged by
  the fusion rule of benchmark 1.2.0 (`docs/PLAN.md` §5), fixed before this version was fitted.
- **Technique / issue:** roadmap step, no technique issue; PR: the stacker fusion. Version 1 is
  the entry below.
- **Config:**
  - Fusion `stacker` v2 over `cure`, `community_forensics` and `dda` (v1, variant `mps-fp32`),
    and `c2pa`, `unsigned_metadata` and `dwt_dct_watermark` (v1). B-Free is no longer a
    component.
  - Regimes: an image is small when DDA padded it (short side below its 336 px crop), or when
    DDA did not score it (it abstains only below its minimum size). Every image of the robust
    and clean tracks is small (99.6% and 100% on `calib`), and 18% of the original files.
  - Small regime: the regression uses CuRe alone whenever CuRe scored, so it ranks exactly like
    CuRe, calibrated; the regressions of the other subsets cover CuRe's abstentions. Large
    regime: one regression per subset of the three passes. Each regime has its own votes (5%
    FPR), AI threshold (1% FPR out of fold) and real threshold (1% of fakes out of fold). The
    rest is as in version 1.
  - Design choices, all on `calib` out-of-fold scores (TPR at 1% FPR over all fakes, per
    track), with the rule for each written down before its numbers were read:
    - Small regime: add a pass to CuRe only if it gains at least 1 point on both 256 px tracks.
      CuRe alone: 49.4% robust, 65.7% clean; adding Community Forensics: 48.5% and 67.3%
      (-0.9 and +1.6); adding DDA and B-Free too: 48.5% and 67.3-67.6%. So CuRe alone.
    - Large regime: drop B-Free if removing it costs less than 0.5 points on the original
      files. With it 92.7%, without it 92.7%. So dropped.
    - The routed fusion on `calib`: 49.4% robust, 65.7% clean, 92.7% original files; CuRe
      alone 49.3%, 65.8% and 82.5%.
  - Fitted on `calib` only (61,111 images; small regime 22,017 real and 21,608 fake, large
    6,810 and 10,676), GenImage SD v1.4 left out. Thresholds: small AI above 0.835, real
    below 0.136; large AI above 0.786, real below 0.049.
  - Benchmark 1.2.0, `val`, all three tracks, evaluated once. Gate: `scripts/gate.py --fusion`,
    CuRe v1 against stacker v2, GenImage SD v1.4 left out on both sides. Output in
    `results/experiments/2026-12-12-stacker-v2-gate.json`.
- **Results** (`val`, GenImage SD v1.4 excluded; 95% intervals from 1,000 group resamples,
  paired for the changes; each at its own 1% FPR threshold on the main pool's real images;
  n = 30,736 images on the robust and clean tracks and 32,258 on the original files, macro TPR
  over 20,506 and 21,237 main-pool images):

  | Metric | Track | CuRe [95% CI] | Stacker v2 [95% CI] | Change [paired 95% CI] |
  |---|---|---|---|---|
  | **Macro TPR at 1% FPR**, % | robust | 48.5 [46.7, 50.4] | 48.5 [46.7, 50.4] | **+0.0 [-0.1, +0.1]** |
  | Macro TPR at 1% FPR, % | clean | 60.6 [58.3, 62.3] | 60.6 [58.3, 62.3] | +0.0 [+0.0, +0.0] |
  | **Macro TPR at 1% FPR**, % | metadata | 63.7 [60.4, 66.3] | 85.4 [84.1, 86.9] | **+21.7 [+19.6, +25.3]** |
  | Macro TPR, unseen families, % | metadata | 53.6 | 78.5 [76.7, 81.1] | |
  | Macro TPR at 0.1% FPR, % | metadata | | 67.4 [65.9, 72.2] | |
  | ROC-AUC | metadata | 0.929 | 0.982 | |
  | ECE | robust | 0.293 | 0.041 | -0.252 [-0.254, -0.249] |
  | ECE | clean | 0.249 | 0.050 | -0.199 [-0.202, -0.196] |
  | ECE | metadata | 0.134 | 0.065 | |

  - Version 1 on the same images: 46.5%, 59.8% and 81.0%.
  - Original files: weakest families Sora 53.7% (n = 255), Z-Image 63.6%, FLUX 66.1% (n = 817),
    GPT Image 70.3% (n = 1,253) and Recraft 70.5%. Real-image FPR at the report's threshold:
    2.0% on DOCCI (unseen), 2.7% on human art, 5.0% on NTIRE's reals, 0.4% on LAION.
  - Tri-state verdicts (main pool):

    | Track | Coverage, % | Accuracy decided, % | Fakes called AI, % | Reals called AI, % | Fakes called real, % |
    |---|---|---|---|---|---|
    | robust | 8.1 [7.6, 8.5] | 97.2 [96.4, 98.0] | 15.0 | 0.4 [0.3, 0.6] | 0.0 |
    | clean | 16.7 [16.0, 17.4] | 98.8 [98.5, 99.2] | 31.7 | 0.4 [0.3, 0.5] | 0.0 |
    | metadata | 63.7 [63.0, 64.4] | 97.0 [96.7, 97.3] | 91.6 | **3.5 [3.1, 3.9]** | 0.4 |

  - The 3.5% of real originals called AI are all pixel verdicts in the large regime (no label or
    watermark fired), 330 of them OpenFake reals. Above the large regime's AI threshold are 0.3%
    of OpenFake's `calib` reals but 4.6% of its `val` reals; other `val` real sets range from 0%
    (RVL-CDIP) to 19.5% (Hypersim renders). `calib` holds only the seen real sources, so a
    threshold set on it does not hold its budget on unseen ones.
  - Median runtime from the cache: 292 ms per 256 px image (CuRe alone 139 ms), 356 ms per
    original file; the fusion's own step is negligible.
- **Gate:** **passed** the fusion rule: robust and clean within the margin with no slice or real
  source failing rules 2-3 and ECE far lower (rule 4), and +21.7 points on the original files.
  Rule 5 (runtime) needs the `runtime-justified` label: a fusion runs its passes, about twice
  CuRe's time. Merged as the first default fusion.
- **Lesson:**
  - On small inputs the other pixel passes carry nothing a linear fusion can use, so the fusion
    should not touch CuRe's ranking there. Routing by the input's size, read from a pass's own
    evidence, keeps the robust track level and lets the fusion gain 21.7 points on originals.
  - B-Free adds nothing on any track and is out of the fusion; it stays a pass, as a baseline.
  - The tri-state "AI" verdict misses its 1% budget on real originals from sources `calib` does
    not have (3.5%). The scores are fine (the gated numbers use `val`'s own threshold); the
    verdict threshold is not. Next for the fusion: set verdict thresholds with a margin for
    unseen sources, by a rule fixed on `calib` before the next `val` run.

---

### 2026-12-12: First fusion, the stacker, on `val` (PLAN Phase 5, step 5)

- **Hypothesis:** a calibrated fusion of the four pixel passes and the three provenance and
  watermark passes beats the best single pass, CuRe, on the robust track. The pixel passes'
  scores are weakly correlated there (Spearman 0.11-0.34), so a fusion should gain from them.
  It should also be far better calibrated than CuRe (ECE 0.29), and say "inconclusive" when it
  lacks independent support.
- **Technique / issue:** roadmap step, no technique issue. Code on branch `fusion/stacker`
  (`5497372`, not merged): `mpaid.fusion.stacker`, `mpaid.fusion.fit`, `scripts/fit_fusion.py`.
- **Config:**
  - Fusion `stacker` v1 over `cure`, `dda`, `community_forensics` and `bfree` (v1, variant
    `mps-fp32`), and `c2pa`, `unsigned_metadata` and `dwt_dct_watermark` (v1).
  - Score: a logistic regression on the clipped logits of the pixel passes that scored the image.
    There is one regression per subset of the four (15), so an abstention uses the model of the
    passes left. Each has Platt scaling fitted on out-of-fold scores (five folds by group). The
    score is the largest of that P(AI), a signed C2PA declaration or watermark match, and an
    unsigned AI label.
  - Verdict: AI when a signed declaration or watermark fired, or when the score is above the
    threshold for 1% FPR on `calib`'s real images (out of fold) and at least two independent
    groups vote AI. A pixel pass votes at its own 5% FPR on `calib`. DDA and B-Free are one group
    (both DINOv2); an unsigned label is one vote. Real when the score is below the 1% quantile
    of `calib`'s fakes and no label is present; inconclusive otherwise, or when nothing scored.
  - Fitted on `calib` only (`scripts/fit_fusion.py`, about 10 s): 61,111 images of the three
    tracks pooled, each track's real and fake images weighted equally. GenImage SD v1.4 is
    left out of the fit and of the reports (CuRe trained on it). No pixel pass abstained on any
    `calib` image. Thresholds: AI above 0.845, real below 0.071.
  - Benchmark 1.1.0, `val`, all three tracks; one evaluation, no design choice made on `val`.
    Gate: `scripts/gate.py`, CuRe v1 against the stacker, robust track, clean secondary. Ablations
    drop one pass at a time from the same fitted fusion. Output in
    `results/experiments/2026-12-12-stacker-v1.json`.
- **Results** (`val`, GenImage SD v1.4 excluded; 95% intervals from 1,000 group resamples, 300
  for the ablation rows; paired for the changes; each at its own 1% FPR threshold on the main
  pool's real images; n = 30,736 images on the robust and clean tracks and 32,258 on the
  original files):

  | Metric | Track | CuRe [95% CI] | Stacker [95% CI] | Change [paired 95% CI] |
  |---|---|---|---|---|
  | **Macro TPR at 1% FPR**, % | robust | 48.5 [46.5, 50.5] | 46.5 [44.3, 48.3] | **-2.0 [-3.5, -0.8]** |
  | Macro TPR at 1% FPR, % | clean | 60.6 [58.2, 62.0] | 59.8 [57.8, 61.4] | -0.8 [-2.1, +0.9] |
  | Macro TPR at 1% FPR, % | metadata | 63.7 [60.4, 66.3] | 81.0 [79.0, 82.5] | **+17.3 [+15.2, +19.7]** |
  | Macro TPR, unseen families, % | robust | 39.7 | 37.0 | |
  | Macro TPR, unseen families, % | metadata | 53.6 | 71.6 | |
  | ECE | robust | 0.293 | 0.044 | |
  | ECE | metadata | 0.134 | 0.067 | |

  - Tri-state verdicts (main pool; n = 20,506 on the 256 px tracks, 21,237 originals):

    | Track | Coverage, % | Accuracy decided, % | Fakes called AI, % | Reals called AI, % | Fakes called real, % |
    |---|---|---|---|---|---|
    | robust | 13.2 [12.6, 13.8] | 94.1 [93.1, 94.9] | 21.8 | 1.2 [1.0, 1.4] | 0.4 |
    | clean | 24.9 [24.1, 25.6] | 94.0 [93.3, 94.7] | 37.0 | 1.0 [0.8, 1.2] | 2.0 |
    | metadata | 59.7 [58.9, 60.4] | 98.2 [98.0, 98.4] | 86.1 | 1.9 [1.7, 2.2] | 0.2 |

  - Ablations, macro TPR at 1% FPR (robust / clean / metadata): full stacker 46.5 / 59.8 /
    81.0; without B-Free 46.8 / 60.0 / 81.0; without Community Forensics 47.2 / 58.8 / 76.5;
    without DDA 45.1 / 60.2 / 77.7; without CuRe 7.7 / 25.9 / 84.5; pixel passes only 46.5 /
    59.8 / 79.9. Dropping B-Free changes nothing significantly on any track.
  - Out-of-fold check on `calib` (TPR at 1% FPR over all fakes, not macro): on the robust track
    CuRe alone gets 49.3%, the pooled regression 47.1%, and a regression fitted on the robust
    track alone 49.5%. Even knowing the track, a linear fusion of these passes gains almost
    nothing there.
- **Gate:** **failed** (rule 1: -2.0 [-3.3, -0.5] points on the robust track; rule 2: 26 fake
  slices lose more than 2 points, GPT Image most, -9.9; rule 3: blur and crop reals go above 1%).
  The gate's table counts GenImage SD v1.4 on both sides (`gate.compare` has no exclusion); the
  excluded paired change above agrees. Not merged.
- **Lesson:**
  - On the 256 px tracks, CuRe carries the fusion. DDA, Community Forensics and B-Free are near
    chance there, and fitting one model on all three tracks gives them weights earned on the
    original files, where they are strong. That costs 2 points on the robust track.
  - On the original files the fusion is much better than any pass: +17 points over CuRe and +8
    over Community Forensics, the best pass there. The gain comes from the pixel passes, not
    provenance (+1.1 points). There the pooled weights underuse the others: without CuRe it gets
    84.5%.
  - B-Free adds nothing measurable and can leave the fusion.
  - The AI verdict's threshold, set on pooled `calib` scores, overshoots its 1% budget on the
    original files (1.9% of reals called AI).
  - Whether a fusion should be judged on more than the robust track is open question 9 in
    `STATUS.md`. DDA's `padded` and B-Free's `tiled` evidence mark inputs smaller than their
    crop; a fusion can use them to weigh those passes by input size without knowing the track.

---

### 2026-12-11: B-Free (DINOv2 ViT-B/14, native-resolution crops) on `val` (issue #15)

- **Hypothesis:** B-Free carries over to MPAID's generators better than the two baselines, mostly
  on the stripped tracks. It is trained on "bias-free" fakes: COCO photos reconstructed and
  inpainted by Stable Diffusion 2.1, with heavy augmentation. Independent benchmarks put it among
  the best released checkpoints in the wild (So-Fake, SynthScope). Its native-resolution crops
  differ from every other pass. The risk is overlap with DDA: the same backbone family (DINOv2)
  and COCO-derived training data.
- **Technique / issue:** [#15](https://github.com/ArthurWarlop/mpaid/issues/15), checklist rank 9
  (PLAN Phase 5, step 4); PR: the B-Free pass. B-Free, "A Bias-Free Training Paradigm for More
  General AI-generated Image Detection" (CVPR 2025), <https://github.com/grip-unina/B-Free> at
  `c6a9f89` (GRIP-UNINA license: non-profit use only).
- **Config:**
  - Pass `bfree` v1, fp32 on MPS (variant `mps-fp32`), median 99 ms per image on the 256 px
    tracks and 478 ms on the original files.
  - Inference is my own reimplementation of upstream's `Wrapper5crops`: timm's
    `vit_base_patch14_reg4_dinov2` at 504 px with one logit, ImageNet normalization, no resize.
    The image is cut to whole 14 px patches. If it has fewer than 36 patches on either side, it
    is tiled to 504 x 504 and scored once; otherwise five 504 px crops (centre and four corners)
    are scored. The score is the sigmoid of the mean logit. It abstains below 32 px on the short
    side (no `val` image).
  - Nothing of upstream is copied: the license forbids it. The weights archive
    (`BFREE_dino2reg4.zip`, 321.7 MB, MD5 as published) is fetched at install time and pinned by
    SHA-256. Its checkpoint is read from inside the zip with `weights_only=True`
    (`mpaid.weights.load_pickle_member`, new).
  - Equivalence with upstream's own code at `c6a9f89`:
    - on upstream's demo images it reproduces their published logits (`results.csv`);
    - on 80 `calib` images (40 originals and 40 resized copies; 35 five-crop, 45 tiled) the
      logit matches within 4.8e-7 on CPU and 4.5e-5 on MPS;
    - a unit test checks that my pixel crops equal upstream's crops of the token grid.
  - Contamination: trained on COCO train2017 reals and their SD 2.1 reconstructions and
    inpaintings. No COCO image is in the benchmark, so nothing is excluded; the
    `stable-diffusion` family is flagged in `registry/models.yaml`.
  - Every clean- and robust-track image is 256 x 256, so B-Free tiles all of them. On the original
    files, 24.5% are tiled.
  - Benchmark 1.0.0, `val`, all three tracks; no fusion; no design choice made on `val`.
- **Results** (`val`, 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main
  pool's real images, per track; macro TPR over the 21,355 main-pool images of the robust and
  clean tracks and the 22,114 original files of the metadata track; ROC-AUC over 21,496 and
  22,255; DDA and Community Forensics from their committed reports, on the same images):

  | Metric | Track | B-Free [95% CI] | DDA [95% CI] | Community Forensics [95% CI] |
  |---|---|---|---|---|
  | **Macro TPR at 1% FPR**, % | robust | **6.8 [6.0, 7.6]** | 4.9 [4.0, 5.7] | 5.0 [4.1, 5.8] |
  | Macro TPR, unseen families, % | robust | 2.8 [2.1, 3.4] | 2.4 [1.6, 3.3] | 1.6 [1.1, 2.2] |
  | ROC-AUC | robust | 0.561 [0.552, 0.569] | 0.606 [0.598, 0.614] | 0.563 [0.555, 0.571] |
  | **Macro TPR at 1% FPR**, % | clean | 12.4 [11.0, 13.4] | 8.9 [7.8, 10.5] | **22.4 [20.7, 24.5]** |
  | Macro TPR, unseen families, % | clean | 4.7 [3.8, 5.6] | 4.7 [3.5, 5.9] | 8.0 [6.7, 9.6] |
  | ROC-AUC | clean | 0.621 [0.612, 0.629] | 0.664 [0.656, 0.673] | 0.734 [0.727, 0.742] |
  | **Macro TPR at 1% FPR**, % | metadata | 56.7 [55.3, 58.3] | 62.5 [59.6, 64.5] | **73.3 [71.7, 74.7]** |
  | Macro TPR, unseen families, % | metadata | 32.0 [30.1, 34.2] | 50.8 [47.4, 53.0] | 54.1 [51.7, 56.8] |
  | ROC-AUC | metadata | 0.850 [0.843, 0.856] | 0.928 [0.924, 0.932] | 0.957 [0.954, 0.960] |

  - CuRe, on its own pool (GenImage SD v1.4 excluded): 48.5% robust, 60.6% clean and 63.7%
    metadata. B-Free on that pool: 6.7% [5.9, 7.5], 12.3% [10.8, 13.4] and 56.1% [55.1, 57.8].
  - Metadata track:
    - seen families 73.1% [71.7, 74.6]; macro TPR at 0.1% FPR 44.1% [40.6, 46.3]; ECE 0.122;
    - strongest families: Stable Diffusion 99.4% (n = 982, its training family), Nova and GoT
      100% and OmniGen 99.0% (n = 105 each);
    - weakest families: GPT Image 9.2% (n = 1,253), Frames 14.4%, Sora 19.2%, Imagen 21.8%, FLUX
      21.9% and Nano Banana 23.7%;
    - real images: FPR 2.5% on LAION and 8.3% [6.4, 9.9] on human art, the highest hard-negative
      rate of any pixel pass so far.
  - Robust track: every degradation leaves TPR between 2.9% (sharpen) and 5.4% (one JPEG).
  - Rank correlation (Spearman) of the scores with the other pixel passes, every image of the
    track:

    | Track | B-Free / DDA | B-Free / Community Forensics | B-Free / CuRe | DDA / Community Forensics |
    |---|---|---|---|---|
    | robust | 0.34 | 0.23 | 0.12 | 0.11 |
    | clean | 0.42 | 0.28 | 0.19 | 0.33 |
    | metadata | 0.70 | 0.60 | 0.50 | 0.68 |

- **Gate:** not applicable: a new pass, with no version on `main` to compare it with. It enters
  as a baseline (checked by the Mac's detection job). Merged.
- **Lesson:**
  - B-Free does not carry over to this benchmark. On the stripped tracks it is near chance (ROC-AUC
    0.56-0.62), like DDA and Community Forensics. Its macro TPR at 1% FPR is a little above DDA's,
    but its ROC-AUC is lower. On the original files it is below both baselines, and far below
    them on unseen families (32.0% against 50.8-54.1%).
  - The 256 px tracks are outside its design: it is built for large images at native
    resolution, and here every input is tiled. This run cannot separate that from the loss of
    format shortcuts, which costs the two baselines as much.
  - The issue's risk is confirmed: of the pixel passes, its scores correlate most with DDA's on
    every track (0.70 on the original files). With its high FPR on human art, it is unlikely to
    add much to a fusion that already has DDA and CuRe. The fusion's ablation will say.
  - Next: the first fusion (PLAN Phase 5) over the passes on `main`. Smaug (rank 10) stays in the
    backlog.

---

### 2026-12-10: CuRe (PE-Core L/14 + LoRA) on `val` (issue #10)

- **Hypothesis:** CuRe, a LoRA and a 128-dimensional subspace head on Meta's Perception Encoder
  (PE-Core L/14, 336 px), trained on GenImage SD v1.4 and its blends, carries over to MPAID's
  2025-26 generators far better than the two baselines (about 5% macro TPR on the robust track),
  unseen families included: its paper reports strong cross-generator results, and its backbone is
  a contrastive vision-language encoder (DDA uses DINOv2 at the same L/14 size, Community
  Forensics a ViT-S).
- **Technique / issue:** [#10](https://github.com/ArthurWarlop/mpaid/issues/10), checklist rank 4
  (PLAN Phase 5, step 4); PR: the CuRe pass. CuRe, "Learning Continuous Source Responses For
  Generalizable AI-Generated Image Detection" (arXiv 2609.14316),
  <https://github.com/manic-cui/CuRe> (Apache-2.0).
- **Config:**
  - Pass `cure` v1, fp32 on MPS (variant `mps-fp32`), median 139 ms per image. It is a local
    port of the model, with the LoRA merged into the q and v rows of each block's fused
    projection (scale 2.0). No code is fetched. Upstream's model and preprocessing code at commit
    `5d87c92` is vendored unchanged in `third_party/cure/`, for the equivalence test only.
  - Weights:
    - the adapter `cure_adapter.pt` from `mannicui0/CuRe` at revision `4a60341`, 25.7 MB;
    - Meta's `PE-Core-L14-336.pt` from `facebook/PE-Core-L14-336` at revision `bafb0f7`, 2.68 GB.

    Both are pickles, pinned by SHA-256 and loaded with `weights_only=True`. Only the vision
    tower is used.
  - Preprocessing as upstream's test transform, reproduced without albumentations:
    1. a PNG is first re-encoded as JPEG q96;
    2. the short side is resized to 390 (bicubic), then the image is centre-cropped and resized
       to 336;
    3. the image is JPEG-encoded at q70 and decoded;
    4. pixels are normalized to [-1, 1].

    On 300 `calib` images the port's input matches albumentations 2.0.8 within 6e-8. On 40
    `calib` images with the real weights, P(AI) matches upstream's model within 3.3e-5 on CPU and
    7.1e-5 on MPS. A slow unit test checks the full-size port against the vendored model on
    random weights.
  - Score: the softmax probability of the fake class. It abstains below 32 px on the short side
    (no `val` image).
  - Contamination: CuRe was trained on GenImage SD v1.4 (`genimage-sd14-test`), so that dataset
    is excluded from every `val` number below. Its real class is ImageNet, flagged in
    `registry/models.yaml`. To compare like with like, I re-scored DDA and Community Forensics
    from the score cache on the same images (same exclusion). Their committed reports are
    unchanged.
  - Benchmark 1.0.0, `val`, all three tracks; no fusion; no design choice made on `val`.
- **Results** (`val`, 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main
  pool's real images, per track; macro TPR over the 20,365 main-pool images of the robust and
  clean tracks and the 21,096 original files of the metadata track; ROC-AUC over 20,506 and
  21,237):

  | Metric | Track | CuRe [95% CI] | DDA [95% CI] | Community Forensics [95% CI] |
  |---|---|---|---|---|
  | **Macro TPR at 1% FPR**, % | robust | **48.5 [46.7, 50.4]** | 4.9 [4.0, 5.7] | 4.9 [4.0, 5.7] |
  | Macro TPR, unseen families, % | robust | 39.7 [37.5, 42.1] | 2.3 [1.5, 3.2] | 1.6 [1.1, 2.2] |
  | ROC-AUC | robust | 0.835 [0.829, 0.841] | 0.601 [0.593, 0.609] | 0.556 [0.547, 0.564] |
  | **Macro TPR at 1% FPR**, % | clean | **60.6 [58.3, 62.3]** | 8.9 [7.9, 10.3] | 22.3 [20.5, 24.4] |
  | Macro TPR, unseen families, % | clean | 49.5 [46.4, 52.2] | 4.3 [3.4, 5.7] | 8.1 [6.7, 9.7] |
  | ROC-AUC | clean | 0.863 [0.857, 0.869] | 0.653 [0.645, 0.662] | 0.725 [0.717, 0.733] |
  | **Macro TPR at 1% FPR**, % | metadata | 63.7 [59.9, 66.1] | 61.9 [58.9, 63.9] | **73.0 [71.2, 74.5]** |
  | Macro TPR, unseen families, % | metadata | 53.6 [48.9, 56.6] | 50.0 [46.7, 52.4] | 53.7 [50.7, 56.3] |
  | ROC-AUC | metadata | 0.929 [0.925, 0.933] | 0.923 [0.919, 0.927] | 0.954 [0.951, 0.957] |

  More CuRe numbers (full tables in `results/eval/cure/`):
  - Robust track:
    - seen families 54.8% [52.7, 56.9]; macro TPR at 0.1% FPR 28.1% [20.6, 35.8];
    - ECE 0.293 [0.287, 0.298]: the threshold at 1% FPR is 0.43, so many fakes score below 0.5;
    - weakest families: Nano Banana 20.8% (n = 1,310), Ideogram 25.8%, Z-Image 28.4%, Recraft
      31.1% and FLUX 32.2%;
    - strongest families: OmniGen 88.6% and Nova 81.9% (n = 105 each), and Stable Diffusion
      70.1% (n = 732, partly in its training family).
  - Real images:
    - FPR is higher on DOCCI, the unseen real source: 1.3% robust, 1.8% clean and 2.0% metadata,
      against 0.1-0.7% on ImageNet and LAION;
    - hard negatives stay at or below 3.0% FPR (human art, robust track).
  - Degradations (robust track) cost little: TPR 34.6% (sharpen) to 49.0% (last JPEG q80-95).
  - Reference sets, ROC-AUC on the robust track: NTIRE 2026 0.757 and RRDataset 0.836.
- **Gate:** not applicable: a new pass, with no version on `main` to compare it with. It enters
  as a baseline (checked by the Mac's detection job). Merged.
- **Lesson:**
  - The first downloaded detector that works on this benchmark once metadata and format are
    stripped: about ten times the baselines on the robust track, with intervals far apart. Six
    times on unseen families.
  - On the original files it is below Community Forensics (63.7% against 73.0%). There the
    baselines also profit from format shortcuts, which CuRe's JPEG re-encoding of every input
    removes by design. Its metadata-track threshold (0.986) shows that real originals score high.
  - Its calibration is poor (ECE 0.25-0.29 on the stripped tracks), and its errors fall on the
    newest closed generators (Nano Banana, Ideogram, Recraft, FLUX). So it is a strong input for
    the fusion, which calibrates on `calib`, not a detector to threshold at 0.5.
  - Next: a second pixel detector from the backlog (B-Free, rank 9, or Smaug, rank 10) and the
    first fusion.

---

### 2026-12-10: reverse-SynthID v4 spectral detection (issue #79)

- **Hypothesis:** Gemini's SynthID leaves carriers at fixed, resolution-dependent FFT bins with a
  fixed phase. reverse-SynthID's v4 codebook holds those bins and phases for Nano Banana 2
  (`gemini-3.1-flash-image-preview`) and Nano Banana Pro at 7 resolutions each. Its detector
  should identify unedited Gemini images at those sizes, the only offline signal for them once
  metadata is stripped. The clean and robust tracks resize, so it should gain only on the metadata
  track.
- **Technique / issue:** [#79](https://github.com/ArthurWarlop/mpaid/issues/79), checklist rank 29
  (PLAN Phase 5, step 3); PR [#80](https://github.com/ArthurWarlop/mpaid/pull/80), closed without
  merging. reverse-SynthID by Alosh Denny, <https://github.com/aloshdenny/reverse-SynthID>
  (reverse-SynthID Research License v1.0: non-commercial, attribution required).
- **Config:**
  - Pass `reverse_synthid` v1 (branch `pass/reverse-synthid`, commit `e26dccf`; CPU, about 0.3 s
    per image). It calls upstream's `RobustSynthIDExtractor.detect_from_v4_codebook`: the top 128
    carrier bins per channel by consensus, a weighted phase match, and upstream's sigmoid, with a
    match above 0.5 confidence (phase match above 0.52).
  - It uses `robust_extractor.py` and `spectral_codebook_v4.npz` at commit `b110836`, fetched at
    install time and pinned by SHA-256. No removal code and no pickles: the codebook is read with
    `allow_pickle=False`, and the full spectrum is rebuilt by conjugate symmetry, which is tested
    against `np.fft.fft2`.
  - It scores every model's profile at the image's exact size and keeps the best. It abstains on
    any other size, and on no match.
  - Benchmark 1.0.0. The design checks used only `reserve` and `calib`; `val` was scored once,
    after the decision.
- **Results:**
  - Design check: share of images with a match (confidence above 0.5), 95% Wilson intervals.

    | Split | Images | n | Match rate [95% CI] |
    |---|---|---:|---|
    | `reserve` | T2I-CoReBench Nano Banana 2, 1024 x 1024 | 100 | 44.0% [34.7, 53.8] |
    | `reserve` | T2I-CoReBench Nano Banana Pro, 1024 x 1024 | 100 | 45.0% [35.6, 54.8] |
    | `calib` | Imagen 3 and 4 at a profiled size | 263 | 32.7% [27.3, 38.6] |
    | `calib` | other generators at a profiled size (DALL-E, FLUX.2, Ideogram, ...) | 600 | 35.8% [32.1, 39.7] |
    | `calib` | real photos, centre crop to 1024 x 1024 (PNG) | 222 | 33.8% [27.9, 40.2] |

    The phase-match distributions overlap almost entirely: median 0.517 on Gemini images, 0.512 to
    0.513 on the others. Real photos match about as often as Gemini images.
  - Carrier check (`reserve` and `calib`, 1024 x 1024, green channel, top 128 bins): averaging
    `exp(i (image phase - codebook phase))` over 100 images gives a mean resultant length of
    0.092 to 0.103 on Nano Banana 2 and Pro images, the same as on other fakes (0.083 to 0.097)
    and as chance (0.100). No bin is above 0.5. In these images the carriers are not at the phase
    the codebook records.
  - `val`, abstentions as 0.5, 95% intervals from 1,000 group resamples:

    | Metric | Track | Slice | n | Value [95% CI] |
    |---|---|---|---:|---|
    | Macro TPR at 1% FPR | metadata | all | 22,114 | 15.3% [14.4, 16.2] |
    | TPR | metadata | nano-banana | 1,310 | 36.2% [33.8, 39.0] |
    | TPR | metadata | dall-e | 726 | 32.8% [29.2, 36.1] |
    | TPR | metadata | imagen | 142 | 30.3% [22.4, 38.5] |
    | FPR | metadata | seen and unseen real | 11,129 | 0.0% [0.0, 0.1] |
    | ROC-AUC | metadata | main pool | 22,255 | 0.573 [0.569, 0.577] |
    | Macro TPR at 1% FPR | clean | all | 31,698 | 0.0% [0.0, 0.0] |
    | Macro TPR at 1% FPR | robust | all | 31,726 | 0.0% [0.0, 0.0] |

    The metadata-track TPR is a size shortcut. The pass scores only images at a profiled size, and
    almost no real photo in `val` is 1024 x 1024 while many fakes are. A match is about as likely
    on DALL-E (32.8%) as on Nano Banana (36.2%). The clean and robust tracks resize every image
    off the profiled sizes, so the pass abstains on all of them.
- **Gate:** **rejected**, before the gate: the score does not measure SynthID. A real photo
  cropped to a profiled size matches as often as a Gemini image (33.8% against 44-45%). Its `val`
  number would reward image size, which the clean track exists to remove. Closed without merging;
  the code stays on `pass/reverse-synthid`.
- **Lesson:** a published codebook with no false-positive rate on real images needs a real-image
  check at the exact sizes it profiles, here a centre crop of large real photos. That check
  decided this result before `val`. I could not tell why the carriers are absent:
  - T2I-CoReBench's PNGs may not be the API's original files.
  - The v4 codebook may not transfer from solid-colour outputs to images with content.
  - Google may have changed the watermark after the codebook was built.

  A Gemini image known to be original would separate these, but rule 7 forbids generating one
  through the API for this purpose. I'll revisit only if reverse-SynthID publishes a
  false-positive rate on real photos, or a newer codebook.

---

### 2026-12-09: Public DWT-DCT watermarks on `val` (issue #8)

- **Hypothesis:** the public `invisible-watermark` dwtDct marks that diffusers writes by default
  into SDXL and FLUX.1 outputs, and that the Stable Diffusion 1 and 2 scripts wrote, identify
  those fakes with almost no false positives: a 48-bit match by chance is very unlikely. Recall is
  limited to unedited files from those pipelines. The mark does not survive resizing or strong
  JPEG, so the clean and robust tracks should gain little.
- **Technique / issue:** [#8](https://github.com/ArthurWarlop/mpaid/issues/8), checklist rank 2;
  PR [#74](https://github.com/ArthurWarlop/mpaid/pull/74).
- **Config:**
  - Pass `dwt_dct_watermark` v1 (OpenCV and PyWavelets, CPU). It is a vectorized port of the
    vendored `invisible-watermark` decoder (`third_party/invisible-watermark/`, MIT, decoding code
    only), checked bit-for-bit against it in the tests.
  - Four public messages: the SDXL 48-bit and FLUX.1 46-bit messages from diffusers, and the
    `StableDiffusionV1` and `SDV2` strings from the Stability scripts. Each is decoded from the
    image in both BGR and RGB order, since older diffusers did not flip the channels.
  - Thresholds fixed on `calib` (23,205 original files and 21,849 clean images): the largest
    match count on any `calib` image was 38 of 48 (SDXL), 36 of 46 (FLUX.1), 88 of 136 (SD 1) and
    26 of 32 (SD 2). I set the thresholds just above those: 40, 39, 100 and 30. No `calib` fake
    exceeded them, so no `calib` image carries one of the marks.
  - A match scores 0.97. No match is an abstention, scored 0.5 in the reports; so is an image
    with fewer than four 4x4 blocks per bit.
  - Benchmark 1.0.0, `val`, all three tracks; no fusion. Median 1.8 ms (robust), 3.5 ms (clean)
    and 54 ms (original files) per image.
- **Results** (`val`, 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main
  pool's real images, per track):

  | Metric | Track | Slice | n | Value [95% CI] |
  |---|---|---|---:|---|
  | **Macro TPR at 1% FPR**, % | robust | main pool | 21,355 | 0.0 [0.0, 0.0] (abstains on all 31,726) |
  | **Macro TPR at 1% FPR**, % | clean | main pool | 21,355 | 0.0 [0.0, 0.0] (abstains on all 31,726) |
  | **Macro TPR at 1% FPR**, % | metadata | main pool | 22,114 | 0.0 [0.0, 0.0] |
  | FPR, % | metadata | real sources, hard negatives, references | 11,129 + 5,021 + 3,000 | 0.0 [0.0, 0.0] each |
  | ROC-AUC | metadata | ntire-2026-robust-aigi (reference) | 3,000 | 0.501 [0.500, 0.502] |

  It scores 2 of 33,276 original files, both fakes from the NTIRE 2026 reference set, whose
  generator is not labelled. Both match the SDXL message in BGR order, with 45 and 48 of 48 bits.
  It abstains on everything else: 372 images are too small to decode (366 of them on the robust
  track) and the rest carry no mark.
- **Gate:** not applicable: a new pass, with no version on `main` to compare it with. It enters as
  a baseline (checked by the Mac's detection job).
- **Lesson:**
  - Negative on this benchmark: no main-pool fake carries a public dwtDct mark, so recall is 0.0.
    The benchmark's SDXL and FLUX images come from datasets that resized, cropped or re-encoded
    them, or from pipelines that did not embed the mark.
  - Precision held where it fired: 2 of 2 scored images are fakes and no real image matched on
    any track.
  - I merge it anyway, as a cheap high-precision signal for the fusion's with-metadata profile
    and for unedited local SDXL and FLUX outputs in the wild, which this benchmark does not
    contain. It costs about 54 ms on a full-size original. If a later benchmark version adds
    unedited diffusers outputs, it should be measured again there.

---

### 2026-12-09: Unsigned AI labels in metadata on `val` (issue #13)

- **Hypothesis:** generation parameters and AI labels that tools write into metadata without a
  signature mark fakes almost as precisely as a C2PA declaration, because real photos almost never
  carry them. Recall is limited to the original files that keep them. Nothing in this design
  helps on the clean and robust tracks.
- **Technique / issue:** [#13](https://github.com/ArthurWarlop/mpaid/issues/13), checklist rank 7;
  PR: the unsigned-metadata pass.
- **Config:**
  - Pass `unsigned_metadata` v1 (Pillow plus defusedxml, CPU). It reads only real metadata
    fields, never raw bytes:
    - the IPTC DigitalSourceType in XMP, as a URI or the bare term, plus the IPTC 2025.1 AI
      fields;
    - the GB 45438-2025 AIGC JSON label;
    - A1111, ComfyUI, InvokeAI, Fooocus and NovelAI parameters, in PNG text or in EXIF
      UserComment and ImageDescription;
    - the EXIF Make "Black Forest Labs" or "Ideogram AI", and the FLUX Software tag.
  - Scores were fixed in the design, below the c2pa pass: fully 0.95, partly 0.80, AIGC
    "suspected" 0.65. No label is an abstention, scored 0.5 in the reports.
  - Designed on `calib`: 1,324 fakes carry a label and no real image does. That scan led to two
    choices:
    - Read only metadata fields: the bytes "AIGC" also occur by chance inside compressed image
      data, including on 3 real images.
    - Accept ComfyUI graphs whose dict entries are at least half nodes, since Civitai adds
      `extra` entries to them.
  - NovelAI's Ed25519 signature is not checked: no NovelAI image in `calib` to test it on.
  - Benchmark 1.0.0, `val`, all three tracks; no fusion. Median 0.015-0.03 ms per image.
- **Results** (`val`, 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main
  pool's real images, per track):

  | Metric | Track | Slice | n | Value [95% CI] |
  |---|---|---|---:|---|
  | **Macro TPR at 1% FPR**, % | robust | main pool | 21,355 | 0.0 [0.0, 0.0] (abstains on all 31,726) |
  | **Macro TPR at 1% FPR**, % | clean | main pool | 21,355 | 0.0 [0.0, 0.0] (abstains on all 31,726) |
  | **Macro TPR at 1% FPR**, % | metadata | main pool | 22,114 | 11.9 [11.4, 12.4] |
  | Macro TPR, seen families, % | metadata | main pool | 16,708 | 11.2 [10.6, 11.8] |
  | Macro TPR, unseen families, % | metadata | main pool | 16,535 | 12.8 [12.1, 13.6] |
  | TPR, % | metadata | illustrious | 250 | 83.2 [78.3, 87.6] |
  | TPR, % | metadata | ernie-image | 467 | 76.0 [72.4, 79.7] |
  | TPR, % | metadata | midjourney | 657 | 39.3 [35.7, 43.2] |
  | TPR, % | metadata | z-image | 250 | 35.6 [29.7, 41.3] |
  | TPR, % | metadata | seedream | 269 | 32.7 [27.0, 38.9] |
  | TPR, % | metadata | gpt-image | 1,253 | 17.5 [15.4, 19.7] |
  | FPR, % | metadata | real sources, hard negatives, references | 11,129 + 5,021 + 3,000 | 0.0 [0.0, 0.0] each |
  | ROC-AUC | metadata | main pool | 22,255 | 0.557 [0.554, 0.561] |

  It scores 1,277 original files, all fakes: 1,275 as fully generated, 2 as partly. The signals
  were:
  - A1111 parameters in EXIF UserComment (641) or in PNG text (142);
  - the IPTC `trainedAlgorithmicMedia` in XMP (272);
  - ComfyUI graphs (148 in PNG text, 69 in UserComment);
  - the EXIF Make "Ideogram AI" (39);
  - the AIGC label (2).

- **Gate:** not applicable: a new pass, with no version on `main` to compare it with. It enters as
  a baseline (checked by the Mac's detection job).
- **Lesson:**
  - As with C2PA, precision held: no real image scored on any source, hard negative or reference
    set.
  - Recall on the original files is about twice the c2pa pass's (11.9% against 5.7% macro), and
    it covers other families: local and community generators (Illustrious, Z-Image), Midjourney
    and ERNIE. C2PA covers OpenAI, Adobe and BFL.
  - The AIGC label is rare in this benchmark (2 files), despite being "probably the widest"
    label in circulation. The benchmark's Chinese generators come mostly through datasets that
    re-save the files.
  - Both provenance passes are worth something only in the fusion's with-metadata profile.

---

### 2026-12-09: C2PA manifest validation on `val` (issue #12)

- **Hypothesis:** a C2PA manifest whose signer declares generative AI marks a fake with
  near-perfect precision. Recall equals the share of files that still carry such a manifest: zero
  on the clean and robust tracks, which strip metadata, and small on the original files.
- **Technique / issue:** [#12](https://github.com/ArthurWarlop/mpaid/issues/12), checklist rank 6;
  PR: the C2PA pass.
- **Config:**
  - Pass `c2pa` v1. c2pa-python 0.39.1 (MIT OR Apache-2.0) runs offline: remote manifest fetch
    and OCSP are off, and trust is checked against the official C2PA Trust List (vendored, commit
    dd91e68, CC-BY-4.0).
  - What counts as an AI declaration is the GenAI `digitalSourceType` set of the C2PA signal
    rubrics. The image is *fully* generated when the creation it descends from (through `parentOf`
    ingredients) is `trainedAlgorithmicMedia`, otherwise *partly*.
  - Scores were fixed in the design, not on `val`: fully 0.99 / 0.98 / 0.95 and partly 0.90 /
    0.88 / 0.85 (trusted / valid / invalid). No manifest, or a manifest without an AI declaration
    such as a camera's, is an abstention, scored 0.5 in the reports.
  - Interpretation checked on `calib` first: 533 manifests, all on fakes (Firefly, Black Forest
    Labs, ChatGPT).
  - CPU, no variant; benchmark 1.0.0, `val`, all three tracks; no fusion. Median 0.04-0.09 ms
    per image.
- **Results** (`val`, 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main
  pool's real images, per track):

  | Metric | Track | Slice | n | Value [95% CI] |
  |---|---|---|---:|---|
  | **Macro TPR at 1% FPR**, % | robust | main pool | 21,355 | 0.0 [0.0, 0.0] (abstains on all 31,726) |
  | **Macro TPR at 1% FPR**, % | clean | main pool | 21,355 | 0.0 [0.0, 0.0] (abstains on all 31,726) |
  | **Macro TPR at 1% FPR**, % | metadata | main pool | 22,114 | 5.7 [5.4, 6.1] |
  | Macro TPR, seen families, % | metadata | main pool | 16,708 | 3.8 [3.4, 4.1] |
  | Macro TPR, unseen families, % | metadata | main pool | 16,535 | 8.6 [8.0, 9.3] |
  | TPR, % | metadata | gpt-image | 1,253 | 53.7 [51.0, 56.3] |
  | TPR, % | metadata | firefly | 383 | 47.8 [42.8, 52.6] |
  | TPR, % | metadata | sora | 255 | 15.7 [11.5, 19.9] |
  | TPR, % | metadata | seedream | 269 | 13.4 [9.4, 17.5] |
  | TPR, % | metadata | flux | 817 | 6.7 [5.0, 8.6] |
  | FPR, % | metadata | real, seen and unseen sources | 11,129 | 0.0 [0.0, 0.0] |
  | ROC-AUC | metadata | main pool | 22,255 | 0.547 [0.544, 0.549] |

  On the original files it scores 1,040 images, all of them fakes. Of these, 178 are in the
  trusted tier (OpenAI OpCo and Google, whose certificates are on the C2PA Trust List). 655 are
  valid or invalid with signers the list does not hold (OpenAI's older certificate, Adobe,
  Microsoft, Black Forest Labs, Volcano Engine), and 132 are partly generated: ChatGPT files
  whose active manifest links the AI image as a component. It abstains on five files whose
  manifest is only on the web (fetching it is off) and on five manifests with no AI declaration.

- **Gate:** not applicable: a new pass, with no version on `main` to compare it with. It enters as
  a baseline (the Mac's detection check verified its reports).
- **Lesson:**
  - The precision is what the design promised: no real image scored, on any source.
  - Recall on the original files is 5.7% macro, but it is high where the vendors sign: about half
    of GPT Image and Firefly images. Nothing pixel-based gives that signal, so its value is in the
    fusion's with-metadata profile, not as a detector on its own.
  - Most signers are valid but not on the official C2PA Trust List, which covers only the
    conformance program's products. So the trust tier separates little here, and validity
    separates more.
  - On the primary track it can add nothing: platforms strip the manifest.

---

### 2026-12-09: DDA at the input's own size (issue #57)

- **Hypothesis:** DDA v1 pads every 256 x 256 image of the clean and robust tracks to 336 x 336
  with a 40-pixel black frame it never saw in training. Cropping such an image to 252 x 252 and
  running the model on that 18 x 18 patch grid should raise macro TPR at 1% FPR on both tracks.
  The metadata track should barely move, since about 90% of its images are at least 336 px. One
  variant, decided before seeing its numbers.
- **Technique / issue:** [#57](https://github.com/ArthurWarlop/mpaid/issues/57), a variant of
  #14; PR [#58](https://github.com/ArthurWarlop/mpaid/pull/58), closed without merging. The code
  stays on branch `pass/dda-native`.
- **Config:**
  - Pass `dda` v2 against v1 (`main`). Same weights.
  - An image whose short side is below 336 px is centre-cropped to the largest square of whole
    14 px patches, with no padding and no resampling. DINOv2's 37 x 37 positional embedding is
    resized to that grid with DINOv2's own bicubic call (offset 0.1, no antialias). Images of at
    least 336 px are scored as in v1.
  - Port check: v2 matches the upstream DINOv2 + LoRA model within 2.9e-5 in logit on 10 `val`
    images, including a 90 x 90 robust image and a 340 x 270 original.
  - fp32 on MPS (variant `mps-fp32`), no abstentions, no fusion; benchmark 1.0.0, `val`, all
    three tracks.
  - Gate: `scripts/gate.py`, v1 against v2, robust track, with clean as the secondary track.
    Output in `results/experiments/2026-12-09-dda-native-size-gate.json`.
- **Results** (`val`, 95% intervals from 1,000 group resamples, paired for the changes; each
  version at its own 1% FPR threshold on the main pool's real images):

  | Metric | Track | Slice | n | Before (v1) [95% CI] | After (v2) [95% CI] | Change [paired 95% CI] |
  |---|---|---|---:|---|---|---|
  | **Macro TPR at 1% FPR**, % | robust | main pool | 21,355 | 4.9 [4.0, 5.7] | 4.7 [4.0, 5.8] | -0.2 [-0.9, +0.9] |
  | Macro TPR, seen families, % | robust | main pool | 15,951 | 6.7 [5.5, 7.7] | 6.7 [5.7, 8.2] | |
  | Macro TPR, unseen families, % | robust | main pool | 15,959 | 2.4 [1.6, 3.3] | 1.9 [1.4, 2.5] | |
  | TPR at 1% FPR, % | robust | stable-diffusion | 982 | 22.0 | 18.5 | -3.5 [-5.6, -0.5] |
  | ROC-AUC | robust | main pool | 21,496 | 0.606 [0.598, 0.614] | 0.596 [0.588, 0.604] | |
  | ECE | robust | main pool | 21,496 | 0.140 [0.134, 0.147] | 0.298 [0.293, 0.305] | +0.158 [+0.151, +0.165] |
  | **Macro TPR at 1% FPR**, % | clean | main pool | 21,355 | 8.9 [7.8, 10.5] | 10.7 [9.3, 12.2] | +1.8 [+0.5, +3.0] |
  | Macro TPR, seen families, % | clean | main pool | 15,951 | 11.8 [10.6, 14.0] | 14.8 [13.0, 16.8] | |
  | Macro TPR, unseen families, % | clean | main pool | 15,959 | 4.7 [3.5, 5.9] | 4.9 [3.9, 6.2] | |
  | ROC-AUC | clean | main pool | 21,496 | 0.664 [0.656, 0.673] | 0.673 [0.664, 0.681] | |
  | ECE | clean | main pool | 21,496 | 0.208 [0.203, 0.214] | 0.269 [0.264, 0.274] | |
  | **Macro TPR at 1% FPR**, % | metadata | main pool | 22,114 | 62.5 [59.6, 64.5] | 62.6 [59.8, 64.6] | |

  Median runtime per image: 55 ms on the robust track and 78 ms on the clean track, against
  134 ms for v1. On the robust track the median score falls from 0.40 to 0.14, and the two
  versions' scores have a rank correlation of 0.81 (0.94 on the clean track).

- **Gate:** **rejected** on three rules:
  - Rule 1: no improvement in the primary metric (paired interval [-0.9, +0.9]).
  - Rule 2: stable-diffusion loses 3.5 points with its interval below 0.
  - Rule 4: ECE rises by 0.158.

  Rule 3 (real-slice FPR) and rule 5 (runtime, x0.41) pass. `main` keeps v1.
- **Lesson:**
  - The black frame is not what holds DDA back on the robust track. Removing it helps on the clean
    track, which is not gated (+1.8 points, interval above 0, mostly on seen families). It does
    nothing for the primary metric, and on the robust track it loses on the slices where v1 was
    strongest: Stable Diffusion, Synthbuster -2.2 [-3.9, +0.1], and the blur and noise
    degradations.
  - At 252 px the scores move toward "real" for real and fake images alike. Since most fakes are
    missed, they get confident wrong scores, and calibration more than doubles in error. The 18 x
    18 grid is further from the grids it was trained at (37 x 37 pretraining, 24 x 24
    fine-tuning) than the padded 24 x 24 input.
  - On the robust track DDA's limit is the degradations, not the frame. Getting its 256 px inputs
    closer to its training resolution would mean resampling them, as in the multi-scale crops of
    `docs/PLAN.md` §8 (Phase 6), not this fix.

---

### 2026-12-09: DDA (DINOv2 ViT-L/14 + LoRA) baseline on `val` (issue #14)

- **Hypothesis:** DDA, trained only on COCO photos and their VAE reconstructions, carries over to
  MPAID's 2025-26 generators better than Community Forensics, above all on unseen families,
  because it learns what generation adds to a photo rather than one generator's artifacts.
- **Technique / issue:** [#14](https://github.com/ArthurWarlop/mpaid/issues/14); PR: the DDA
  baseline pass.
- **Config:** pass `dda` v1 (weights `Junwei-Xi/Dual-Data-Alignment` revision 4390d90,
  `DDA_ckpt.pth`, Apache-2.0; the release the authors point to, the ModelScope one being legacy),
  LoRA merged into the linear weights, run on timm's DINOv2 ViT-L/14 with no code fetched; fp32 on
  MPS (variant `mps-fp32`), run as published (upstream test transform: center crop 336 x 336, no
  resize, zero padding for smaller images), no fusion; benchmark 1.0.0, `val`, all three tracks;
  no abstentions; no dataset excluded (none of the benchmark's datasets is in its training data;
  EvalGEN, built by the DDA authors, is flagged in `registry/models.yaml`). The port matches the
  upstream DINOv2 + LoRA model within 2.5e-5 in logit on four images. Median 134 ms per image.
- **Results** (`val`, 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main
  pool's real images, per track):

  | Metric | Track | Slice | n | Value [95% CI] |
  |---|---|---|---:|---|
  | **Macro TPR at 1% FPR**, % | robust | main pool | 21,355 | 4.9 [4.0, 5.7] |
  | Macro TPR, seen families, % | robust | main pool | 15,951 | 6.7 [5.5, 7.7] |
  | Macro TPR, unseen families, % | robust | main pool | 15,959 | 2.4 [1.6, 3.3] |
  | Macro TPR at 0.1% FPR, % | robust | main pool | 21,355 | 1.3 [0.6, 1.8] |
  | ROC-AUC | robust | main pool | 21,496 | 0.606 [0.598, 0.614] |
  | ECE | robust | main pool | 21,496 | 0.140 [0.134, 0.147] |
  | **Macro TPR at 1% FPR**, % | clean | main pool | 21,355 | 8.9 [7.8, 10.5] |
  | Macro TPR, seen families, % | clean | main pool | 15,951 | 11.8 [10.6, 14.0] |
  | Macro TPR, unseen families, % | clean | main pool | 15,959 | 4.7 [3.5, 5.9] |
  | Macro TPR at 0.1% FPR, % | clean | main pool | 21,355 | 2.6 [1.6, 3.5] |
  | ROC-AUC | clean | main pool | 21,496 | 0.664 [0.656, 0.673] |
  | ECE | clean | main pool | 21,496 | 0.208 [0.203, 0.214] |
  | **Macro TPR at 1% FPR**, % | metadata | main pool | 22,114 | 62.5 [59.6, 64.5] |
  | Macro TPR, seen families, % | metadata | main pool | 16,708 | 70.2 [67.6, 72.4] |
  | Macro TPR, unseen families, % | metadata | main pool | 16,535 | 50.8 [47.4, 53.0] |
  | Macro TPR at 0.1% FPR, % | metadata | main pool | 22,114 | 41.6 [38.1, 45.3] |
  | ROC-AUC | metadata | main pool | 22,255 | 0.928 [0.924, 0.932] |
  | ECE | metadata | main pool | 22,255 | 0.042 [0.038, 0.046] |

  Sanity check on 60 fake and 60 real GenImage SD 1.4 images: ROC-AUC 0.999 on the original files,
  0.923 on the clean track, 0.731 on the robust track (Community Forensics: 1.000, 0.998, 0.738).

- **Gate:** not applicable: a published baseline run as released, with nothing on `main` to
  compare it to. It is a number to beat.
- **Lesson:** on the primary track it is no better than Community Forensics (4.9% against 5.0%
  macro TPR at 1% FPR, intervals overlapping), though its ROC-AUC is higher (0.606 against 0.563);
  on the clean track it is clearly worse (8.9% against 22.4%). Its unseen-family TPR is low on
  every track that strips metadata (2.4% robust, 4.7% clean), so the hypothesis does not hold
  here. One likely reason is the input size: every clean and robust image is 256 x 256, and DDA's
  test transform, which never resizes, pads it to 336 x 336 with a 40-pixel black frame that it
  never saw in training. The sanity check fits that: on the same GenImage images it loses more
  between the original files and the clean track than Community Forensics does (0.999 to 0.923
  against 1.000 to 0.998). On the original files, which are mostly larger than 336 px, it reaches
  62.5% (below Community Forensics' 73.3%, and with the same format shortcuts). It is much better
  calibrated than Community Forensics (ECE 0.04-0.21 against 0.22-0.48). Running it at the
  input's own size (252 x 252, an 18 x 18 patch grid) instead of padding is a separate
  experiment, gated on `val`.

---

### 2026-12-08: Community Forensics ViT-S/384 baseline on `val` (issue #9)

- **Hypothesis:** a detector trained on about 4,800 generators carries over to MPAID's 2025-26
  generators: well above chance on the clean track, lower but useful on the robust track.
- **Technique / issue:** [#9](https://github.com/ArthurWarlop/mpaid/issues/9); PR: the Community
  Forensics baseline pass.
- **Config:** pass `community_forensics` v1 (weights `OwensLab/commfor-model-384` revision
  6076002, MIT), fp32 on MPS (variant `mps-fp32`), run as published (upstream test transform), no
  fusion; benchmark 1.0.0, `val`, all three tracks; no abstentions; no dataset excluded (none of
  the benchmark's datasets is in its training data; see `registry/models.yaml`). The port
  reproduces the upstream notebook's five scores to four decimals on CPU and MPS. Median 16 ms per
  image (19 ms on original files).
- **Results** (`val`, 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main
  pool's real images, per track):

  | Metric | Track | Slice | n | Value [95% CI] |
  |---|---|---|---:|---|
  | **Macro TPR at 1% FPR**, % | robust | main pool | 21,355 | 5.0 [4.1, 5.8] |
  | Macro TPR, seen families, % | robust | main pool | 15,951 | 7.5 [6.1, 8.6] |
  | Macro TPR, unseen families, % | robust | main pool | 15,959 | 1.6 [1.1, 2.2] |
  | Macro TPR at 0.1% FPR, % | robust | main pool | 21,355 | 2.2 [1.4, 2.7] |
  | ROC-AUC | robust | main pool | 21,496 | 0.563 [0.555, 0.571] |
  | ECE | robust | main pool | 21,496 | 0.482 [0.476, 0.488] |
  | **Macro TPR at 1% FPR**, % | clean | main pool | 21,355 | 22.4 [20.7, 24.5] |
  | Macro TPR, seen families, % | clean | main pool | 15,951 | 32.7 [30.3, 35.4] |
  | Macro TPR, unseen families, % | clean | main pool | 15,959 | 8.0 [6.7, 9.6] |
  | Macro TPR at 0.1% FPR, % | clean | main pool | 21,355 | 10.8 [8.7, 12.3] |
  | ROC-AUC | clean | main pool | 21,496 | 0.734 [0.727, 0.742] |
  | ECE | clean | main pool | 21,496 | 0.382 [0.377, 0.387] |
  | **Macro TPR at 1% FPR**, % | metadata | main pool | 22,114 | 73.3 [71.7, 74.7] |
  | Macro TPR, seen families, % | metadata | main pool | 16,708 | 86.0 [84.7, 87.1] |
  | Macro TPR, unseen families, % | metadata | main pool | 16,535 | 54.1 [51.7, 56.8] |
  | Macro TPR at 0.1% FPR, % | metadata | main pool | 22,114 | 54.8 [50.7, 58.3] |
  | ROC-AUC | metadata | main pool | 22,255 | 0.957 [0.954, 0.960] |
  | ECE | metadata | main pool | 22,255 | 0.220 [0.216, 0.225] |

  Sanity check on 60 fake and 60 real GenImage SD 1.4 images: ROC-AUC 1.000 on the original files,
  0.998 on the clean track, 0.738 on the robust track.

- **Gate:** not applicable: a published baseline run as released, with nothing on `main` to
  compare it to. It is a number to beat.
- **Lesson:** it is close to chance on the primary track (5.0% macro TPR at 1% FPR, ROC-AUC
  0.563): the robust track's resizing, blur, noise and repeated JPEG erase what it relies on,
  even on GenImage SD 1.4 (20.8% TPR), which it separates perfectly in the original files. On the
  clean track it reaches 22.4%, with a wide seen/unseen gap (32.7% against 8.0%): the newest
  commercial families stay under 5% (GPT Image 2.0%, Nano Banana 0.9%, Sora 2.4%, Ideogram 4.4%).
  The with-metadata track's 73.3% is not comparable to the others: original files keep their
  format and size shortcuts, and retouched photos reach 18.2% FPR there. Its probabilities are far
  from calibrated (ECE 0.22-0.48), so fusion must recalibrate it.

---

### 2026-12-08: leakage test rerun on benchmark 0.6.0 (one image per group and stratum)

- **Hypothesis:** taking one image per prompt and generator changes which images are in the
  splits but not the track pipeline, so the tracks still pass.
- **Technique / issue:** harness check, no technique issue; PR: one image per group and stratum.
- **Config:** as on 2026-12-07 (`scripts/leakage.py run`, default salt), benchmark 0.6.0, tracks
  rebuilt for the new splits.
- **Results** (ROC-AUC, out-of-fold, 95% CI over groups; limit 0.55):

  | Check | Split | Track | n | AUC [95% CI] |
  |---|---|---|---:|---|
  | file level | train / calib / val | clean | 7,540 / 21,849 / 31,726 | 0.500 on each |
  | file level | train | robust | 7,540 | 0.492 [0.479, 0.505] |
  | file level | calib | robust | 21,849 | 0.508 [0.500, 0.515] |
  | file level | val | robust | 31,726 | 0.502 [0.496, 0.508] |
  | compression history | train+calib pairs | clean | 1,416 | 0.513 [0.496, 0.528] |
  | compression history | train+calib pairs | robust | 1,416 | 0.492 [0.476, 0.507] |
  | control: aligned, lossless | train+calib pairs | - | 1,416 | 0.951 [0.944, 0.958] |

- **Gate:** passes (no merge gate: a harness check).
- **Lesson:** as expected; the numbers match 0.5.0 within their intervals.

---

### 2026-12-07: leakage test of the clean and robust tracks

- **Hypothesis:** after the clean pipeline (sRGB, square crop downscaled to 256 x 256 by at least
  8/9, no metadata, one JPEG at quality 90), neither file-level features nor a real photo's
  earlier JPEG compression can tell the classes apart.
- **Technique / issue:** harness check, no technique issue (`docs/PLAN.md` §4.4); PR: leakage test.
- **Config:** `mpaid.data.leakage` (L2 logistic regression on standardized features, 5 folds by
  group, 1,000-group bootstrap); `scripts/leakage.py run --pairs 1500`. Compression history: 1,418
  pairs of a never-compressed PNG fake from `train`/`calib`, downscaled to a seen real photo's short
  side (median 375 px), with and without a JPEG at a seen real photo's quality (median 96, 10th
  percentile 75); a second sample (`b`) changes the salt that picks sources, sizes and qualities.
- **Results** (ROC-AUC of "which copy had a JPEG past", n = 1,418 pairs; 0.5 is chance, limit
  0.55):

  | Benchmark | Clean pipeline | Sample | AUC [95% CI] |
  |---|---|---|---|
  | 0.4.0 | as built (final JPEG q90) | a | 0.559 [0.544, 0.576] |
  | 0.4.0 | as built | b | 0.576 [0.559, 0.593] |
  | 0.4.0 | final JPEG q75 | a | 0.541 |
  | 0.4.0 | final JPEG q80 | a / b | 0.526 / 0.547 [0.532, 0.564] |
  | 0.4.0 | final JPEG q85 | a | 0.562 |
  | 0.4.0 | final q80, 224 px | a / b | 0.509 / 0.544 [0.529, 0.561] |
  | 0.4.0 | Gaussian blur 0.6 before the final JPEG | a | 0.581 |
  | 0.4.0 | every image JPEG q75 first | a / b | 0.511 [0.495, 0.528] / 0.517 [0.500, 0.533] |
  | 0.5.0 | adopted: JPEG q75 first | a | clean 0.511 [0.495, 0.528]; robust 0.512 [0.497, 0.527] |

  On 0.4.0 sample `a`, the leak sat in earlier JPEGs at quality 85 or below (0.635, 468 pairs)
  against 0.523 at quality 93 or above (876 pairs), and in small images (0.572 under 384 px). The
  robust track was at chance throughout (0.487 on 0.4.0, 0.512 on 0.5.0). Controls on 0.5.0: an
  aligned crop saved losslessly 0.944 [0.936, 0.951] (power check), saved as the clean JPEG 0.759
  [0.745, 0.774]. File level on 0.5.0, `val`: original files 0.888 [0.883, 0.892] (n 39,574),
  clean 0.500 and robust 0.499 [0.493, 0.505] (n 37,820); `train` and `calib` likewise.
- **Gate:** the leakage limit (out-of-fold AUC <= 0.55). Failed on 0.4.0; passes on 0.5.0, after
  every image gets one JPEG at quality 75 before the crop (chosen by me on 2026-12-07).
- **Lesson:** downscaling misaligns an earlier JPEG's grid but leaves its blocking visible to
  simple features when the earlier quality is low. Tuning the final JPEG moved the leak around
  without removing it, and a slight blur made it worse. Giving both classes the same JPEG past
  was the change that held on both samples. A pass means a simple classifier finds nothing; a
  stronger one might.

---

_The detection experiments arrive with the Phase 3 baselines._
