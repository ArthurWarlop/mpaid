## smaug: val, robust track

Benchmark 2.2.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 31.6 [29.3, 34.6] | 29,175 | 25,593 |
| Macro TPR at 1% FPR, seen families, % | 31.2 [28.7, 34.7] | 20,625 | 18,701 |
| Macro TPR at 1% FPR, unseen families, % | 32.0 [29.5, 34.9] | 22,910 | 21,729 |
| Macro TPR at 0.1% FPR, % | 11.5 [10.5, 14.0] | 29,175 | 25,593 |
| ROC-AUC (main pool) | 0.866 [0.862, 0.871] | 29,316 | 25,640 |
| Balanced accuracy at the threshold | 0.626 [0.615, 0.639] | 29,316 | 25,640 |
| ECE | 0.274 [0.269, 0.280] | 29,316 | 25,640 |
| Brier score | 0.271 [0.266, 0.276] | 29,316 | 25,640 |
| Threshold | 0.997 [0.994, 0.998] | 14,360 | 14,360 |
| ROC-AUC, aigi-26 | 0.851 [0.837, 0.864] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.812 [0.798, 0.828] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.877 [0.864, 0.889] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 22.4 [15.3, 29.3] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 30.0 [26.5, 34.2] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 45.8 [40.4, 50.8] | 467 | 461 |  |
| firefly (seen) | family | TPR | 15.4 [11.8, 19.8] | 383 | 383 |  |
| flux (seen) | family | TPR | 26.8 [23.8, 31.0] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 9.1 [4.2, 14.2] | 132 | 132 |  |
| got (seen) | family | TPR | 59.0 [48.6, 69.3] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 28.8 [26.1, 32.9] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 16.0 [8.9, 23.4] | 94 | 94 |  |
| hidream (seen) | family | TPR | 59.6 [45.0, 73.5] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 58.8 [53.0, 65.1] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 8.4 [6.0, 11.8] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 76.0 [70.6, 82.3] | 250 | 250 |  |
| imagen (seen) | family | TPR | 23.2 [19.0, 29.6] | 388 | 388 |  |
| infinity (seen) | family | TPR | 20.0 [12.1, 28.2] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 28.7 [24.1, 33.3] | 404 | 404 |  |
| lumina (seen) | family | TPR | 47.7 [40.6, 55.1] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 10.1 [7.8, 12.9] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 17.5 [15.2, 19.8] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 23.8 [14.8, 32.4] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 58.1 [48.9, 68.5] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 58.4 [52.6, 65.0] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 12.1 [9.6, 15.0] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 22.6 [18.8, 27.6] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 34.9 [29.2, 42.3] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 13.3 [10.8, 16.9] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 26.0 [22.1, 30.5] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 50.6 [43.4, 56.9] | 261 | 261 |  |
| z-image (seen) | family | TPR | 25.4 [20.9, 32.0] | 413 | 413 |  |
| seen fake | role | TPR | 23.7 [21.8, 26.8] | 6,312 | 4,388 | yes |
| unseen fake | role | TPR | 27.8 [25.6, 30.6] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 0.5 [0.4, 0.7] | 7,970 | 7,970 | yes |
| unseen real | role | FPR | 1.6 [1.4, 1.7] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.6 [1.4, 1.7] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.5 [0.4, 0.7] | 5,754 | 5,754 | yes |
| laion (seen) | source | FPR | 0.6 [0.3, 0.9] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 0.8 [0.0, 2.8] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 1.8 [0.9, 3.1] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 1.8 [1.1, 2.5] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 1.6 [0.9, 2.7] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 2.0 [1.0, 3.1] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 0.5 [0.2, 1.5] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 0.4 [0.0, 1.2] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 1.0 [0.0, 4.4] | 100 | 100 |  |
| render | hard-negative | FPR | 1.1 [0.5, 1.9] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 1.2 [0.5, 1.9] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 1.4 [0.7, 2.3] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.9 [0.3, 1.8] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 23.3 [20.0, 27.5] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 15.5 [13.3, 18.5] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 28.2 [25.0, 33.0] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 0.7 [0.3, 1.1] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 0.9 [0.5, 1.5] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 0.5 [0.1, 0.9] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 24.5 [21.9, 28.4] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 40.4 [34.5, 46.4] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 13.2 [9.0, 18.7] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 30.0 [27.7, 33.2] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 18.6 [15.7, 22.8] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 15.0 [12.9, 17.8] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 15.3 [12.5, 18.1] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 28.9 [26.5, 32.0] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 0.6 [0.3, 0.9] | 2,096 | 2,096 | yes |
| genimage-sd14-test real | dataset | FPR | 0.0 [0.0, 0.3] | 1,002 | 1,002 | yes |
| openfake-core-v2 real | dataset | FPR | 1.2 [1.1, 1.2] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 0.8 [0.0, 2.8] | 120 | 120 |  |
| 1 JPEG | degradation | TPR | 32.6 [30.2, 35.8] | 5,017 | 4,287 | yes |
| 2 JPEG | degradation | TPR | 22.8 [20.7, 25.9] | 4,916 | 4,236 | yes |
| 3 JPEG | degradation | TPR | 22.8 [20.5, 25.4] | 5,023 | 4,350 | yes |
| blur | degradation | TPR | 24.8 [22.5, 27.6] | 3,791 | 3,356 | yes |
| color | degradation | TPR | 25.0 [22.5, 27.8] | 5,954 | 5,021 | yes |
| crop | degradation | TPR | 25.0 [22.3, 27.9] | 4,451 | 3,897 | yes |
| last JPEG q50-64 | degradation | TPR | 19.4 [17.3, 22.2] | 4,861 | 4,203 | yes |
| last JPEG q65-79 | degradation | TPR | 23.1 [21.1, 25.8] | 4,803 | 4,136 | yes |
| last JPEG q80-95 | degradation | TPR | 35.0 [32.5, 38.2] | 5,292 | 4,519 | yes |
| noise | degradation | TPR | 20.6 [18.6, 23.3] | 4,516 | 3,946 | yes |
| resize | degradation | TPR | 27.0 [24.7, 30.6] | 5,911 | 5,019 | yes |
| screenshot | degradation | TPR | 20.2 [17.8, 23.1] | 1,496 | 1,421 | yes |
| sharpen | degradation | TPR | 26.3 [23.5, 30.4] | 1,610 | 1,521 | yes |
| 1 JPEG | degradation | FPR | 2.5 [2.2, 2.7] | 4,762 | 4,762 | yes |
| 2 JPEG | degradation | FPR | 0.4 [0.2, 0.6] | 4,811 | 4,811 | yes |
| 3 JPEG | degradation | FPR | 0.1 [0.0, 0.2] | 4,787 | 4,787 | yes |
| blur | degradation | FPR | 0.7 [0.5, 1.0] | 3,563 | 3,563 | yes |
| color | degradation | FPR | 1.0 [0.8, 1.2] | 5,679 | 5,679 | yes |
| crop | degradation | FPR | 0.3 [0.1, 0.5] | 4,395 | 4,395 | yes |
| last JPEG q50-64 | degradation | FPR | 0.0 [0.0, 0.1] | 4,666 | 4,666 | yes |
| last JPEG q65-79 | degradation | FPR | 0.1 [0.0, 0.2] | 4,702 | 4,702 | yes |
| last JPEG q80-95 | degradation | FPR | 2.8 [2.6, 2.9] | 4,992 | 4,992 | yes |
| noise | degradation | FPR | 1.1 [0.9, 1.4] | 4,257 | 4,257 | yes |
| resize | degradation | FPR | 0.6 [0.4, 0.8] | 5,851 | 5,851 | yes |
| screenshot | degradation | FPR | 0.1 [0.0, 0.3] | 1,418 | 1,418 | yes |
| sharpen | degradation | FPR | 1.5 [1.0, 2.2] | 1,631 | 1,631 | yes |
