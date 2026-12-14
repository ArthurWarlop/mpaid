## stacker: val, metadata track

Benchmark 1.4.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images. Excluded (contamination): genimage-sd14-test.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 85.7 [84.4, 87.0] | 21,096 | 18,044 |
| Macro TPR at 1% FPR, seen families, % | 90.1 [89.1, 91.2] | 15,690 | 13,626 |
| Macro TPR at 1% FPR, unseen families, % | 79.0 [76.7, 81.4] | 15,767 | 14,930 |
| Macro TPR at 0.1% FPR, % | 68.1 [66.7, 73.3] | 21,096 | 18,044 |
| ROC-AUC (main pool) | 0.983 [0.981, 0.985] | 21,237 | 18,091 |
| Balanced accuracy at the threshold | 0.905 [0.897, 0.914] | 21,237 | 18,091 |
| ECE | 0.059 [0.056, 0.062] | 21,237 | 18,091 |
| Brier score | 0.052 [0.050, 0.055] | 21,237 | 18,091 |
| Threshold | 0.961 [0.953, 0.969] | 10,361 | 10,361 |
| ROC-AUC, ntire-2026-robust-aigi | 0.905 [0.894, 0.915] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.896 [0.884, 0.909] | 3,000 | 3,000 |

Tri-state verdicts on the main pool, from the fusion's own thresholds:

| Verdict metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| Coverage (not inconclusive), % | 66.8 [66.1, 67.5] | 21,237 | 18,091 |
| Accuracy on decided images, % | 97.1 [96.8, 97.4] | 14,185 | 11,214 |
| Fakes called AI, % | 91.6 [91.0, 92.1] | 10,876 | 7,730 |
| Real images called AI, % | 3.5 [3.1, 3.9] | 10,361 | 10,361 |
| Fakes called real, % | 0.4 [0.3, 0.6] | 10,876 | 7,730 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 98.6 [96.3, 100.0] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 96.8 [95.4, 98.1] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 81.8 [77.9, 85.2] | 467 | 461 |  |
| firefly (seen) | family | TPR | 90.9 [87.7, 93.8] | 383 | 383 |  |
| flux (seen) | family | TPR | 66.2 [62.7, 69.8] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 84.1 [77.0, 90.2] | 132 | 132 |  |
| glide (seen) | family | TPR | 69.9 [63.0, 76.8] | 183 | 183 |  |
| got (seen) | family | TPR | 99.0 [96.8, 100.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 70.4 [67.5, 74.5] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 83.0 [75.0, 90.0] | 94 | 94 |  |
| hidream (seen) | family | TPR | 80.9 [69.2, 91.1] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 93.2 [90.7, 95.4] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 97.2 [95.0, 99.2] | 250 | 250 |  |
| imagen (seen) | family | TPR | 83.1 [76.9, 89.2] | 142 | 142 |  |
| infinity (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| lumina (seen) | family | TPR | 99.0 [97.3, 100.0] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 91.9 [89.4, 94.1] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 74.2 [70.2, 78.7] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 70.7 [67.2, 74.8] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 79.9 [75.5, 85.2] | 269 | 269 |  |
| sora (unseen) | family | TPR | 55.3 [47.4, 62.2] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 99.9 [99.5, 100.0] | 732 | 183 | yes |
| veo (unseen) | family | TPR | 80.5 [76.7, 84.4] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 94.3 [91.1, 97.0] | 261 | 261 |  |
| z-image (seen) | family | TPR | 64.8 [58.2, 70.7] | 250 | 250 |  |
| seen fake | role | TPR | 88.6 [87.3, 89.7] | 5,376 | 3,312 | yes |
| unseen fake | role | TPR | 75.5 [73.1, 78.2] | 5,500 | 4,569 | yes |
| seen real | role | FPR | 0.1 [0.1, 0.2] | 5,628 | 5,628 | yes |
| unseen real | role | FPR | 2.0 [1.9, 2.1] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 2.0 [1.9, 2.1] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 0.1 [0.0, 0.2] | 3,923 | 3,923 | yes |
| laion (seen) | source | FPR | 0.2 [0.1, 0.5] | 1,705 | 1,705 | yes |
| computational-photo | hard-negative | FPR | 0.8 [0.2, 1.6] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 2.4 [1.6, 3.4] | 1,272 | 1,272 | yes |
| render | hard-negative | FPR | 2.2 [1.1, 3.6] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 1.0 [0.4, 1.9] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.0 [0.0, 0.0] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 67.2 [64.4, 70.5] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 59.3 [56.4, 62.6] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 5.6 [4.4, 7.2] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 0.7 [0.3, 1.3] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 94.6 [93.1, 95.7] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 99.2 [98.2, 99.8] | 525 | 105 | yes |
| openfake-core-v2 fake | dataset | TPR | 74.0 [71.9, 76.3] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 82.2 [79.5, 85.2] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 95.3 [94.2, 96.3] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 72.8 [68.3, 77.7] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 0.2 [0.1, 0.5] | 1,705 | 1,705 | yes |
| openfake-core-v2 real | dataset | FPR | 1.1 [1.1, 1.2] | 8,656 | 8,656 | yes |
