## qwen3_vl: val, clean track

Benchmark 2.0.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 52.7 [51.0, 54.2] | 29,175 | 25,593 |
| Macro TPR at 1% FPR, seen families, % | 51.1 [49.0, 53.0] | 20,625 | 18,701 |
| Macro TPR at 1% FPR, unseen families, % | 54.5 [52.6, 56.1] | 22,910 | 21,729 |
| Macro TPR at 0.1% FPR, % | 41.9 [39.2, 44.2] | 29,175 | 25,593 |
| ROC-AUC (main pool) | 0.817 [0.811, 0.822] | 29,316 | 25,640 |
| Balanced accuracy at the threshold | 0.721 [0.715, 0.727] | 29,316 | 25,640 |
| ECE | 0.137 [0.133, 0.142] | 29,316 | 25,640 |
| Brier score | 0.194 [0.191, 0.198] | 29,316 | 25,640 |
| Threshold | 0.989 [0.987, 0.991] | 14,360 | 14,360 |
| ROC-AUC, aigi-26 | 0.725 [0.706, 0.745] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.674 [0.654, 0.694] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.715 [0.694, 0.734] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 51.7 [43.2, 59.1] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 52.5 [49.6, 55.4] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 69.4 [64.7, 73.6] | 467 | 461 |  |
| firefly (seen) | family | TPR | 33.7 [29.2, 38.3] | 383 | 383 |  |
| flux (seen) | family | TPR | 38.0 [34.9, 40.7] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 48.5 [39.2, 57.5] | 132 | 132 |  |
| got (seen) | family | TPR | 89.5 [82.4, 94.7] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 54.2 [51.6, 56.5] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 42.6 [31.6, 52.7] | 94 | 94 |  |
| hidream (seen) | family | TPR | 72.3 [57.1, 84.0] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 68.0 [63.5, 72.3] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 31.7 [28.0, 35.8] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 90.0 [85.8, 93.5] | 250 | 250 |  |
| imagen (seen) | family | TPR | 37.6 [33.0, 42.8] | 388 | 388 |  |
| infinity (seen) | family | TPR | 44.8 [34.3, 53.7] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 37.6 [32.9, 42.3] | 404 | 404 |  |
| lumina (seen) | family | TPR | 74.9 [68.7, 81.0] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 42.0 [38.7, 45.2] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 34.0 [31.4, 36.3] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 56.2 [46.1, 65.7] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 81.9 [73.7, 89.2] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 69.4 [64.2, 73.9] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 33.9 [29.8, 37.0] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 36.1 [32.7, 40.1] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 63.9 [57.5, 70.5] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 13.2 [11.0, 15.6] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 62.0 [57.4, 66.0] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 79.3 [74.7, 84.6] | 261 | 261 |  |
| z-image (seen) | family | TPR | 29.8 [25.2, 34.0] | 413 | 413 |  |
| seen fake | role | TPR | 40.4 [38.9, 41.9] | 6,312 | 4,388 | yes |
| unseen fake | role | TPR | 48.8 [47.1, 50.1] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 0.7 [0.6, 0.9] | 7,970 | 7,970 | yes |
| unseen real | role | FPR | 1.3 [1.1, 1.5] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.3 [1.1, 1.5] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.2 [0.1, 0.4] | 5,754 | 5,754 | yes |
| laion (seen) | source | FPR | 2.1 [1.6, 2.6] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 0.8 [0.0, 2.9] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 0.8 [0.2, 1.5] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 2.9 [1.8, 3.6] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 4.5 [2.9, 5.6] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 0.3 [0.0, 0.7] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 0.9 [0.2, 1.6] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 0.4 [0.0, 1.1] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 3.0 [0.0, 6.6] | 100 | 100 |  |
| render | hard-negative | FPR | 56.8 [50.3, 62.0] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.1 [0.0, 0.4] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.2] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 4.6 [2.8, 6.3] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 34.6 [31.1, 37.3] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 23.6 [21.2, 26.0] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 39.3 [36.5, 41.9] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 2.2 [1.5, 3.0] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 4.5 [3.4, 5.7] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 2.9 [2.0, 3.8] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 43.1 [40.6, 45.6] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 70.9 [65.2, 75.2] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 6.4 [3.7, 9.7] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 57.9 [56.0, 59.5] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 36.8 [33.6, 40.2] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 26.3 [24.2, 28.3] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 32.8 [29.2, 36.5] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 40.6 [38.8, 42.3] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 2.1 [1.6, 2.6] | 2,096 | 2,096 | yes |
| genimage-sd14-test real | dataset | FPR | 0.3 [0.0, 0.7] | 1,002 | 1,002 | yes |
| openfake-core-v2 real | dataset | FPR | 0.9 [0.7, 0.9] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 0.8 [0.0, 2.9] | 120 | 120 |  |
