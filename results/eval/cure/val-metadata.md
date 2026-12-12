## cure: val, metadata track

Benchmark 1.2.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images. Excluded (contamination): genimage-sd14-test.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 63.7 [59.9, 66.1] | 21,096 | 18,044 |
| Macro TPR at 1% FPR, seen families, % | 70.4 [67.0, 72.8] | 15,690 | 13,626 |
| Macro TPR at 1% FPR, unseen families, % | 53.6 [48.9, 56.6] | 15,767 | 14,930 |
| Macro TPR at 0.1% FPR, % | 26.0 [15.0, 34.6] | 21,096 | 18,044 |
| ROC-AUC (main pool) | 0.929 [0.925, 0.933] | 21,237 | 18,091 |
| Balanced accuracy at the threshold | 0.779 [0.761, 0.791] | 21,237 | 18,091 |
| ECE | 0.134 [0.129, 0.139] | 21,237 | 18,091 |
| Brier score | 0.135 [0.131, 0.140] | 21,237 | 18,091 |
| Threshold | 0.986 [0.979, 0.993] | 10,361 | 10,361 |
| ROC-AUC, ntire-2026-robust-aigi | 0.887 [0.875, 0.899] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.893 [0.881, 0.905] | 3,000 | 3,000 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 75.5 [67.1, 82.6] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 68.3 [64.0, 73.1] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 60.6 [54.1, 66.0] | 467 | 461 |  |
| firefly (seen) | family | TPR | 50.4 [45.2, 55.7] | 383 | 383 |  |
| flux (seen) | family | TPR | 50.9 [46.7, 54.6] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 40.2 [30.5, 48.5] | 132 | 132 |  |
| glide (seen) | family | TPR | 58.5 [49.5, 65.5] | 183 | 183 |  |
| got (seen) | family | TPR | 99.0 [96.3, 100.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 53.6 [49.0, 57.2] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 40.4 [29.8, 50.6] | 94 | 94 |  |
| hidream (seen) | family | TPR | 74.5 [62.2, 87.5] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 37.5 [31.3, 43.2] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 73.6 [65.3, 79.7] | 250 | 250 |  |
| imagen (seen) | family | TPR | 49.3 [39.3, 58.6] | 142 | 142 |  |
| infinity (seen) | family | TPR | 86.7 [78.9, 93.4] | 105 | 105 |  |
| lumina (seen) | family | TPR | 87.7 [82.7, 92.1] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 64.8 [60.3, 69.2] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 30.2 [26.1, 33.7] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 92.4 [86.1, 97.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 99.0 [96.6, 100.0] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 40.6 [35.4, 44.8] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 49.8 [43.4, 56.1] | 269 | 269 |  |
| sora (unseen) | family | TPR | 44.3 [33.5, 50.8] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 94.9 [92.0, 96.8] | 732 | 183 | yes |
| veo (unseen) | family | TPR | 63.2 [57.1, 67.4] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 78.2 [70.7, 83.6] | 261 | 261 |  |
| z-image (seen) | family | TPR | 42.4 [36.2, 49.6] | 250 | 250 |  |
| seen fake | role | TPR | 65.3 [61.9, 68.2] | 5,376 | 3,312 | yes |
| unseen fake | role | TPR | 48.4 [44.3, 51.2] | 5,500 | 4,569 | yes |
| seen real | role | FPR | 0.1 [0.1, 0.2] | 5,628 | 5,628 | yes |
| unseen real | role | FPR | 2.0 [1.9, 2.1] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 2.0 [1.9, 2.1] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 0.0 [0.0, 0.0] | 3,923 | 3,923 | yes |
| laion (seen) | source | FPR | 0.5 [0.2, 0.8] | 1,705 | 1,705 | yes |
| computational-photo | hard-negative | FPR | 0.7 [0.0, 1.3] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 1.3 [0.5, 2.1] | 1,272 | 1,272 | yes |
| render | hard-negative | FPR | 0.3 [0.0, 0.7] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.1 [0.0, 0.6] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.0 [0.0, 0.3] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 55.2 [50.8, 58.6] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 51.2 [46.9, 54.7] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 3.1 [2.2, 4.2] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 1.7 [1.1, 2.6] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 62.4 [58.2, 66.1] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 89.5 [85.3, 92.7] | 525 | 105 | yes |
| openfake-core-v2 fake | dataset | TPR | 53.9 [49.7, 56.7] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 43.0 [37.8, 47.7] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 75.2 [72.1, 77.8] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 27.1 [22.8, 30.8] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 0.5 [0.2, 0.8] | 1,705 | 1,705 | yes |
| openfake-core-v2 real | dataset | FPR | 1.1 [1.0, 1.2] | 8,656 | 8,656 | yes |
