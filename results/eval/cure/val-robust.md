## cure: val, robust track

Benchmark 1.0.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images. Excluded (contamination): genimage-sd14-test.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 48.5 [46.7, 50.4] | 20,365 | 17,496 |
| Macro TPR at 1% FPR, seen families, % | 54.8 [52.7, 56.9] | 14,961 | 13,080 |
| Macro TPR at 1% FPR, unseen families, % | 39.7 [37.5, 42.1] | 15,219 | 14,382 |
| Macro TPR at 0.1% FPR, % | 28.1 [20.6, 35.8] | 20,365 | 17,496 |
| ROC-AUC (main pool) | 0.835 [0.829, 0.841] | 20,506 | 17,543 |
| Balanced accuracy at the threshold | 0.714 [0.704, 0.722] | 20,506 | 17,543 |
| ECE | 0.293 [0.287, 0.298] | 20,506 | 17,543 |
| Brier score | 0.281 [0.275, 0.287] | 20,506 | 17,543 |
| Threshold | 0.429 [0.338, 0.519] | 9,815 | 9,815 |
| ROC-AUC, ntire-2026-robust-aigi | 0.757 [0.740, 0.775] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.836 [0.820, 0.852] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 29.9 [22.8, 37.7] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 54.7 [51.9, 58.0] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 62.7 [58.4, 67.6] | 467 | 461 |  |
| firefly (seen) | family | TPR | 42.3 [37.4, 47.2] | 383 | 383 |  |
| flux (seen) | family | TPR | 32.2 [28.8, 35.7] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 25.0 [17.3, 33.1] | 132 | 132 |  |
| got (seen) | family | TPR | 77.1 [68.7, 85.3] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 52.8 [48.9, 56.3] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 22.3 [14.3, 31.0] | 94 | 94 |  |
| hidream (seen) | family | TPR | 70.2 [54.8, 82.8] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 25.8 [22.0, 30.1] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 63.2 [56.5, 69.2] | 250 | 250 |  |
| imagen (seen) | family | TPR | 33.8 [25.6, 41.2] | 142 | 142 |  |
| infinity (seen) | family | TPR | 56.2 [45.8, 65.1] | 105 | 105 |  |
| lumina (seen) | family | TPR | 69.7 [63.9, 76.9] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 43.4 [39.3, 48.1] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 20.8 [18.2, 23.6] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 81.9 [74.0, 89.3] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 88.6 [81.8, 94.0] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 31.1 [27.2, 34.4] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 32.3 [26.8, 38.9] | 269 | 269 |  |
| sora (unseen) | family | TPR | 33.7 [27.9, 41.5] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 70.1 [66.4, 74.0] | 732 | 183 | yes |
| veo (unseen) | family | TPR | 41.6 [37.0, 45.5] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 67.0 [61.3, 72.8] | 261 | 261 |  |
| z-image (seen) | family | TPR | 28.4 [23.1, 35.0] | 250 | 250 |  |
| seen fake | role | TPR | 48.8 [46.8, 50.7] | 5,193 | 3,312 | yes |
| unseen fake | role | TPR | 38.9 [36.8, 41.0] | 5,498 | 4,567 | yes |
| seen real | role | FPR | 0.7 [0.5, 0.9] | 5,082 | 5,082 | yes |
| unseen real | role | FPR | 1.3 [1.1, 1.5] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 1.3 [1.1, 1.5] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 0.7 [0.4, 0.9] | 3,533 | 3,533 | yes |
| laion (seen) | source | FPR | 0.8 [0.4, 1.2] | 1,549 | 1,549 | yes |
| computational-photo | hard-negative | FPR | 2.3 [1.2, 3.5] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 3.0 [2.0, 4.4] | 1,006 | 1,006 | yes |
| render | hard-negative | FPR | 0.4 [0.0, 0.9] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 2.3 [1.2, 3.5] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.6 [0.1, 1.3] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 42.1 [39.2, 45.4] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 51.5 [48.4, 54.6] | 1,244 | 1,244 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 3.8 [2.8, 5.0] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 2.7 [1.9, 3.6] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 44.0 [41.4, 46.8] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 69.3 [64.4, 73.9] | 525 | 105 | yes |
| openfake-core-v2 fake | dataset | TPR | 43.5 [41.2, 45.7] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 34.8 [31.2, 38.5] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 57.5 [54.9, 60.4] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 18.9 [16.2, 21.9] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 0.8 [0.4, 1.2] | 1,549 | 1,549 | yes |
| openfake-core-v2 real | dataset | FPR | 1.0 [0.9, 1.1] | 8,266 | 8,266 | yes |
| 1 JPEG | degradation | TPR | 45.7 [43.5, 48.0] | 3,595 | 2,952 | yes |
| 2 JPEG | degradation | TPR | 42.7 [40.5, 44.8] | 3,518 | 2,924 | yes |
| 3 JPEG | degradation | TPR | 42.7 [40.3, 44.9] | 3,578 | 2,997 | yes |
| blur | degradation | TPR | 46.9 [44.2, 49.5] | 2,704 | 2,317 | yes |
| color | degradation | TPR | 43.7 [41.5, 45.8] | 4,282 | 3,473 | yes |
| crop | degradation | TPR | 40.8 [38.2, 43.0] | 3,155 | 2,674 | yes |
| last JPEG q50-64 | degradation | TPR | 38.9 [36.5, 41.1] | 3,472 | 2,894 | yes |
| last JPEG q65-79 | degradation | TPR | 42.6 [40.4, 45.0] | 3,416 | 2,838 | yes |
| last JPEG q80-95 | degradation | TPR | 49.0 [47.1, 51.3] | 3,803 | 3,123 | yes |
| noise | degradation | TPR | 43.3 [40.9, 45.7] | 3,259 | 2,740 | yes |
| resize | degradation | TPR | 38.3 [36.3, 40.4] | 4,178 | 3,395 | yes |
| screenshot | degradation | TPR | 36.7 [33.3, 40.0] | 1,070 | 1,001 | yes |
| sharpen | degradation | TPR | 34.6 [31.5, 37.8] | 1,169 | 1,086 | yes |
| 1 JPEG | degradation | FPR | 1.2 [1.0, 1.6] | 3,243 | 3,243 | yes |
| 2 JPEG | degradation | FPR | 0.8 [0.5, 1.0] | 3,304 | 3,304 | yes |
| 3 JPEG | degradation | FPR | 0.9 [0.7, 1.2] | 3,268 | 3,268 | yes |
| blur | degradation | FPR | 1.7 [1.4, 2.1] | 2,429 | 2,429 | yes |
| color | degradation | FPR | 1.0 [0.8, 1.3] | 3,861 | 3,861 | yes |
| crop | degradation | FPR | 0.8 [0.5, 1.1] | 3,024 | 3,024 | yes |
| last JPEG q50-64 | degradation | FPR | 0.5 [0.3, 0.8] | 3,222 | 3,222 | yes |
| last JPEG q65-79 | degradation | FPR | 0.9 [0.6, 1.2] | 3,185 | 3,185 | yes |
| last JPEG q80-95 | degradation | FPR | 1.5 [1.2, 1.8] | 3,408 | 3,408 | yes |
| noise | degradation | FPR | 1.2 [0.9, 1.5] | 2,931 | 2,931 | yes |
| resize | degradation | FPR | 0.7 [0.5, 0.9] | 3,978 | 3,978 | yes |
| screenshot | degradation | FPR | 0.6 [0.2, 1.1] | 963 | 963 | yes |
| sharpen | degradation | FPR | 0.2 [0.0, 0.5] | 1,114 | 1,114 | yes |
