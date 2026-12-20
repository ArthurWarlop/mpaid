## ladder_5: val, robust track

Benchmark 2.1.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images. Excluded (contamination): genimage-sd14-test.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 68.2 [66.8, 69.7] | 27,923 | 24,341 |
| Macro TPR at 1% FPR, seen families, % | 68.7 [66.9, 70.6] | 19,373 | 17,449 |
| Macro TPR at 1% FPR, unseen families, % | 67.7 [65.9, 69.5] | 21,908 | 20,727 |
| Macro TPR at 0.1% FPR, % | 50.6 [47.2, 54.7] | 27,923 | 24,341 |
| ROC-AUC (main pool) | 0.932 [0.929, 0.935] | 28,064 | 24,388 |
| Balanced accuracy at the threshold | 0.811 [0.804, 0.818] | 28,064 | 24,388 |
| ECE | 0.065 [0.061, 0.068] | 28,064 | 24,388 |
| Brier score | 0.107 [0.105, 0.110] | 28,064 | 24,388 |
| Threshold | 0.782 [0.758, 0.810] | 13,358 | 13,358 |
| ROC-AUC, aigi-26 | 0.920 [0.909, 0.929] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.864 [0.850, 0.877] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.922 [0.911, 0.933] | 2,740 | 2,740 |

Tri-state verdicts on the main pool, from the fusion's own thresholds:

| Verdict metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| Coverage (not inconclusive), % | 34.6 [34.1, 35.2] | 28,064 | 24,388 |
| Accuracy on decided images, % | 97.1 [96.8, 97.4] | 9,712 | 8,942 |
| Fakes called AI, % | 35.2 [34.4, 36.0] | 14,706 | 11,030 |
| Real images called AI, % | 0.0 [0.0, 0.1] | 13,358 | 13,358 |
| Fakes called real, % | 1.9 [1.7, 2.1] | 14,706 | 11,030 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 54.4 [46.4, 62.9] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 61.0 [57.9, 63.9] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 82.2 [78.4, 85.7] | 467 | 461 |  |
| firefly (seen) | family | TPR | 57.7 [52.6, 63.4] | 383 | 383 |  |
| flux (seen) | family | TPR | 59.9 [56.7, 63.6] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 48.5 [39.2, 56.1] | 132 | 132 |  |
| got (seen) | family | TPR | 93.3 [88.8, 98.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 74.0 [71.8, 76.2] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 35.1 [26.9, 45.7] | 94 | 94 |  |
| hidream (seen) | family | TPR | 85.1 [73.8, 94.0] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 88.0 [84.9, 91.2] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 43.4 [39.2, 47.8] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 96.0 [93.2, 98.4] | 250 | 250 |  |
| imagen (seen) | family | TPR | 63.1 [58.6, 68.3] | 388 | 388 |  |
| infinity (seen) | family | TPR | 58.1 [48.8, 67.5] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 67.1 [62.5, 71.8] | 404 | 404 |  |
| lumina (seen) | family | TPR | 82.6 [76.8, 87.8] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 55.3 [51.7, 59.0] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 44.5 [41.6, 47.3] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 78.1 [68.8, 85.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 92.4 [87.0, 96.7] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 89.0 [85.7, 91.9] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 50.7 [46.9, 54.6] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 61.9 [58.0, 65.9] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 69.8 [63.9, 75.7] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 68.9 [64.8, 73.2] | 732 | 183 | yes |
| veo (unseen) | family | TPR | 63.4 [59.1, 67.3] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 86.2 [81.5, 90.0] | 261 | 261 |  |
| z-image (seen) | family | TPR | 51.8 [47.4, 57.0] | 413 | 413 |  |
| seen fake | role | TPR | 62.2 [60.5, 64.2] | 6,062 | 4,138 | yes |
| unseen fake | role | TPR | 63.8 [62.1, 65.5] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 0.4 [0.3, 0.6] | 6,968 | 6,968 | yes |
| unseen real | role | FPR | 1.6 [1.4, 1.7] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.6 [1.4, 1.7] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.3 [0.1, 0.4] | 4,752 | 4,752 | yes |
| laion (seen) | source | FPR | 0.9 [0.5, 1.3] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 0.8 [0.0, 2.7] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 2.7 [1.4, 4.1] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 5.7 [4.5, 7.0] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 4.1 [2.9, 5.4] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 8.1 [6.0, 10.6] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 1.4 [0.5, 2.3] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 1.3 [0.2, 2.2] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 2.0 [0.0, 5.1] | 100 | 100 |  |
| render | hard-negative | FPR | 1.5 [0.7, 2.3] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.5 [0.1, 1.3] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.1 [0.0, 0.5] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.9 [0.3, 1.7] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 67.1 [64.4, 69.7] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 54.1 [50.6, 56.8] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 68.7 [66.0, 71.6] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 1.7 [1.1, 2.6] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 3.8 [2.7, 4.9] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 2.5 [1.6, 3.3] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 60.3 [57.6, 62.9] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 79.2 [75.6, 83.0] | 525 | 105 | yes |
| openfake-core-v2 fake | dataset | TPR | 68.0 [66.4, 69.9] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 58.1 [54.2, 62.1] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 61.5 [59.0, 64.9] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 40.4 [36.1, 44.5] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 63.3 [61.4, 65.2] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 0.9 [0.5, 1.3] | 2,096 | 2,096 | yes |
| openfake-core-v2 real | dataset | FPR | 1.0 [0.9, 1.1] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 0.8 [0.0, 2.7] | 120 | 120 |  |
| 1 JPEG | degradation | TPR | 71.4 [69.8, 73.2] | 4,922 | 4,192 | yes |
| 2 JPEG | degradation | TPR | 60.7 [59.0, 62.6] | 4,845 | 4,165 | yes |
| 3 JPEG | degradation | TPR | 57.3 [55.2, 59.5] | 4,939 | 4,266 | yes |
| blur | degradation | TPR | 64.0 [62.3, 65.9] | 3,722 | 3,287 | yes |
| color | degradation | TPR | 61.5 [59.5, 63.5] | 5,844 | 4,911 | yes |
| crop | degradation | TPR | 56.5 [54.4, 58.4] | 4,370 | 3,816 | yes |
| last JPEG q50-64 | degradation | TPR | 56.2 [54.3, 58.2] | 4,775 | 4,117 | yes |
| last JPEG q65-79 | degradation | TPR | 61.7 [59.7, 63.8] | 4,722 | 4,055 | yes |
| last JPEG q80-95 | degradation | TPR | 70.8 [69.1, 72.5] | 5,209 | 4,436 | yes |
| noise | degradation | TPR | 60.1 [58.3, 62.2] | 4,442 | 3,872 | yes |
| resize | degradation | TPR | 60.8 [59.3, 62.8] | 5,802 | 4,910 | yes |
| screenshot | degradation | TPR | 61.3 [58.4, 64.2] | 1,464 | 1,389 | yes |
| sharpen | degradation | TPR | 61.3 [58.8, 64.1] | 1,581 | 1,492 | yes |
| 1 JPEG | degradation | FPR | 1.8 [1.6, 2.1] | 4,438 | 4,438 | yes |
| 2 JPEG | degradation | FPR | 0.6 [0.4, 0.8] | 4,496 | 4,496 | yes |
| 3 JPEG | degradation | FPR | 0.5 [0.3, 0.7] | 4,424 | 4,424 | yes |
| blur | degradation | FPR | 1.3 [1.0, 1.7] | 3,303 | 3,303 | yes |
| color | degradation | FPR | 0.9 [0.7, 1.1] | 5,276 | 5,276 | yes |
| crop | degradation | FPR | 1.1 [0.8, 1.3] | 4,110 | 4,110 | yes |
| last JPEG q50-64 | degradation | FPR | 0.2 [0.1, 0.4] | 4,335 | 4,335 | yes |
| last JPEG q65-79 | degradation | FPR | 0.5 [0.3, 0.7] | 4,377 | 4,377 | yes |
| last JPEG q80-95 | degradation | FPR | 2.2 [2.0, 2.4] | 4,646 | 4,646 | yes |
| noise | degradation | FPR | 1.1 [0.8, 1.3] | 3,969 | 3,969 | yes |
| resize | degradation | FPR | 1.0 [0.8, 1.2] | 5,443 | 5,443 | yes |
| screenshot | degradation | FPR | 0.5 [0.2, 0.9] | 1,313 | 1,313 | yes |
| sharpen | degradation | FPR | 1.5 [1.0, 2.1] | 1,505 | 1,505 | yes |
