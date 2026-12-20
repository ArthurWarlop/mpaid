## ladder_4: val, clean track

Benchmark 2.2.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 80.0 [78.3, 81.8] | 29,175 | 25,593 |
| Macro TPR at 1% FPR, seen families, % | 81.7 [79.9, 83.3] | 20,625 | 18,701 |
| Macro TPR at 1% FPR, unseen families, % | 78.2 [76.3, 80.3] | 22,910 | 21,729 |
| Macro TPR at 0.1% FPR, % | 59.1 [52.0, 64.3] | 29,175 | 25,593 |
| ROC-AUC (main pool) | 0.973 [0.971, 0.974] | 29,316 | 25,640 |
| Balanced accuracy at the threshold | 0.861 [0.851, 0.871] | 29,316 | 25,640 |
| ECE | 0.046 [0.044, 0.049] | 29,316 | 25,640 |
| Brier score | 0.068 [0.065, 0.070] | 29,316 | 25,640 |
| Threshold | 0.984 [0.980, 0.986] | 14,360 | 14,360 |
| ROC-AUC, aigi-26 | 0.961 [0.954, 0.967] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.918 [0.908, 0.928] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.954 [0.946, 0.962] | 2,740 | 2,740 |

Tri-state verdicts on the main pool, from the fusion's own thresholds:

| Verdict metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| Coverage (not inconclusive), % | 60.2 [59.7, 60.8] | 29,316 | 25,640 |
| Accuracy on decided images, % | 98.6 [98.4, 98.8] | 17,656 | 15,726 |
| Fakes called AI, % | 63.1 [62.2, 63.9] | 14,956 | 11,280 |
| Real images called AI, % | 0.4 [0.3, 0.5] | 14,360 | 14,360 |
| Fakes called real, % | 1.3 [1.1, 1.5] | 14,956 | 11,280 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 88.4 [82.0, 94.2] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 63.1 [59.9, 66.4] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 86.3 [82.6, 89.3] | 467 | 461 |  |
| firefly (seen) | family | TPR | 53.8 [47.7, 59.2] | 383 | 383 |  |
| flux (seen) | family | TPR | 69.7 [66.4, 73.4] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 67.4 [58.1, 75.6] | 132 | 132 |  |
| got (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 79.4 [77.0, 81.9] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 57.4 [48.5, 70.1] | 94 | 94 |  |
| hidream (seen) | family | TPR | 87.2 [77.1, 96.1] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 95.9 [94.0, 97.8] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 61.1 [55.6, 66.1] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 100.0 [100.0, 100.0] | 250 | 250 |  |
| imagen (seen) | family | TPR | 82.7 [78.5, 86.4] | 388 | 388 |  |
| infinity (seen) | family | TPR | 84.8 [76.8, 91.7] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 77.2 [71.9, 81.7] | 404 | 404 |  |
| lumina (seen) | family | TPR | 96.4 [93.6, 98.9] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 74.8 [70.2, 78.0] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 47.2 [44.2, 50.8] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 95.2 [89.9, 98.9] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 98.1 [96.6, 99.4] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 58.5 [54.3, 63.1] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 72.1 [68.1, 76.3] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 82.7 [77.6, 87.3] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 94.2 [91.9, 96.0] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 69.5 [66.0, 74.5] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 93.5 [90.2, 96.4] | 261 | 261 |  |
| z-image (seen) | family | TPR | 68.5 [63.6, 73.9] | 413 | 413 |  |
| seen fake | role | TPR | 76.3 [74.0, 78.4] | 6,312 | 4,388 | yes |
| unseen fake | role | TPR | 70.8 [68.9, 73.2] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 0.1 [0.1, 0.2] | 7,970 | 7,970 | yes |
| unseen real | role | FPR | 2.1 [1.9, 2.2] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 2.1 [1.9, 2.2] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.1 [0.0, 0.1] | 5,754 | 5,754 | yes |
| laion (seen) | source | FPR | 0.4 [0.1, 0.7] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 2.7 [1.4, 4.5] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 3.5 [2.6, 4.5] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 2.0 [1.2, 3.0] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 5.7 [4.1, 7.8] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 1.4 [0.5, 2.4] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 1.3 [0.4, 2.4] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 2.0 [0.0, 5.2] | 100 | 100 |  |
| render | hard-negative | FPR | 1.6 [0.8, 2.7] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.9 [0.3, 1.7] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.0 [0.0, 0.0] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 71.5 [68.0, 75.1] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 63.3 [60.2, 67.0] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 68.7 [65.6, 72.2] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 1.6 [1.1, 2.5] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 1.8 [1.2, 3.0] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 1.6 [1.0, 2.3] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 74.1 [70.9, 76.9] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 95.8 [93.7, 97.5] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 96.8 [94.3, 98.9] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 77.1 [75.3, 79.4] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 70.9 [67.2, 74.4] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 74.6 [71.8, 77.0] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 40.3 [36.1, 44.7] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 71.5 [69.3, 74.0] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 0.4 [0.1, 0.7] | 2,096 | 2,096 | yes |
| genimage-sd14-test real | dataset | FPR | 0.2 [0.0, 0.5] | 1,002 | 1,002 | yes |
| openfake-core-v2 real | dataset | FPR | 1.2 [1.1, 1.2] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
