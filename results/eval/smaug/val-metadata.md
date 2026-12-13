## smaug: val, metadata track

Benchmark 1.3.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 82.3 [81.1, 84.2] | 22,114 | 19,062 |
| Macro TPR at 1% FPR, seen families, % | 83.2 [81.8, 84.8] | 16,708 | 14,644 |
| Macro TPR at 1% FPR, unseen families, % | 81.1 [79.6, 83.6] | 16,535 | 15,698 |
| Macro TPR at 0.1% FPR, % | 62.9 [58.6, 67.7] | 22,114 | 19,062 |
| ROC-AUC (main pool) | 0.974 [0.972, 0.976] | 22,255 | 19,109 |
| Balanced accuracy at the threshold | 0.898 [0.891, 0.907] | 22,255 | 19,109 |
| ECE | 0.081 [0.077, 0.085] | 22,255 | 19,109 |
| Brier score | 0.082 [0.078, 0.085] | 22,255 | 19,109 |
| Threshold | 0.813 [0.650, 0.889] | 11,129 | 11,129 |
| ROC-AUC, ntire-2026-robust-aigi | 0.913 [0.904, 0.923] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.937 [0.928, 0.945] | 3,000 | 3,000 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 98.0 [95.4, 100.0] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 69.1 [66.5, 71.9] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 92.7 [89.9, 95.1] | 467 | 461 |  |
| firefly (seen) | family | TPR | 35.5 [30.5, 41.5] | 383 | 383 |  |
| flux (seen) | family | TPR | 91.3 [89.3, 93.4] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 51.5 [44.3, 61.8] | 132 | 132 |  |
| glide (seen) | family | TPR | 51.9 [45.3, 60.4] | 183 | 183 |  |
| got (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 89.4 [87.5, 91.2] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 59.6 [48.9, 70.6] | 94 | 94 |  |
| hidream (seen) | family | TPR | 97.9 [92.3, 100.0] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 70.9 [67.4, 75.4] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 100.0 [100.0, 100.0] | 250 | 250 |  |
| imagen (seen) | family | TPR | 88.0 [82.3, 93.3] | 142 | 142 |  |
| infinity (seen) | family | TPR | 92.4 [86.7, 97.1] | 105 | 105 |  |
| lumina (seen) | family | TPR | 94.9 [91.5, 97.9] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 86.1 [82.4, 89.4] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 82.1 [79.4, 85.6] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 90.5 [84.3, 96.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 43.8 [40.4, 48.6] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 82.2 [76.8, 86.9] | 269 | 269 |  |
| sora (unseen) | family | TPR | 87.5 [83.5, 92.7] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 89.4 [87.1, 91.8] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 85.0 [82.1, 89.2] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 99.2 [97.8, 100.0] | 261 | 261 |  |
| z-image (seen) | family | TPR | 87.2 [82.3, 91.3] | 250 | 250 |  |
| seen fake | role | TPR | 81.0 [79.6, 82.8] | 5,626 | 3,562 | yes |
| unseen fake | role | TPR | 80.1 [78.5, 82.4] | 5,500 | 4,569 | yes |
| seen real | role | FPR | 1.4 [1.3, 1.5] | 6,396 | 6,396 | yes |
| unseen real | role | FPR | 0.4 [0.3, 0.6] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 0.4 [0.3, 0.6] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 1.6 [1.3, 1.8] | 4,691 | 4,691 | yes |
| laion (seen) | source | FPR | 0.9 [0.5, 1.4] | 1,705 | 1,705 | yes |
| computational-photo | hard-negative | FPR | 0.2 [0.0, 0.5] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 0.6 [0.2, 1.1] | 1,272 | 1,272 | yes |
| render | hard-negative | FPR | 0.4 [0.0, 1.3] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.1 [0.0, 0.4] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.8 [0.1, 1.4] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 73.1 [70.3, 76.3] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 72.7 [70.2, 75.3] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 9.1 [7.4, 10.8] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 2.1 [1.4, 3.2] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 81.7 [79.5, 83.9] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 96.4 [94.6, 97.9] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 96.8 [94.2, 98.8] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 82.5 [81.0, 84.6] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 76.4 [73.2, 79.8] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 67.9 [65.5, 70.9] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 80.2 [77.1, 84.0] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 0.9 [0.5, 1.4] | 1,705 | 1,705 | yes |
| genimage-sd14-test real | dataset | FPR | 1.7 [0.9, 2.6] | 768 | 768 | yes |
| openfake-core-v2 real | dataset | FPR | 0.9 [0.8, 1.0] | 8,656 | 8,656 | yes |
