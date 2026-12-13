## fsd: val, metadata track

Benchmark 1.3.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 50.1 [46.8, 53.9] | 22,114 | 19,062 |
| Macro TPR at 1% FPR, seen families, % | 61.5 [58.0, 65.7] | 16,708 | 14,644 |
| Macro TPR at 1% FPR, unseen families, % | 32.9 [29.7, 35.9] | 16,535 | 15,698 |
| Macro TPR at 0.1% FPR, % | 12.4 [3.4, 15.2] | 22,114 | 19,062 |
| ROC-AUC (main pool) | 0.918 [0.914, 0.922] | 22,255 | 19,109 |
| Balanced accuracy at the threshold | 0.722 [0.704, 0.741] | 22,255 | 19,109 |
| ECE | 0.108 [0.104, 0.112] | 22,255 | 19,109 |
| Brier score | 0.111 [0.109, 0.113] | 22,255 | 19,109 |
| Threshold | 0.852 [0.841, 0.862] | 11,129 | 11,129 |
| ROC-AUC, ntire-2026-robust-aigi | 0.539 [0.520, 0.558] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.711 [0.693, 0.730] | 3,000 | 3,000 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 15.0 [9.6, 21.5] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 42.3 [36.5, 49.4] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 26.3 [21.8, 31.4] | 467 | 461 |  |
| firefly (seen) | family | TPR | 67.9 [63.4, 72.6] | 383 | 383 |  |
| flux (seen) | family | TPR | 44.4 [40.0, 49.7] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 95.5 [88.9, 98.8] | 132 | 132 |  |
| glide (seen) | family | TPR | 97.8 [95.8, 100.0] | 183 | 183 |  |
| got (seen) | family | TPR | 86.7 [79.8, 94.3] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 62.8 [57.5, 67.8] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 20.2 [11.6, 28.7] | 94 | 94 |  |
| hidream (seen) | family | TPR | 61.7 [47.9, 76.3] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 33.3 [28.4, 38.4] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 39.6 [34.0, 46.1] | 250 | 250 |  |
| imagen (seen) | family | TPR | 49.3 [39.4, 60.2] | 142 | 142 |  |
| infinity (seen) | family | TPR | 62.9 [52.5, 74.0] | 105 | 105 |  |
| lumina (seen) | family | TPR | 58.5 [50.5, 67.4] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 49.0 [42.8, 55.7] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 45.2 [39.4, 50.9] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 79.0 [68.4, 86.5] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 87.6 [80.0, 94.4] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 12.1 [9.9, 15.2] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 13.4 [8.6, 19.5] | 269 | 269 |  |
| sora (unseen) | family | TPR | 34.9 [28.2, 42.2] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 67.1 [63.5, 71.3] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 12.7 [10.0, 16.2] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 11.1 [7.0, 15.5] | 261 | 261 |  |
| z-image (seen) | family | TPR | 57.6 [51.0, 64.1] | 250 | 250 |  |
| seen fake | role | TPR | 54.6 [50.9, 58.9] | 5,626 | 3,562 | yes |
| unseen fake | role | TPR | 36.1 [32.5, 39.3] | 5,500 | 4,569 | yes |
| seen real | role | FPR | 1.1 [0.9, 1.2] | 6,396 | 6,396 | yes |
| unseen real | role | FPR | 0.8 [0.7, 1.1] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 0.8 [0.7, 1.1] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 0.2 [0.1, 0.3] | 4,691 | 4,691 | yes |
| laion (seen) | source | FPR | 3.7 [2.9, 4.1] | 1,705 | 1,705 | yes |
| computational-photo | hard-negative | FPR | 0.5 [0.0, 1.2] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 2.3 [1.5, 3.2] | 1,272 | 1,272 | yes |
| render | hard-negative | FPR | 6.3 [4.5, 8.8] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.0 [0.0, 0.0] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 9.9 [7.9, 12.4] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 51.5 [47.0, 57.0] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 7.1 [5.7, 8.9] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 40.5 [36.8, 44.4] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 4.3 [3.3, 5.7] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 10.1 [8.5, 11.8] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 46.5 [42.1, 50.9] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 78.7 [72.7, 84.3] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 85.6 [81.2, 90.4] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 35.2 [32.5, 38.2] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 41.2 [34.6, 49.1] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 61.1 [57.9, 65.5] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 46.8 [40.2, 53.0] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 3.7 [2.9, 4.1] | 1,705 | 1,705 | yes |
| genimage-sd14-test real | dataset | FPR | 0.1 [0.0, 0.4] | 768 | 768 | yes |
| openfake-core-v2 real | dataset | FPR | 0.5 [0.5, 0.7] | 8,656 | 8,656 | yes |
