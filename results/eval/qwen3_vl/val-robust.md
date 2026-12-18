## qwen3_vl: val, robust track

Benchmark 2.0.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 30.7 [29.1, 31.9] | 29,175 | 25,593 |
| Macro TPR at 1% FPR, seen families, % | 29.2 [27.2, 30.9] | 20,625 | 18,701 |
| Macro TPR at 1% FPR, unseen families, % | 32.3 [30.3, 33.7] | 22,910 | 21,729 |
| Macro TPR at 0.1% FPR, % | 22.1 [18.9, 24.2] | 29,175 | 25,593 |
| ROC-AUC (main pool) | 0.725 [0.718, 0.731] | 29,316 | 25,640 |
| Balanced accuracy at the threshold | 0.625 [0.618, 0.629] | 29,316 | 25,640 |
| ECE | 0.219 [0.214, 0.225] | 29,316 | 25,640 |
| Brier score | 0.271 [0.268, 0.275] | 29,316 | 25,640 |
| Threshold | 0.996 [0.996, 0.997] | 14,360 | 14,360 |
| ROC-AUC, aigi-26 | 0.659 [0.640, 0.679] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.586 [0.566, 0.607] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.612 [0.590, 0.634] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 21.8 [15.9, 28.7] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 37.2 [34.0, 40.2] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 51.4 [46.7, 55.9] | 467 | 461 |  |
| firefly (seen) | family | TPR | 22.2 [17.9, 26.5] | 383 | 383 |  |
| flux (seen) | family | TPR | 19.1 [16.5, 21.4] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 26.5 [19.7, 34.7] | 132 | 132 |  |
| got (seen) | family | TPR | 53.3 [43.7, 62.7] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 31.3 [28.6, 33.5] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 25.5 [16.5, 34.5] | 94 | 94 |  |
| hidream (seen) | family | TPR | 36.2 [22.7, 50.0] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 44.6 [39.6, 49.2] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 13.4 [10.3, 16.2] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 75.6 [69.6, 80.7] | 250 | 250 |  |
| imagen (seen) | family | TPR | 19.1 [15.0, 22.8] | 388 | 388 |  |
| infinity (seen) | family | TPR | 25.7 [17.1, 34.0] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 21.0 [17.2, 25.1] | 404 | 404 |  |
| lumina (seen) | family | TPR | 41.0 [34.4, 47.7] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 15.7 [13.4, 18.2] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 18.7 [16.6, 20.5] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 26.7 [17.5, 35.6] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 37.1 [28.0, 46.1] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 39.7 [34.5, 44.4] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 17.4 [14.4, 20.1] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 19.8 [16.3, 22.7] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 35.7 [29.5, 41.6] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 5.7 [4.3, 7.2] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 37.5 [33.0, 41.3] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 54.0 [47.3, 59.8] | 261 | 261 |  |
| z-image (seen) | family | TPR | 17.4 [13.6, 21.1] | 413 | 413 |  |
| seen fake | role | TPR | 22.3 [20.9, 23.4] | 6,312 | 4,388 | yes |
| unseen fake | role | TPR | 28.7 [27.0, 29.7] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 0.8 [0.6, 0.9] | 7,970 | 7,970 | yes |
| unseen real | role | FPR | 1.3 [1.1, 1.5] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.3 [1.1, 1.5] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.5 [0.3, 0.6] | 5,754 | 5,754 | yes |
| laion (seen) | source | FPR | 1.5 [1.0, 2.0] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 1.7 [0.0, 4.4] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 0.8 [0.0, 1.8] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 2.6 [1.8, 3.3] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 4.1 [2.8, 5.2] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 0.3 [0.0, 0.7] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 1.2 [0.2, 2.0] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 0.8 [0.0, 1.6] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 3.0 [0.0, 6.7] | 100 | 100 |  |
| render | hard-negative | FPR | 27.5 [23.0, 30.5] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 1.3 [0.5, 2.2] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.9 [0.1, 1.5] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 2.3 [0.9, 3.5] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 16.5 [14.1, 18.3] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 10.4 [8.5, 11.9] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 21.1 [18.6, 23.2] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 2.0 [1.2, 2.7] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 3.6 [2.7, 4.7] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 2.3 [1.5, 3.1] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 23.7 [21.3, 25.7] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 36.2 [31.1, 41.1] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 2.4 [0.8, 4.5] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 34.9 [32.9, 36.3] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 14.5 [11.9, 17.0] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 15.6 [14.1, 17.1] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 17.7 [14.5, 20.7] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 23.5 [21.6, 24.9] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 1.5 [1.0, 2.0] | 2,096 | 2,096 | yes |
| genimage-sd14-test real | dataset | FPR | 0.5 [0.0, 1.1] | 1,002 | 1,002 | yes |
| openfake-core-v2 real | dataset | FPR | 0.9 [0.8, 1.0] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 1.7 [0.0, 4.4] | 120 | 120 |  |
| 1 JPEG | degradation | TPR | 28.9 [27.1, 30.2] | 5,017 | 4,287 | yes |
| 2 JPEG | degradation | TPR | 24.9 [23.3, 26.2] | 4,916 | 4,236 | yes |
| 3 JPEG | degradation | TPR | 24.2 [22.5, 25.5] | 5,023 | 4,350 | yes |
| blur | degradation | TPR | 25.6 [23.2, 27.0] | 3,791 | 3,356 | yes |
| color | degradation | TPR | 25.4 [23.9, 26.6] | 5,954 | 5,021 | yes |
| crop | degradation | TPR | 21.1 [19.3, 22.4] | 4,451 | 3,897 | yes |
| last JPEG q50-64 | degradation | TPR | 24.0 [22.3, 25.2] | 4,861 | 4,203 | yes |
| last JPEG q65-79 | degradation | TPR | 25.0 [23.3, 26.3] | 4,803 | 4,136 | yes |
| last JPEG q80-95 | degradation | TPR | 28.7 [26.8, 30.0] | 5,292 | 4,519 | yes |
| noise | degradation | TPR | 21.9 [20.3, 23.2] | 4,516 | 3,946 | yes |
| resize | degradation | TPR | 23.8 [22.1, 24.9] | 5,911 | 5,019 | yes |
| screenshot | degradation | TPR | 27.1 [24.2, 29.2] | 1,496 | 1,421 | yes |
| sharpen | degradation | TPR | 21.7 [19.5, 23.8] | 1,610 | 1,521 | yes |
| 1 JPEG | degradation | FPR | 1.0 [0.8, 1.3] | 4,762 | 4,762 | yes |
| 2 JPEG | degradation | FPR | 0.8 [0.6, 1.1] | 4,811 | 4,811 | yes |
| 3 JPEG | degradation | FPR | 1.1 [0.9, 1.3] | 4,787 | 4,787 | yes |
| blur | degradation | FPR | 1.9 [1.6, 2.3] | 3,563 | 3,563 | yes |
| color | degradation | FPR | 1.2 [1.0, 1.4] | 5,679 | 5,679 | yes |
| crop | degradation | FPR | 1.5 [1.2, 1.8] | 4,395 | 4,395 | yes |
| last JPEG q50-64 | degradation | FPR | 1.2 [0.9, 1.4] | 4,666 | 4,666 | yes |
| last JPEG q65-79 | degradation | FPR | 0.8 [0.6, 1.0] | 4,702 | 4,702 | yes |
| last JPEG q80-95 | degradation | FPR | 1.0 [0.8, 1.3] | 4,992 | 4,992 | yes |
| noise | degradation | FPR | 0.8 [0.6, 1.1] | 4,257 | 4,257 | yes |
| resize | degradation | FPR | 1.4 [1.2, 1.6] | 5,851 | 5,851 | yes |
| screenshot | degradation | FPR | 3.1 [2.3, 3.9] | 1,418 | 1,418 | yes |
| sharpen | degradation | FPR | 0.6 [0.2, 1.0] | 1,631 | 1,631 | yes |
