## simlbr: val, robust track

Benchmark 1.2.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images. Excluded (contamination): genimage-sd14-test.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 32.1 [30.6, 33.9] | 20,365 | 17,496 |
| Macro TPR at 1% FPR, seen families, % | 33.9 [31.6, 36.0] | 14,961 | 13,080 |
| Macro TPR at 1% FPR, unseen families, % | 29.7 [28.0, 31.6] | 15,219 | 14,382 |
| Macro TPR at 0.1% FPR, % | 24.7 [21.7, 27.1] | 20,365 | 17,496 |
| ROC-AUC (main pool) | 0.779 [0.773, 0.786] | 20,506 | 17,543 |
| Balanced accuracy at the threshold | 0.649 [0.642, 0.656] | 20,506 | 17,543 |
| ECE | 0.185 [0.180, 0.192] | 20,506 | 17,543 |
| Brier score | 0.236 [0.231, 0.240] | 20,506 | 17,543 |
| Threshold | 0.878 [0.859, 0.892] | 9,815 | 9,815 |
| ROC-AUC, ntire-2026-robust-aigi | 0.694 [0.673, 0.712] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.818 [0.801, 0.835] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 27.9 [21.0, 35.8] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 43.3 [40.4, 46.7] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 47.1 [42.2, 51.7] | 467 | 461 |  |
| firefly (seen) | family | TPR | 24.5 [20.4, 29.2] | 383 | 383 |  |
| flux (seen) | family | TPR | 19.1 [16.3, 22.1] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 12.9 [7.5, 19.0] | 132 | 132 |  |
| got (seen) | family | TPR | 43.8 [34.3, 53.8] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 39.2 [36.5, 42.1] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 16.0 [8.8, 22.9] | 94 | 94 |  |
| hidream (seen) | family | TPR | 46.8 [32.0, 61.4] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 11.3 [9.0, 14.9] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 51.6 [45.3, 57.1] | 250 | 250 |  |
| imagen (seen) | family | TPR | 26.1 [18.9, 32.9] | 142 | 142 |  |
| infinity (seen) | family | TPR | 16.2 [9.2, 23.3] | 105 | 105 |  |
| lumina (seen) | family | TPR | 46.2 [38.8, 53.6] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 33.8 [30.2, 37.9] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 16.2 [13.8, 18.5] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 40.0 [30.9, 49.5] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 47.6 [38.2, 57.0] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 18.1 [15.3, 21.4] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 21.2 [16.5, 26.1] | 269 | 269 |  |
| sora (unseen) | family | TPR | 34.1 [28.7, 40.2] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 50.4 [45.9, 54.9] | 732 | 183 | yes |
| veo (unseen) | family | TPR | 31.2 [27.2, 35.1] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 49.0 [42.5, 54.9] | 261 | 261 |  |
| z-image (seen) | family | TPR | 20.4 [15.5, 25.7] | 250 | 250 |  |
| seen fake | role | TPR | 32.8 [31.0, 34.7] | 5,193 | 3,312 | yes |
| unseen fake | role | TPR | 28.7 [27.4, 30.3] | 5,498 | 4,567 | yes |
| seen real | role | FPR | 0.4 [0.2, 0.6] | 5,082 | 5,082 | yes |
| unseen real | role | FPR | 1.6 [1.5, 1.8] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 1.6 [1.5, 1.8] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 0.2 [0.1, 0.4] | 3,533 | 3,533 | yes |
| laion (seen) | source | FPR | 0.8 [0.4, 1.3] | 1,549 | 1,549 | yes |
| computational-photo | hard-negative | FPR | 3.0 [1.4, 4.4] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 1.3 [0.6, 2.1] | 1,006 | 1,006 | yes |
| render | hard-negative | FPR | 0.1 [0.0, 0.5] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.6 [0.1, 1.4] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.6 [0.1, 1.6] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 1.2 [0.4, 2.1] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 18.6 [16.4, 20.8] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 46.8 [43.8, 49.8] | 1,244 | 1,244 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 1.5 [0.9, 2.2] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 0.9 [0.4, 1.7] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 24.9 [22.6, 27.7] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 34.7 [28.8, 40.6] | 525 | 105 | yes |
| openfake-core-v2 fake | dataset | TPR | 32.4 [31.0, 34.1] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 22.8 [20.0, 26.1] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 46.4 [43.5, 49.4] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 13.1 [10.6, 15.6] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 0.8 [0.4, 1.3] | 1,549 | 1,549 | yes |
| openfake-core-v2 real | dataset | FPR | 1.0 [0.9, 1.1] | 8,266 | 8,266 | yes |
| 1 JPEG | degradation | TPR | 34.3 [32.3, 36.5] | 3,595 | 2,952 | yes |
| 2 JPEG | degradation | TPR | 29.5 [27.7, 31.3] | 3,518 | 2,924 | yes |
| 3 JPEG | degradation | TPR | 28.3 [26.6, 30.3] | 3,578 | 2,997 | yes |
| blur | degradation | TPR | 25.3 [23.3, 27.4] | 2,704 | 2,317 | yes |
| color | degradation | TPR | 30.7 [29.0, 32.6] | 4,282 | 3,473 | yes |
| crop | degradation | TPR | 27.6 [25.9, 29.6] | 3,155 | 2,674 | yes |
| last JPEG q50-64 | degradation | TPR | 24.7 [23.0, 26.7] | 3,472 | 2,894 | yes |
| last JPEG q65-79 | degradation | TPR | 30.8 [28.9, 32.8] | 3,416 | 2,838 | yes |
| last JPEG q80-95 | degradation | TPR | 36.2 [34.4, 38.2] | 3,803 | 3,123 | yes |
| noise | degradation | TPR | 26.3 [24.6, 28.2] | 3,259 | 2,740 | yes |
| resize | degradation | TPR | 25.6 [24.0, 27.5] | 4,178 | 3,395 | yes |
| screenshot | degradation | TPR | 22.7 [19.9, 25.4] | 1,070 | 1,001 | yes |
| sharpen | degradation | TPR | 29.6 [26.8, 33.1] | 1,169 | 1,086 | yes |
| 1 JPEG | degradation | FPR | 1.0 [0.7, 1.3] | 3,243 | 3,243 | yes |
| 2 JPEG | degradation | FPR | 1.0 [0.7, 1.2] | 3,304 | 3,304 | yes |
| 3 JPEG | degradation | FPR | 1.0 [0.7, 1.3] | 3,268 | 3,268 | yes |
| blur | degradation | FPR | 0.8 [0.5, 1.1] | 2,429 | 2,429 | yes |
| color | degradation | FPR | 1.0 [0.7, 1.2] | 3,861 | 3,861 | yes |
| crop | degradation | FPR | 0.9 [0.6, 1.2] | 3,024 | 3,024 | yes |
| last JPEG q50-64 | degradation | FPR | 0.9 [0.7, 1.2] | 3,222 | 3,222 | yes |
| last JPEG q65-79 | degradation | FPR | 0.8 [0.5, 1.0] | 3,185 | 3,185 | yes |
| last JPEG q80-95 | degradation | FPR | 1.3 [1.0, 1.5] | 3,408 | 3,408 | yes |
| noise | degradation | FPR | 0.6 [0.4, 0.9] | 2,931 | 2,931 | yes |
| resize | degradation | FPR | 1.0 [0.7, 1.2] | 3,978 | 3,978 | yes |
| screenshot | degradation | FPR | 0.3 [0.0, 0.8] | 963 | 963 | yes |
| sharpen | degradation | FPR | 0.9 [0.4, 1.5] | 1,114 | 1,114 | yes |
