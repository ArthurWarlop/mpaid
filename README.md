# MPAID: Multi-Pass AI Image Detector

*Open, local-first, multi-pass AI-image detection, with honest benchmarks.*

[![CI](https://github.com/ArthurWarlop/mpaid/actions/workflows/ci.yml/badge.svg)](https://github.com/ArthurWarlop/mpaid/actions/workflows/ci.yml)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)

> **Status: pre-alpha (Phase 3, evaluation harness and baselines).** MPAID has no detector of its
> own yet: the leaderboard below scores published detectors, run as released, on MPAID's benchmark.
> They are the numbers MPAID's own passes and fusion will have to beat.

Given an image, MPAID will answer **AI**, **real** or **inconclusive**, with a calibrated
probability and a human-readable evidence report: which passes fired, what they found and how
confident they are.

## How it will work

- **Passes.** Every technique is a pass that returns a score or abstains, with its evidence:
  provenance (C2PA manifests, EXIF/XMP/IPTC tags), open watermarks (Stable Diffusion
  invisible-watermark, TrustMark, ...), classic forensics, and ready-made open-weight pixel detectors
  from several model families.
- **Fusion.** A calibrated stacker fitted on a calibration split. Abstentions are first-class,
  pixel evidence needs a quorum of independent detectors, and the three-way output is tuned to keep
  false positives on real photos at or below 1%.
- **Local-first.** Runs offline on a laptop (CPU or Apple-Silicon GPU). Online checks are optional
  plugins, off by default. No telemetry, ever.
- **Honest benchmarks.** Splits by generator and source so the numbers measure unseen generators, a
  sealed test set scored only at releases, format-normalized tracks so file formats cannot leak the
  label, a 95% bootstrap confidence interval on every number, and a merge gate in CI.
- **Detection only.** This project never contains watermark-removal, watermark-forging or
  detector-evasion code.

## Leaderboard

<!-- LEADERBOARD:START -->
**Robust track (primary)**: benchmark 1.4.0, `val`, 20,506 images in 17,543 groups, 24 families.

| Detector | Macro TPR at 1% FPR, % | Seen, % | Unseen, % | TPR at 0.1% FPR, % | ROC-AUC | Balanced acc. | ECE | License |
|---|---|---|---|---|---|---|---|---|
| [stacker](results/eval/stacker/val-robust.md) (excl. genimage-sd14-test) | **48.5 [46.7, 50.4]** | 54.9 [52.8, 57.0] | 39.6 [37.4, 42.0] | 28.1 [20.6, 35.9] | 0.835 [0.829, 0.841] | 0.713 [0.704, 0.722] | 0.041 [0.036, 0.046] | Apache-2.0 (MPAID code; parameters fitted on calib) |
| [cure](results/eval/cure/val-robust.md) (excl. genimage-sd14-test) | **48.5 [46.7, 50.4]** | 54.8 [52.7, 56.9] | 39.7 [37.5, 42.1] | 28.1 [20.6, 35.8] | 0.835 [0.829, 0.841] | 0.714 [0.704, 0.722] | 0.293 [0.287, 0.298] | Apache-2.0 |
| [simlbr](results/eval/simlbr/val-robust.md) (excl. genimage-sd14-test) | **32.1 [30.6, 33.9]** | 33.9 [31.6, 36.0] | 29.7 [28.0, 31.6] | 24.7 [21.7, 27.1] | 0.779 [0.773, 0.786] | 0.649 [0.642, 0.656] | 0.185 [0.180, 0.192] | MIT heads; DINOv3 License backbone (custom) |
| [smaug](results/eval/smaug/val-robust.md) | **29.8 [27.1, 33.5]** | 31.4 [28.7, 35.7] | 27.6 [24.8, 31.2] | 10.7 [8.5, 13.3] | 0.860 [0.855, 0.865] | 0.621 [0.610, 0.637] | 0.280 [0.274, 0.286] | Apache-2.0 |
| [bfree](results/eval/bfree/val-robust.md) | **6.8 [6.0, 7.6]** | 9.6 [8.4, 10.9] | 2.8 [2.1, 3.4] | 2.3 [1.5, 3.0] | 0.561 [0.552, 0.569] | 0.519 [0.516, 0.522] | 0.333 [0.326, 0.339] | GRIP-UNINA custom license (non-profit use only) (non-commercial, custom) |
| [probe_resnet50](results/eval/probe_resnet50/val-robust.md) (excl. genimage-sd14-test) | **5.5 [4.7, 6.6]** | 7.5 [6.4, 9.1] | 2.7 [2.0, 3.6] | 1.2 [0.8, 1.9] | 0.561 [0.553, 0.569] | 0.514 [0.512, 0.518] | 0.422 [0.416, 0.428] | unlicensed (code and weights) (no-redistribution) |
| [community_forensics](results/eval/community_forensics/val-robust.md) | **5.0 [4.1, 5.8]** | 7.5 [6.1, 8.6] | 1.6 [1.1, 2.2] | 2.2 [1.4, 2.7] | 0.563 [0.555, 0.571] | 0.513 [0.510, 0.515] | 0.482 [0.476, 0.488] | MIT |
| [dda](results/eval/dda/val-robust.md) | **4.9 [4.0, 5.7]** | 6.7 [5.5, 7.7] | 2.4 [1.6, 3.3] | 1.3 [0.6, 1.8] | 0.606 [0.598, 0.614] | 0.520 [0.516, 0.524] | 0.140 [0.134, 0.147] | Apache-2.0 |
| [nonescape_mini](results/eval/nonescape_mini/val-robust.md) | **2.5 [2.2, 3.0]** | 2.8 [2.2, 3.5] | 2.2 [1.7, 2.7] | 0.8 [0.5, 1.1] | 0.591 [0.583, 0.598] | 0.506 [0.505, 0.508] | 0.287 [0.281, 0.294] | Apache-2.0 |
| [fsd](results/eval/fsd/val-robust.md) | **1.0 [0.8, 1.4]** | 1.1 [0.8, 1.5] | 1.0 [0.6, 1.6] | 0.0 [0.0, 0.1] | 0.500 [0.492, 0.507] | 0.500 [0.499, 0.501] | 0.300 [0.293, 0.307] | CC BY-NC-SA 4.0 (non-commercial, copyleft) |
| [patchcraft](results/eval/patchcraft/val-robust.md) | **1.0 [0.7, 1.3]** | 1.1 [0.8, 1.6] | 0.8 [0.6, 1.1] | 0.1 [0.0, 0.3] | 0.495 [0.487, 0.503] | 0.499 [0.498, 0.500] | 0.295 [0.288, 0.302] | unknown (no license stated by the authors) (no-redistribution) |
| [rigid](results/eval/rigid/val-robust.md) | **0.5 [0.3, 0.8]** | 0.6 [0.3, 1.0] | 0.4 [0.2, 0.7] | 0.1 [0.0, 0.1] | 0.476 [0.468, 0.484] | 0.498 [0.497, 0.499] | 0.494 [0.487, 0.501] | Apache-2.0 backbone |
| [clide](results/eval/clide/val-robust.md) | **0.2 [0.1, 0.4]** | 0.0 [0.0, 0.1] | 0.5 [0.2, 0.8] | 0.0 [0.0, 0.0] | 0.478 [0.468, 0.486] | 0.496 [0.496, 0.497] | 0.295 [0.288, 0.302] | CC BY-NC 4.0, patent rights reserved; OpenAI CLIP backbone (custom, non-commercial) |
| [c2pa](results/eval/c2pa/val-robust.md) | **0.0 [0.0, 0.0]** | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.500 [0.500, 0.500] | 0.500 [0.500, 0.500] | 0.009 [0.002, 0.016] | MIT OR Apache-2.0 |
| [dwt_dct_watermark](results/eval/dwt_dct_watermark/val-robust.md) | **0.0 [0.0, 0.0]** | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.500 [0.500, 0.500] | 0.500 [0.500, 0.500] | 0.009 [0.002, 0.016] | MIT |
| [unsigned_metadata](results/eval/unsigned_metadata/val-robust.md) | **0.0 [0.0, 0.0]** | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.500 [0.500, 0.500] | 0.500 [0.500, 0.500] | 0.009 [0.002, 0.016] | Apache-2.0 |

**Clean-normalized track**: benchmark 1.4.0, `val`, 20,506 images in 17,543 groups, 24 families.

| Detector | Macro TPR at 1% FPR, % | Seen, % | Unseen, % | TPR at 0.1% FPR, % | ROC-AUC | Balanced acc. | ECE | License |
|---|---|---|---|---|---|---|---|---|
| [cure](results/eval/cure/val-clean.md) (excl. genimage-sd14-test) | **60.6 [58.3, 62.3]** | 68.6 [66.4, 70.2] | 49.5 [46.4, 52.2] | 35.0 [21.6, 40.7] | 0.863 [0.857, 0.869] | 0.761 [0.748, 0.770] | 0.249 [0.244, 0.255] | Apache-2.0 |
| [stacker](results/eval/stacker/val-clean.md) (excl. genimage-sd14-test) | **60.6 [58.3, 62.3]** | 68.6 [66.4, 70.2] | 49.5 [46.4, 52.2] | 35.0 [21.6, 40.7] | 0.862 [0.857, 0.868] | 0.761 [0.748, 0.770] | 0.050 [0.045, 0.054] | Apache-2.0 (MPAID code; parameters fitted on calib) |
| [simlbr](results/eval/simlbr/val-clean.md) (excl. genimage-sd14-test) | **59.3 [57.7, 60.8]** | 62.1 [60.1, 64.0] | 55.4 [53.5, 57.3] | 46.0 [38.6, 51.8] | 0.863 [0.857, 0.868] | 0.768 [0.760, 0.774] | 0.089 [0.085, 0.095] | MIT heads; DINOv3 License backbone (custom) |
| [smaug](results/eval/smaug/val-clean.md) | **51.1 [49.7, 53.3]** | 55.5 [53.5, 58.1] | 45.1 [43.3, 47.6] | 41.8 [39.3, 45.0] | 0.888 [0.884, 0.893] | 0.717 [0.710, 0.727] | 0.194 [0.188, 0.199] | Apache-2.0 |
| [nonescape_mini](results/eval/nonescape_mini/val-clean.md) | **32.3 [29.0, 34.3]** | 37.3 [33.5, 39.6] | 25.4 [22.2, 27.5] | 10.5 [7.9, 16.8] | 0.813 [0.807, 0.820] | 0.616 [0.603, 0.624] | 0.285 [0.278, 0.292] | Apache-2.0 |
| [community_forensics](results/eval/community_forensics/val-clean.md) | **22.4 [20.7, 24.5]** | 32.7 [30.3, 35.4] | 8.0 [6.7, 9.6] | 10.8 [8.7, 12.3] | 0.734 [0.727, 0.742] | 0.578 [0.572, 0.585] | 0.382 [0.377, 0.387] | MIT |
| [bfree](results/eval/bfree/val-clean.md) | **12.4 [11.0, 13.4]** | 17.8 [15.9, 19.4] | 4.7 [3.8, 5.6] | 4.5 [3.3, 6.4] | 0.621 [0.612, 0.629] | 0.544 [0.538, 0.549] | 0.343 [0.338, 0.350] | GRIP-UNINA custom license (non-profit use only) (non-commercial, custom) |
| [dda](results/eval/dda/val-clean.md) | **8.9 [7.8, 10.5]** | 11.8 [10.6, 14.0] | 4.7 [3.5, 5.9] | 2.6 [1.6, 3.5] | 0.664 [0.656, 0.673] | 0.538 [0.533, 0.545] | 0.208 [0.203, 0.214] | Apache-2.0 |
| [probe_resnet50](results/eval/probe_resnet50/val-clean.md) (excl. genimage-sd14-test) | **7.7 [6.6, 9.2]** | 10.3 [8.9, 12.3] | 4.0 [3.0, 5.1] | 2.3 [1.3, 2.9] | 0.677 [0.669, 0.685] | 0.523 [0.519, 0.528] | 0.308 [0.303, 0.315] | unlicensed (code and weights) (no-redistribution) |
| [fsd](results/eval/fsd/val-clean.md) | **1.2 [0.9, 1.8]** | 1.4 [1.0, 2.2] | 0.9 [0.6, 1.4] | 0.1 [0.0, 0.2] | 0.516 [0.508, 0.523] | 0.500 [0.498, 0.502] | 0.392 [0.386, 0.399] | CC BY-NC-SA 4.0 (non-commercial, copyleft) |
| [clide](results/eval/clide/val-clean.md) | **1.0 [0.7, 1.2]** | 0.7 [0.4, 0.9] | 1.4 [0.9, 1.9] | 0.1 [0.0, 0.2] | 0.461 [0.451, 0.470] | 0.500 [0.499, 0.502] | 0.281 [0.274, 0.288] | CC BY-NC 4.0, patent rights reserved; OpenAI CLIP backbone (custom, non-commercial) |
| [patchcraft](results/eval/patchcraft/val-clean.md) | **0.6 [0.4, 0.9]** | 0.8 [0.4, 1.2] | 0.3 [0.2, 0.6] | 0.1 [0.0, 0.2] | 0.529 [0.521, 0.538] | 0.498 [0.497, 0.499] | 0.448 [0.442, 0.454] | unknown (no license stated by the authors) (no-redistribution) |
| [rigid](results/eval/rigid/val-clean.md) | **0.2 [0.1, 0.4]** | 0.2 [0.1, 0.4] | 0.3 [0.1, 0.5] | 0.0 [0.0, 0.0] | 0.519 [0.511, 0.527] | 0.496 [0.496, 0.497] | 0.500 [0.493, 0.506] | Apache-2.0 backbone |
| [c2pa](results/eval/c2pa/val-clean.md) | **0.0 [0.0, 0.0]** | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.500 [0.500, 0.500] | 0.500 [0.500, 0.500] | 0.009 [0.002, 0.016] | MIT OR Apache-2.0 |
| [dwt_dct_watermark](results/eval/dwt_dct_watermark/val-clean.md) | **0.0 [0.0, 0.0]** | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.500 [0.500, 0.500] | 0.500 [0.500, 0.500] | 0.009 [0.002, 0.016] | MIT |
| [unsigned_metadata](results/eval/unsigned_metadata/val-clean.md) | **0.0 [0.0, 0.0]** | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.500 [0.500, 0.500] | 0.500 [0.500, 0.500] | 0.009 [0.002, 0.016] | Apache-2.0 |

**With-metadata track (original files)**: benchmark 1.4.0, `val`, 21,237 images in 18,091 groups, 25 families. The original files keep their formats, sizes and metadata, which tell many fakes from real photos on their own (`docs/datasets/leakage.md`): not comparable with the tracks above.

| Detector | Macro TPR at 1% FPR, % | Seen, % | Unseen, % | TPR at 0.1% FPR, % | ROC-AUC | Balanced acc. | ECE | License |
|---|---|---|---|---|---|---|---|---|
| [stacker](results/eval/stacker/val-metadata.md) (excl. genimage-sd14-test) | **85.4 [84.1, 86.9]** | 90.0 [88.9, 91.1] | 78.5 [76.7, 81.1] | 67.4 [65.9, 72.2] | 0.982 [0.980, 0.983] | 0.904 [0.896, 0.913] | 0.065 [0.062, 0.068] | Apache-2.0 (MPAID code; parameters fitted on calib) |
| [smaug](results/eval/smaug/val-metadata.md) | **82.3 [81.1, 84.2]** | 83.2 [81.8, 84.8] | 81.1 [79.6, 83.6] | 62.9 [58.6, 67.7] | 0.974 [0.972, 0.976] | 0.898 [0.891, 0.907] | 0.081 [0.077, 0.085] | Apache-2.0 |
| [community_forensics](results/eval/community_forensics/val-metadata.md) | **73.3 [71.7, 74.7]** | 86.0 [84.7, 87.1] | 54.1 [51.7, 56.8] | 54.8 [50.7, 58.3] | 0.957 [0.954, 0.960] | 0.827 [0.818, 0.837] | 0.220 [0.216, 0.225] | MIT |
| [simlbr](results/eval/simlbr/val-metadata.md) (excl. genimage-sd14-test) | **69.5 [68.1, 70.8]** | 74.8 [73.2, 76.4] | 61.5 [59.6, 63.5] | 61.5 [59.8, 63.9] | 0.912 [0.908, 0.916] | 0.815 [0.808, 0.822] | 0.064 [0.059, 0.069] | MIT heads; DINOv3 License backbone (custom) |
| [cure](results/eval/cure/val-metadata.md) (excl. genimage-sd14-test) | **63.7 [59.9, 66.1]** | 70.4 [67.0, 72.8] | 53.6 [48.9, 56.6] | 26.0 [15.0, 34.6] | 0.929 [0.925, 0.933] | 0.779 [0.761, 0.791] | 0.134 [0.129, 0.139] | Apache-2.0 |
| [dda](results/eval/dda/val-metadata.md) | **62.5 [59.6, 64.5]** | 70.2 [67.6, 72.4] | 50.8 [47.4, 53.0] | 41.6 [38.1, 45.3] | 0.928 [0.924, 0.932] | 0.792 [0.778, 0.802] | 0.042 [0.038, 0.046] | Apache-2.0 |
| [bfree](results/eval/bfree/val-metadata.md) | **56.7 [55.3, 58.3]** | 73.1 [71.7, 74.6] | 32.0 [30.1, 34.2] | 44.1 [40.6, 46.3] | 0.850 [0.843, 0.856] | 0.742 [0.733, 0.751] | 0.122 [0.117, 0.128] | GRIP-UNINA custom license (non-profit use only) (non-commercial, custom) |
| [fsd](results/eval/fsd/val-metadata.md) | **50.1 [46.8, 53.9]** | 61.5 [58.0, 65.7] | 32.9 [29.7, 35.9] | 12.4 [3.4, 15.2] | 0.918 [0.914, 0.922] | 0.722 [0.704, 0.741] | 0.108 [0.104, 0.112] | CC BY-NC-SA 4.0 (non-commercial, copyleft) |
| [probe_resnet50](results/eval/probe_resnet50/val-metadata.md) (excl. genimage-sd14-test) | **32.1 [29.9, 34.1]** | 40.4 [37.6, 42.9] | 19.6 [17.7, 21.4] | 17.3 [13.0, 19.5] | 0.798 [0.792, 0.804] | 0.647 [0.638, 0.656] | 0.183 [0.179, 0.189] | unlicensed (code and weights) (no-redistribution) |
| [patchcraft](results/eval/patchcraft/val-metadata.md) | **32.0 [29.7, 34.3]** | 39.2 [36.3, 42.0] | 21.3 [19.4, 23.1] | 12.7 [7.5, 19.1] | 0.804 [0.798, 0.809] | 0.677 [0.666, 0.690] | 0.160 [0.155, 0.165] | unknown (no license stated by the authors) (no-redistribution) |
| [nonescape_mini](results/eval/nonescape_mini/val-metadata.md) | **28.5 [25.9, 31.0]** | 31.4 [28.6, 34.2] | 24.1 [21.6, 26.7] | 11.9 [9.8, 14.9] | 0.872 [0.867, 0.877] | 0.616 [0.605, 0.626] | 0.086 [0.082, 0.092] | Apache-2.0 |
| [unsigned_metadata](results/eval/unsigned_metadata/val-metadata.md) | **11.9 [11.4, 12.4]** | 11.2 [10.6, 11.8] | 12.8 [12.1, 13.6] | 11.9 [11.4, 12.4] | 0.557 [0.554, 0.561] | 0.557 [0.554, 0.561] | 0.032 [0.024, 0.038] | Apache-2.0 |
| [c2pa](results/eval/c2pa/val-metadata.md) | **5.7 [5.4, 6.1]** | 3.8 [3.4, 4.1] | 8.6 [8.0, 9.3] | 5.7 [5.4, 6.1] | 0.547 [0.544, 0.549] | 0.547 [0.544, 0.549] | 0.026 [0.018, 0.032] | MIT OR Apache-2.0 |
| [rigid](results/eval/rigid/val-metadata.md) | **1.4 [1.0, 2.0]** | 2.1 [1.5, 3.0] | 0.4 [0.2, 0.6] | 0.1 [0.0, 0.2] | 0.651 [0.644, 0.659] | 0.500 [0.499, 0.502] | 0.489 [0.483, 0.496] | Apache-2.0 backbone |
| [clide](results/eval/clide/val-metadata.md) | **0.9 [0.7, 1.1]** | 0.4 [0.3, 0.7] | 1.5 [1.1, 2.0] | 0.1 [0.0, 0.2] | 0.437 [0.428, 0.447] | 0.500 [0.499, 0.501] | 0.286 [0.279, 0.292] | CC BY-NC 4.0, patent rights reserved; OpenAI CLIP backbone (custom, non-commercial) |
| [dwt_dct_watermark](results/eval/dwt_dct_watermark/val-metadata.md) | **0.0 [0.0, 0.0]** | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.500 [0.500, 0.500] | 0.500 [0.500, 0.500] | 0.000 [0.000, 0.008] | MIT |

Every pass is a published detector run as released, on its own; a fusion combines the passes its report lists, fitted on `calib` and scored from their cached results. Each number is a point estimate with its 95% interval from 1,000 resamples of whole groups (prompt siblings and near-duplicates). The threshold is set per detector and track at 1% FPR on the main pool's real photos; macro TPR averages the generator families with at least 100 images, and seen and unseen are relative to MPAID's `train` split, not to each detector's training data. A detector's datasets in `registry/models.yaml` (`trained_on`) are excluded from its row when they are in the benchmark; possible overlaps are flagged there. Each detector name links to its full report, with every slice.
<!-- LEADERBOARD:END -->

## Quickstart (development)

Requires macOS or Linux, Python 3.11 or newer, and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/ArthurWarlop/mpaid.git
cd mpaid
make install          # dev environment and git hooks
make test             # lint, type checks, unit tests
uv run mpaid info     # version, compute device, memory, data root
```

`make install-ml` adds PyTorch, timm and safetensors, which the learned passes and `mpaid info
--check` need. `uv run python scripts/fetch_weights.py` then downloads the weights of the
registered passes into the data root, each checked against the SHA-256 in `registry/models.yaml`.

Datasets, checkpoints and the score cache live outside the repository, in `~/mpaid-data` by default
(set `MPAID_DATA_ROOT` to move it).

Planned command line (not implemented yet):

```bash
mpaid scan path/or/folder --profile standard --report out.html --json out.json
```

## Documentation

- [`docs/PLAN.md`](docs/PLAN.md): scope, architecture, data protocol, metrics, merge gate, roadmap.
- [`STATUS.md`](STATUS.md): where the project is right now.
- [`EXPERIMENTS.md`](EXPERIMENTS.md): every experiment, including the ones that failed.
- [`CLAUDE.md`](CLAUDE.md): the permanent working rules for this repository.
- [`docs/CHECKLIST.md`](docs/CHECKLIST.md): the technique checklist, generated from the technique
  issues, which are also on the [Project board](https://github.com/users/ArthurWarlop/projects/3).

## Contributing

`main` changes only through pull requests that pass CI. Read the working rules in
[`CLAUDE.md`](CLAUDE.md), use the issue forms to propose a technique or a dataset, and fill in the
pull request template.

## Limitations and responsible use

No AI-image detector is reliable enough to be the only evidence for a decision about a person.
MPAID is designed to say "inconclusive" rather than guess and to publish its error rates, but it
will make mistakes, especially on generators it has never seen and on heavily processed real photos.

## License

Apache-2.0 (see [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE)). Vendored code in `third_party/`
keeps its own license. MPAID is a non-commercial project, and some passes download code or weights
that are non-commercial, research-only or unlicensed: they are fetched from their authors at install
time, never redistributed here, and flagged in [`registry/`](registry/) and in every report. Check
those flags before any commercial use.
