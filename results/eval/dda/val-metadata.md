## dda: val, metadata track

Benchmark 1.0.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 62.6 [59.8, 64.6] | 22,114 | 19,062 |
| Macro TPR at 1% FPR, seen families, % | 70.5 [68.0, 72.7] | 16,708 | 14,644 |
| Macro TPR at 1% FPR, unseen families, % | 50.8 [47.4, 52.8] | 16,535 | 15,698 |
| Macro TPR at 0.1% FPR, % | 41.8 [38.2, 45.6] | 22,114 | 19,062 |
| ROC-AUC (main pool) | 0.929 [0.926, 0.933] | 22,255 | 19,109 |
| Balanced accuracy at the threshold | 0.792 [0.779, 0.802] | 22,255 | 19,109 |
| ECE | 0.042 [0.038, 0.046] | 22,255 | 19,109 |
| Brier score | 0.107 [0.104, 0.110] | 22,255 | 19,109 |
| Threshold | 0.963 [0.958, 0.969] | 11,129 | 11,129 |
| ROC-AUC, ntire-2026-robust-aigi | 0.790 [0.774, 0.805] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.801 [0.785, 0.818] | 3,000 | 3,000 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 76.2 [68.3, 82.4] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 68.6 [64.4, 72.2] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 62.7 [56.8, 67.2] | 467 | 461 |  |
| firefly (seen) | family | TPR | 66.1 [61.4, 72.1] | 383 | 383 |  |
| flux (seen) | family | TPR | 43.2 [39.5, 46.9] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 52.3 [43.4, 60.7] | 132 | 132 |  |
| glide (seen) | family | TPR | 23.5 [18.0, 30.9] | 183 | 183 |  |
| got (seen) | family | TPR | 91.4 [84.7, 96.3] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 21.8 [18.9, 24.5] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 61.7 [52.4, 72.4] | 94 | 94 |  |
| hidream (seen) | family | TPR | 51.1 [34.1, 66.7] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 78.7 [74.6, 82.1] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 90.8 [86.4, 94.6] | 250 | 250 |  |
| imagen (seen) | family | TPR | 46.5 [37.9, 54.7] | 142 | 142 |  |
| infinity (seen) | family | TPR | 86.7 [79.1, 92.9] | 105 | 105 |  |
| lumina (seen) | family | TPR | 71.8 [66.0, 78.6] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 68.5 [64.4, 72.9] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 76.8 [73.0, 79.8] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 93.3 [87.8, 97.9] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 92.4 [85.9, 96.7] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 33.2 [28.6, 37.9] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 58.0 [51.2, 64.3] | 269 | 269 |  |
| sora (unseen) | family | TPR | 13.3 [8.8, 17.6] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 93.6 [91.5, 95.1] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 50.0 [45.1, 54.4] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 63.2 [56.7, 69.3] | 261 | 261 |  |
| z-image (seen) | family | TPR | 42.8 [36.6, 49.0] | 250 | 250 |  |
| seen fake | role | TPR | 69.6 [67.2, 71.6] | 5,626 | 3,562 | yes |
| unseen fake | role | TPR | 49.0 [46.1, 51.3] | 5,500 | 4,569 | yes |
| seen real | role | FPR | 0.1 [0.0, 0.2] | 6,396 | 6,396 | yes |
| unseen real | role | FPR | 2.2 [2.1, 2.3] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 2.2 [2.1, 2.3] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 0.0 [0.0, 0.1] | 4,691 | 4,691 | yes |
| laion (seen) | source | FPR | 0.2 [0.1, 0.5] | 1,705 | 1,705 | yes |
| computational-photo | hard-negative | FPR | 0.5 [0.0, 1.1] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 0.9 [0.5, 1.5] | 1,272 | 1,272 | yes |
| render | hard-negative | FPR | 2.7 [1.5, 3.8] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 1.0 [0.3, 1.8] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.0 [0.0, 0.0] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 34.0 [31.5, 36.6] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 32.4 [29.6, 34.9] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 3.1 [2.2, 4.0] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 0.1 [0.0, 0.3] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 71.9 [68.4, 74.9] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 84.0 [80.0, 87.3] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 91.6 [87.6, 94.6] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 44.2 [41.2, 46.2] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 40.8 [36.0, 45.2] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 77.1 [74.9, 79.5] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 81.3 [77.6, 84.4] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 0.2 [0.1, 0.5] | 1,705 | 1,705 | yes |
| genimage-sd14-test real | dataset | FPR | 0.1 [0.0, 0.4] | 768 | 768 | yes |
| openfake-core-v2 real | dataset | FPR | 1.2 [1.2, 1.3] | 8,656 | 8,656 | yes |
