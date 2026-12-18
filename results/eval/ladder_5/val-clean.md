## ladder_5: val, clean track

Benchmark 2.0.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images. Excluded (contamination): genimage-sd14-test.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 83.1 [81.9, 84.4] | 27,923 | 24,341 |
| Macro TPR at 1% FPR, seen families, % | 85.0 [83.8, 86.3] | 19,373 | 17,449 |
| Macro TPR at 1% FPR, unseen families, % | 81.1 [79.6, 82.7] | 21,908 | 20,727 |
| Macro TPR at 0.1% FPR, % | 65.4 [62.2, 69.2] | 27,923 | 24,341 |
| ROC-AUC (main pool) | 0.973 [0.971, 0.974] | 28,064 | 24,388 |
| Balanced accuracy at the threshold | 0.875 [0.868, 0.883] | 28,064 | 24,388 |
| ECE | 0.033 [0.030, 0.035] | 28,064 | 24,388 |
| Brier score | 0.064 [0.062, 0.066] | 28,064 | 24,388 |
| Threshold | 0.970 [0.963, 0.973] | 13,358 | 13,358 |
| ROC-AUC, aigi-26 | 0.967 [0.960, 0.972] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.929 [0.919, 0.938] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.960 [0.952, 0.967] | 2,740 | 2,740 |

Tri-state verdicts on the main pool, from the fusion's own thresholds:

| Verdict metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| Coverage (not inconclusive), % | 59.3 [58.6, 59.8] | 28,064 | 24,388 |
| Accuracy on decided images, % | 98.6 [98.4, 98.8] | 16,628 | 14,584 |
| Fakes called AI, % | 61.8 [60.9, 62.6] | 14,706 | 11,030 |
| Real images called AI, % | 0.2 [0.1, 0.3] | 13,358 | 13,358 |
| Fakes called real, % | 1.4 [1.2, 1.6] | 14,706 | 11,030 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 91.8 [86.7, 96.1] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 70.9 [67.8, 74.2] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 87.8 [84.1, 90.6] | 467 | 461 |  |
| firefly (seen) | family | TPR | 63.2 [58.4, 68.1] | 383 | 383 |  |
| flux (seen) | family | TPR | 69.9 [66.7, 73.5] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 71.2 [63.0, 79.3] | 132 | 132 |  |
| got (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 81.5 [79.7, 83.8] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 58.5 [49.4, 69.0] | 94 | 94 |  |
| hidream (seen) | family | TPR | 87.2 [76.0, 95.8] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 98.0 [96.5, 99.3] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 66.2 [61.8, 70.7] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 100.0 [100.0, 100.0] | 250 | 250 |  |
| imagen (seen) | family | TPR | 86.1 [82.5, 89.7] | 388 | 388 |  |
| infinity (seen) | family | TPR | 89.5 [83.9, 95.7] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 81.2 [77.5, 85.5] | 404 | 404 |  |
| lumina (seen) | family | TPR | 97.4 [95.1, 99.5] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 80.4 [77.7, 83.4] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 49.7 [46.9, 53.1] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 98.1 [95.1, 100.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 98.4 [97.1, 99.5] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 64.1 [60.5, 67.9] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 74.8 [70.9, 78.9] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 84.7 [80.2, 89.2] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 98.6 [97.6, 99.3] | 732 | 183 | yes |
| veo (unseen) | family | TPR | 76.5 [72.8, 80.6] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 94.6 [92.0, 97.5] | 261 | 261 |  |
| z-image (seen) | family | TPR | 69.0 [64.4, 73.9] | 413 | 413 |  |
| seen fake | role | TPR | 79.4 [77.9, 81.1] | 6,062 | 4,138 | yes |
| unseen fake | role | TPR | 73.6 [72.1, 75.4] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 0.1 [0.0, 0.2] | 6,968 | 6,968 | yes |
| unseen real | role | FPR | 2.0 [1.9, 2.0] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 2.0 [1.9, 2.0] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.0 [0.0, 0.1] | 4,752 | 4,752 | yes |
| laion (seen) | source | FPR | 0.3 [0.1, 0.6] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 2.2 [1.1, 3.5] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 5.9 [4.7, 7.2] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 3.4 [2.4, 4.6] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 9.9 [7.4, 12.3] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 1.2 [0.4, 2.5] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 1.1 [0.2, 2.5] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 2.0 [0.0, 5.2] | 100 | 100 |  |
| render | hard-negative | FPR | 2.0 [1.0, 3.0] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.8 [0.3, 1.6] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.0 [0.0, 0.0] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 79.3 [77.2, 81.7] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 70.1 [67.6, 73.0] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 77.2 [74.6, 79.7] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 2.0 [1.3, 2.8] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 2.8 [2.0, 3.8] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 2.2 [1.6, 3.0] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 78.2 [75.8, 80.5] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 97.3 [96.1, 98.8] | 525 | 105 | yes |
| openfake-core-v2 fake | dataset | TPR | 79.9 [78.4, 81.6] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 74.0 [70.8, 77.3] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 82.0 [80.3, 84.0] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 43.0 [39.1, 47.5] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 74.1 [72.2, 76.3] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 0.3 [0.1, 0.6] | 2,096 | 2,096 | yes |
| openfake-core-v2 real | dataset | FPR | 1.1 [1.1, 1.2] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
