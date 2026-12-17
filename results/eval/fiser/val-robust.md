## fiser: val, robust track

Benchmark 2.0.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 55.5 [53.9, 57.6] | 29,175 | 25,593 |
| Macro TPR at 1% FPR, seen families, % | 54.2 [52.0, 56.9] | 20,625 | 18,701 |
| Macro TPR at 1% FPR, unseen families, % | 57.0 [55.1, 59.0] | 22,910 | 21,729 |
| Macro TPR at 0.1% FPR, % | 35.3 [27.5, 39.2] | 29,175 | 25,593 |
| ROC-AUC (main pool) | 0.923 [0.920, 0.926] | 29,316 | 25,640 |
| Balanced accuracy at the threshold | 0.758 [0.750, 0.767] | 29,316 | 25,640 |
| ECE | 0.179 [0.175, 0.184] | 29,316 | 25,640 |
| Brier score | 0.176 [0.174, 0.178] | 29,316 | 25,640 |
| Threshold | 0.507 [0.491, 0.511] | 14,360 | 14,360 |
| ROC-AUC, aigi-26 | 0.892 [0.882, 0.904] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.820 [0.804, 0.836] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.858 [0.843, 0.872] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 36.7 [30.1, 44.8] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 53.2 [49.9, 56.5] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 74.1 [69.8, 78.4] | 467 | 461 |  |
| firefly (seen) | family | TPR | 52.7 [47.5, 57.8] | 383 | 383 |  |
| flux (seen) | family | TPR | 48.3 [45.3, 52.0] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 39.4 [30.6, 48.3] | 132 | 132 |  |
| got (seen) | family | TPR | 72.4 [64.3, 81.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 62.7 [60.6, 65.7] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 39.4 [28.7, 48.9] | 94 | 94 |  |
| hidream (seen) | family | TPR | 72.3 [59.5, 85.1] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 78.3 [74.3, 82.5] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 33.6 [28.9, 37.7] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 90.0 [86.9, 94.4] | 250 | 250 |  |
| imagen (seen) | family | TPR | 53.1 [47.5, 57.8] | 388 | 388 |  |
| infinity (seen) | family | TPR | 34.3 [24.5, 45.0] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 55.4 [50.4, 60.9] | 404 | 404 |  |
| lumina (seen) | family | TPR | 69.7 [63.5, 76.8] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 43.7 [39.8, 47.2] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 37.7 [34.8, 40.3] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 44.8 [35.6, 55.6] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 70.5 [61.7, 78.9] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 79.6 [75.1, 83.8] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 43.2 [39.1, 46.7] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 52.8 [48.7, 56.8] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 54.5 [48.5, 60.8] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 49.9 [45.7, 53.5] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 52.2 [47.7, 56.3] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 74.3 [68.7, 79.2] | 261 | 261 |  |
| z-image (seen) | family | TPR | 42.4 [37.1, 47.4] | 413 | 413 |  |
| seen fake | role | TPR | 50.3 [48.4, 52.4] | 6,312 | 4,388 | yes |
| unseen fake | role | TPR | 54.3 [52.6, 56.1] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 0.4 [0.3, 0.6] | 7,970 | 7,970 | yes |
| unseen real | role | FPR | 1.7 [1.5, 1.9] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.7 [1.5, 1.9] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.1 [0.0, 0.2] | 5,754 | 5,754 | yes |
| laion (seen) | source | FPR | 1.3 [0.8, 1.7] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 2.5 [0.0, 5.7] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 4.6 [2.9, 6.5] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 3.6 [2.7, 4.8] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 2.3 [1.5, 3.5] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 5.6 [3.8, 7.7] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 3.0 [1.4, 4.4] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 3.4 [1.6, 5.2] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 1.0 [0.0, 3.3] | 100 | 100 |  |
| render | hard-negative | FPR | 1.1 [0.3, 1.8] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 2.2 [1.1, 3.4] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.1 [0.0, 0.4] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 1.4 [0.6, 2.3] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 43.5 [40.4, 47.8] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 36.5 [33.8, 39.6] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 53.5 [50.2, 56.8] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 1.8 [1.1, 2.6] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 2.6 [1.7, 3.5] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 3.0 [2.0, 4.0] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 47.2 [44.2, 50.1] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 55.2 [50.9, 60.8] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 48.4 [39.9, 54.1] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 58.0 [56.3, 60.0] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 46.2 [42.7, 50.3] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 50.9 [47.9, 53.9] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 33.7 [29.6, 36.9] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 54.5 [52.3, 56.7] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 1.3 [0.8, 1.7] | 2,096 | 2,096 | yes |
| genimage-sd14-test real | dataset | FPR | 0.0 [0.0, 0.2] | 1,002 | 1,002 | yes |
| openfake-core-v2 real | dataset | FPR | 1.0 [0.9, 1.1] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 2.5 [0.0, 5.7] | 120 | 120 |  |
| 1 JPEG | degradation | TPR | 66.4 [64.4, 68.2] | 5,017 | 4,287 | yes |
| 2 JPEG | degradation | TPR | 50.1 [48.0, 52.0] | 4,916 | 4,236 | yes |
| 3 JPEG | degradation | TPR | 41.4 [39.5, 43.6] | 5,023 | 4,350 | yes |
| blur | degradation | TPR | 50.9 [49.0, 53.1] | 3,791 | 3,356 | yes |
| color | degradation | TPR | 50.6 [48.6, 52.6] | 5,954 | 5,021 | yes |
| crop | degradation | TPR | 39.9 [38.1, 42.3] | 4,451 | 3,897 | yes |
| last JPEG q50-64 | degradation | TPR | 45.1 [43.2, 47.2] | 4,861 | 4,203 | yes |
| last JPEG q65-79 | degradation | TPR | 51.9 [50.0, 54.1] | 4,803 | 4,136 | yes |
| last JPEG q80-95 | degradation | TPR | 60.2 [58.1, 62.1] | 5,292 | 4,519 | yes |
| noise | degradation | TPR | 49.8 [48.0, 52.0] | 4,516 | 3,946 | yes |
| resize | degradation | TPR | 46.7 [44.9, 48.7] | 5,911 | 5,019 | yes |
| screenshot | degradation | TPR | 51.2 [48.1, 54.0] | 1,496 | 1,421 | yes |
| sharpen | degradation | TPR | 56.3 [53.2, 59.0] | 1,610 | 1,521 | yes |
| 1 JPEG | degradation | FPR | 2.2 [1.9, 2.4] | 4,762 | 4,762 | yes |
| 2 JPEG | degradation | FPR | 0.6 [0.4, 0.8] | 4,811 | 4,811 | yes |
| 3 JPEG | degradation | FPR | 0.3 [0.1, 0.4] | 4,787 | 4,787 | yes |
| blur | degradation | FPR | 0.7 [0.5, 1.0] | 3,563 | 3,563 | yes |
| color | degradation | FPR | 0.9 [0.7, 1.1] | 5,679 | 5,679 | yes |
| crop | degradation | FPR | 0.6 [0.4, 0.8] | 4,395 | 4,395 | yes |
| last JPEG q50-64 | degradation | FPR | 0.3 [0.2, 0.5] | 4,666 | 4,666 | yes |
| last JPEG q65-79 | degradation | FPR | 0.9 [0.7, 1.1] | 4,702 | 4,702 | yes |
| last JPEG q80-95 | degradation | FPR | 1.7 [1.4, 1.9] | 4,992 | 4,992 | yes |
| noise | degradation | FPR | 0.9 [0.6, 1.1] | 4,257 | 4,257 | yes |
| resize | degradation | FPR | 0.8 [0.6, 1.0] | 5,851 | 5,851 | yes |
| screenshot | degradation | FPR | 0.4 [0.1, 0.7] | 1,418 | 1,418 | yes |
| sharpen | degradation | FPR | 2.5 [1.8, 3.1] | 1,631 | 1,631 | yes |
