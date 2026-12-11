## community_forensics: val, clean track

Benchmark 1.1.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 22.4 [20.7, 24.5] | 21,355 | 18,486 |
| Macro TPR at 1% FPR, seen families, % | 32.7 [30.3, 35.4] | 15,951 | 14,070 |
| Macro TPR at 1% FPR, unseen families, % | 8.0 [6.7, 9.6] | 15,959 | 15,122 |
| Macro TPR at 0.1% FPR, % | 10.8 [8.7, 12.3] | 21,355 | 18,486 |
| ROC-AUC (main pool) | 0.734 [0.727, 0.742] | 21,496 | 18,533 |
| Balanced accuracy at the threshold | 0.578 [0.572, 0.585] | 21,496 | 18,533 |
| ECE | 0.382 [0.377, 0.387] | 21,496 | 18,533 |
| Brier score | 0.381 [0.376, 0.386] | 21,496 | 18,533 |
| Threshold | 0.822 [0.754, 0.859] | 10,555 | 10,555 |
| ROC-AUC, ntire-2026-robust-aigi | 0.723 [0.704, 0.742] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.670 [0.648, 0.689] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 21.8 [15.0, 28.9] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 24.1 [20.5, 28.2] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 7.5 [5.1, 10.1] | 467 | 461 |  |
| firefly (seen) | family | TPR | 17.5 [13.6, 21.4] | 383 | 383 |  |
| flux (seen) | family | TPR | 6.5 [4.8, 8.4] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 9.1 [4.6, 15.2] | 132 | 132 |  |
| got (seen) | family | TPR | 55.2 [46.1, 65.5] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 2.0 [1.2, 3.0] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 9.6 [4.4, 16.7] | 94 | 94 |  |
| hidream (seen) | family | TPR | 27.7 [16.0, 41.7] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 4.4 [2.6, 6.2] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 35.6 [30.5, 42.5] | 250 | 250 |  |
| imagen (seen) | family | TPR | 5.6 [1.9, 9.0] | 142 | 142 |  |
| infinity (seen) | family | TPR | 25.7 [17.9, 37.1] | 105 | 105 |  |
| lumina (seen) | family | TPR | 40.0 [32.1, 46.9] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 5.8 [3.9, 8.2] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 0.9 [0.5, 1.6] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 83.8 [75.3, 91.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 76.2 [67.4, 85.8] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 5.6 [3.7, 7.5] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 5.6 [3.0, 8.9] | 269 | 269 |  |
| sora (unseen) | family | TPR | 2.4 [0.7, 4.3] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 72.9 [69.9, 76.6] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 8.4 [6.0, 11.0] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 16.9 [12.5, 22.7] | 261 | 261 |  |
| z-image (seen) | family | TPR | 4.4 [2.0, 7.4] | 250 | 250 |  |
| seen fake | role | TPR | 28.0 [26.3, 30.1] | 5,443 | 3,562 | yes |
| unseen fake | role | TPR | 5.1 [4.4, 6.1] | 5,498 | 4,567 | yes |
| seen real | role | FPR | 0.7 [0.5, 0.9] | 5,822 | 5,822 | yes |
| unseen real | role | FPR | 1.4 [1.1, 1.6] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 1.4 [1.1, 1.6] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 1.0 [0.7, 1.2] | 4,273 | 4,273 | yes |
| laion (seen) | source | FPR | 0.0 [0.0, 0.0] | 1,549 | 1,549 | yes |
| computational-photo | hard-negative | FPR | 1.8 [0.9, 3.0] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 0.9 [0.3, 1.6] | 1,006 | 1,006 | yes |
| render | hard-negative | FPR | 0.5 [0.1, 1.1] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 1.0 [0.4, 1.8] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.2 [0.0, 0.6] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 12.1 [10.4, 14.5] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 8.7 [7.0, 10.4] | 1,244 | 1,244 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 1.0 [0.5, 1.7] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 1.1 [0.5, 1.8] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 11.7 [9.6, 13.9] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 50.3 [45.5, 56.1] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 91.2 [87.3, 94.4] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 8.6 [7.6, 9.9] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 5.9 [4.2, 7.7] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 42.7 [40.4, 45.5] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 0.1 [0.0, 0.4] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 0.0 [0.0, 0.0] | 1,549 | 1,549 | yes |
| genimage-sd14-test real | dataset | FPR | 1.1 [0.4, 1.8] | 740 | 740 | yes |
| openfake-core-v2 real | dataset | FPR | 1.2 [1.1, 1.2] | 8,266 | 8,266 | yes |
