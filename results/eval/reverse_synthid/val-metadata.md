## reverse_synthid: val, metadata track

Benchmark 1.0.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 15.3 [14.4, 16.2] | 22,114 | 19,062 |
| Macro TPR at 1% FPR, seen families, % | 20.7 [19.2, 22.0] | 16,708 | 14,644 |
| Macro TPR at 1% FPR, unseen families, % | 7.2 [6.6, 7.8] | 16,535 | 15,698 |
| Macro TPR at 0.1% FPR, % | 15.3 [14.4, 16.2] | 22,114 | 19,062 |
| ROC-AUC (main pool) | 0.573 [0.569, 0.577] | 22,255 | 19,109 |
| Balanced accuracy at the threshold | 0.573 [0.569, 0.577] | 22,255 | 19,109 |
| ECE | 0.045 [0.038, 0.052] | 22,255 | 19,109 |
| Brier score | 0.246 [0.246, 0.246] | 22,255 | 19,109 |
| Threshold | 0.500 [0.500, 0.500] | 11,129 | 11,129 |
| ROC-AUC, ntire-2026-robust-aigi | 0.505 [0.502, 0.507] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.544 [0.537, 0.551] | 3,000 | 3,000 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 0.0 [0.0, 0.0] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 32.8 [29.2, 36.1] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 4.7 [2.8, 6.8] | 467 | 461 |  |
| firefly (seen) | family | TPR | 0.0 [0.0, 0.0] | 383 | 383 |  |
| flux (seen) | family | TPR | 16.9 [14.4, 19.5] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 0.0 [0.0, 0.0] | 132 | 132 |  |
| glide (seen) | family | TPR | 0.0 [0.0, 0.0] | 183 | 183 |  |
| got (seen) | family | TPR | 36.2 [27.2, 45.9] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 5.6 [4.4, 7.0] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 0.0 [0.0, 0.0] | 94 | 94 |  |
| hidream (seen) | family | TPR | 25.5 [13.3, 38.5] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 24.0 [20.8, 27.7] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 2.8 [0.9, 5.1] | 250 | 250 |  |
| imagen (seen) | family | TPR | 30.3 [22.4, 38.5] | 142 | 142 |  |
| infinity (seen) | family | TPR | 34.3 [24.6, 42.9] | 105 | 105 |  |
| lumina (seen) | family | TPR | 33.8 [27.7, 40.5] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 15.7 [13.0, 18.4] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 36.2 [33.8, 39.0] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 31.4 [22.9, 40.4] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 30.5 [22.4, 39.1] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 10.5 [8.4, 12.8] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 14.1 [10.2, 18.5] | 269 | 269 |  |
| sora (unseen) | family | TPR | 0.8 [0.0, 2.0] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 0.4 [0.1, 0.8] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 0.2 [0.0, 0.6] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 0.0 [0.0, 0.0] | 261 | 261 |  |
| z-image (seen) | family | TPR | 20.8 [15.9, 26.0] | 250 | 250 |  |
| seen fake | role | TPR | 16.7 [15.6, 17.9] | 5,626 | 3,562 | yes |
| unseen fake | role | TPR | 12.5 [11.5, 13.4] | 5,500 | 4,569 | yes |
| seen real | role | FPR | 0.0 [0.0, 0.1] | 6,396 | 6,396 | yes |
| unseen real | role | FPR | 0.0 [0.0, 0.0] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 0.0 [0.0, 0.0] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 0.0 [0.0, 0.0] | 4,691 | 4,691 | yes |
| laion (seen) | source | FPR | 0.2 [0.0, 0.4] | 1,705 | 1,705 | yes |
| computational-photo | hard-negative | FPR | 0.0 [0.0, 0.0] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 0.0 [0.0, 0.0] | 1,272 | 1,272 | yes |
| render | hard-negative | FPR | 0.0 [0.0, 0.0] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.0 [0.0, 0.0] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.0 [0.0, 0.0] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 0.9 [0.5, 1.4] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 9.2 [7.8, 10.7] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 0.0 [0.0, 0.0] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 0.5 [0.1, 0.8] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 21.6 [19.3, 23.7] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 33.7 [29.9, 37.6] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 0.0 [0.0, 0.0] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 6.3 [5.6, 7.0] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 25.3 [22.4, 28.5] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 7.1 [6.0, 8.3] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 42.9 [40.2, 46.1] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 0.2 [0.0, 0.4] | 1,705 | 1,705 | yes |
| genimage-sd14-test real | dataset | FPR | 0.0 [0.0, 0.0] | 768 | 768 | yes |
| openfake-core-v2 real | dataset | FPR | 0.0 [0.0, 0.0] | 8,656 | 8,656 | yes |
