## fiser: val, robust track

Benchmark 2.2.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 55.1 [53.4, 56.9] | 29,175 | 25,593 |
| Macro TPR at 1% FPR, seen families, % | 53.6 [51.5, 55.9] | 20,625 | 18,701 |
| Macro TPR at 1% FPR, unseen families, % | 56.7 [54.8, 58.4] | 22,910 | 21,729 |
| Macro TPR at 0.1% FPR, % | 35.1 [31.1, 37.9] | 29,175 | 25,593 |
| ROC-AUC (main pool) | 0.922 [0.919, 0.925] | 29,316 | 25,640 |
| Balanced accuracy at the threshold | 0.755 [0.747, 0.763] | 29,316 | 25,640 |
| ECE | 0.184 [0.180, 0.189] | 29,316 | 25,640 |
| Brier score | 0.176 [0.174, 0.178] | 29,316 | 25,640 |
| Threshold | 0.510 [0.493, 0.528] | 14,360 | 14,360 |
| ROC-AUC, aigi-26 | 0.890 [0.879, 0.902] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.819 [0.803, 0.834] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.856 [0.841, 0.870] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 38.8 [31.4, 46.5] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 53.0 [49.4, 56.0] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 73.7 [69.3, 77.8] | 467 | 461 |  |
| firefly (seen) | family | TPR | 52.0 [46.9, 57.2] | 383 | 383 |  |
| flux (seen) | family | TPR | 47.7 [44.4, 51.4] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 39.4 [30.3, 47.9] | 132 | 132 |  |
| got (seen) | family | TPR | 72.4 [63.6, 79.8] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 62.4 [59.7, 64.7] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 39.4 [28.6, 49.0] | 94 | 94 |  |
| hidream (seen) | family | TPR | 70.2 [56.8, 83.8] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 77.6 [73.5, 81.8] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 32.1 [28.1, 36.3] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 91.2 [87.4, 94.5] | 250 | 250 |  |
| imagen (seen) | family | TPR | 50.5 [45.0, 55.4] | 388 | 388 |  |
| infinity (seen) | family | TPR | 33.3 [23.5, 44.5] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 54.7 [49.6, 59.9] | 404 | 404 |  |
| lumina (seen) | family | TPR | 69.2 [62.6, 75.8] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 43.3 [39.4, 46.9] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 36.9 [34.1, 39.6] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 44.8 [35.6, 55.6] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 70.5 [61.1, 78.7] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 78.8 [74.6, 83.0] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 43.1 [39.1, 46.3] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 52.4 [48.1, 56.6] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 53.3 [46.8, 59.3] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 49.2 [45.3, 53.1] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 51.6 [47.2, 55.6] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 74.3 [68.2, 79.5] | 261 | 261 |  |
| z-image (seen) | family | TPR | 41.4 [36.5, 46.1] | 413 | 413 |  |
| seen fake | role | TPR | 49.6 [47.7, 51.6] | 6,312 | 4,388 | yes |
| unseen fake | role | TPR | 53.9 [52.1, 55.5] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 0.4 [0.3, 0.6] | 7,970 | 7,970 | yes |
| unseen real | role | FPR | 1.7 [1.5, 1.9] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.7 [1.5, 1.9] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.1 [0.0, 0.2] | 5,754 | 5,754 | yes |
| laion (seen) | source | FPR | 1.2 [0.7, 1.6] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 3.3 [0.8, 7.1] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 4.6 [3.0, 6.7] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 3.4 [2.5, 4.5] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 2.1 [1.3, 3.1] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 5.4 [3.7, 7.6] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 3.0 [1.6, 4.7] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 3.4 [1.8, 5.3] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 1.0 [0.0, 3.3] | 100 | 100 |  |
| render | hard-negative | FPR | 0.9 [0.3, 1.8] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 2.3 [1.3, 3.7] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.1 [0.0, 0.3] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 1.1 [0.3, 1.9] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 43.3 [39.5, 46.8] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 35.6 [32.8, 38.8] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 52.7 [49.8, 56.1] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 1.4 [0.9, 2.4] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 2.4 [1.7, 3.5] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 2.7 [1.8, 3.8] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 46.2 [43.3, 48.8] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 54.9 [50.4, 59.8] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 44.8 [38.5, 50.9] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 58.0 [56.0, 59.7] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 46.4 [42.8, 50.2] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 51.2 [48.1, 54.3] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 32.7 [28.9, 36.3] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 53.2 [51.1, 55.3] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 1.2 [0.7, 1.6] | 2,096 | 2,096 | yes |
| genimage-sd14-test real | dataset | FPR | 0.1 [0.0, 0.3] | 1,002 | 1,002 | yes |
| openfake-core-v2 real | dataset | FPR | 1.0 [0.9, 1.1] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 3.3 [0.8, 7.1] | 120 | 120 |  |
| 1 JPEG | degradation | TPR | 65.8 [63.8, 67.6] | 5,017 | 4,287 | yes |
| 2 JPEG | degradation | TPR | 49.3 [47.3, 51.3] | 4,916 | 4,236 | yes |
| 3 JPEG | degradation | TPR | 41.0 [38.9, 43.0] | 5,023 | 4,350 | yes |
| blur | degradation | TPR | 50.6 [48.3, 52.6] | 3,791 | 3,356 | yes |
| color | degradation | TPR | 49.9 [48.0, 52.0] | 5,954 | 5,021 | yes |
| crop | degradation | TPR | 39.5 [37.6, 41.5] | 4,451 | 3,897 | yes |
| last JPEG q50-64 | degradation | TPR | 44.8 [42.6, 46.7] | 4,861 | 4,203 | yes |
| last JPEG q65-79 | degradation | TPR | 51.4 [49.4, 53.4] | 4,803 | 4,136 | yes |
| last JPEG q80-95 | degradation | TPR | 59.3 [57.3, 61.2] | 5,292 | 4,519 | yes |
| noise | degradation | TPR | 49.4 [47.4, 51.4] | 4,516 | 3,946 | yes |
| resize | degradation | TPR | 46.4 [44.4, 48.4] | 5,911 | 5,019 | yes |
| screenshot | degradation | TPR | 51.0 [48.0, 53.6] | 1,496 | 1,421 | yes |
| sharpen | degradation | TPR | 56.0 [52.9, 58.9] | 1,610 | 1,521 | yes |
| 1 JPEG | degradation | FPR | 2.2 [1.9, 2.4] | 4,762 | 4,762 | yes |
| 2 JPEG | degradation | FPR | 0.6 [0.4, 0.8] | 4,811 | 4,811 | yes |
| 3 JPEG | degradation | FPR | 0.3 [0.1, 0.4] | 4,787 | 4,787 | yes |
| blur | degradation | FPR | 0.7 [0.5, 1.0] | 3,563 | 3,563 | yes |
| color | degradation | FPR | 1.0 [0.7, 1.2] | 5,679 | 5,679 | yes |
| crop | degradation | FPR | 0.6 [0.4, 0.8] | 4,395 | 4,395 | yes |
| last JPEG q50-64 | degradation | FPR | 0.4 [0.2, 0.6] | 4,666 | 4,666 | yes |
| last JPEG q65-79 | degradation | FPR | 0.9 [0.7, 1.1] | 4,702 | 4,702 | yes |
| last JPEG q80-95 | degradation | FPR | 1.7 [1.4, 1.9] | 4,992 | 4,992 | yes |
| noise | degradation | FPR | 1.0 [0.7, 1.2] | 4,257 | 4,257 | yes |
| resize | degradation | FPR | 0.7 [0.5, 0.9] | 5,851 | 5,851 | yes |
| screenshot | degradation | FPR | 0.4 [0.1, 0.8] | 1,418 | 1,418 | yes |
| sharpen | degradation | FPR | 2.5 [1.8, 3.2] | 1,631 | 1,631 | yes |
