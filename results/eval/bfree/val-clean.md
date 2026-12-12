## bfree: val, clean track

Benchmark 1.2.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 12.4 [11.0, 13.4] | 21,355 | 18,486 |
| Macro TPR at 1% FPR, seen families, % | 17.8 [15.9, 19.4] | 15,951 | 14,070 |
| Macro TPR at 1% FPR, unseen families, % | 4.7 [3.8, 5.6] | 15,959 | 15,122 |
| Macro TPR at 0.1% FPR, % | 4.5 [3.3, 6.4] | 21,355 | 18,486 |
| ROC-AUC (main pool) | 0.621 [0.612, 0.629] | 21,496 | 18,533 |
| Balanced accuracy at the threshold | 0.544 [0.538, 0.549] | 21,496 | 18,533 |
| ECE | 0.343 [0.338, 0.350] | 21,496 | 18,533 |
| Brier score | 0.368 [0.363, 0.373] | 21,496 | 18,533 |
| Threshold | 0.949 [0.936, 0.961] | 10,555 | 10,555 |
| ROC-AUC, ntire-2026-robust-aigi | 0.613 [0.592, 0.635] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.515 [0.493, 0.537] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 10.2 [5.5, 15.7] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 23.8 [20.1, 27.5] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 1.3 [0.4, 2.5] | 467 | 461 |  |
| firefly (seen) | family | TPR | 14.1 [10.5, 17.7] | 383 | 383 |  |
| flux (seen) | family | TPR | 1.7 [0.9, 2.6] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 2.3 [0.0, 5.0] | 132 | 132 |  |
| got (seen) | family | TPR | 24.8 [16.0, 32.9] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 1.9 [1.1, 2.6] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 5.3 [1.2, 10.8] | 94 | 94 |  |
| hidream (seen) | family | TPR | 6.4 [0.0, 15.2] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 4.2 [2.5, 6.0] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 10.0 [6.1, 14.1] | 250 | 250 |  |
| imagen (seen) | family | TPR | 2.1 [0.0, 4.7] | 142 | 142 |  |
| infinity (seen) | family | TPR | 6.7 [2.6, 11.7] | 105 | 105 |  |
| lumina (seen) | family | TPR | 20.0 [13.7, 26.1] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 5.8 [3.8, 7.6] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 1.4 [0.7, 2.0] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 74.3 [65.5, 82.4] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 22.9 [14.3, 30.1] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 5.7 [3.7, 7.5] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 1.9 [0.4, 3.5] | 269 | 269 |  |
| sora (unseen) | family | TPR | 4.7 [2.0, 7.6] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 35.9 [31.4, 40.3] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 8.6 [6.5, 11.0] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 9.2 [5.4, 12.7] | 261 | 261 |  |
| z-image (seen) | family | TPR | 3.6 [1.6, 6.3] | 250 | 250 |  |
| seen fake | role | TPR | 16.0 [14.1, 17.5] | 5,443 | 3,562 | yes |
| unseen fake | role | TPR | 3.7 [3.0, 4.2] | 5,498 | 4,567 | yes |
| seen real | role | FPR | 1.0 [0.8, 1.2] | 5,822 | 5,822 | yes |
| unseen real | role | FPR | 1.0 [0.8, 1.2] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 1.0 [0.8, 1.2] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 0.6 [0.4, 0.8] | 4,273 | 4,273 | yes |
| laion (seen) | source | FPR | 2.1 [1.5, 2.8] | 1,549 | 1,549 | yes |
| computational-photo | hard-negative | FPR | 1.2 [0.2, 2.2] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 5.5 [3.5, 7.0] | 1,006 | 1,006 | yes |
| render | hard-negative | FPR | 1.1 [0.4, 1.9] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 1.0 [0.4, 2.0] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.2 [0.0, 0.6] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 1.2 [0.5, 2.1] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 10.9 [9.1, 13.1] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 6.0 [4.7, 7.5] | 1,244 | 1,244 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 2.3 [1.5, 3.1] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 1.3 [0.6, 1.9] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 10.9 [9.0, 12.5] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 26.3 [22.2, 29.7] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 43.6 [36.7, 50.8] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 5.2 [4.3, 5.9] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 2.9 [1.7, 4.0] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 24.0 [20.6, 27.4] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 0.3 [0.0, 0.6] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 2.1 [1.5, 2.8] | 1,549 | 1,549 | yes |
| genimage-sd14-test real | dataset | FPR | 1.1 [0.4, 1.8] | 740 | 740 | yes |
| openfake-core-v2 real | dataset | FPR | 0.8 [0.7, 0.9] | 8,266 | 8,266 | yes |
