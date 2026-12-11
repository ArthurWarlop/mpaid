## bfree: val, robust track

Benchmark 1.1.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 6.8 [6.0, 7.6] | 21,355 | 18,486 |
| Macro TPR at 1% FPR, seen families, % | 9.6 [8.4, 10.9] | 15,951 | 14,070 |
| Macro TPR at 1% FPR, unseen families, % | 2.8 [2.1, 3.4] | 15,959 | 15,122 |
| Macro TPR at 0.1% FPR, % | 2.3 [1.5, 3.0] | 21,355 | 18,486 |
| ROC-AUC (main pool) | 0.561 [0.552, 0.569] | 21,496 | 18,533 |
| Balanced accuracy at the threshold | 0.519 [0.516, 0.522] | 21,496 | 18,533 |
| ECE | 0.333 [0.326, 0.339] | 21,496 | 18,533 |
| Brier score | 0.373 [0.368, 0.378] | 21,496 | 18,533 |
| Threshold | 0.979 [0.976, 0.982] | 10,555 | 10,555 |
| ROC-AUC, ntire-2026-robust-aigi | 0.559 [0.537, 0.580] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.535 [0.512, 0.557] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 5.4 [2.0, 9.7] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 9.1 [7.1, 11.4] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 0.6 [0.0, 1.5] | 467 | 461 |  |
| firefly (seen) | family | TPR | 9.1 [5.9, 12.1] | 383 | 383 |  |
| flux (seen) | family | TPR | 1.5 [0.6, 2.3] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 0.8 [0.0, 2.5] | 132 | 132 |  |
| got (seen) | family | TPR | 8.6 [3.7, 14.6] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 1.4 [0.7, 2.0] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 3.2 [0.0, 7.3] | 94 | 94 |  |
| hidream (seen) | family | TPR | 2.1 [0.0, 7.7] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 2.4 [1.1, 3.7] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 6.0 [3.4, 9.2] | 250 | 250 |  |
| imagen (seen) | family | TPR | 0.7 [0.0, 3.0] | 142 | 142 |  |
| infinity (seen) | family | TPR | 2.9 [0.0, 6.7] | 105 | 105 |  |
| lumina (seen) | family | TPR | 10.3 [5.6, 14.8] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 4.3 [2.8, 5.9] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 0.9 [0.4, 1.4] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 46.7 [37.2, 56.7] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 17.1 [10.0, 24.8] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 2.8 [1.6, 4.0] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 1.1 [0.0, 2.6] | 269 | 269 |  |
| sora (unseen) | family | TPR | 5.1 [2.6, 8.0] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 13.4 [11.1, 16.2] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 4.5 [2.7, 6.2] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 5.4 [2.6, 8.3] | 261 | 261 |  |
| z-image (seen) | family | TPR | 2.0 [0.4, 3.7] | 250 | 250 |  |
| seen fake | role | TPR | 7.5 [6.6, 8.4] | 5,443 | 3,562 | yes |
| unseen fake | role | TPR | 2.2 [1.7, 2.6] | 5,498 | 4,567 | yes |
| seen real | role | FPR | 1.1 [1.0, 1.3] | 5,822 | 5,822 | yes |
| unseen real | role | FPR | 0.8 [0.6, 1.0] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 0.8 [0.6, 1.0] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 1.1 [0.9, 1.3] | 4,273 | 4,273 | yes |
| laion (seen) | source | FPR | 1.2 [0.7, 1.7] | 1,549 | 1,549 | yes |
| computational-photo | hard-negative | FPR | 2.8 [1.6, 4.2] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 3.1 [1.9, 4.2] | 1,006 | 1,006 | yes |
| render | hard-negative | FPR | 0.5 [0.0, 1.1] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 1.3 [0.6, 2.2] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.4] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.5 [0.0, 1.1] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 5.2 [4.0, 6.5] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 3.4 [2.3, 4.5] | 1,244 | 1,244 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 1.9 [1.2, 2.7] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 1.4 [0.8, 2.2] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 6.0 [4.8, 7.2] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 15.4 [12.4, 18.6] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 20.4 [15.6, 25.4] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 2.9 [2.4, 3.4] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 2.1 [1.1, 3.1] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 8.6 [6.8, 10.6] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 0.3 [0.0, 0.6] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 1.2 [0.7, 1.7] | 1,549 | 1,549 | yes |
| genimage-sd14-test real | dataset | FPR | 1.2 [0.5, 2.0] | 740 | 740 | yes |
| openfake-core-v2 real | dataset | FPR | 0.9 [0.8, 1.0] | 8,266 | 8,266 | yes |
| 1 JPEG | degradation | TPR | 5.4 [4.5, 6.3] | 3,690 | 3,047 | yes |
| 2 JPEG | degradation | TPR | 4.7 [3.9, 5.5] | 3,589 | 2,995 | yes |
| 3 JPEG | degradation | TPR | 4.4 [3.8, 5.2] | 3,662 | 3,081 | yes |
| blur | degradation | TPR | 4.5 [3.6, 5.5] | 2,773 | 2,386 | yes |
| color | degradation | TPR | 4.3 [3.6, 5.1] | 4,392 | 3,583 | yes |
| crop | degradation | TPR | 4.5 [3.7, 5.3] | 3,236 | 2,755 | yes |
| last JPEG q50-64 | degradation | TPR | 4.4 [3.7, 5.2] | 3,558 | 2,980 | yes |
| last JPEG q65-79 | degradation | TPR | 4.9 [4.2, 5.7] | 3,497 | 2,919 | yes |
| last JPEG q80-95 | degradation | TPR | 5.1 [4.2, 5.9] | 3,886 | 3,206 | yes |
| noise | degradation | TPR | 3.9 [3.2, 4.6] | 3,333 | 2,814 | yes |
| resize | degradation | TPR | 3.5 [2.8, 4.1] | 4,287 | 3,504 | yes |
| screenshot | degradation | TPR | 3.2 [2.2, 4.2] | 1,102 | 1,033 | yes |
| sharpen | degradation | TPR | 2.9 [1.9, 3.9] | 1,198 | 1,115 | yes |
| 1 JPEG | degradation | FPR | 0.7 [0.4, 0.9] | 3,477 | 3,477 | yes |
| 2 JPEG | degradation | FPR | 1.0 [0.7, 1.3] | 3,527 | 3,527 | yes |
| 3 JPEG | degradation | FPR | 1.3 [1.0, 1.6] | 3,551 | 3,551 | yes |
| blur | degradation | FPR | 1.4 [1.0, 1.7] | 2,612 | 2,612 | yes |
| color | degradation | FPR | 1.0 [0.7, 1.2] | 4,165 | 4,165 | yes |
| crop | degradation | FPR | 1.2 [0.9, 1.6] | 3,242 | 3,242 | yes |
| last JPEG q50-64 | degradation | FPR | 0.8 [0.5, 1.0] | 3,466 | 3,466 | yes |
| last JPEG q65-79 | degradation | FPR | 0.9 [0.7, 1.2] | 3,430 | 3,430 | yes |
| last JPEG q80-95 | degradation | FPR | 1.3 [1.0, 1.6] | 3,659 | 3,659 | yes |
| noise | degradation | FPR | 0.7 [0.4, 1.0] | 3,143 | 3,143 | yes |
| resize | degradation | FPR | 0.9 [0.6, 1.1] | 4,279 | 4,279 | yes |
| screenshot | degradation | FPR | 0.8 [0.3, 1.3] | 1,045 | 1,045 | yes |
| sharpen | degradation | FPR | 0.6 [0.2, 1.1] | 1,212 | 1,212 | yes |
