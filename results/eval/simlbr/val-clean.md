## simlbr: val, clean track

Benchmark 1.2.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images. Excluded (contamination): genimage-sd14-test.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 59.3 [57.7, 60.8] | 20,365 | 17,496 |
| Macro TPR at 1% FPR, seen families, % | 62.1 [60.1, 64.0] | 14,961 | 13,080 |
| Macro TPR at 1% FPR, unseen families, % | 55.4 [53.5, 57.3] | 15,219 | 14,382 |
| Macro TPR at 0.1% FPR, % | 46.0 [38.6, 51.8] | 20,365 | 17,496 |
| ROC-AUC (main pool) | 0.863 [0.857, 0.868] | 20,506 | 17,543 |
| Balanced accuracy at the threshold | 0.768 [0.760, 0.774] | 20,506 | 17,543 |
| ECE | 0.089 [0.085, 0.095] | 20,506 | 17,543 |
| Brier score | 0.156 [0.152, 0.160] | 20,506 | 17,543 |
| Threshold | 0.914 [0.904, 0.930] | 9,815 | 9,815 |
| ROC-AUC, ntire-2026-robust-aigi | 0.795 [0.779, 0.810] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.906 [0.893, 0.917] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 74.8 [67.6, 81.8] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 60.1 [56.4, 63.1] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 64.2 [59.7, 68.3] | 467 | 461 |  |
| firefly (seen) | family | TPR | 39.4 [34.4, 44.3] | 383 | 383 |  |
| flux (seen) | family | TPR | 41.5 [38.0, 45.1] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 29.5 [21.7, 37.9] | 132 | 132 |  |
| got (seen) | family | TPR | 81.9 [73.7, 89.4] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 63.1 [60.2, 66.0] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 29.8 [20.4, 39.4] | 94 | 94 |  |
| hidream (seen) | family | TPR | 78.7 [67.4, 90.7] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 33.8 [29.7, 37.6] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 76.0 [70.3, 81.0] | 250 | 250 |  |
| imagen (seen) | family | TPR | 54.9 [46.7, 63.9] | 142 | 142 |  |
| infinity (seen) | family | TPR | 46.7 [36.6, 55.8] | 105 | 105 |  |
| lumina (seen) | family | TPR | 71.8 [65.1, 78.7] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 74.7 [71.1, 77.9] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 27.4 [24.7, 30.2] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 79.0 [71.2, 86.7] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 90.5 [84.7, 95.5] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 41.5 [37.5, 45.0] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 56.9 [50.6, 62.7] | 269 | 269 |  |
| sora (unseen) | family | TPR | 63.5 [57.5, 69.5] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 82.1 [78.9, 85.1] | 732 | 183 | yes |
| veo (unseen) | family | TPR | 56.1 [52.0, 60.7] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 77.0 [71.6, 82.3] | 261 | 261 |  |
| z-image (seen) | family | TPR | 37.6 [31.6, 43.4] | 250 | 250 |  |
| seen fake | role | TPR | 59.0 [57.2, 60.7] | 5,193 | 3,312 | yes |
| unseen fake | role | TPR | 50.3 [48.6, 52.0] | 5,498 | 4,567 | yes |
| seen real | role | FPR | 0.4 [0.2, 0.6] | 5,082 | 5,082 | yes |
| unseen real | role | FPR | 1.6 [1.4, 1.8] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 1.6 [1.4, 1.8] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 0.2 [0.1, 0.4] | 3,533 | 3,533 | yes |
| laion (seen) | source | FPR | 0.8 [0.4, 1.2] | 1,549 | 1,549 | yes |
| computational-photo | hard-negative | FPR | 4.0 [2.3, 5.7] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 1.3 [0.6, 2.0] | 1,006 | 1,006 | yes |
| render | hard-negative | FPR | 0.4 [0.0, 0.9] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.4 [0.0, 0.9] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.1 [0.0, 0.3] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.5 [0.0, 1.0] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 38.9 [36.1, 41.4] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 67.3 [64.6, 70.0] | 1,244 | 1,244 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 1.6 [0.9, 2.4] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 1.3 [0.8, 2.0] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 50.2 [47.3, 52.7] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 73.1 [68.2, 78.0] | 525 | 105 | yes |
| openfake-core-v2 fake | dataset | TPR | 55.9 [54.2, 57.6] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 52.2 [48.1, 55.4] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 73.0 [70.6, 75.1] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 22.0 [19.0, 25.0] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 0.8 [0.4, 1.2] | 1,549 | 1,549 | yes |
| openfake-core-v2 real | dataset | FPR | 1.0 [0.9, 1.1] | 8,266 | 8,266 | yes |
