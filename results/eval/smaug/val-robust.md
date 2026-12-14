## smaug: val, robust track

Benchmark 1.4.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 29.8 [27.1, 33.5] | 21,355 | 18,486 |
| Macro TPR at 1% FPR, seen families, % | 31.4 [28.7, 35.7] | 15,951 | 14,070 |
| Macro TPR at 1% FPR, unseen families, % | 27.6 [24.8, 31.2] | 15,959 | 15,122 |
| Macro TPR at 0.1% FPR, % | 10.7 [8.5, 13.3] | 21,355 | 18,486 |
| ROC-AUC (main pool) | 0.860 [0.855, 0.865] | 21,496 | 18,533 |
| Balanced accuracy at the threshold | 0.621 [0.610, 0.637] | 21,496 | 18,533 |
| ECE | 0.280 [0.274, 0.286] | 21,496 | 18,533 |
| Brier score | 0.277 [0.271, 0.283] | 21,496 | 18,533 |
| Threshold | 0.997 [0.993, 0.998] | 10,555 | 10,555 |
| ROC-AUC, ntire-2026-robust-aigi | 0.812 [0.798, 0.827] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.876 [0.863, 0.889] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 22.4 [15.3, 29.9] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 30.2 [26.5, 34.7] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 46.0 [41.0, 50.6] | 467 | 461 |  |
| firefly (seen) | family | TPR | 15.7 [11.7, 20.1] | 383 | 383 |  |
| flux (seen) | family | TPR | 28.3 [24.9, 33.6] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 9.1 [4.1, 14.9] | 132 | 132 |  |
| got (seen) | family | TPR | 59.0 [49.5, 69.2] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 30.2 [27.0, 35.9] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 16.0 [8.7, 23.6] | 94 | 94 |  |
| hidream (seen) | family | TPR | 59.6 [45.0, 73.6] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 8.5 [6.3, 12.3] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 76.0 [70.8, 82.9] | 250 | 250 |  |
| imagen (seen) | family | TPR | 17.6 [11.1, 29.0] | 142 | 142 |  |
| infinity (seen) | family | TPR | 20.0 [13.1, 28.0] | 105 | 105 |  |
| lumina (seen) | family | TPR | 47.7 [40.8, 56.6] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 12.0 [9.1, 15.4] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 16.8 [14.2, 19.7] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 23.8 [14.7, 33.3] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 58.1 [49.3, 68.6] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 12.2 [9.6, 15.3] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 27.5 [22.5, 35.7] | 269 | 269 |  |
| sora (unseen) | family | TPR | 34.9 [28.7, 43.5] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 13.4 [10.9, 17.2] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 26.0 [21.9, 30.6] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 50.6 [43.6, 57.8] | 261 | 261 |  |
| z-image (seen) | family | TPR | 29.2 [23.3, 36.2] | 250 | 250 |  |
| seen fake | role | TPR | 24.8 [22.5, 28.2] | 5,443 | 3,562 | yes |
| unseen fake | role | TPR | 25.6 [23.1, 28.8] | 5,498 | 4,567 | yes |
| seen real | role | FPR | 0.5 [0.4, 0.7] | 5,822 | 5,822 | yes |
| unseen real | role | FPR | 1.6 [1.4, 1.8] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 1.6 [1.4, 1.8] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 0.5 [0.3, 0.7] | 4,273 | 4,273 | yes |
| laion (seen) | source | FPR | 0.6 [0.2, 1.0] | 1,549 | 1,549 | yes |
| computational-photo | hard-negative | FPR | 1.8 [0.8, 3.1] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 1.4 [0.8, 2.6] | 1,006 | 1,006 | yes |
| render | hard-negative | FPR | 1.1 [0.4, 1.9] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 1.2 [0.5, 1.9] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 1.4 [0.7, 2.3] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.9 [0.3, 2.0] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 15.6 [13.3, 18.9] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 28.2 [25.1, 33.6] | 1,244 | 1,244 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 0.9 [0.4, 1.5] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 0.5 [0.2, 1.0] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 24.5 [21.9, 29.5] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 40.4 [34.7, 46.5] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 13.6 [8.7, 19.8] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 30.2 [27.6, 33.7] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 18.6 [15.6, 23.3] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 15.2 [13.0, 18.0] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 15.2 [12.4, 18.3] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 0.6 [0.2, 1.0] | 1,549 | 1,549 | yes |
| genimage-sd14-test real | dataset | FPR | 0.0 [0.0, 0.3] | 740 | 740 | yes |
| openfake-core-v2 real | dataset | FPR | 1.2 [1.1, 1.2] | 8,266 | 8,266 | yes |
| 1 JPEG | degradation | TPR | 31.6 [29.1, 35.5] | 3,690 | 3,047 | yes |
| 2 JPEG | degradation | TPR | 21.9 [19.5, 25.2] | 3,589 | 2,995 | yes |
| 3 JPEG | degradation | TPR | 21.9 [19.4, 25.1] | 3,662 | 3,081 | yes |
| blur | degradation | TPR | 23.7 [21.2, 27.0] | 2,773 | 2,386 | yes |
| color | degradation | TPR | 24.3 [21.5, 27.7] | 4,392 | 3,583 | yes |
| crop | degradation | TPR | 24.4 [21.5, 27.6] | 3,236 | 2,755 | yes |
| last JPEG q50-64 | degradation | TPR | 18.2 [15.9, 21.3] | 3,558 | 2,980 | yes |
| last JPEG q65-79 | degradation | TPR | 22.4 [19.9, 25.8] | 3,497 | 2,919 | yes |
| last JPEG q80-95 | degradation | TPR | 34.0 [31.2, 37.8] | 3,886 | 3,206 | yes |
| noise | degradation | TPR | 20.0 [17.5, 23.1] | 3,333 | 2,814 | yes |
| resize | degradation | TPR | 25.7 [23.3, 29.5] | 4,287 | 3,504 | yes |
| screenshot | degradation | TPR | 20.2 [17.9, 24.0] | 1,102 | 1,033 | yes |
| sharpen | degradation | TPR | 25.1 [22.3, 30.1] | 1,198 | 1,115 | yes |
| 1 JPEG | degradation | FPR | 2.6 [2.3, 2.7] | 3,477 | 3,477 | yes |
| 2 JPEG | degradation | FPR | 0.3 [0.2, 0.5] | 3,527 | 3,527 | yes |
| 3 JPEG | degradation | FPR | 0.1 [0.0, 0.3] | 3,551 | 3,551 | yes |
| blur | degradation | FPR | 0.7 [0.4, 1.0] | 2,612 | 2,612 | yes |
| color | degradation | FPR | 1.1 [0.9, 1.4] | 4,165 | 4,165 | yes |
| crop | degradation | FPR | 0.2 [0.1, 0.4] | 3,242 | 3,242 | yes |
| last JPEG q50-64 | degradation | FPR | 0.0 [0.0, 0.1] | 3,466 | 3,466 | yes |
| last JPEG q65-79 | degradation | FPR | 0.0 [0.0, 0.1] | 3,430 | 3,430 | yes |
| last JPEG q80-95 | degradation | FPR | 2.8 [2.7, 2.9] | 3,659 | 3,659 | yes |
| noise | degradation | FPR | 1.0 [0.7, 1.3] | 3,143 | 3,143 | yes |
| resize | degradation | FPR | 0.5 [0.3, 0.7] | 4,279 | 4,279 | yes |
| screenshot | degradation | FPR | 0.1 [0.0, 0.4] | 1,045 | 1,045 | yes |
| sharpen | degradation | FPR | 1.5 [0.8, 2.1] | 1,212 | 1,212 | yes |
