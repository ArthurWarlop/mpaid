## community_forensics: val, metadata track

Benchmark 1.0.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 73.3 [71.7, 74.7] | 22,114 | 19,062 |
| Macro TPR at 1% FPR, seen families, % | 86.0 [84.7, 87.1] | 16,708 | 14,644 |
| Macro TPR at 1% FPR, unseen families, % | 54.1 [51.7, 56.8] | 16,535 | 15,698 |
| Macro TPR at 0.1% FPR, % | 54.8 [50.7, 58.3] | 22,114 | 19,062 |
| ROC-AUC (main pool) | 0.957 [0.954, 0.960] | 22,255 | 19,109 |
| Balanced accuracy at the threshold | 0.827 [0.818, 0.837] | 22,255 | 19,109 |
| ECE | 0.220 [0.216, 0.225] | 22,255 | 19,109 |
| Brier score | 0.196 [0.192, 0.201] | 22,255 | 19,109 |
| Threshold | 0.132 [0.106, 0.162] | 11,129 | 11,129 |
| ROC-AUC, ntire-2026-robust-aigi | 0.813 [0.798, 0.829] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.783 [0.766, 0.800] | 3,000 | 3,000 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 87.1 [81.3, 92.3] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 91.7 [89.6, 93.9] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 43.7 [38.7, 48.7] | 467 | 461 |  |
| firefly (seen) | family | TPR | 80.2 [75.7, 84.1] | 383 | 383 |  |
| flux (seen) | family | TPR | 60.6 [57.0, 64.0] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 74.2 [66.9, 81.7] | 132 | 132 |  |
| glide (seen) | family | TPR | 99.5 [98.2, 100.0] | 183 | 183 |  |
| got (seen) | family | TPR | 97.1 [93.0, 100.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 37.9 [34.5, 41.9] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 78.7 [70.6, 86.8] | 94 | 94 |  |
| hidream (seen) | family | TPR | 63.8 [48.7, 78.0] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 87.3 [83.9, 90.1] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 89.2 [85.2, 93.4] | 250 | 250 |  |
| imagen (seen) | family | TPR | 66.9 [59.2, 74.0] | 142 | 142 |  |
| infinity (seen) | family | TPR | 97.1 [92.9, 100.0] | 105 | 105 |  |
| lumina (seen) | family | TPR | 94.4 [91.0, 97.4] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 84.5 [80.7, 87.4] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 43.6 [39.9, 47.8] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 98.1 [95.0, 100.0] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 61.0 [56.5, 65.3] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 45.4 [38.9, 52.0] | 269 | 269 |  |
| sora (unseen) | family | TPR | 32.5 [26.5, 39.0] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 99.4 [98.9, 99.8] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 45.7 [40.8, 51.3] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 69.7 [64.3, 75.7] | 261 | 261 |  |
| z-image (seen) | family | TPR | 44.8 [38.0, 50.9] | 250 | 250 |  |
| seen fake | role | TPR | 84.2 [82.7, 85.5] | 5,626 | 3,562 | yes |
| unseen fake | role | TPR | 48.2 [45.7, 51.1] | 5,500 | 4,569 | yes |
| seen real | role | FPR | 0.4 [0.3, 0.6] | 6,396 | 6,396 | yes |
| unseen real | role | FPR | 1.8 [1.6, 1.9] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 1.8 [1.6, 1.9] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 0.2 [0.1, 0.4] | 4,691 | 4,691 | yes |
| laion (seen) | source | FPR | 0.9 [0.5, 1.4] | 1,705 | 1,705 | yes |
| computational-photo | hard-negative | FPR | 4.5 [3.0, 7.5] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 3.5 [2.3, 4.8] | 1,272 | 1,272 | yes |
| render | hard-negative | FPR | 5.5 [4.0, 8.1] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 18.2 [14.8, 21.6] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.2 [0.0, 0.5] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.6 [0.1, 1.3] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 51.5 [48.3, 54.3] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 49.5 [47.0, 52.7] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 6.8 [5.4, 8.2] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 3.0 [2.1, 4.1] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 88.0 [85.9, 89.8] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 94.5 [92.3, 96.2] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 100.0 [100.0, 100.0] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 53.0 [50.6, 55.6] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 51.5 [47.6, 55.9] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 96.0 [94.8, 97.0] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 42.5 [38.6, 47.4] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 0.9 [0.5, 1.4] | 1,705 | 1,705 | yes |
| genimage-sd14-test real | dataset | FPR | 0.3 [0.0, 0.7] | 768 | 768 | yes |
| openfake-core-v2 real | dataset | FPR | 1.1 [1.0, 1.1] | 8,656 | 8,656 | yes |
