## simlbr: val, metadata track

Benchmark 1.4.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images. Excluded (contamination): genimage-sd14-test.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 69.5 [68.1, 70.8] | 21,096 | 18,044 |
| Macro TPR at 1% FPR, seen families, % | 74.8 [73.2, 76.4] | 15,690 | 13,626 |
| Macro TPR at 1% FPR, unseen families, % | 61.5 [59.6, 63.5] | 15,767 | 14,930 |
| Macro TPR at 0.1% FPR, % | 61.5 [59.8, 63.9] | 21,096 | 18,044 |
| ROC-AUC (main pool) | 0.912 [0.908, 0.916] | 21,237 | 18,091 |
| Balanced accuracy at the threshold | 0.815 [0.808, 0.822] | 21,237 | 18,091 |
| ECE | 0.064 [0.059, 0.069] | 21,237 | 18,091 |
| Brier score | 0.123 [0.120, 0.127] | 21,237 | 18,091 |
| Threshold | 0.928 [0.918, 0.937] | 10,361 | 10,361 |
| ROC-AUC, ntire-2026-robust-aigi | 0.806 [0.791, 0.822] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.859 [0.846, 0.874] | 3,000 | 3,000 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 83.7 [77.3, 89.7] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 78.1 [75.0, 81.4] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 69.2 [64.5, 73.8] | 467 | 461 |  |
| firefly (seen) | family | TPR | 60.1 [54.7, 64.8] | 383 | 383 |  |
| flux (seen) | family | TPR | 54.5 [50.8, 58.0] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 41.7 [33.6, 50.4] | 132 | 132 |  |
| glide (seen) | family | TPR | 80.3 [74.8, 85.9] | 183 | 183 |  |
| got (seen) | family | TPR | 92.4 [86.8, 97.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 70.0 [67.5, 72.6] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 48.9 [38.0, 58.5] | 94 | 94 |  |
| hidream (seen) | family | TPR | 83.0 [71.4, 93.2] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 47.9 [44.1, 52.5] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 82.8 [77.8, 87.0] | 250 | 250 |  |
| imagen (seen) | family | TPR | 64.1 [56.1, 72.7] | 142 | 142 |  |
| infinity (seen) | family | TPR | 61.0 [50.9, 70.0] | 105 | 105 |  |
| lumina (seen) | family | TPR | 83.1 [77.2, 87.8] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 81.7 [78.5, 85.3] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 32.0 [28.8, 34.8] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 95.2 [90.7, 99.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 99.0 [96.6, 100.0] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 46.4 [42.5, 50.7] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 63.6 [57.8, 69.8] | 269 | 269 |  |
| sora (unseen) | family | TPR | 65.5 [59.3, 71.4] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 93.7 [91.8, 95.4] | 732 | 183 | yes |
| veo (unseen) | family | TPR | 62.7 [58.7, 66.6] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 80.8 [75.5, 85.4] | 261 | 261 |  |
| z-image (seen) | family | TPR | 48.0 [41.4, 54.0] | 250 | 250 |  |
| seen fake | role | TPR | 72.0 [70.3, 73.7] | 5,376 | 3,312 | yes |
| unseen fake | role | TPR | 56.2 [54.5, 57.9] | 5,500 | 4,569 | yes |
| seen real | role | FPR | 0.3 [0.2, 0.5] | 5,628 | 5,628 | yes |
| unseen real | role | FPR | 1.8 [1.6, 2.0] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 1.8 [1.6, 2.0] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 0.1 [0.0, 0.1] | 3,923 | 3,923 | yes |
| laion (seen) | source | FPR | 0.9 [0.5, 1.4] | 1,705 | 1,705 | yes |
| computational-photo | hard-negative | FPR | 5.6 [3.6, 7.6] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 1.4 [0.8, 2.3] | 1,272 | 1,272 | yes |
| render | hard-negative | FPR | 1.7 [0.9, 2.8] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 1.5 [0.8, 2.7] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 1.0 [0.3, 2.1] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 2.9 [1.5, 4.6] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 46.7 [43.8, 49.2] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 61.5 [59.0, 64.2] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 2.9 [2.1, 4.2] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 2.1 [1.2, 2.8] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 65.6 [63.0, 68.3] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 86.9 [83.1, 89.9] | 525 | 105 | yes |
| openfake-core-v2 fake | dataset | TPR | 62.5 [60.9, 64.2] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 58.9 [55.4, 62.6] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 86.5 [84.8, 88.1] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 26.7 [23.2, 30.1] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 0.9 [0.5, 1.4] | 1,705 | 1,705 | yes |
| openfake-core-v2 real | dataset | FPR | 1.0 [0.9, 1.1] | 8,656 | 8,656 | yes |
