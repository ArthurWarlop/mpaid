## stacker: val, robust track

Benchmark 1.4.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images. Excluded (contamination): genimage-sd14-test.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 57.1 [54.6, 59.1] | 20,365 | 17,496 |
| Macro TPR at 1% FPR, seen families, % | 61.4 [58.8, 63.6] | 14,961 | 13,080 |
| Macro TPR at 1% FPR, unseen families, % | 51.0 [47.9, 53.6] | 15,219 | 14,382 |
| Macro TPR at 0.1% FPR, % | 35.5 [28.7, 42.9] | 20,365 | 17,496 |
| ROC-AUC (main pool) | 0.891 [0.887, 0.896] | 20,506 | 17,543 |
| Balanced accuracy at the threshold | 0.753 [0.743, 0.763] | 20,506 | 17,543 |
| ECE | 0.073 [0.068, 0.078] | 20,506 | 17,543 |
| Brier score | 0.137 [0.134, 0.141] | 20,506 | 17,543 |
| Threshold | 0.842 [0.820, 0.864] | 9,815 | 9,815 |
| ROC-AUC, ntire-2026-robust-aigi | 0.827 [0.813, 0.841] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.897 [0.884, 0.910] | 2,740 | 2,740 |

Tri-state verdicts on the main pool, from the fusion's own thresholds:

| Verdict metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| Coverage (not inconclusive), % | 26.8 [26.1, 27.4] | 20,506 | 17,543 |
| Accuracy on decided images, % | 96.4 [96.0, 97.0] | 5,487 | 4,688 |
| Fakes called AI, % | 34.5 [33.5, 35.4] | 10,691 | 7,728 |
| Real images called AI, % | 0.5 [0.3, 0.6] | 9,815 | 9,815 |
| Fakes called real, % | 1.4 [1.2, 1.6] | 10,691 | 7,728 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 42.9 [33.5, 50.4] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 57.4 [54.7, 60.6] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 71.1 [66.7, 75.4] | 467 | 461 |  |
| firefly (seen) | family | TPR | 42.8 [38.2, 47.8] | 383 | 383 |  |
| flux (seen) | family | TPR | 40.4 [36.3, 43.5] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 28.8 [20.2, 36.9] | 132 | 132 |  |
| got (seen) | family | TPR | 89.5 [82.4, 96.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 66.0 [62.3, 69.3] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 29.8 [19.6, 38.5] | 94 | 94 |  |
| hidream (seen) | family | TPR | 80.9 [68.9, 91.7] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 28.9 [24.5, 33.2] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 90.0 [86.1, 93.8] | 250 | 250 |  |
| imagen (seen) | family | TPR | 38.7 [29.9, 46.3] | 142 | 142 |  |
| infinity (seen) | family | TPR | 59.0 [46.8, 67.6] | 105 | 105 |  |
| lumina (seen) | family | TPR | 80.0 [74.1, 85.7] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 47.6 [43.2, 51.3] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 30.1 [26.7, 32.8] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 81.0 [72.3, 88.8] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 92.4 [86.5, 97.2] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 32.8 [28.9, 36.2] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 46.8 [40.2, 53.7] | 269 | 269 |  |
| sora (unseen) | family | TPR | 57.6 [51.2, 63.5] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 70.2 [65.1, 74.3] | 732 | 183 | yes |
| veo (unseen) | family | TPR | 51.6 [46.8, 56.0] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 82.0 [76.4, 86.3] | 261 | 261 |  |
| z-image (seen) | family | TPR | 42.0 [35.5, 48.3] | 250 | 250 |  |
| seen fake | role | TPR | 54.3 [52.1, 56.4] | 5,193 | 3,312 | yes |
| unseen fake | role | TPR | 49.2 [46.7, 51.2] | 5,498 | 4,567 | yes |
| seen real | role | FPR | 0.6 [0.5, 0.8] | 5,082 | 5,082 | yes |
| unseen real | role | FPR | 1.4 [1.2, 1.6] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 1.4 [1.2, 1.6] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 0.8 [0.5, 1.0] | 3,533 | 3,533 | yes |
| laion (seen) | source | FPR | 0.4 [0.1, 0.7] | 1,549 | 1,549 | yes |
| computational-photo | hard-negative | FPR | 1.7 [0.7, 2.6] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 5.1 [3.6, 6.9] | 1,006 | 1,006 | yes |
| render | hard-negative | FPR | 1.2 [0.4, 2.2] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 1.4 [0.6, 2.3] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.4] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.8 [0.2, 1.6] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 45.9 [42.8, 48.7] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 58.6 [54.9, 62.4] | 1,244 | 1,244 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 3.4 [2.4, 4.3] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 2.2 [1.5, 3.1] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 49.6 [46.7, 52.5] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 76.2 [71.2, 80.6] | 525 | 105 | yes |
| openfake-core-v2 fake | dataset | TPR | 55.1 [52.5, 57.0] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 40.3 [36.2, 44.2] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 57.1 [54.0, 60.0] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 26.5 [23.1, 29.8] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 0.4 [0.1, 0.7] | 1,549 | 1,549 | yes |
| openfake-core-v2 real | dataset | FPR | 1.1 [1.0, 1.2] | 8,266 | 8,266 | yes |
| 1 JPEG | degradation | TPR | 55.5 [52.7, 57.5] | 3,595 | 2,952 | yes |
| 2 JPEG | degradation | TPR | 49.4 [46.8, 51.7] | 3,518 | 2,924 | yes |
| 3 JPEG | degradation | TPR | 50.1 [47.7, 52.5] | 3,578 | 2,997 | yes |
| blur | degradation | TPR | 54.1 [51.0, 57.3] | 2,704 | 2,317 | yes |
| color | degradation | TPR | 50.8 [48.3, 53.0] | 4,282 | 3,473 | yes |
| crop | degradation | TPR | 49.6 [46.8, 51.8] | 3,155 | 2,674 | yes |
| last JPEG q50-64 | degradation | TPR | 46.0 [43.2, 48.2] | 3,472 | 2,894 | yes |
| last JPEG q65-79 | degradation | TPR | 49.7 [46.9, 52.2] | 3,416 | 2,838 | yes |
| last JPEG q80-95 | degradation | TPR | 58.7 [56.4, 60.7] | 3,803 | 3,123 | yes |
| noise | degradation | TPR | 49.7 [46.9, 51.9] | 3,259 | 2,740 | yes |
| resize | degradation | TPR | 49.0 [46.3, 51.0] | 4,178 | 3,395 | yes |
| screenshot | degradation | TPR | 45.9 [40.9, 48.9] | 1,070 | 1,001 | yes |
| sharpen | degradation | TPR | 44.5 [41.0, 47.6] | 1,169 | 1,086 | yes |
| 1 JPEG | degradation | FPR | 1.5 [1.1, 1.8] | 3,243 | 3,243 | yes |
| 2 JPEG | degradation | FPR | 0.7 [0.5, 1.0] | 3,304 | 3,304 | yes |
| 3 JPEG | degradation | FPR | 0.8 [0.5, 1.1] | 3,268 | 3,268 | yes |
| blur | degradation | FPR | 1.9 [1.4, 2.2] | 2,429 | 2,429 | yes |
| color | degradation | FPR | 1.0 [0.8, 1.3] | 3,861 | 3,861 | yes |
| crop | degradation | FPR | 1.1 [0.7, 1.3] | 3,024 | 3,024 | yes |
| last JPEG q50-64 | degradation | FPR | 0.3 [0.2, 0.5] | 3,222 | 3,222 | yes |
| last JPEG q65-79 | degradation | FPR | 0.6 [0.3, 0.8] | 3,185 | 3,185 | yes |
| last JPEG q80-95 | degradation | FPR | 2.0 [1.8, 2.3] | 3,408 | 3,408 | yes |
| noise | degradation | FPR | 1.2 [0.9, 1.5] | 2,931 | 2,931 | yes |
| resize | degradation | FPR | 0.9 [0.6, 1.1] | 3,978 | 3,978 | yes |
| screenshot | degradation | FPR | 0.4 [0.1, 1.0] | 963 | 963 | yes |
| sharpen | degradation | FPR | 0.4 [0.1, 0.9] | 1,114 | 1,114 | yes |
