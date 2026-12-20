## stacker: val, clean track

Benchmark 2.0.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 62.1 [60.5, 63.6] | 29,175 | 25,593 |
| Macro TPR at 1% FPR, seen families, % | 68.5 [67.0, 70.0] | 20,625 | 18,701 |
| Macro TPR at 1% FPR, unseen families, % | 55.2 [53.1, 57.2] | 22,910 | 21,729 |
| Macro TPR at 0.1% FPR, % | 39.3 [32.3, 46.1] | 29,175 | 25,593 |
| ROC-AUC (main pool) | 0.856 [0.851, 0.861] | 29,316 | 25,640 |
| Balanced accuracy at the threshold | 0.758 [0.750, 0.766] | 29,316 | 25,640 |
| ECE | 0.047 [0.043, 0.051] | 29,316 | 25,640 |
| Brier score | 0.141 [0.139, 0.144] | 29,316 | 25,640 |
| Threshold | 0.847 [0.819, 0.867] | 14,360 | 14,360 |
| ROC-AUC, aigi-26 | 0.883 [0.869, 0.896] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.829 [0.813, 0.844] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.872 [0.857, 0.885] | 2,740 | 2,740 |

Tri-state verdicts on the main pool, from the fusion's own thresholds:

| Verdict metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| Coverage (not inconclusive), % | 21.6 [21.0, 22.2] | 29,316 | 25,640 |
| Accuracy on decided images, % | 99.4 [99.2, 99.6] | 6,336 | 4,866 |
| Fakes called AI, % | 42.1 [41.2, 43.0] | 14,956 | 11,280 |
| Real images called AI, % | 0.3 [0.2, 0.4] | 14,360 | 14,360 |
| Fakes called real, % | 0.0 [0.0, 0.0] | 14,956 | 11,280 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 62.6 [54.9, 70.0] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 67.2 [64.3, 70.4] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 66.4 [61.7, 70.9] | 467 | 461 |  |
| firefly (seen) | family | TPR | 46.5 [41.7, 52.2] | 383 | 383 |  |
| flux (seen) | family | TPR | 40.7 [37.6, 43.9] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 27.3 [19.8, 34.8] | 132 | 132 |  |
| got (seen) | family | TPR | 97.1 [93.5, 100.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 48.7 [45.3, 51.8] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 35.1 [24.8, 44.8] | 94 | 94 |  |
| hidream (seen) | family | TPR | 80.9 [68.9, 91.7] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 92.4 [89.8, 95.2] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 32.1 [27.8, 36.0] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 76.4 [70.9, 81.3] | 250 | 250 |  |
| imagen (seen) | family | TPR | 54.6 [49.0, 59.6] | 388 | 388 |  |
| infinity (seen) | family | TPR | 73.3 [64.2, 82.2] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 58.2 [53.1, 63.6] | 404 | 404 |  |
| lumina (seen) | family | TPR | 89.2 [84.4, 93.4] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 54.4 [50.4, 58.1] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 23.3 [21.2, 25.6] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 97.1 [93.4, 100.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 99.0 [96.8, 100.0] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 81.0 [76.7, 84.9] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 33.0 [29.1, 36.6] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 41.3 [37.3, 44.7] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 52.5 [45.6, 58.5] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 96.2 [94.9, 97.5] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 51.1 [46.9, 55.6] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 79.3 [73.9, 84.4] | 261 | 261 |  |
| z-image (seen) | family | TPR | 35.4 [30.6, 39.9] | 413 | 413 |  |
| seen fake | role | TPR | 61.0 [59.4, 62.6] | 6,312 | 4,388 | yes |
| unseen fake | role | TPR | 46.5 [44.6, 48.5] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 0.3 [0.2, 0.4] | 7,970 | 7,970 | yes |
| unseen real | role | FPR | 1.9 [1.7, 2.0] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.9 [1.7, 2.0] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.3 [0.2, 0.4] | 5,754 | 5,754 | yes |
| laion (seen) | source | FPR | 0.3 [0.1, 0.6] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 1.8 [0.8, 2.9] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 4.7 [3.4, 5.6] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 2.0 [1.3, 3.0] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 8.9 [6.2, 11.0] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 0.5 [0.0, 1.4] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 0.4 [0.0, 1.3] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 1.0 [0.0, 3.3] | 100 | 100 |  |
| render | hard-negative | FPR | 0.3 [0.0, 0.7] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 1.0 [0.4, 1.8] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.2 [0.0, 0.5] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 67.0 [63.9, 69.9] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 58.3 [55.5, 61.5] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 58.8 [55.6, 62.3] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 1.1 [0.6, 1.7] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 3.7 [2.7, 5.0] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 1.7 [1.0, 2.5] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 55.8 [53.3, 58.6] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 86.7 [83.5, 89.6] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 99.2 [97.9, 100.0] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 51.2 [48.9, 53.5] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 43.7 [39.8, 47.2] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 76.2 [74.4, 78.0] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 19.3 [16.2, 22.4] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 47.7 [45.4, 49.8] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 0.3 [0.1, 0.6] | 2,096 | 2,096 | yes |
| genimage-sd14-test real | dataset | FPR | 0.5 [0.1, 0.9] | 1,002 | 1,002 | yes |
| openfake-core-v2 real | dataset | FPR | 1.2 [1.1, 1.2] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
