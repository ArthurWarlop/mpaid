## nonescape_mini: val, robust track

Benchmark 2.1.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 2.7 [2.4, 3.2] | 29,175 | 25,593 |
| Macro TPR at 1% FPR, seen families, % | 2.8 [2.3, 3.4] | 20,625 | 18,701 |
| Macro TPR at 1% FPR, unseen families, % | 2.7 [2.2, 3.2] | 22,910 | 21,729 |
| Macro TPR at 0.1% FPR, % | 0.9 [0.6, 1.2] | 29,175 | 25,593 |
| ROC-AUC (main pool) | 0.593 [0.586, 0.599] | 29,316 | 25,640 |
| Balanced accuracy at the threshold | 0.507 [0.505, 0.508] | 29,316 | 25,640 |
| ECE | 0.285 [0.279, 0.291] | 29,316 | 25,640 |
| Brier score | 0.335 [0.331, 0.339] | 29,316 | 25,640 |
| Threshold | 0.998 [0.998, 0.998] | 14,360 | 14,360 |
| ROC-AUC, aigi-26 | 0.552 [0.530, 0.573] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.585 [0.565, 0.606] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.601 [0.580, 0.621] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 0.7 [0.0, 2.1] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 3.7 [2.4, 5.3] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 7.7 [5.4, 10.3] | 467 | 461 |  |
| firefly (seen) | family | TPR | 4.4 [2.5, 6.6] | 383 | 383 |  |
| flux (seen) | family | TPR | 1.6 [0.9, 2.4] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 0.8 [0.0, 2.4] | 132 | 132 |  |
| got (seen) | family | TPR | 3.8 [0.9, 7.8] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 1.8 [1.2, 2.4] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 3.2 [0.0, 7.2] | 94 | 94 |  |
| hidream (seen) | family | TPR | 8.5 [1.9, 17.5] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 6.1 [3.9, 8.4] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 0.3 [0.0, 1.0] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 4.4 [2.0, 7.1] | 250 | 250 |  |
| imagen (seen) | family | TPR | 0.8 [0.0, 1.7] | 388 | 388 |  |
| infinity (seen) | family | TPR | 1.9 [0.0, 6.0] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 1.0 [0.0, 1.9] | 404 | 404 |  |
| lumina (seen) | family | TPR | 5.6 [2.5, 9.0] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 1.0 [0.3, 1.6] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 2.0 [1.4, 2.8] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 1.0 [0.0, 3.1] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 6.7 [2.3, 11.4] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 5.1 [3.2, 7.4] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 1.3 [0.5, 2.4] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 1.2 [0.5, 2.0] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 1.6 [0.4, 3.3] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 2.0 [1.1, 3.0] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 1.3 [0.4, 2.3] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 4.6 [2.3, 7.4] | 261 | 261 |  |
| z-image (seen) | family | TPR | 1.9 [0.7, 3.7] | 413 | 413 |  |
| seen fake | role | TPR | 2.2 [1.9, 2.7] | 6,312 | 4,388 | yes |
| unseen fake | role | TPR | 2.4 [2.1, 2.8] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 1.4 [1.3, 1.5] | 7,970 | 7,970 | yes |
| unseen real | role | FPR | 0.5 [0.3, 0.6] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 0.5 [0.3, 0.6] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 1.9 [1.7, 2.1] | 5,754 | 5,754 | yes |
| laion (seen) | source | FPR | 0.2 [0.0, 0.4] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 0.2 [0.0, 0.8] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 0.1 [0.0, 0.3] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 0.0 [0.0, 0.0] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 0.3 [0.0, 0.7] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 0.3 [0.0, 0.9] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 0.2 [0.0, 0.7] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 1.0 [0.0, 3.3] | 100 | 100 |  |
| render | hard-negative | FPR | 0.0 [0.0, 0.0] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.9 [0.3, 1.6] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.1 [0.0, 0.3] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.0 [0.0, 0.0] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 1.5 [0.7, 2.1] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 0.9 [0.4, 1.5] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 2.4 [1.6, 3.2] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 0.5 [0.1, 0.9] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 0.5 [0.1, 1.0] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 0.3 [0.1, 0.6] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 2.2 [1.5, 3.0] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 3.6 [2.2, 5.4] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 4.0 [1.6, 6.7] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 2.3 [1.9, 2.7] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 2.2 [1.3, 3.5] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 2.3 [1.6, 3.2] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 1.4 [0.7, 2.4] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 2.5 [2.0, 3.0] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 0.2 [0.0, 0.4] | 2,096 | 2,096 | yes |
| genimage-sd14-test real | dataset | FPR | 1.4 [0.8, 2.2] | 1,002 | 1,002 | yes |
| openfake-core-v2 real | dataset | FPR | 1.1 [1.0, 1.2] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
| 1 JPEG | degradation | TPR | 2.4 [2.0, 2.8] | 5,017 | 4,287 | yes |
| 2 JPEG | degradation | TPR | 2.2 [1.8, 2.7] | 4,916 | 4,236 | yes |
| 3 JPEG | degradation | TPR | 2.4 [2.0, 2.9] | 5,023 | 4,350 | yes |
| blur | degradation | TPR | 2.2 [1.7, 2.7] | 3,791 | 3,356 | yes |
| color | degradation | TPR | 2.1 [1.7, 2.6] | 5,954 | 5,021 | yes |
| crop | degradation | TPR | 1.4 [1.1, 1.8] | 4,451 | 3,897 | yes |
| last JPEG q50-64 | degradation | TPR | 1.9 [1.5, 2.4] | 4,861 | 4,203 | yes |
| last JPEG q65-79 | degradation | TPR | 2.2 [1.8, 2.6] | 4,803 | 4,136 | yes |
| last JPEG q80-95 | degradation | TPR | 2.9 [2.4, 3.4] | 5,292 | 4,519 | yes |
| noise | degradation | TPR | 1.4 [1.1, 1.8] | 4,516 | 3,946 | yes |
| resize | degradation | TPR | 1.9 [1.6, 2.3] | 5,911 | 5,019 | yes |
| screenshot | degradation | TPR | 2.4 [1.7, 3.2] | 1,496 | 1,421 | yes |
| sharpen | degradation | TPR | 1.3 [0.8, 2.0] | 1,610 | 1,521 | yes |
| 1 JPEG | degradation | FPR | 0.3 [0.1, 0.4] | 4,762 | 4,762 | yes |
| 2 JPEG | degradation | FPR | 1.0 [0.8, 1.3] | 4,811 | 4,811 | yes |
| 3 JPEG | degradation | FPR | 1.7 [1.4, 1.9] | 4,787 | 4,787 | yes |
| blur | degradation | FPR | 1.0 [0.8, 1.3] | 3,563 | 3,563 | yes |
| color | degradation | FPR | 1.0 [0.8, 1.2] | 5,679 | 5,679 | yes |
| crop | degradation | FPR | 0.7 [0.5, 0.9] | 4,395 | 4,395 | yes |
| last JPEG q50-64 | degradation | FPR | 0.8 [0.6, 1.1] | 4,666 | 4,666 | yes |
| last JPEG q65-79 | degradation | FPR | 1.0 [0.8, 1.3] | 4,702 | 4,702 | yes |
| last JPEG q80-95 | degradation | FPR | 1.1 [0.9, 1.3] | 4,992 | 4,992 | yes |
| noise | degradation | FPR | 0.8 [0.5, 1.0] | 4,257 | 4,257 | yes |
| resize | degradation | FPR | 0.9 [0.8, 1.1] | 5,851 | 5,851 | yes |
| screenshot | degradation | FPR | 0.8 [0.4, 1.3] | 1,418 | 1,418 | yes |
| sharpen | degradation | FPR | 0.3 [0.1, 0.6] | 1,631 | 1,631 | yes |
