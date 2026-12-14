## smaug: val, clean track

Benchmark 1.4.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 51.1 [49.7, 53.3] | 21,355 | 18,486 |
| Macro TPR at 1% FPR, seen families, % | 55.5 [53.5, 58.1] | 15,951 | 14,070 |
| Macro TPR at 1% FPR, unseen families, % | 45.1 [43.3, 47.6] | 15,959 | 15,122 |
| Macro TPR at 0.1% FPR, % | 41.8 [39.3, 45.0] | 21,355 | 18,486 |
| ROC-AUC (main pool) | 0.888 [0.884, 0.893] | 21,496 | 18,533 |
| Balanced accuracy at the threshold | 0.717 [0.710, 0.727] | 21,496 | 18,533 |
| ECE | 0.194 [0.188, 0.199] | 21,496 | 18,533 |
| Brier score | 0.201 [0.195, 0.206] | 21,496 | 18,533 |
| Threshold | 1.000 [1.000, 1.000] | 10,555 | 10,555 |
| ROC-AUC, ntire-2026-robust-aigi | 0.861 [0.847, 0.873] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.929 [0.919, 0.938] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 60.5 [52.7, 68.4] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 51.2 [48.5, 54.3] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 62.3 [58.1, 67.8] | 467 | 461 |  |
| firefly (seen) | family | TPR | 27.7 [23.6, 32.6] | 383 | 383 |  |
| flux (seen) | family | TPR | 44.1 [40.8, 47.8] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 18.9 [12.9, 27.1] | 132 | 132 |  |
| got (seen) | family | TPR | 86.7 [80.2, 92.9] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 51.0 [47.8, 54.2] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 27.7 [18.4, 37.2] | 94 | 94 |  |
| hidream (seen) | family | TPR | 85.1 [73.8, 94.9] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 20.6 [17.5, 24.7] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 98.0 [96.3, 99.6] | 250 | 250 |  |
| imagen (seen) | family | TPR | 43.7 [36.1, 53.0] | 142 | 142 |  |
| infinity (seen) | family | TPR | 48.6 [38.9, 59.0] | 105 | 105 |  |
| lumina (seen) | family | TPR | 79.5 [74.4, 85.3] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 39.7 [35.9, 43.9] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 24.9 [22.1, 28.0] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 47.6 [37.9, 59.2] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 92.4 [86.1, 97.2] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 19.0 [16.0, 22.4] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 40.1 [34.1, 46.2] | 269 | 269 |  |
| sora (unseen) | family | TPR | 65.1 [59.6, 71.7] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 55.3 [51.2, 59.2] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 36.7 [32.8, 41.5] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 72.0 [66.9, 78.1] | 261 | 261 |  |
| z-image (seen) | family | TPR | 41.6 [34.9, 47.7] | 250 | 250 |  |
| seen fake | role | TPR | 48.8 [47.1, 51.0] | 5,443 | 3,562 | yes |
| unseen fake | role | TPR | 40.1 [38.6, 42.3] | 5,498 | 4,567 | yes |
| seen real | role | FPR | 0.2 [0.1, 0.4] | 5,822 | 5,822 | yes |
| unseen real | role | FPR | 1.9 [1.8, 2.1] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 1.9 [1.8, 2.1] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 0.3 [0.2, 0.5] | 4,273 | 4,273 | yes |
| laion (seen) | source | FPR | 0.1 [0.0, 0.3] | 1,549 | 1,549 | yes |
| computational-photo | hard-negative | FPR | 0.5 [0.0, 1.1] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 1.9 [1.1, 2.8] | 1,006 | 1,006 | yes |
| render | hard-negative | FPR | 0.3 [0.0, 0.8] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.4 [0.0, 1.0] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.0 [0.0, 0.0] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 32.6 [30.0, 35.3] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 43.2 [40.3, 46.4] | 1,244 | 1,244 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 1.5 [0.9, 2.2] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 0.2 [0.0, 0.5] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 46.4 [44.1, 49.2] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 71.0 [66.2, 76.5] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 58.4 [51.0, 64.8] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 46.9 [45.3, 49.0] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 37.2 [33.8, 41.1] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 42.8 [40.0, 45.5] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 20.6 [17.9, 23.9] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 0.1 [0.0, 0.3] | 1,549 | 1,549 | yes |
| genimage-sd14-test real | dataset | FPR | 0.3 [0.0, 0.8] | 740 | 740 | yes |
| openfake-core-v2 real | dataset | FPR | 1.2 [1.2, 1.3] | 8,266 | 8,266 | yes |
