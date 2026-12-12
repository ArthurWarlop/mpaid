## dda: val, robust track

Benchmark 1.2.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 4.9 [4.0, 5.7] | 21,355 | 18,486 |
| Macro TPR at 1% FPR, seen families, % | 6.7 [5.5, 7.7] | 15,951 | 14,070 |
| Macro TPR at 1% FPR, unseen families, % | 2.4 [1.6, 3.3] | 15,959 | 15,122 |
| Macro TPR at 0.1% FPR, % | 1.3 [0.6, 1.8] | 21,355 | 18,486 |
| ROC-AUC (main pool) | 0.606 [0.598, 0.614] | 21,496 | 18,533 |
| Balanced accuracy at the threshold | 0.520 [0.516, 0.524] | 21,496 | 18,533 |
| ECE | 0.140 [0.134, 0.147] | 21,496 | 18,533 |
| Brier score | 0.267 [0.264, 0.270] | 21,496 | 18,533 |
| Threshold | 0.910 [0.902, 0.920] | 10,555 | 10,555 |
| ROC-AUC, ntire-2026-robust-aigi | 0.573 [0.551, 0.594] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.544 [0.523, 0.566] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 5.4 [2.1, 9.9] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 9.0 [6.5, 10.9] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 0.9 [0.0, 1.8] | 467 | 461 |  |
| firefly (seen) | family | TPR | 7.3 [4.6, 10.2] | 383 | 383 |  |
| flux (seen) | family | TPR | 0.9 [0.2, 1.5] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 3.0 [0.0, 5.8] | 132 | 132 |  |
| got (seen) | family | TPR | 0.0 [0.0, 0.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 1.0 [0.4, 1.7] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 4.3 [0.9, 8.2] | 94 | 94 |  |
| hidream (seen) | family | TPR | 0.0 [0.0, 0.0] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 3.0 [1.2, 4.4] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 7.2 [4.1, 10.6] | 250 | 250 |  |
| imagen (seen) | family | TPR | 0.0 [0.0, 0.0] | 142 | 142 |  |
| infinity (seen) | family | TPR | 1.0 [0.0, 3.1] | 105 | 105 |  |
| lumina (seen) | family | TPR | 3.6 [0.5, 6.0] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 6.8 [4.9, 9.3] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 1.2 [0.6, 2.0] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 26.7 [18.3, 35.6] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 5.7 [1.9, 10.3] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 2.3 [1.2, 3.4] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 1.5 [0.4, 3.1] | 269 | 269 |  |
| sora (unseen) | family | TPR | 0.8 [0.0, 2.0] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 22.0 [18.4, 25.1] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 4.7 [2.8, 6.5] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 3.4 [1.3, 6.7] | 261 | 261 |  |
| z-image (seen) | family | TPR | 0.4 [0.0, 1.6] | 250 | 250 |  |
| seen fake | role | TPR | 8.1 [6.7, 9.2] | 5,443 | 3,562 | yes |
| unseen fake | role | TPR | 1.9 [1.4, 2.5] | 5,498 | 4,567 | yes |
| seen real | role | FPR | 0.6 [0.4, 0.8] | 5,822 | 5,822 | yes |
| unseen real | role | FPR | 1.5 [1.3, 1.7] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 1.5 [1.3, 1.7] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 0.5 [0.3, 0.7] | 4,273 | 4,273 | yes |
| laion (seen) | source | FPR | 0.8 [0.4, 1.3] | 1,549 | 1,549 | yes |
| computational-photo | hard-negative | FPR | 0.7 [0.2, 1.6] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 2.1 [1.1, 3.1] | 1,006 | 1,006 | yes |
| render | hard-negative | FPR | 0.4 [0.0, 0.8] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 1.5 [0.5, 2.5] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.3 [0.0, 0.8] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 6.7 [5.3, 8.2] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 3.3 [2.2, 4.3] | 1,244 | 1,244 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 1.5 [0.9, 2.4] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 0.9 [0.5, 1.4] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 5.0 [3.6, 6.1] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 6.7 [4.7, 8.6] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 13.6 [9.1, 18.4] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 2.6 [1.9, 3.3] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 0.8 [0.1, 1.6] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 17.0 [14.4, 19.5] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 0.3 [0.0, 0.7] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 0.8 [0.4, 1.3] | 1,549 | 1,549 | yes |
| genimage-sd14-test real | dataset | FPR | 0.5 [0.1, 1.1] | 740 | 740 | yes |
| openfake-core-v2 real | dataset | FPR | 1.1 [1.0, 1.2] | 8,266 | 8,266 | yes |
| 1 JPEG | degradation | TPR | 5.6 [4.7, 6.5] | 3,690 | 3,047 | yes |
| 2 JPEG | degradation | TPR | 4.9 [3.7, 5.8] | 3,589 | 2,995 | yes |
| 3 JPEG | degradation | TPR | 4.5 [3.5, 5.5] | 3,662 | 3,081 | yes |
| blur | degradation | TPR | 4.1 [3.0, 5.0] | 2,773 | 2,386 | yes |
| color | degradation | TPR | 4.7 [3.8, 5.6] | 4,392 | 3,583 | yes |
| crop | degradation | TPR | 3.1 [2.2, 3.8] | 3,236 | 2,755 | yes |
| last JPEG q50-64 | degradation | TPR | 4.1 [3.2, 4.9] | 3,558 | 2,980 | yes |
| last JPEG q65-79 | degradation | TPR | 4.9 [3.9, 5.9] | 3,497 | 2,919 | yes |
| last JPEG q80-95 | degradation | TPR | 5.9 [4.7, 7.0] | 3,886 | 3,206 | yes |
| noise | degradation | TPR | 3.1 [2.2, 3.9] | 3,333 | 2,814 | yes |
| resize | degradation | TPR | 2.8 [2.1, 3.5] | 4,287 | 3,504 | yes |
| screenshot | degradation | TPR | 4.4 [3.2, 5.9] | 1,102 | 1,033 | yes |
| sharpen | degradation | TPR | 4.8 [3.5, 6.2] | 1,198 | 1,115 | yes |
| 1 JPEG | degradation | FPR | 0.9 [0.6, 1.1] | 3,477 | 3,477 | yes |
| 2 JPEG | degradation | FPR | 0.9 [0.7, 1.2] | 3,527 | 3,527 | yes |
| 3 JPEG | degradation | FPR | 1.2 [0.9, 1.4] | 3,551 | 3,551 | yes |
| blur | degradation | FPR | 1.0 [0.7, 1.4] | 2,612 | 2,612 | yes |
| color | degradation | FPR | 1.1 [0.8, 1.3] | 4,165 | 4,165 | yes |
| crop | degradation | FPR | 0.8 [0.5, 1.1] | 3,242 | 3,242 | yes |
| last JPEG q50-64 | degradation | FPR | 0.9 [0.7, 1.2] | 3,466 | 3,466 | yes |
| last JPEG q65-79 | degradation | FPR | 0.9 [0.6, 1.2] | 3,430 | 3,430 | yes |
| last JPEG q80-95 | degradation | FPR | 1.1 [0.9, 1.4] | 3,659 | 3,659 | yes |
| noise | degradation | FPR | 0.6 [0.4, 0.9] | 3,143 | 3,143 | yes |
| resize | degradation | FPR | 0.8 [0.6, 1.0] | 4,279 | 4,279 | yes |
| screenshot | degradation | FPR | 0.9 [0.4, 1.5] | 1,045 | 1,045 | yes |
| sharpen | degradation | FPR | 0.7 [0.2, 1.2] | 1,212 | 1,212 | yes |
