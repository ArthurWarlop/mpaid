## dda: val, robust track

Benchmark 2.0.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 4.4 [3.7, 5.1] | 29,175 | 25,593 |
| Macro TPR at 1% FPR, seen families, % | 6.7 [5.6, 7.6] | 20,625 | 18,701 |
| Macro TPR at 1% FPR, unseen families, % | 2.0 [1.4, 2.7] | 22,910 | 21,729 |
| Macro TPR at 0.1% FPR, % | 1.1 [0.7, 1.5] | 29,175 | 25,593 |
| ROC-AUC (main pool) | 0.581 [0.573, 0.588] | 29,316 | 25,640 |
| Balanced accuracy at the threshold | 0.515 [0.512, 0.517] | 29,316 | 25,640 |
| ECE | 0.159 [0.154, 0.165] | 29,316 | 25,640 |
| Brier score | 0.278 [0.276, 0.281] | 29,316 | 25,640 |
| Threshold | 0.909 [0.902, 0.917] | 14,360 | 14,360 |
| ROC-AUC, aigi-26 | 0.663 [0.644, 0.682] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.573 [0.552, 0.595] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.545 [0.523, 0.564] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 5.4 [2.3, 9.8] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 9.1 [6.9, 11.2] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 0.9 [0.0, 1.8] | 467 | 461 |  |
| firefly (seen) | family | TPR | 7.3 [4.8, 10.4] | 383 | 383 |  |
| flux (seen) | family | TPR | 1.3 [0.6, 2.0] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 3.0 [0.0, 5.7] | 132 | 132 |  |
| got (seen) | family | TPR | 0.0 [0.0, 0.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 0.8 [0.4, 1.2] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 4.3 [0.0, 8.9] | 94 | 94 |  |
| hidream (seen) | family | TPR | 0.0 [0.0, 0.0] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 1.2 [0.2, 3.0] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 3.0 [1.5, 4.5] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 7.6 [4.1, 10.8] | 250 | 250 |  |
| imagen (seen) | family | TPR | 0.8 [0.0, 1.6] | 388 | 388 |  |
| infinity (seen) | family | TPR | 1.0 [0.0, 3.1] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 0.5 [0.0, 1.2] | 404 | 404 |  |
| lumina (seen) | family | TPR | 3.6 [0.9, 6.5] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 5.4 [3.9, 7.1] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 1.1 [0.7, 1.7] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 26.7 [18.5, 35.9] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 5.7 [1.8, 10.4] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 0.3 [0.0, 1.1] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 2.3 [1.2, 3.5] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 1.0 [0.3, 1.8] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 0.8 [0.0, 2.0] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 22.2 [18.7, 25.3] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 4.7 [2.8, 6.4] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 3.8 [1.2, 6.8] | 261 | 261 |  |
| z-image (seen) | family | TPR | 0.2 [0.0, 0.9] | 413 | 413 |  |
| seen fake | role | TPR | 7.2 [6.2, 8.1] | 6,312 | 4,388 | yes |
| unseen fake | role | TPR | 1.5 [1.1, 1.9] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 0.7 [0.6, 0.8] | 7,970 | 7,970 | yes |
| unseen real | role | FPR | 1.4 [1.2, 1.5] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.4 [1.2, 1.5] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.6 [0.4, 0.7] | 5,754 | 5,754 | yes |
| laion (seen) | source | FPR | 1.0 [0.6, 1.4] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 1.7 [0.0, 3.9] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 0.7 [0.2, 1.6] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 1.7 [1.0, 2.4] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 1.8 [0.9, 2.5] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 1.6 [0.7, 2.8] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 1.6 [0.5, 2.6] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 1.9 [0.6, 3.1] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 0.0 [0.0, 0.0] | 100 | 100 |  |
| render | hard-negative | FPR | 0.4 [0.0, 0.8] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 1.5 [0.7, 2.4] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.3 [0.0, 0.8] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 23.7 [21.6, 26.3] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 6.7 [5.4, 8.1] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 3.3 [2.3, 4.4] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 1.7 [1.0, 2.4] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 1.6 [0.9, 2.5] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 0.9 [0.5, 1.5] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 5.0 [3.8, 6.2] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 6.7 [4.8, 8.7] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 14.0 [9.4, 18.0] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 2.7 [1.9, 3.3] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 0.8 [0.3, 1.6] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 17.1 [14.8, 19.5] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 0.3 [0.0, 0.6] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 0.8 [0.5, 1.3] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 1.0 [0.6, 1.4] | 2,096 | 2,096 | yes |
| genimage-sd14-test real | dataset | FPR | 0.5 [0.1, 1.0] | 1,002 | 1,002 | yes |
| openfake-core-v2 real | dataset | FPR | 1.0 [0.9, 1.1] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 1.7 [0.0, 3.9] | 120 | 120 |  |
| 1 JPEG | degradation | TPR | 4.3 [3.7, 5.0] | 5,017 | 4,287 | yes |
| 2 JPEG | degradation | TPR | 3.8 [3.0, 4.5] | 4,916 | 4,236 | yes |
| 3 JPEG | degradation | TPR | 3.6 [2.9, 4.3] | 5,023 | 4,350 | yes |
| blur | degradation | TPR | 3.5 [2.5, 4.1] | 3,791 | 3,356 | yes |
| color | degradation | TPR | 3.7 [3.0, 4.3] | 5,954 | 5,021 | yes |
| crop | degradation | TPR | 2.5 [1.9, 3.1] | 4,451 | 3,897 | yes |
| last JPEG q50-64 | degradation | TPR | 3.3 [2.7, 3.9] | 4,861 | 4,203 | yes |
| last JPEG q65-79 | degradation | TPR | 3.7 [3.0, 4.3] | 4,803 | 4,136 | yes |
| last JPEG q80-95 | degradation | TPR | 4.7 [3.8, 5.5] | 5,292 | 4,519 | yes |
| noise | degradation | TPR | 2.3 [1.8, 2.9] | 4,516 | 3,946 | yes |
| resize | degradation | TPR | 2.2 [1.7, 2.7] | 5,911 | 5,019 | yes |
| screenshot | degradation | TPR | 3.5 [2.5, 4.6] | 1,496 | 1,421 | yes |
| sharpen | degradation | TPR | 4.0 [2.9, 5.0] | 1,610 | 1,521 | yes |
| 1 JPEG | degradation | FPR | 0.9 [0.7, 1.1] | 4,762 | 4,762 | yes |
| 2 JPEG | degradation | FPR | 1.0 [0.8, 1.2] | 4,811 | 4,811 | yes |
| 3 JPEG | degradation | FPR | 1.1 [0.9, 1.3] | 4,787 | 4,787 | yes |
| blur | degradation | FPR | 1.0 [0.7, 1.3] | 3,563 | 3,563 | yes |
| color | degradation | FPR | 1.1 [0.8, 1.2] | 5,679 | 5,679 | yes |
| crop | degradation | FPR | 0.9 [0.7, 1.1] | 4,395 | 4,395 | yes |
| last JPEG q50-64 | degradation | FPR | 0.8 [0.6, 1.0] | 4,666 | 4,666 | yes |
| last JPEG q65-79 | degradation | FPR | 0.9 [0.7, 1.2] | 4,702 | 4,702 | yes |
| last JPEG q80-95 | degradation | FPR | 1.2 [1.0, 1.5] | 4,992 | 4,992 | yes |
| noise | degradation | FPR | 0.5 [0.4, 0.7] | 4,257 | 4,257 | yes |
| resize | degradation | FPR | 0.8 [0.6, 0.9] | 5,851 | 5,851 | yes |
| screenshot | degradation | FPR | 0.9 [0.5, 1.4] | 1,418 | 1,418 | yes |
| sharpen | degradation | FPR | 0.6 [0.3, 1.0] | 1,631 | 1,631 | yes |
