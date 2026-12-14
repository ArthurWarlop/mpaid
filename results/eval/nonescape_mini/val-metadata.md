## nonescape_mini: val, metadata track

Benchmark 1.4.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 28.5 [25.9, 31.0] | 22,114 | 19,062 |
| Macro TPR at 1% FPR, seen families, % | 31.4 [28.6, 34.2] | 16,708 | 14,644 |
| Macro TPR at 1% FPR, unseen families, % | 24.1 [21.6, 26.7] | 16,535 | 15,698 |
| Macro TPR at 0.1% FPR, % | 11.9 [9.8, 14.9] | 22,114 | 19,062 |
| ROC-AUC (main pool) | 0.872 [0.867, 0.877] | 22,255 | 19,109 |
| Balanced accuracy at the threshold | 0.616 [0.605, 0.626] | 22,255 | 19,109 |
| ECE | 0.086 [0.082, 0.092] | 22,255 | 19,109 |
| Brier score | 0.155 [0.152, 0.159] | 22,255 | 19,109 |
| Threshold | 0.991 [0.989, 0.992] | 11,129 | 11,129 |
| ROC-AUC, ntire-2026-robust-aigi | 0.715 [0.696, 0.732] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.747 [0.731, 0.765] | 3,000 | 3,000 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 17.7 [11.4, 24.0] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 35.8 [32.1, 39.0] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 36.4 [32.1, 41.5] | 467 | 461 |  |
| firefly (seen) | family | TPR | 28.7 [24.5, 33.4] | 383 | 383 |  |
| flux (seen) | family | TPR | 37.2 [33.0, 40.8] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 20.5 [14.2, 29.3] | 132 | 132 |  |
| glide (seen) | family | TPR | 9.3 [4.5, 13.9] | 183 | 183 |  |
| got (seen) | family | TPR | 69.5 [60.6, 79.4] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 21.4 [18.7, 24.5] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 21.3 [13.2, 30.0] | 94 | 94 |  |
| hidream (seen) | family | TPR | 55.3 [40.0, 71.1] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 20.4 [16.4, 23.9] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 39.6 [32.4, 46.9] | 250 | 250 |  |
| imagen (seen) | family | TPR | 16.9 [10.9, 23.4] | 142 | 142 |  |
| infinity (seen) | family | TPR | 19.0 [11.8, 27.2] | 105 | 105 |  |
| lumina (seen) | family | TPR | 47.7 [41.6, 55.0] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 21.3 [17.6, 25.6] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 13.0 [10.8, 15.2] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 29.5 [21.1, 38.9] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 71.4 [59.5, 81.1] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 15.3 [12.3, 18.1] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 17.5 [12.9, 23.1] | 269 | 269 |  |
| sora (unseen) | family | TPR | 24.3 [18.0, 30.4] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 8.0 [6.3, 10.0] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 29.5 [24.8, 34.2] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 46.0 [39.5, 52.6] | 261 | 261 |  |
| z-image (seen) | family | TPR | 17.2 [12.7, 22.3] | 250 | 250 |  |
| seen fake | role | TPR | 26.9 [24.4, 28.9] | 5,626 | 3,562 | yes |
| unseen fake | role | TPR | 21.6 [19.4, 23.6] | 5,500 | 4,569 | yes |
| seen real | role | FPR | 1.4 [1.2, 1.5] | 6,396 | 6,396 | yes |
| unseen real | role | FPR | 0.5 [0.3, 0.7] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 0.5 [0.3, 0.7] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 1.3 [1.1, 1.5] | 4,691 | 4,691 | yes |
| laion (seen) | source | FPR | 1.6 [1.0, 2.1] | 1,705 | 1,705 | yes |
| computational-photo | hard-negative | FPR | 0.7 [0.2, 1.4] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 0.9 [0.4, 1.5] | 1,272 | 1,272 | yes |
| render | hard-negative | FPR | 1.1 [0.4, 2.1] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.3 [0.0, 0.7] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 1.1 [0.3, 2.1] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 20.8 [17.8, 23.9] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 30.0 [26.9, 33.0] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 4.2 [2.8, 5.6] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 1.7 [1.0, 2.8] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 35.3 [32.0, 38.1] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 48.8 [42.2, 54.8] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 7.6 [4.3, 11.6] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 24.9 [22.7, 27.2] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 23.7 [20.0, 27.8] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 16.0 [13.7, 17.9] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 9.2 [7.0, 11.4] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 1.6 [1.0, 2.1] | 1,705 | 1,705 | yes |
| genimage-sd14-test real | dataset | FPR | 0.8 [0.3, 1.4] | 768 | 768 | yes |
| openfake-core-v2 real | dataset | FPR | 0.9 [0.8, 1.0] | 8,656 | 8,656 | yes |
