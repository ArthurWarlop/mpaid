## bfree: val, metadata track

Benchmark 1.2.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 56.7 [55.3, 58.3] | 22,114 | 19,062 |
| Macro TPR at 1% FPR, seen families, % | 73.1 [71.7, 74.6] | 16,708 | 14,644 |
| Macro TPR at 1% FPR, unseen families, % | 32.0 [30.1, 34.2] | 16,535 | 15,698 |
| Macro TPR at 0.1% FPR, % | 44.1 [40.6, 46.3] | 22,114 | 19,062 |
| ROC-AUC (main pool) | 0.850 [0.843, 0.856] | 22,255 | 19,109 |
| Balanced accuracy at the threshold | 0.742 [0.733, 0.751] | 22,255 | 19,109 |
| ECE | 0.122 [0.117, 0.128] | 22,255 | 19,109 |
| Brier score | 0.169 [0.164, 0.173] | 22,255 | 19,109 |
| Threshold | 0.949 [0.939, 0.955] | 11,129 | 11,129 |
| ROC-AUC, ntire-2026-robust-aigi | 0.796 [0.780, 0.813] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.732 [0.712, 0.751] | 3,000 | 3,000 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 24.5 [17.6, 31.5] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 81.7 [78.3, 84.8] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 37.3 [32.9, 41.9] | 467 | 461 |  |
| firefly (seen) | family | TPR | 86.7 [81.8, 90.4] | 383 | 383 |  |
| flux (seen) | family | TPR | 21.9 [18.9, 25.2] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 14.4 [8.5, 21.2] | 132 | 132 |  |
| glide (seen) | family | TPR | 43.7 [36.8, 51.5] | 183 | 183 |  |
| got (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 9.2 [7.6, 11.0] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 42.6 [32.4, 52.3] | 94 | 94 |  |
| hidream (seen) | family | TPR | 78.7 [67.3, 90.5] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 69.7 [65.2, 74.5] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 96.4 [94.0, 98.7] | 250 | 250 |  |
| imagen (seen) | family | TPR | 21.8 [14.5, 28.9] | 142 | 142 |  |
| infinity (seen) | family | TPR | 95.2 [90.1, 98.9] | 105 | 105 |  |
| lumina (seen) | family | TPR | 90.8 [86.7, 94.7] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 61.2 [56.9, 64.9] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 23.7 [20.8, 26.9] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 99.0 [96.6, 100.0] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 43.0 [38.9, 46.8] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 61.0 [55.0, 66.8] | 269 | 269 |  |
| sora (unseen) | family | TPR | 19.2 [14.2, 24.6] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 99.4 [98.7, 99.9] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 34.5 [30.0, 38.3] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 53.3 [46.9, 59.3] | 261 | 261 |  |
| z-image (seen) | family | TPR | 29.2 [22.9, 34.7] | 250 | 250 |  |
| seen fake | role | TPR | 69.9 [68.1, 71.7] | 5,626 | 3,562 | yes |
| unseen fake | role | TPR | 28.4 [26.7, 30.3] | 5,500 | 4,569 | yes |
| seen real | role | FPR | 0.9 [0.7, 1.1] | 6,396 | 6,396 | yes |
| unseen real | role | FPR | 1.1 [0.9, 1.3] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 1.1 [0.9, 1.3] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 0.4 [0.2, 0.6] | 4,691 | 4,691 | yes |
| laion (seen) | source | FPR | 2.5 [1.8, 3.0] | 1,705 | 1,705 | yes |
| computational-photo | hard-negative | FPR | 0.0 [0.0, 0.5] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 8.3 [6.4, 9.9] | 1,272 | 1,272 | yes |
| render | hard-negative | FPR | 1.5 [0.7, 2.6] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.0 [0.0, 0.0] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.6 [0.0, 1.2] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 39.8 [37.0, 42.5] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 33.1 [30.4, 35.6] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 2.3 [1.6, 3.2] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 0.3 [0.1, 0.6] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 65.7 [62.8, 68.5] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 85.7 [83.7, 87.8] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 100.0 [100.0, 100.0] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 35.3 [33.5, 37.3] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 32.3 [28.7, 35.9] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 86.6 [84.8, 88.3] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 18.9 [15.9, 22.2] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 2.5 [1.8, 3.0] | 1,705 | 1,705 | yes |
| genimage-sd14-test real | dataset | FPR | 0.1 [0.0, 0.4] | 768 | 768 | yes |
| openfake-core-v2 real | dataset | FPR | 0.8 [0.7, 0.9] | 8,656 | 8,656 | yes |
