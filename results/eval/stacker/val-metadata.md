## stacker: val, metadata track

Benchmark 1.2.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images. Excluded (contamination): genimage-sd14-test.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 85.4 [84.1, 86.9] | 21,096 | 18,044 |
| Macro TPR at 1% FPR, seen families, % | 90.0 [88.9, 91.1] | 15,690 | 13,626 |
| Macro TPR at 1% FPR, unseen families, % | 78.5 [76.7, 81.1] | 15,767 | 14,930 |
| Macro TPR at 0.1% FPR, % | 67.4 [65.9, 72.2] | 21,096 | 18,044 |
| ROC-AUC (main pool) | 0.982 [0.980, 0.983] | 21,237 | 18,091 |
| Balanced accuracy at the threshold | 0.904 [0.896, 0.913] | 21,237 | 18,091 |
| ECE | 0.065 [0.062, 0.068] | 21,237 | 18,091 |
| Brier score | 0.054 [0.052, 0.057] | 21,237 | 18,091 |
| Threshold | 0.963 [0.954, 0.969] | 10,361 | 10,361 |
| ROC-AUC, ntire-2026-robust-aigi | 0.901 [0.891, 0.912] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.896 [0.883, 0.909] | 3,000 | 3,000 |

Tri-state verdicts on the main pool, from the fusion's own thresholds:

| Verdict metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| Coverage (not inconclusive), % | 63.7 [63.0, 64.4] | 21,237 | 18,091 |
| Accuracy on decided images, % | 97.0 [96.7, 97.3] | 13,533 | 10,562 |
| Fakes called AI, % | 91.6 [91.0, 92.1] | 10,876 | 7,730 |
| Real images called AI, % | 3.5 [3.1, 3.9] | 10,361 | 10,361 |
| Fakes called real, % | 0.4 [0.3, 0.5] | 10,876 | 7,730 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 98.6 [96.3, 100.0] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 96.7 [95.3, 98.1] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 81.4 [77.9, 85.1] | 467 | 461 |  |
| firefly (seen) | family | TPR | 90.9 [87.7, 93.7] | 383 | 383 |  |
| flux (seen) | family | TPR | 66.1 [62.7, 69.6] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 82.6 [76.8, 89.7] | 132 | 132 |  |
| glide (seen) | family | TPR | 69.4 [61.9, 76.7] | 183 | 183 |  |
| got (seen) | family | TPR | 99.0 [96.8, 100.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 70.3 [67.2, 74.2] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 83.0 [75.0, 90.0] | 94 | 94 |  |
| hidream (seen) | family | TPR | 80.9 [69.2, 91.1] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 92.9 [90.5, 95.4] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 97.2 [94.9, 99.2] | 250 | 250 |  |
| imagen (seen) | family | TPR | 83.1 [76.7, 89.1] | 142 | 142 |  |
| infinity (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| lumina (seen) | family | TPR | 99.0 [97.3, 100.0] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 91.6 [89.2, 94.1] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 73.7 [69.9, 78.3] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 70.5 [66.9, 74.5] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 79.9 [75.3, 84.9] | 269 | 269 |  |
| sora (unseen) | family | TPR | 53.7 [47.1, 61.7] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 99.9 [99.5, 100.0] | 732 | 183 | yes |
| veo (unseen) | family | TPR | 80.0 [76.6, 84.0] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 94.3 [91.0, 97.0] | 261 | 261 |  |
| z-image (seen) | family | TPR | 63.6 [57.9, 70.0] | 250 | 250 |  |
| seen fake | role | TPR | 88.4 [87.2, 89.6] | 5,376 | 3,312 | yes |
| unseen fake | role | TPR | 75.2 [73.0, 78.0] | 5,500 | 4,569 | yes |
| seen real | role | FPR | 0.2 [0.1, 0.3] | 5,628 | 5,628 | yes |
| unseen real | role | FPR | 2.0 [1.8, 2.1] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 2.0 [1.8, 2.1] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 0.1 [0.0, 0.2] | 3,923 | 3,923 | yes |
| laion (seen) | source | FPR | 0.4 [0.1, 0.7] | 1,705 | 1,705 | yes |
| computational-photo | hard-negative | FPR | 0.8 [0.2, 1.5] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 2.7 [1.8, 3.7] | 1,272 | 1,272 | yes |
| render | hard-negative | FPR | 2.0 [1.1, 3.4] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 1.0 [0.4, 1.8] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.0 [0.0, 0.0] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 64.4 [61.9, 68.0] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 57.0 [54.2, 60.5] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 5.0 [4.0, 6.3] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 0.6 [0.3, 1.2] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 94.4 [93.1, 95.7] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 99.2 [98.1, 99.8] | 525 | 105 | yes |
| openfake-core-v2 fake | dataset | TPR | 73.7 [71.7, 76.2] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 82.1 [79.3, 84.9] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 95.1 [94.1, 96.2] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 72.2 [68.0, 77.5] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 0.4 [0.1, 0.7] | 1,705 | 1,705 | yes |
| openfake-core-v2 real | dataset | FPR | 1.1 [1.1, 1.2] | 8,656 | 8,656 | yes |
