## nonescape_mini: val, clean track

Benchmark 1.4.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 32.3 [29.0, 34.3] | 21,355 | 18,486 |
| Macro TPR at 1% FPR, seen families, % | 37.3 [33.5, 39.6] | 15,951 | 14,070 |
| Macro TPR at 1% FPR, unseen families, % | 25.4 [22.2, 27.5] | 15,959 | 15,122 |
| Macro TPR at 0.1% FPR, % | 10.5 [7.9, 16.8] | 21,355 | 18,486 |
| ROC-AUC (main pool) | 0.813 [0.807, 0.820] | 21,496 | 18,533 |
| Balanced accuracy at the threshold | 0.616 [0.603, 0.624] | 21,496 | 18,533 |
| ECE | 0.285 [0.278, 0.292] | 21,496 | 18,533 |
| Brier score | 0.282 [0.276, 0.289] | 21,496 | 18,533 |
| Threshold | 0.843 [0.818, 0.878] | 10,555 | 10,555 |
| ROC-AUC, ntire-2026-robust-aigi | 0.691 [0.673, 0.711] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.735 [0.717, 0.754] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 17.7 [11.2, 24.5] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 32.2 [27.6, 35.5] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 36.0 [30.8, 40.5] | 467 | 461 |  |
| firefly (seen) | family | TPR | 23.8 [19.2, 28.9] | 383 | 383 |  |
| flux (seen) | family | TPR | 29.7 [25.5, 33.6] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 18.2 [11.2, 25.2] | 132 | 132 |  |
| got (seen) | family | TPR | 82.9 [74.5, 90.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 21.0 [17.5, 23.7] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 17.0 [9.5, 25.8] | 94 | 94 |  |
| hidream (seen) | family | TPR | 61.7 [47.1, 76.1] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 14.5 [11.2, 17.2] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 53.2 [45.2, 58.8] | 250 | 250 |  |
| imagen (seen) | family | TPR | 15.5 [9.2, 21.2] | 142 | 142 |  |
| infinity (seen) | family | TPR | 36.2 [26.7, 46.0] | 105 | 105 |  |
| lumina (seen) | family | TPR | 55.9 [47.2, 63.5] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 21.8 [18.0, 25.2] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 10.7 [7.9, 12.6] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 50.5 [39.6, 60.2] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 81.0 [70.7, 88.0] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 14.0 [11.3, 16.7] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 23.8 [17.7, 29.2] | 269 | 269 |  |
| sora (unseen) | family | TPR | 36.1 [29.1, 42.2] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 6.9 [5.2, 8.5] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 31.7 [25.8, 35.4] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 44.4 [38.3, 50.8] | 261 | 261 |  |
| z-image (seen) | family | TPR | 18.8 [13.9, 24.0] | 250 | 250 |  |
| seen fake | role | TPR | 26.9 [24.1, 28.9] | 5,443 | 3,562 | yes |
| unseen fake | role | TPR | 21.7 [19.0, 23.4] | 5,498 | 4,567 | yes |
| seen real | role | FPR | 1.4 [1.2, 1.5] | 5,822 | 5,822 | yes |
| unseen real | role | FPR | 0.5 [0.3, 0.7] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 0.5 [0.3, 0.7] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 1.0 [0.7, 1.2] | 4,273 | 4,273 | yes |
| laion (seen) | source | FPR | 2.5 [1.9, 3.2] | 1,549 | 1,549 | yes |
| computational-photo | hard-negative | FPR | 0.0 [0.0, 0.0] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 2.2 [1.2, 3.3] | 1,006 | 1,006 | yes |
| render | hard-negative | FPR | 0.8 [0.1, 1.5] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 1.2 [0.5, 1.9] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 2.3 [1.2, 3.6] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 23.2 [19.3, 25.8] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 23.2 [19.7, 25.5] | 1,244 | 1,244 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 4.5 [3.1, 5.7] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 1.6 [1.0, 2.3] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 31.6 [27.5, 34.6] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 62.3 [55.7, 67.9] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 6.0 [3.6, 9.2] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 26.6 [23.6, 28.4] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 18.1 [14.9, 20.8] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 12.5 [10.3, 14.3] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 7.7 [5.2, 9.7] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 2.5 [1.9, 3.2] | 1,549 | 1,549 | yes |
| genimage-sd14-test real | dataset | FPR | 0.3 [0.0, 0.7] | 740 | 740 | yes |
| openfake-core-v2 real | dataset | FPR | 0.8 [0.6, 0.9] | 8,266 | 8,266 | yes |
