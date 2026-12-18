## fiser: val, clean track

Benchmark 2.0.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 81.6 [80.0, 82.9] | 29,175 | 25,593 |
| Macro TPR at 1% FPR, seen families, % | 84.9 [83.5, 86.1] | 20,625 | 18,701 |
| Macro TPR at 1% FPR, unseen families, % | 78.0 [76.1, 79.9] | 22,910 | 21,729 |
| Macro TPR at 0.1% FPR, % | 55.8 [47.1, 61.0] | 29,175 | 25,593 |
| ROC-AUC (main pool) | 0.974 [0.972, 0.975] | 29,316 | 25,640 |
| Balanced accuracy at the threshold | 0.873 [0.865, 0.881] | 29,316 | 25,640 |
| ECE | 0.220 [0.217, 0.223] | 29,316 | 25,640 |
| Brier score | 0.114 [0.113, 0.115] | 29,316 | 25,640 |
| Threshold | 0.686 [0.680, 0.691] | 14,360 | 14,360 |
| ROC-AUC, aigi-26 | 0.943 [0.934, 0.951] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.907 [0.896, 0.918] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.933 [0.923, 0.944] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 84.4 [77.6, 89.9] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 72.5 [69.6, 75.5] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 86.9 [83.8, 90.5] | 467 | 461 |  |
| firefly (seen) | family | TPR | 77.0 [72.6, 81.1] | 383 | 383 |  |
| flux (seen) | family | TPR | 76.1 [73.3, 79.0] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 66.7 [58.2, 75.4] | 132 | 132 |  |
| got (seen) | family | TPR | 99.0 [96.9, 100.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 79.5 [77.4, 81.6] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 56.4 [46.7, 66.7] | 94 | 94 |  |
| hidream (seen) | family | TPR | 83.0 [71.1, 92.9] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 97.6 [96.0, 98.8] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 64.6 [60.3, 69.0] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 99.2 [98.0, 100.0] | 250 | 250 |  |
| imagen (seen) | family | TPR | 81.7 [77.7, 85.7] | 388 | 388 |  |
| infinity (seen) | family | TPR | 85.7 [78.7, 92.5] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 80.7 [76.6, 84.6] | 404 | 404 |  |
| lumina (seen) | family | TPR | 92.3 [88.3, 96.0] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 81.9 [78.8, 84.2] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 49.0 [46.1, 52.0] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 92.4 [87.1, 97.1] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 94.9 [92.7, 97.3] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 63.0 [58.9, 67.4] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 75.4 [71.5, 79.3] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 77.3 [71.4, 82.4] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 96.9 [95.9, 98.0] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 69.0 [64.7, 73.3] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 90.0 [86.0, 93.6] | 261 | 261 |  |
| z-image (seen) | family | TPR | 68.5 [62.7, 73.2] | 413 | 413 |  |
| seen fake | role | TPR | 81.3 [79.7, 82.6] | 6,312 | 4,388 | yes |
| unseen fake | role | TPR | 71.6 [69.7, 73.4] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 0.2 [0.1, 0.3] | 7,970 | 7,970 | yes |
| unseen real | role | FPR | 2.0 [1.8, 2.1] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 2.0 [1.8, 2.1] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.1 [0.0, 0.1] | 5,754 | 5,754 | yes |
| laion (seen) | source | FPR | 0.5 [0.2, 0.8] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 3.3 [0.7, 7.0] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 6.8 [4.8, 9.2] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 2.5 [1.8, 3.4] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 1.9 [1.1, 2.8] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 3.4 [2.2, 5.1] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 2.3 [1.1, 3.6] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 2.8 [1.4, 4.3] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 0.0 [0.0, 0.0] | 100 | 100 |  |
| render | hard-negative | FPR | 1.3 [0.6, 2.3] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 3.5 [2.0, 4.8] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.6 [0.1, 1.3] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 49.9 [47.0, 53.0] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 59.8 [56.8, 63.0] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 76.1 [73.5, 78.7] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 1.9 [1.1, 2.8] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 2.6 [1.8, 3.6] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 3.3 [2.2, 4.3] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 74.6 [72.1, 77.1] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 95.2 [93.3, 97.0] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 98.8 [97.2, 100.0] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 78.1 [76.3, 79.9] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 73.3 [70.1, 76.7] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 88.2 [86.4, 89.9] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 42.2 [38.6, 46.5] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 73.7 [71.5, 75.7] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 0.5 [0.2, 0.8] | 2,096 | 2,096 | yes |
| genimage-sd14-test real | dataset | FPR | 0.1 [0.0, 0.4] | 1,002 | 1,002 | yes |
| openfake-core-v2 real | dataset | FPR | 1.1 [1.1, 1.2] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 3.3 [0.7, 7.0] | 120 | 120 |  |
