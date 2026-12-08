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
