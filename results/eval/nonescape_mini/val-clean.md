## nonescape_mini: val, clean track

Benchmark 2.2.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 33.3 [30.6, 34.9] | 29,175 | 25,593 |
| Macro TPR at 1% FPR, seen families, % | 37.5 [34.2, 39.8] | 20,625 | 18,701 |
| Macro TPR at 1% FPR, unseen families, % | 28.9 [26.5, 30.6] | 22,910 | 21,729 |
| Macro TPR at 0.1% FPR, % | 11.0 [8.9, 14.6] | 29,175 | 25,593 |
| ROC-AUC (main pool) | 0.812 [0.806, 0.818] | 29,316 | 25,640 |
| Balanced accuracy at the threshold | 0.617 [0.606, 0.624] | 29,316 | 25,640 |
| ECE | 0.285 [0.280, 0.291] | 29,316 | 25,640 |
| Brier score | 0.283 [0.278, 0.288] | 29,316 | 25,640 |
| Threshold | 0.841 [0.818, 0.871] | 14,360 | 14,360 |
| ROC-AUC, aigi-26 | 0.648 [0.629, 0.669] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.691 [0.670, 0.711] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.735 [0.716, 0.753] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 17.7 [11.4, 24.2] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 32.4 [28.3, 35.7] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 36.4 [30.9, 40.6] | 467 | 461 |  |
| firefly (seen) | family | TPR | 24.0 [19.2, 28.8] | 383 | 383 |  |
| flux (seen) | family | TPR | 27.7 [23.8, 30.7] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 18.2 [11.5, 24.8] | 132 | 132 |  |
| got (seen) | family | TPR | 83.8 [75.4, 90.1] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 21.5 [18.6, 23.6] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 17.0 [10.5, 25.8] | 94 | 94 |  |
| hidream (seen) | family | TPR | 61.7 [46.8, 75.0] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 45.6 [39.8, 51.1] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 14.5 [11.3, 17.7] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 53.2 [45.1, 59.0] | 250 | 250 |  |
| imagen (seen) | family | TPR | 22.7 [18.3, 27.4] | 388 | 388 |  |
| infinity (seen) | family | TPR | 36.2 [27.5, 45.7] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 19.1 [14.9, 22.6] | 404 | 404 |  |
| lumina (seen) | family | TPR | 55.9 [48.8, 63.1] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 18.5 [15.1, 21.0] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 12.4 [10.3, 13.9] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 50.5 [40.2, 60.2] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 81.0 [70.8, 87.6] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 59.5 [54.0, 64.2] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 14.0 [11.4, 16.6] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 18.0 [14.2, 21.1] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 36.5 [29.9, 42.1] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 7.1 [5.4, 8.6] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 31.7 [26.7, 35.5] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 44.8 [38.3, 50.9] | 261 | 261 |  |
| z-image (seen) | family | TPR | 17.7 [13.1, 21.0] | 413 | 413 |  |
| seen fake | role | TPR | 25.8 [23.3, 27.4] | 6,312 | 4,388 | yes |
| unseen fake | role | TPR | 23.5 [21.3, 24.8] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 1.4 [1.3, 1.5] | 7,970 | 7,970 | yes |
| unseen real | role | FPR | 0.5 [0.3, 0.6] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 0.5 [0.3, 0.6] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.9 [0.7, 1.1] | 5,754 | 5,754 | yes |
| laion (seen) | source | FPR | 2.7 [2.2, 3.3] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 0.8 [0.0, 2.7] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 0.0 [0.0, 0.0] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 1.4 [0.9, 2.0] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 1.9 [1.1, 2.7] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 0.7 [0.1, 1.4] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 0.2 [0.0, 0.6] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 0.0 [0.0, 0.0] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 1.0 [0.0, 3.5] | 100 | 100 |  |
| render | hard-negative | FPR | 0.8 [0.1, 1.5] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 1.2 [0.4, 1.9] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 2.3 [1.2, 3.6] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 21.2 [18.5, 23.5] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 23.3 [19.6, 25.8] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 23.3 [20.1, 25.6] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 6.9 [4.9, 8.5] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 4.5 [3.1, 5.6] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 1.6 [1.0, 2.3] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 31.7 [27.9, 34.5] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 62.5 [55.8, 67.9] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 6.4 [3.5, 9.6] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 26.8 [24.2, 28.3] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 18.1 [14.9, 20.7] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 12.7 [10.5, 14.5] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 7.9 [5.5, 9.9] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 24.4 [22.1, 26.0] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 2.7 [2.2, 3.3] | 2,096 | 2,096 | yes |
| genimage-sd14-test real | dataset | FPR | 0.4 [0.1, 0.8] | 1,002 | 1,002 | yes |
| openfake-core-v2 real | dataset | FPR | 0.7 [0.6, 0.8] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 0.8 [0.0, 2.7] | 120 | 120 |  |
