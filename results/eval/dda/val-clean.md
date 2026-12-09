## dda: val, clean track

Benchmark 1.0.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 10.7 [9.3, 12.2] | 21,355 | 18,486 |
| Macro TPR at 1% FPR, seen families, % | 14.8 [13.0, 16.8] | 15,951 | 14,070 |
| Macro TPR at 1% FPR, unseen families, % | 4.9 [3.9, 6.2] | 15,959 | 15,122 |
| Macro TPR at 0.1% FPR, % | 2.7 [2.0, 3.5] | 21,355 | 18,486 |
| ROC-AUC (main pool) | 0.673 [0.664, 0.681] | 21,496 | 18,533 |
| Balanced accuracy at the threshold | 0.542 [0.537, 0.548] | 21,496 | 18,533 |
| ECE | 0.269 [0.264, 0.274] | 21,496 | 18,533 |
| Brier score | 0.307 [0.303, 0.311] | 21,496 | 18,533 |
| Threshold | 0.950 [0.942, 0.958] | 10,555 | 10,555 |
| ROC-AUC, ntire-2026-robust-aigi | 0.659 [0.639, 0.679] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.636 [0.615, 0.657] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 15.0 [9.5, 22.1] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 15.0 [12.4, 18.1] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 0.4 [0.0, 1.3] | 467 | 461 |  |
| firefly (seen) | family | TPR | 12.3 [9.1, 15.9] | 383 | 383 |  |
| flux (seen) | family | TPR | 1.2 [0.5, 2.0] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 0.8 [0.0, 3.2] | 132 | 132 |  |
| got (seen) | family | TPR | 5.7 [1.0, 9.8] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 0.5 [0.2, 0.9] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 7.4 [2.1, 12.8] | 94 | 94 |  |
| hidream (seen) | family | TPR | 0.0 [0.0, 4.4] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 5.4 [3.3, 7.3] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 10.4 [6.8, 14.9] | 250 | 250 |  |
| imagen (seen) | family | TPR | 2.1 [0.0, 5.0] | 142 | 142 |  |
| infinity (seen) | family | TPR | 10.5 [5.3, 19.3] | 105 | 105 |  |
| lumina (seen) | family | TPR | 5.6 [2.6, 9.3] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 11.9 [8.9, 14.7] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 1.3 [0.7, 2.0] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 62.9 [52.4, 72.3] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 20.0 [12.4, 28.1] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 4.3 [2.7, 5.9] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 4.5 [2.1, 7.1] | 269 | 269 |  |
| sora (unseen) | family | TPR | 4.7 [2.5, 7.7] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 43.0 [38.6, 47.1] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 10.0 [7.5, 12.7] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 8.0 [4.6, 11.9] | 261 | 261 |  |
| z-image (seen) | family | TPR | 1.2 [0.0, 2.8] | 250 | 250 |  |
| seen fake | role | TPR | 15.5 [13.9, 17.2] | 5,443 | 3,562 | yes |
| unseen fake | role | TPR | 3.4 [2.8, 4.1] | 5,498 | 4,567 | yes |
| seen real | role | FPR | 0.5 [0.4, 0.7] | 5,822 | 5,822 | yes |
| unseen real | role | FPR | 1.6 [1.3, 1.7] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 1.6 [1.3, 1.7] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 0.3 [0.2, 0.5] | 4,273 | 4,273 | yes |
| laion (seen) | source | FPR | 1.2 [0.7, 1.7] | 1,549 | 1,549 | yes |
| computational-photo | hard-negative | FPR | 0.5 [0.0, 1.1] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 1.1 [0.6, 2.1] | 1,006 | 1,006 | yes |
| render | hard-negative | FPR | 0.0 [0.0, 0.3] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.8 [0.3, 1.4] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.2 [0.0, 0.5] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 13.9 [11.7, 16.0] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 3.5 [2.5, 4.7] | 1,244 | 1,244 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 1.5 [1.0, 2.3] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 0.3 [0.1, 0.7] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 9.5 [7.9, 11.2] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 19.8 [16.2, 23.6] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 24.4 [18.5, 30.3] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 4.5 [3.7, 5.4] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 1.3 [0.5, 2.4] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 31.8 [28.5, 35.1] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 0.0 [0.0, 0.0] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 1.2 [0.7, 1.7] | 1,549 | 1,549 | yes |
| genimage-sd14-test real | dataset | FPR | 0.1 [0.0, 0.4] | 740 | 740 | yes |
| openfake-core-v2 real | dataset | FPR | 1.0 [0.9, 1.1] | 8,266 | 8,266 | yes |
