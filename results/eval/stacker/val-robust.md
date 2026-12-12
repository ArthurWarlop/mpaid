## stacker: val, robust track

Benchmark 1.2.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images. Excluded (contamination): genimage-sd14-test.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 48.5 [46.7, 50.4] | 20,365 | 17,496 |
| Macro TPR at 1% FPR, seen families, % | 54.9 [52.8, 57.0] | 14,961 | 13,080 |
| Macro TPR at 1% FPR, unseen families, % | 39.6 [37.4, 42.0] | 15,219 | 14,382 |
| Macro TPR at 0.1% FPR, % | 28.1 [20.6, 35.9] | 20,365 | 17,496 |
| ROC-AUC (main pool) | 0.835 [0.829, 0.841] | 20,506 | 17,543 |
| Balanced accuracy at the threshold | 0.713 [0.704, 0.722] | 20,506 | 17,543 |
| ECE | 0.041 [0.036, 0.046] | 20,506 | 17,543 |
| Brier score | 0.157 [0.153, 0.160] | 20,506 | 17,543 |
| Threshold | 0.886 [0.870, 0.900] | 9,815 | 9,815 |
| ROC-AUC, ntire-2026-robust-aigi | 0.757 [0.740, 0.775] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.837 [0.820, 0.852] | 2,740 | 2,740 |

Tri-state verdicts on the main pool, from the fusion's own thresholds:

| Verdict metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| Coverage (not inconclusive), % | 8.1 [7.6, 8.5] | 20,506 | 17,543 |
| Accuracy on decided images, % | 97.2 [96.4, 98.0] | 1,657 | 1,229 |
| Fakes called AI, % | 15.0 [14.3, 15.7] | 10,691 | 7,728 |
| Real images called AI, % | 0.4 [0.3, 0.6] | 9,815 | 9,815 |
| Fakes called real, % | 0.0 [0.0, 0.1] | 10,691 | 7,728 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 29.9 [22.8, 37.7] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 54.8 [52.0, 58.2] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 62.5 [58.3, 67.3] | 467 | 461 |  |
| firefly (seen) | family | TPR | 42.3 [37.4, 47.2] | 383 | 383 |  |
| flux (seen) | family | TPR | 32.1 [28.8, 35.6] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 25.0 [17.3, 33.1] | 132 | 132 |  |
| got (seen) | family | TPR | 77.1 [68.7, 85.3] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 52.7 [48.9, 56.2] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 22.3 [14.3, 31.0] | 94 | 94 |  |
| hidream (seen) | family | TPR | 70.2 [54.8, 82.8] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 25.8 [22.0, 30.0] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 63.2 [56.5, 69.2] | 250 | 250 |  |
| imagen (seen) | family | TPR | 33.8 [25.6, 41.2] | 142 | 142 |  |
| infinity (seen) | family | TPR | 56.2 [45.8, 65.1] | 105 | 105 |  |
| lumina (seen) | family | TPR | 70.3 [64.4, 77.2] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 43.5 [39.4, 48.4] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 20.7 [18.1, 23.4] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 82.9 [75.0, 90.2] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 88.6 [81.8, 94.0] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 31.0 [27.0, 34.3] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 32.3 [26.8, 38.9] | 269 | 269 |  |
| sora (unseen) | family | TPR | 33.3 [27.5, 41.0] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 70.1 [66.4, 74.0] | 732 | 183 | yes |
| veo (unseen) | family | TPR | 41.4 [36.6, 45.3] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 67.0 [61.3, 72.8] | 261 | 261 |  |
| z-image (seen) | family | TPR | 28.4 [23.1, 35.0] | 250 | 250 |  |
| seen fake | role | TPR | 48.8 [46.9, 50.8] | 5,193 | 3,312 | yes |
| unseen fake | role | TPR | 38.8 [36.7, 40.8] | 5,498 | 4,567 | yes |
| seen real | role | FPR | 0.7 [0.5, 0.9] | 5,082 | 5,082 | yes |
| unseen real | role | FPR | 1.3 [1.1, 1.5] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 1.3 [1.1, 1.5] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 0.7 [0.4, 0.9] | 3,533 | 3,533 | yes |
| laion (seen) | source | FPR | 0.8 [0.4, 1.2] | 1,549 | 1,549 | yes |
| computational-photo | hard-negative | FPR | 2.3 [1.2, 3.5] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 3.1 [2.1, 4.5] | 1,006 | 1,006 | yes |
| render | hard-negative | FPR | 0.4 [0.0, 0.9] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 2.2 [1.1, 3.2] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.6 [0.1, 1.3] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 42.1 [39.2, 45.4] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 51.4 [48.3, 54.5] | 1,244 | 1,244 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 3.7 [2.7, 5.0] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 2.7 [1.9, 3.6] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 44.0 [41.4, 46.8] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 69.5 [64.6, 74.0] | 525 | 105 | yes |
| openfake-core-v2 fake | dataset | TPR | 43.4 [41.2, 45.6] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 34.7 [31.0, 38.3] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 57.6 [55.0, 60.5] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 18.8 [16.0, 21.8] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 0.8 [0.4, 1.2] | 1,549 | 1,549 | yes |
| openfake-core-v2 real | dataset | FPR | 1.0 [0.9, 1.1] | 8,266 | 8,266 | yes |
| 1 JPEG | degradation | TPR | 45.6 [43.4, 48.0] | 3,595 | 2,952 | yes |
| 2 JPEG | degradation | TPR | 42.6 [40.5, 44.7] | 3,518 | 2,924 | yes |
| 3 JPEG | degradation | TPR | 42.7 [40.3, 44.9] | 3,578 | 2,997 | yes |
| blur | degradation | TPR | 47.0 [44.2, 49.6] | 2,704 | 2,317 | yes |
| color | degradation | TPR | 43.6 [41.4, 45.7] | 4,282 | 3,473 | yes |
| crop | degradation | TPR | 40.8 [38.2, 43.0] | 3,155 | 2,674 | yes |
| last JPEG q50-64 | degradation | TPR | 38.9 [36.5, 41.0] | 3,472 | 2,894 | yes |
| last JPEG q65-79 | degradation | TPR | 42.6 [40.4, 45.0] | 3,416 | 2,838 | yes |
| last JPEG q80-95 | degradation | TPR | 48.9 [47.0, 51.1] | 3,803 | 3,123 | yes |
| noise | degradation | TPR | 43.2 [40.8, 45.5] | 3,259 | 2,740 | yes |
| resize | degradation | TPR | 38.4 [36.3, 40.5] | 4,178 | 3,395 | yes |
| screenshot | degradation | TPR | 36.4 [33.1, 39.5] | 1,070 | 1,001 | yes |
| sharpen | degradation | TPR | 34.6 [31.3, 37.7] | 1,169 | 1,086 | yes |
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
