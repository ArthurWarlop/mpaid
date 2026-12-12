## patchcraft: val, metadata track

Benchmark 1.2.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 32.0 [29.7, 34.3] | 22,114 | 19,062 |
| Macro TPR at 1% FPR, seen families, % | 39.2 [36.3, 42.0] | 16,708 | 14,644 |
| Macro TPR at 1% FPR, unseen families, % | 21.3 [19.4, 23.1] | 16,535 | 15,698 |
| Macro TPR at 0.1% FPR, % | 12.7 [7.5, 19.1] | 22,114 | 19,062 |
| ROC-AUC (main pool) | 0.804 [0.798, 0.809] | 22,255 | 19,109 |
| Balanced accuracy at the threshold | 0.677 [0.666, 0.690] | 22,255 | 19,109 |
| ECE | 0.160 [0.155, 0.165] | 22,255 | 19,109 |
| Brier score | 0.207 [0.203, 0.211] | 22,255 | 19,109 |
| Threshold | 0.971 [0.959, 0.981] | 11,129 | 11,129 |
| ROC-AUC, ntire-2026-robust-aigi | 0.535 [0.515, 0.555] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.693 [0.673, 0.713] | 3,000 | 3,000 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 19.7 [11.6, 26.5] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 39.5 [35.2, 44.5] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 14.8 [11.3, 18.4] | 467 | 461 |  |
| firefly (seen) | family | TPR | 15.1 [10.9, 19.6] | 383 | 383 |  |
| flux (seen) | family | TPR | 30.8 [27.4, 34.5] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 94.7 [90.6, 98.4] | 132 | 132 |  |
| glide (seen) | family | TPR | 38.3 [30.9, 47.0] | 183 | 183 |  |
| got (seen) | family | TPR | 1.0 [0.0, 4.9] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 40.7 [36.8, 44.0] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 52.1 [42.3, 65.8] | 94 | 94 |  |
| hidream (seen) | family | TPR | 6.4 [0.0, 17.1] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 90.4 [87.9, 93.0] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 22.0 [16.7, 27.2] | 250 | 250 |  |
| imagen (seen) | family | TPR | 71.8 [64.5, 79.6] | 142 | 142 |  |
| infinity (seen) | family | TPR | 53.3 [42.4, 64.9] | 105 | 105 |  |
| lumina (seen) | family | TPR | 49.2 [40.9, 56.9] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 67.6 [62.3, 73.0] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 31.2 [25.7, 36.9] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 2.9 [0.0, 8.8] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 0.0 [0.0, 0.0] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 0.0 [0.0, 0.3] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 4.5 [1.8, 8.0] | 269 | 269 |  |
| sora (unseen) | family | TPR | 7.1 [3.9, 10.4] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 85.4 [82.8, 88.7] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 0.2 [0.0, 0.9] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 0.4 [0.0, 1.9] | 261 | 261 |  |
| z-image (seen) | family | TPR | 20.0 [14.3, 26.0] | 250 | 250 |  |
| seen fake | role | TPR | 50.4 [47.7, 53.2] | 5,626 | 3,562 | yes |
| unseen fake | role | TPR | 22.2 [19.8, 24.6] | 5,500 | 4,569 | yes |
| seen real | role | FPR | 1.5 [1.4, 1.6] | 6,396 | 6,396 | yes |
| unseen real | role | FPR | 0.3 [0.1, 0.4] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 0.3 [0.1, 0.4] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 1.3 [1.1, 1.6] | 4,691 | 4,691 | yes |
| laion (seen) | source | FPR | 2.1 [1.5, 2.6] | 1,705 | 1,705 | yes |
| computational-photo | hard-negative | FPR | 10.3 [7.3, 14.8] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 1.4 [0.8, 2.1] | 1,272 | 1,272 | yes |
| render | hard-negative | FPR | 6.6 [4.5, 8.8] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 9.8 [7.1, 12.5] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.3 [0.0, 0.8] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 4.3 [2.9, 5.7] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 18.9 [16.8, 21.1] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 4.5 [3.1, 6.5] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 1.6 [0.9, 2.3] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 64.9 [61.3, 68.1] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 13.0 [10.0, 17.1] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 83.2 [78.3, 89.0] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 23.6 [21.9, 25.4] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 32.8 [29.0, 37.8] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 52.9 [50.0, 56.6] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 33.8 [27.2, 40.7] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 2.1 [1.5, 2.6] | 1,705 | 1,705 | yes |
| genimage-sd14-test real | dataset | FPR | 0.9 [0.4, 1.7] | 768 | 768 | yes |
| openfake-core-v2 real | dataset | FPR | 0.8 [0.7, 0.9] | 8,656 | 8,656 | yes |
