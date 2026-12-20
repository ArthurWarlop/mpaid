## stacker: val, clean track

Benchmark 2.1.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images. Excluded (contamination): genimage-sd14-test.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 61.9 [59.9, 63.3] | 27,923 | 24,341 |
| Macro TPR at 1% FPR, seen families, % | 68.4 [66.4, 69.7] | 19,373 | 17,449 |
| Macro TPR at 1% FPR, unseen families, % | 55.0 [52.5, 56.8] | 21,908 | 20,727 |
| Macro TPR at 0.1% FPR, % | 39.1 [30.1, 45.5] | 27,923 | 24,341 |
| ROC-AUC (main pool) | 0.854 [0.849, 0.859] | 28,064 | 24,388 |
| Balanced accuracy at the threshold | 0.753 [0.743, 0.761] | 28,064 | 24,388 |
| ECE | 0.058 [0.054, 0.062] | 28,064 | 24,388 |
| Brier score | 0.145 [0.142, 0.148] | 28,064 | 24,388 |
| Threshold | 0.875 [0.852, 0.901] | 13,358 | 13,358 |
| ROC-AUC, aigi-26 | 0.883 [0.869, 0.896] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.829 [0.813, 0.844] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.872 [0.857, 0.885] | 2,740 | 2,740 |

Tri-state verdicts on the main pool, from the fusion's own thresholds:

| Verdict metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| Coverage (not inconclusive), % | 14.9 [14.3, 15.4] | 28,064 | 24,388 |
| Accuracy on decided images, % | 98.7 [98.4, 99.1] | 4,182 | 2,902 |
| Fakes called AI, % | 28.1 [27.2, 29.0] | 14,706 | 11,030 |
| Real images called AI, % | 0.4 [0.3, 0.5] | 13,358 | 13,358 |
| Fakes called real, % | 0.0 [0.0, 0.0] | 14,706 | 11,030 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 62.6 [54.4, 69.7] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 67.2 [64.1, 70.2] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 66.2 [61.5, 70.4] | 467 | 461 |  |
| firefly (seen) | family | TPR | 46.5 [41.4, 51.8] | 383 | 383 |  |
| flux (seen) | family | TPR | 40.6 [37.2, 43.7] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 27.3 [19.5, 34.6] | 132 | 132 |  |
| got (seen) | family | TPR | 97.1 [92.7, 100.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 48.6 [44.2, 51.4] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 35.1 [24.4, 44.8] | 94 | 94 |  |
| hidream (seen) | family | TPR | 80.9 [68.9, 91.7] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 92.4 [89.7, 95.0] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 31.5 [26.9, 35.9] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 76.4 [70.2, 81.2] | 250 | 250 |  |
| imagen (seen) | family | TPR | 54.4 [48.6, 59.3] | 388 | 388 |  |
| infinity (seen) | family | TPR | 73.3 [64.2, 82.1] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 58.2 [52.8, 63.1] | 404 | 404 |  |
| lumina (seen) | family | TPR | 89.2 [84.3, 93.1] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 54.2 [49.9, 57.7] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 23.2 [20.8, 25.4] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 97.1 [93.4, 100.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 99.0 [96.8, 100.0] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 81.0 [76.2, 84.7] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 32.4 [28.6, 36.3] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 41.2 [36.9, 44.5] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 52.2 [44.9, 58.1] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 95.2 [93.5, 96.7] | 732 | 183 | yes |
| veo (unseen) | family | TPR | 50.9 [46.1, 55.2] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 78.9 [73.4, 84.1] | 261 | 261 |  |
| z-image (seen) | family | TPR | 35.1 [29.7, 39.7] | 413 | 413 |  |
| seen fake | role | TPR | 59.3 [57.3, 61.0] | 6,062 | 4,138 | yes |
| unseen fake | role | TPR | 46.3 [43.8, 48.0] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 0.3 [0.2, 0.4] | 6,968 | 6,968 | yes |
| unseen real | role | FPR | 1.8 [1.7, 1.9] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.8 [1.7, 1.9] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.3 [0.1, 0.4] | 4,752 | 4,752 | yes |
| laion (seen) | source | FPR | 0.3 [0.1, 0.6] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 1.8 [0.8, 2.9] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 4.5 [3.2, 5.5] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 2.0 [1.2, 2.9] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 8.4 [5.8, 10.7] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 0.5 [0.0, 1.3] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 0.4 [0.0, 1.3] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 1.0 [0.0, 3.3] | 100 | 100 |  |
| render | hard-negative | FPR | 0.3 [0.0, 0.7] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 1.0 [0.4, 1.8] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.2 [0.0, 0.5] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 66.9 [63.0, 69.7] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 58.1 [55.1, 61.1] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 58.7 [55.1, 61.7] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 1.1 [0.6, 1.6] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 3.7 [2.6, 4.8] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 1.7 [1.0, 2.4] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 55.7 [52.8, 58.3] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 86.7 [83.2, 89.6] | 525 | 105 | yes |
| openfake-core-v2 fake | dataset | TPR | 51.0 [48.1, 53.1] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 43.6 [39.3, 46.9] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 76.2 [74.2, 77.9] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 19.2 [15.9, 22.2] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 47.5 [45.0, 49.3] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 0.3 [0.1, 0.6] | 2,096 | 2,096 | yes |
| openfake-core-v2 real | dataset | FPR | 1.1 [1.1, 1.2] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
