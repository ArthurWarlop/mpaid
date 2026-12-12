## patchcraft: val, robust track

Benchmark 1.2.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 1.0 [0.7, 1.3] | 21,355 | 18,486 |
| Macro TPR at 1% FPR, seen families, % | 1.1 [0.8, 1.6] | 15,951 | 14,070 |
| Macro TPR at 1% FPR, unseen families, % | 0.8 [0.6, 1.1] | 15,959 | 15,122 |
| Macro TPR at 0.1% FPR, % | 0.1 [0.0, 0.3] | 21,355 | 18,486 |
| ROC-AUC (main pool) | 0.495 [0.487, 0.503] | 21,496 | 18,533 |
| Balanced accuracy at the threshold | 0.499 [0.498, 0.500] | 21,496 | 18,533 |
| ECE | 0.295 [0.288, 0.302] | 21,496 | 18,533 |
| Brier score | 0.364 [0.360, 0.369] | 21,496 | 18,533 |
| Threshold | 0.992 [0.990, 0.994] | 10,555 | 10,555 |
| ROC-AUC, ntire-2026-robust-aigi | 0.510 [0.489, 0.530] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.559 [0.537, 0.580] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 0.0 [0.0, 0.0] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 0.6 [0.1, 1.2] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 0.6 [0.0, 1.6] | 467 | 461 |  |
| firefly (seen) | family | TPR | 0.5 [0.0, 1.3] | 383 | 383 |  |
| flux (seen) | family | TPR | 1.0 [0.4, 1.7] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 0.8 [0.0, 2.5] | 132 | 132 |  |
| got (seen) | family | TPR | 3.8 [0.9, 8.2] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 0.8 [0.3, 1.4] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 0.0 [0.0, 0.0] | 94 | 94 |  |
| hidream (seen) | family | TPR | 0.0 [0.0, 0.0] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 0.3 [0.0, 1.2] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 0.8 [0.0, 2.6] | 250 | 250 |  |
| imagen (seen) | family | TPR | 2.1 [0.0, 4.7] | 142 | 142 |  |
| infinity (seen) | family | TPR | 0.0 [0.0, 0.0] | 105 | 105 |  |
| lumina (seen) | family | TPR | 2.1 [0.5, 4.5] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 0.3 [0.0, 0.8] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 0.8 [0.3, 1.3] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 1.9 [0.0, 5.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 1.9 [0.0, 5.1] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 1.6 [0.8, 2.6] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 0.7 [0.0, 1.9] | 269 | 269 |  |
| sora (unseen) | family | TPR | 0.4 [0.0, 1.3] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 0.4 [0.0, 0.8] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 1.4 [0.5, 2.5] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 1.1 [0.0, 2.6] | 261 | 261 |  |
| z-image (seen) | family | TPR | 0.4 [0.0, 1.3] | 250 | 250 |  |
| seen fake | role | TPR | 0.7 [0.5, 1.0] | 5,443 | 3,562 | yes |
| unseen fake | role | TPR | 0.9 [0.7, 1.2] | 5,498 | 4,567 | yes |
| seen real | role | FPR | 1.3 [1.1, 1.5] | 5,822 | 5,822 | yes |
| unseen real | role | FPR | 0.6 [0.4, 0.8] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 0.6 [0.4, 0.8] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 1.5 [1.3, 1.8] | 4,273 | 4,273 | yes |
| laion (seen) | source | FPR | 0.8 [0.3, 1.2] | 1,549 | 1,549 | yes |
| computational-photo | hard-negative | FPR | 0.3 [0.0, 1.0] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 0.5 [0.1, 1.1] | 1,006 | 1,006 | yes |
| render | hard-negative | FPR | 1.1 [0.4, 1.8] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.8 [0.2, 1.5] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.5 [0.1, 1.2] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.6 [0.1, 1.2] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 0.9 [0.3, 1.4] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 0.6 [0.2, 1.0] | 1,244 | 1,244 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 0.6 [0.2, 1.1] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 0.6 [0.2, 1.0] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 0.5 [0.2, 0.9] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 2.1 [1.0, 3.3] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 0.8 [0.0, 2.1] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 1.0 [0.7, 1.3] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 0.7 [0.1, 1.3] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 0.4 [0.1, 0.8] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 0.8 [0.3, 1.3] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 0.8 [0.3, 1.2] | 1,549 | 1,549 | yes |
| genimage-sd14-test real | dataset | FPR | 0.8 [0.3, 1.5] | 740 | 740 | yes |
| openfake-core-v2 real | dataset | FPR | 1.1 [1.0, 1.1] | 8,266 | 8,266 | yes |
| 1 JPEG | degradation | TPR | 0.7 [0.4, 0.9] | 3,690 | 3,047 | yes |
| 2 JPEG | degradation | TPR | 0.8 [0.6, 1.2] | 3,589 | 2,995 | yes |
| 3 JPEG | degradation | TPR | 1.0 [0.7, 1.3] | 3,662 | 3,081 | yes |
| blur | degradation | TPR | 0.1 [0.0, 0.2] | 2,773 | 2,386 | yes |
| color | degradation | TPR | 0.8 [0.6, 1.2] | 4,392 | 3,583 | yes |
| crop | degradation | TPR | 0.8 [0.5, 1.2] | 3,236 | 2,755 | yes |
| last JPEG q50-64 | degradation | TPR | 0.8 [0.6, 1.2] | 3,558 | 2,980 | yes |
| last JPEG q65-79 | degradation | TPR | 0.6 [0.4, 0.9] | 3,497 | 2,919 | yes |
| last JPEG q80-95 | degradation | TPR | 1.0 [0.7, 1.3] | 3,886 | 3,206 | yes |
| noise | degradation | TPR | 0.9 [0.6, 1.2] | 3,333 | 2,814 | yes |
| resize | degradation | TPR | 0.7 [0.4, 1.0] | 4,287 | 3,504 | yes |
| screenshot | degradation | TPR | 0.3 [0.0, 0.6] | 1,102 | 1,033 | yes |
| sharpen | degradation | TPR | 3.3 [2.2, 4.2] | 1,198 | 1,115 | yes |
| 1 JPEG | degradation | FPR | 1.2 [1.0, 1.5] | 3,477 | 3,477 | yes |
| 2 JPEG | degradation | FPR | 1.1 [0.8, 1.3] | 3,527 | 3,527 | yes |
| 3 JPEG | degradation | FPR | 0.7 [0.5, 0.9] | 3,551 | 3,551 | yes |
| blur | degradation | FPR | 0.0 [0.0, 0.1] | 2,612 | 2,612 | yes |
| color | degradation | FPR | 1.1 [0.8, 1.3] | 4,165 | 4,165 | yes |
| crop | degradation | FPR | 1.3 [1.0, 1.6] | 3,242 | 3,242 | yes |
| last JPEG q50-64 | degradation | FPR | 0.6 [0.4, 0.9] | 3,466 | 3,466 | yes |
| last JPEG q65-79 | degradation | FPR | 0.9 [0.6, 1.2] | 3,430 | 3,430 | yes |
| last JPEG q80-95 | degradation | FPR | 1.4 [1.1, 1.7] | 3,659 | 3,659 | yes |
| noise | degradation | FPR | 0.9 [0.6, 1.1] | 3,143 | 3,143 | yes |
| resize | degradation | FPR | 1.1 [0.8, 1.3] | 4,279 | 4,279 | yes |
| screenshot | degradation | FPR | 1.2 [0.7, 1.9] | 1,045 | 1,045 | yes |
| sharpen | degradation | FPR | 3.4 [2.6, 4.1] | 1,212 | 1,212 | yes |
