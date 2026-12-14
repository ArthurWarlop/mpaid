## probe_resnet50: val, robust track

Benchmark 1.3.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images. Excluded (contamination): genimage-sd14-test.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 5.5 [4.7, 6.6] | 20,365 | 17,496 |
| Macro TPR at 1% FPR, seen families, % | 7.5 [6.4, 9.1] | 14,961 | 13,080 |
| Macro TPR at 1% FPR, unseen families, % | 2.7 [2.0, 3.6] | 15,219 | 14,382 |
| Macro TPR at 0.1% FPR, % | 1.2 [0.8, 1.9] | 20,365 | 17,496 |
| ROC-AUC (main pool) | 0.561 [0.553, 0.569] | 20,506 | 17,543 |
| Balanced accuracy at the threshold | 0.514 [0.512, 0.518] | 20,506 | 17,543 |
| ECE | 0.422 [0.416, 0.428] | 20,506 | 17,543 |
| Brier score | 0.437 [0.431, 0.443] | 20,506 | 17,543 |
| Threshold | 0.953 [0.936, 0.960] | 9,815 | 9,815 |
| ROC-AUC, ntire-2026-robust-aigi | 0.529 [0.507, 0.551] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.575 [0.553, 0.597] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 4.1 [1.3, 7.7] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 2.8 [1.5, 4.4] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 2.4 [1.1, 3.9] | 467 | 461 |  |
| firefly (seen) | family | TPR | 2.6 [1.2, 4.6] | 383 | 383 |  |
| flux (seen) | family | TPR | 3.4 [2.2, 4.8] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 4.5 [1.5, 8.8] | 132 | 132 |  |
| got (seen) | family | TPR | 19.0 [12.8, 28.7] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 2.4 [1.6, 3.3] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 2.1 [0.0, 5.3] | 94 | 94 |  |
| hidream (seen) | family | TPR | 6.4 [0.0, 14.6] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 4.5 [2.9, 6.4] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 2.4 [0.8, 4.5] | 250 | 250 |  |
| imagen (seen) | family | TPR | 2.8 [0.7, 6.1] | 142 | 142 |  |
| infinity (seen) | family | TPR | 6.7 [2.4, 12.3] | 105 | 105 |  |
| lumina (seen) | family | TPR | 11.3 [6.8, 15.9] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 2.7 [1.7, 4.7] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 1.8 [1.1, 2.7] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 11.4 [4.2, 18.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 21.9 [13.7, 30.3] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 2.3 [1.0, 3.5] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 0.4 [0.0, 1.2] | 269 | 269 |  |
| sora (unseen) | family | TPR | 2.7 [1.1, 5.0] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 10.2 [8.0, 13.4] | 732 | 183 | yes |
| veo (unseen) | family | TPR | 3.0 [1.6, 4.7] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 3.1 [1.1, 5.7] | 261 | 261 |  |
| z-image (seen) | family | TPR | 3.2 [1.3, 5.9] | 250 | 250 |  |
| seen fake | role | TPR | 5.4 [4.6, 6.6] | 5,193 | 3,312 | yes |
| unseen fake | role | TPR | 2.3 [1.8, 2.9] | 5,498 | 4,567 | yes |
| seen real | role | FPR | 0.5 [0.3, 0.7] | 5,082 | 5,082 | yes |
| unseen real | role | FPR | 1.5 [1.3, 1.7] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 1.5 [1.3, 1.7] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 0.4 [0.2, 0.6] | 3,533 | 3,533 | yes |
| laion (seen) | source | FPR | 0.6 [0.3, 1.1] | 1,549 | 1,549 | yes |
| computational-photo | hard-negative | FPR | 2.2 [1.0, 3.6] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 1.8 [0.9, 2.7] | 1,006 | 1,006 | yes |
| render | hard-negative | FPR | 1.2 [0.5, 2.1] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 1.5 [0.7, 2.6] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.1 [0.0, 0.4] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.3 [0.0, 0.9] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 4.2 [3.2, 5.8] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 3.4 [2.2, 4.4] | 1,244 | 1,244 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 2.0 [1.3, 3.1] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 0.8 [0.4, 1.4] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 4.2 [3.2, 5.4] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 12.6 [9.8, 16.0] | 525 | 105 | yes |
| openfake-core-v2 fake | dataset | TPR | 2.9 [2.3, 3.6] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 1.8 [1.0, 3.0] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 6.4 [5.0, 8.5] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 1.8 [1.0, 2.7] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 0.6 [0.3, 1.1] | 1,549 | 1,549 | yes |
| openfake-core-v2 real | dataset | FPR | 1.1 [1.0, 1.1] | 8,266 | 8,266 | yes |
| 1 JPEG | degradation | TPR | 4.9 [3.9, 6.0] | 3,595 | 2,952 | yes |
| 2 JPEG | degradation | TPR | 3.7 [3.0, 4.8] | 3,518 | 2,924 | yes |
| 3 JPEG | degradation | TPR | 2.9 [2.4, 3.6] | 3,578 | 2,997 | yes |
| blur | degradation | TPR | 4.7 [3.7, 6.0] | 2,704 | 2,317 | yes |
| color | degradation | TPR | 4.2 [3.5, 5.1] | 4,282 | 3,473 | yes |
| crop | degradation | TPR | 1.5 [1.0, 1.9] | 3,155 | 2,674 | yes |
| last JPEG q50-64 | degradation | TPR | 2.9 [2.2, 3.7] | 3,472 | 2,894 | yes |
| last JPEG q65-79 | degradation | TPR | 3.9 [3.2, 5.0] | 3,416 | 2,838 | yes |
| last JPEG q80-95 | degradation | TPR | 4.7 [3.8, 5.6] | 3,803 | 3,123 | yes |
| noise | degradation | TPR | 3.3 [2.6, 4.2] | 3,259 | 2,740 | yes |
| resize | degradation | TPR | 2.5 [2.0, 3.2] | 4,178 | 3,395 | yes |
| screenshot | degradation | TPR | 2.6 [1.6, 3.7] | 1,070 | 1,001 | yes |
| sharpen | degradation | TPR | 3.3 [2.0, 4.5] | 1,169 | 1,086 | yes |
| 1 JPEG | degradation | FPR | 1.3 [1.0, 1.6] | 3,243 | 3,243 | yes |
| 2 JPEG | degradation | FPR | 1.0 [0.7, 1.2] | 3,304 | 3,304 | yes |
| 3 JPEG | degradation | FPR | 0.7 [0.5, 1.0] | 3,268 | 3,268 | yes |
| blur | degradation | FPR | 1.3 [1.0, 1.8] | 2,429 | 2,429 | yes |
| color | degradation | FPR | 1.1 [0.8, 1.3] | 3,861 | 3,861 | yes |
| crop | degradation | FPR | 0.3 [0.1, 0.5] | 3,024 | 3,024 | yes |
| last JPEG q50-64 | degradation | FPR | 0.9 [0.6, 1.2] | 3,222 | 3,222 | yes |
| last JPEG q65-79 | degradation | FPR | 1.0 [0.7, 1.2] | 3,185 | 3,185 | yes |
| last JPEG q80-95 | degradation | FPR | 1.1 [0.8, 1.4] | 3,408 | 3,408 | yes |
| noise | degradation | FPR | 0.6 [0.3, 0.8] | 2,931 | 2,931 | yes |
| resize | degradation | FPR | 0.7 [0.4, 0.9] | 3,978 | 3,978 | yes |
| screenshot | degradation | FPR | 0.5 [0.1, 0.9] | 963 | 963 | yes |
| sharpen | degradation | FPR | 0.7 [0.3, 1.2] | 1,114 | 1,114 | yes |
