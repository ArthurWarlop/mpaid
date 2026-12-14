## stacker: val, clean track

Benchmark 1.4.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images. Excluded (contamination): genimage-sd14-test.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 64.9 [61.4, 67.5] | 20,365 | 17,496 |
| Macro TPR at 1% FPR, seen families, % | 71.6 [68.4, 74.0] | 14,961 | 13,080 |
| Macro TPR at 1% FPR, unseen families, % | 55.5 [51.0, 58.8] | 15,219 | 14,382 |
| Macro TPR at 0.1% FPR, % | 37.4 [31.3, 46.4] | 20,365 | 17,496 |
| ROC-AUC (main pool) | 0.915 [0.911, 0.919] | 20,506 | 17,543 |
| Balanced accuracy at the threshold | 0.783 [0.765, 0.796] | 20,506 | 17,543 |
| ECE | 0.061 [0.058, 0.067] | 20,506 | 17,543 |
| Brier score | 0.125 [0.122, 0.128] | 20,506 | 17,543 |
| Threshold | 0.962 [0.946, 0.976] | 9,815 | 9,815 |
| ROC-AUC, ntire-2026-robust-aigi | 0.898 [0.886, 0.909] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.941 [0.932, 0.950] | 2,740 | 2,740 |

Tri-state verdicts on the main pool, from the fusion's own thresholds:

| Verdict metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| Coverage (not inconclusive), % | 38.9 [38.1, 39.7] | 20,506 | 17,543 |
| Accuracy on decided images, % | 97.0 [96.6, 97.4] | 7,982 | 6,136 |
| Fakes called AI, % | 63.3 [62.3, 64.3] | 10,691 | 7,728 |
| Real images called AI, % | 2.2 [1.9, 2.5] | 9,815 | 9,815 |
| Fakes called real, % | 0.3 [0.2, 0.4] | 10,691 | 7,728 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 71.4 [63.0, 78.9] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 65.7 [61.9, 68.8] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 71.1 [65.8, 75.6] | 467 | 461 |  |
| firefly (seen) | family | TPR | 44.9 [38.6, 50.0] | 383 | 383 |  |
| flux (seen) | family | TPR | 45.7 [41.2, 49.3] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 29.5 [20.6, 38.1] | 132 | 132 |  |
| got (seen) | family | TPR | 98.1 [95.0, 100.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 66.0 [58.4, 70.1] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 36.2 [26.6, 46.1] | 94 | 94 |  |
| hidream (seen) | family | TPR | 83.0 [70.6, 93.2] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 33.4 [27.5, 40.2] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 90.0 [84.5, 94.4] | 250 | 250 |  |
| imagen (seen) | family | TPR | 53.5 [42.4, 61.4] | 142 | 142 |  |
| infinity (seen) | family | TPR | 77.1 [67.0, 85.4] | 105 | 105 |  |
| lumina (seen) | family | TPR | 91.8 [87.2, 95.3] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 65.4 [59.8, 70.4] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 27.5 [23.5, 30.7] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 97.1 [92.4, 100.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 99.0 [96.9, 100.0] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 35.9 [30.9, 41.0] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 51.7 [43.6, 57.5] | 269 | 269 |  |
| sora (unseen) | family | TPR | 62.4 [53.6, 69.4] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 95.9 [93.7, 97.4] | 732 | 183 | yes |
| veo (unseen) | family | TPR | 55.7 [49.5, 61.4] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 83.9 [79.2, 89.1] | 261 | 261 |  |
| z-image (seen) | family | TPR | 45.2 [37.3, 52.7] | 250 | 250 |  |
| seen fake | role | TPR | 64.9 [61.6, 67.3] | 5,193 | 3,312 | yes |
| unseen fake | role | TPR | 50.8 [46.4, 54.0] | 5,498 | 4,567 | yes |
| seen real | role | FPR | 0.2 [0.1, 0.3] | 5,082 | 5,082 | yes |
| unseen real | role | FPR | 1.9 [1.7, 2.0] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 1.9 [1.7, 2.0] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 0.2 [0.1, 0.4] | 3,533 | 3,533 | yes |
| laion (seen) | source | FPR | 0.1 [0.0, 0.3] | 1,549 | 1,549 | yes |
| computational-photo | hard-negative | FPR | 1.5 [0.5, 2.6] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 2.3 [1.1, 3.4] | 1,006 | 1,006 | yes |
| render | hard-negative | FPR | 0.1 [0.0, 0.4] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.4 [0.0, 0.9] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.2 [0.0, 0.6] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 58.2 [53.6, 61.9] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 62.4 [57.6, 66.0] | 1,244 | 1,244 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 2.5 [1.4, 3.6] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 0.9 [0.5, 1.5] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 59.2 [54.7, 62.6] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 89.5 [85.9, 92.1] | 525 | 105 | yes |
| openfake-core-v2 fake | dataset | TPR | 57.8 [53.2, 61.0] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 47.3 [42.2, 51.9] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 74.6 [72.2, 76.4] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 22.9 [18.8, 26.5] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 0.1 [0.0, 0.3] | 1,549 | 1,549 | yes |
| openfake-core-v2 real | dataset | FPR | 1.2 [1.1, 1.2] | 8,266 | 8,266 | yes |
