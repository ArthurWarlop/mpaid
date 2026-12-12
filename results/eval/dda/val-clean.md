## dda: val, clean track

Benchmark 1.2.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 8.9 [7.8, 10.5] | 21,355 | 18,486 |
| Macro TPR at 1% FPR, seen families, % | 11.8 [10.6, 14.0] | 15,951 | 14,070 |
| Macro TPR at 1% FPR, unseen families, % | 4.7 [3.5, 5.9] | 15,959 | 15,122 |
| Macro TPR at 0.1% FPR, % | 2.6 [1.6, 3.5] | 21,355 | 18,486 |
| ROC-AUC (main pool) | 0.664 [0.656, 0.673] | 21,496 | 18,533 |
| Balanced accuracy at the threshold | 0.538 [0.533, 0.545] | 21,496 | 18,533 |
| ECE | 0.208 [0.203, 0.214] | 21,496 | 18,533 |
| Brier score | 0.279 [0.275, 0.283] | 21,496 | 18,533 |
| Threshold | 0.938 [0.928, 0.943] | 10,555 | 10,555 |
| ROC-AUC, ntire-2026-robust-aigi | 0.656 [0.638, 0.677] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.617 [0.595, 0.639] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 14.3 [7.0, 20.8] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 10.9 [8.3, 13.6] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 0.4 [0.0, 1.1] | 467 | 461 |  |
| firefly (seen) | family | TPR | 11.2 [8.2, 14.4] | 383 | 383 |  |
| flux (seen) | family | TPR | 0.6 [0.1, 1.3] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 1.5 [0.0, 3.9] | 132 | 132 |  |
| got (seen) | family | TPR | 1.9 [0.0, 5.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 0.3 [0.1, 0.7] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 1.1 [0.0, 4.8] | 94 | 94 |  |
| hidream (seen) | family | TPR | 0.0 [0.0, 0.0] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 3.8 [2.2, 5.6] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 10.0 [6.2, 15.0] | 250 | 250 |  |
| imagen (seen) | family | TPR | 2.1 [0.0, 4.9] | 142 | 142 |  |
| infinity (seen) | family | TPR | 1.9 [0.0, 7.8] | 105 | 105 |  |
| lumina (seen) | family | TPR | 3.6 [1.4, 6.5] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 9.9 [7.3, 12.8] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 1.5 [0.9, 2.3] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 50.5 [39.4, 60.4] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 13.3 [7.8, 21.8] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 3.3 [2.1, 4.9] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 3.0 [1.1, 5.4] | 269 | 269 |  |
| sora (unseen) | family | TPR | 3.1 [1.2, 5.6] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 46.0 [41.5, 51.0] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 8.8 [6.4, 11.7] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 10.3 [6.6, 14.9] | 261 | 261 |  |
| z-image (seen) | family | TPR | 0.0 [0.0, 1.2] | 250 | 250 |  |
| seen fake | role | TPR | 14.2 [12.8, 16.2] | 5,443 | 3,562 | yes |
| unseen fake | role | TPR | 3.0 [2.4, 3.8] | 5,498 | 4,567 | yes |
| seen real | role | FPR | 0.5 [0.4, 0.7] | 5,822 | 5,822 | yes |
| unseen real | role | FPR | 1.5 [1.4, 1.7] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 1.5 [1.4, 1.7] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 0.4 [0.2, 0.6] | 4,273 | 4,273 | yes |
| laion (seen) | source | FPR | 1.0 [0.5, 1.4] | 1,549 | 1,549 | yes |
| computational-photo | hard-negative | FPR | 0.3 [0.0, 0.8] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 1.6 [0.8, 2.4] | 1,006 | 1,006 | yes |
| render | hard-negative | FPR | 0.0 [0.0, 0.3] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.6 [0.1, 1.3] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.0 [0.0, 0.4] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 13.2 [11.4, 15.3] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 3.4 [2.3, 4.8] | 1,244 | 1,244 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 1.5 [0.9, 2.4] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 0.5 [0.1, 0.9] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 6.3 [5.1, 8.0] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 13.5 [10.9, 17.3] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 25.2 [19.2, 33.5] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 3.9 [3.2, 4.9] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 0.9 [0.3, 1.6] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 33.3 [30.2, 36.7] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 0.1 [0.0, 0.3] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 1.0 [0.5, 1.4] | 1,549 | 1,549 | yes |
| genimage-sd14-test real | dataset | FPR | 0.3 [0.0, 0.7] | 740 | 740 | yes |
| openfake-core-v2 real | dataset | FPR | 1.1 [1.0, 1.1] | 8,266 | 8,266 | yes |
