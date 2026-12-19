## veritaspp: val, clean track

Benchmark 2.0.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 63.2 [61.5, 65.7] | 29,175 | 25,593 |
| Macro TPR at 1% FPR, seen families, % | 62.0 [59.9, 64.5] | 20,625 | 18,701 |
| Macro TPR at 1% FPR, unseen families, % | 64.4 [62.5, 67.1] | 22,910 | 21,729 |
| Macro TPR at 0.1% FPR, % | 44.9 [41.1, 49.6] | 29,175 | 25,593 |
| ROC-AUC (main pool) | 0.903 [0.899, 0.907] | 29,316 | 25,640 |
| Balanced accuracy at the threshold | 0.775 [0.767, 0.787] | 29,316 | 25,640 |
| ECE | 0.128 [0.123, 0.132] | 29,316 | 25,640 |
| Brier score | 0.145 [0.141, 0.148] | 29,316 | 25,640 |
| Threshold | 0.590 [0.562, 0.607] | 14,360 | 14,360 |
| ROC-AUC, aigi-26 | 0.808 [0.792, 0.825] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.783 [0.767, 0.800] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.848 [0.834, 0.862] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 57.8 [50.6, 68.1] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 58.5 [55.7, 61.5] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 76.2 [72.1, 80.4] | 467 | 461 |  |
| firefly (seen) | family | TPR | 42.6 [37.5, 47.9] | 383 | 383 |  |
| flux (seen) | family | TPR | 47.4 [43.5, 50.8] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 59.1 [50.4, 67.8] | 132 | 132 |  |
| got (seen) | family | TPR | 95.2 [91.0, 99.1] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 66.0 [63.5, 68.4] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 45.7 [36.0, 56.4] | 94 | 94 |  |
| hidream (seen) | family | TPR | 78.7 [65.9, 89.5] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 76.8 [72.4, 81.2] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 44.3 [39.8, 49.2] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 97.2 [94.1, 99.2] | 250 | 250 |  |
| imagen (seen) | family | TPR | 49.0 [43.9, 55.0] | 388 | 388 |  |
| infinity (seen) | family | TPR | 61.9 [52.1, 71.6] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 46.0 [41.3, 51.4] | 404 | 404 |  |
| lumina (seen) | family | TPR | 83.1 [78.1, 88.5] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 53.8 [50.5, 59.3] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 47.1 [44.3, 50.6] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 75.2 [65.8, 82.8] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 94.3 [88.5, 99.0] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 79.9 [75.9, 84.9] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 42.0 [37.4, 46.0] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 45.3 [41.1, 49.3] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 78.0 [72.7, 83.1] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 27.4 [24.4, 31.7] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 73.7 [69.4, 77.8] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 89.3 [85.5, 93.4] | 261 | 261 |  |
| z-image (seen) | family | TPR | 38.3 [33.4, 43.1] | 413 | 413 |  |
| seen fake | role | TPR | 51.0 [49.1, 53.8] | 6,312 | 4,388 | yes |
| unseen fake | role | TPR | 59.6 [57.8, 61.8] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 0.8 [0.6, 0.9] | 7,970 | 7,970 | yes |
| unseen real | role | FPR | 1.3 [1.1, 1.5] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.3 [1.1, 1.5] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.3 [0.2, 0.5] | 5,754 | 5,754 | yes |
| laion (seen) | source | FPR | 1.8 [1.4, 2.3] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 1.7 [0.0, 4.4] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 1.7 [0.7, 3.0] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 7.7 [5.8, 11.5] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 10.6 [7.7, 16.4] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 3.1 [2.0, 4.5] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 1.0 [0.3, 2.1] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 1.1 [0.2, 2.2] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 1.0 [0.0, 3.4] | 100 | 100 |  |
| render | hard-negative | FPR | 26.5 [21.3, 33.8] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.6 [0.1, 1.2] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.3 [0.0, 0.9] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 47.8 [44.6, 51.8] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 39.3 [36.3, 42.5] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 55.6 [52.4, 59.2] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 3.0 [2.2, 4.2] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 4.8 [3.7, 6.4] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 3.7 [2.6, 4.7] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 55.9 [53.0, 59.4] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 83.6 [79.5, 87.4] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 21.6 [16.5, 28.5] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 67.6 [65.9, 70.1] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 39.8 [35.9, 43.7] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 35.9 [33.6, 39.2] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 47.9 [43.8, 52.6] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 51.7 [49.6, 54.4] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 1.8 [1.4, 2.3] | 2,096 | 2,096 | yes |
| genimage-sd14-test real | dataset | FPR | 0.5 [0.1, 1.0] | 1,002 | 1,002 | yes |
| openfake-core-v2 real | dataset | FPR | 0.9 [0.8, 1.0] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 1.7 [0.0, 4.4] | 120 | 120 |  |
