## veritaspp: val, robust track

Benchmark 2.0.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 48.2 [46.7, 49.7] | 29,175 | 25,593 |
| Macro TPR at 1% FPR, seen families, % | 46.5 [44.6, 48.3] | 20,625 | 18,701 |
| Macro TPR at 1% FPR, unseen families, % | 50.0 [48.2, 51.9] | 22,910 | 21,729 |
| Macro TPR at 0.1% FPR, % | 33.4 [31.2, 38.2] | 29,175 | 25,593 |
| ROC-AUC (main pool) | 0.845 [0.840, 0.850] | 29,316 | 25,640 |
| Balanced accuracy at the threshold | 0.709 [0.702, 0.716] | 29,316 | 25,640 |
| ECE | 0.193 [0.188, 0.198] | 29,316 | 25,640 |
| Brier score | 0.205 [0.201, 0.208] | 29,316 | 25,640 |
| Threshold | 0.488 [0.473, 0.500] | 14,360 | 14,360 |
| ROC-AUC, aigi-26 | 0.731 [0.711, 0.751] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.667 [0.647, 0.687] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.753 [0.734, 0.772] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 36.1 [28.1, 43.4] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 48.9 [45.7, 52.0] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 69.4 [65.0, 73.9] | 467 | 461 |  |
| firefly (seen) | family | TPR | 34.2 [29.4, 39.4] | 383 | 383 |  |
| flux (seen) | family | TPR | 30.2 [27.3, 33.2] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 43.2 [34.6, 51.9] | 132 | 132 |  |
| got (seen) | family | TPR | 77.1 [68.4, 84.4] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 54.3 [52.0, 56.9] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 37.2 [27.8, 47.4] | 94 | 94 |  |
| hidream (seen) | family | TPR | 44.7 [30.8, 60.4] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 59.0 [54.6, 63.9] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 30.7 [26.5, 34.3] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 94.0 [90.7, 97.2] | 250 | 250 |  |
| imagen (seen) | family | TPR | 37.6 [32.9, 42.6] | 388 | 388 |  |
| infinity (seen) | family | TPR | 28.6 [19.2, 37.1] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 33.2 [28.6, 38.1] | 404 | 404 |  |
| lumina (seen) | family | TPR | 66.2 [58.6, 72.3] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 34.6 [31.5, 38.0] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 36.0 [33.7, 38.5] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 49.5 [38.9, 59.4] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 74.3 [65.3, 82.1] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 56.6 [51.8, 61.8] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 29.9 [26.3, 33.7] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 33.2 [29.6, 37.0] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 63.1 [57.0, 69.7] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 15.4 [13.0, 18.0] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 60.4 [56.2, 64.6] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 76.2 [70.7, 81.3] | 261 | 261 |  |
| z-image (seen) | family | TPR | 30.0 [25.6, 34.7] | 413 | 413 |  |
| seen fake | role | TPR | 37.0 [35.4, 38.6] | 6,312 | 4,388 | yes |
| unseen fake | role | TPR | 46.9 [45.4, 48.4] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 1.0 [0.8, 1.1] | 7,970 | 7,970 | yes |
| unseen real | role | FPR | 1.0 [0.8, 1.2] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.0 [0.8, 1.2] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.3 [0.2, 0.5] | 5,754 | 5,754 | yes |
| laion (seen) | source | FPR | 2.8 [2.3, 3.4] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 1.7 [0.0, 4.5] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 0.5 [0.0, 1.2] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 13.5 [11.3, 16.0] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 20.9 [17.7, 24.8] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 1.6 [0.7, 2.5] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 0.9 [0.2, 1.7] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 1.1 [0.2, 2.1] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 0.0 [0.0, 0.0] | 100 | 100 |  |
| render | hard-negative | FPR | 22.2 [18.7, 25.9] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.8 [0.3, 1.6] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.3 [0.0, 0.7] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 1.1 [0.3, 2.0] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 30.9 [28.2, 33.1] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 23.0 [20.6, 25.4] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 40.1 [37.1, 43.0] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 2.9 [2.0, 3.7] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 5.5 [4.2, 6.9] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 3.3 [2.4, 4.3] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 40.2 [37.6, 42.7] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 56.8 [51.9, 61.8] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 8.4 [5.2, 12.1] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 55.1 [53.1, 56.8] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 26.9 [23.6, 30.3] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 26.2 [23.9, 28.6] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 36.5 [32.9, 40.4] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 38.6 [36.9, 40.5] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 2.8 [2.3, 3.4] | 2,096 | 2,096 | yes |
| genimage-sd14-test real | dataset | FPR | 0.3 [0.0, 0.7] | 1,002 | 1,002 | yes |
| openfake-core-v2 real | dataset | FPR | 0.7 [0.6, 0.8] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 1.7 [0.0, 4.5] | 120 | 120 |  |
| 1 JPEG | degradation | TPR | 47.2 [45.4, 49.0] | 5,017 | 4,287 | yes |
| 2 JPEG | degradation | TPR | 42.0 [40.5, 43.9] | 4,916 | 4,236 | yes |
| 3 JPEG | degradation | TPR | 38.9 [37.3, 40.5] | 5,023 | 4,350 | yes |
| blur | degradation | TPR | 38.3 [36.3, 40.1] | 3,791 | 3,356 | yes |
| color | degradation | TPR | 41.8 [40.3, 43.5] | 5,954 | 5,021 | yes |
| crop | degradation | TPR | 34.3 [32.6, 36.1] | 4,451 | 3,897 | yes |
| last JPEG q50-64 | degradation | TPR | 39.2 [37.7, 41.1] | 4,861 | 4,203 | yes |
| last JPEG q65-79 | degradation | TPR | 42.7 [40.8, 44.5] | 4,803 | 4,136 | yes |
| last JPEG q80-95 | degradation | TPR | 46.0 [44.6, 47.6] | 5,292 | 4,519 | yes |
| noise | degradation | TPR | 38.6 [36.7, 40.6] | 4,516 | 3,946 | yes |
| resize | degradation | TPR | 38.2 [36.6, 39.9] | 5,911 | 5,019 | yes |
| screenshot | degradation | TPR | 38.1 [35.5, 40.8] | 1,496 | 1,421 | yes |
| sharpen | degradation | TPR | 40.3 [37.9, 43.3] | 1,610 | 1,521 | yes |
| 1 JPEG | degradation | FPR | 1.1 [0.9, 1.3] | 4,762 | 4,762 | yes |
| 2 JPEG | degradation | FPR | 1.1 [0.8, 1.3] | 4,811 | 4,811 | yes |
| 3 JPEG | degradation | FPR | 0.8 [0.6, 1.1] | 4,787 | 4,787 | yes |
| blur | degradation | FPR | 1.0 [0.8, 1.3] | 3,563 | 3,563 | yes |
| color | degradation | FPR | 1.1 [0.9, 1.3] | 5,679 | 5,679 | yes |
| crop | degradation | FPR | 0.7 [0.5, 1.0] | 4,395 | 4,395 | yes |
| last JPEG q50-64 | degradation | FPR | 0.9 [0.7, 1.2] | 4,666 | 4,666 | yes |
| last JPEG q65-79 | degradation | FPR | 1.0 [0.8, 1.3] | 4,702 | 4,702 | yes |
| last JPEG q80-95 | degradation | FPR | 1.1 [0.8, 1.3] | 4,992 | 4,992 | yes |
| noise | degradation | FPR | 0.8 [0.6, 1.0] | 4,257 | 4,257 | yes |
| resize | degradation | FPR | 1.0 [0.8, 1.2] | 5,851 | 5,851 | yes |
| screenshot | degradation | FPR | 1.2 [0.7, 1.8] | 1,418 | 1,418 | yes |
| sharpen | degradation | FPR | 0.8 [0.4, 1.2] | 1,631 | 1,631 | yes |
