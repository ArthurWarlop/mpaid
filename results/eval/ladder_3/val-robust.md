## ladder_3: val, robust track

Benchmark 2.2.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 57.7 [56.1, 59.2] | 29,175 | 25,593 |
| Macro TPR at 1% FPR, seen families, % | 57.0 [55.1, 59.2] | 20,625 | 18,701 |
| Macro TPR at 1% FPR, unseen families, % | 58.4 [56.8, 60.2] | 22,910 | 21,729 |
| Macro TPR at 0.1% FPR, % | 35.0 [28.6, 39.4] | 29,175 | 25,593 |
| ROC-AUC (main pool) | 0.890 [0.887, 0.895] | 29,316 | 25,640 |
| Balanced accuracy at the threshold | 0.765 [0.759, 0.773] | 29,316 | 25,640 |
| ECE | 0.064 [0.059, 0.068] | 29,316 | 25,640 |
| Brier score | 0.135 [0.132, 0.137] | 29,316 | 25,640 |
| Threshold | 0.803 [0.769, 0.831] | 14,360 | 14,360 |
| ROC-AUC, aigi-26 | 0.870 [0.856, 0.883] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.803 [0.787, 0.820] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.864 [0.850, 0.878] | 2,740 | 2,740 |

Tri-state verdicts on the main pool, from the fusion's own thresholds:

| Verdict metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| Coverage (not inconclusive), % | 15.0 [14.6, 15.4] | 29,316 | 25,640 |
| Accuracy on decided images, % | 94.5 [93.8, 95.1] | 4,392 | 4,293 |
| Fakes called AI, % | 8.3 [7.8, 8.7] | 14,956 | 11,280 |
| Real images called AI, % | 0.0 [0.0, 0.0] | 14,360 | 14,360 |
| Fakes called real, % | 1.6 [1.4, 1.8] | 14,956 | 11,280 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 37.4 [30.1, 44.9] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 55.1 [51.9, 58.1] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 76.7 [72.9, 80.8] | 467 | 461 |  |
| firefly (seen) | family | TPR | 54.8 [50.1, 60.1] | 383 | 383 |  |
| flux (seen) | family | TPR | 49.7 [46.7, 53.1] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 41.7 [32.8, 49.3] | 132 | 132 |  |
| got (seen) | family | TPR | 77.1 [68.5, 84.4] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 64.0 [61.7, 66.4] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 36.2 [27.2, 45.5] | 94 | 94 |  |
| hidream (seen) | family | TPR | 74.5 [62.8, 87.2] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 79.8 [75.6, 83.7] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 34.7 [30.6, 39.5] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 91.6 [88.5, 95.3] | 250 | 250 |  |
| imagen (seen) | family | TPR | 53.1 [47.8, 57.9] | 388 | 388 |  |
| infinity (seen) | family | TPR | 40.0 [30.0, 49.5] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 57.9 [52.6, 62.8] | 404 | 404 |  |
| lumina (seen) | family | TPR | 71.3 [65.2, 78.2] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 45.5 [42.0, 49.4] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 37.9 [35.6, 40.6] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 53.3 [43.9, 64.1] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 76.2 [67.5, 84.8] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 80.2 [76.0, 84.2] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 44.7 [40.7, 48.1] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 53.5 [49.7, 57.6] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 55.7 [49.2, 61.8] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 52.1 [48.9, 56.0] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 54.5 [49.8, 58.5] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 75.5 [69.9, 80.3] | 261 | 261 |  |
| z-image (seen) | family | TPR | 42.9 [38.2, 47.7] | 413 | 413 |  |
| seen fake | role | TPR | 52.1 [50.6, 54.1] | 6,312 | 4,388 | yes |
| unseen fake | role | TPR | 55.4 [54.0, 57.1] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 0.4 [0.3, 0.6] | 7,970 | 7,970 | yes |
| unseen real | role | FPR | 1.7 [1.5, 1.9] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.7 [1.5, 1.9] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.1 [0.0, 0.2] | 5,754 | 5,754 | yes |
| laion (seen) | source | FPR | 1.2 [0.8, 1.7] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 2.5 [0.0, 5.3] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 4.3 [2.8, 6.2] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 3.6 [2.7, 4.8] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 2.0 [1.2, 3.0] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 6.0 [4.5, 8.4] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 2.4 [1.2, 4.0] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 2.8 [1.3, 4.6] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 1.0 [0.0, 3.2] | 100 | 100 |  |
| render | hard-negative | FPR | 1.1 [0.4, 1.8] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 2.1 [1.2, 3.2] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 1.1 [0.3, 1.9] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 51.0 [47.8, 54.4] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 38.6 [35.8, 41.4] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 55.4 [52.3, 58.1] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 2.3 [1.4, 3.0] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 2.7 [1.9, 3.7] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 2.4 [1.7, 3.3] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 48.9 [46.5, 51.6] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 60.4 [55.8, 65.1] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 48.8 [42.6, 55.4] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 59.6 [58.1, 61.3] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 46.8 [43.4, 50.8] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 53.3 [50.6, 56.6] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 33.6 [30.2, 37.8] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 55.3 [53.6, 57.3] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 1.2 [0.8, 1.7] | 2,096 | 2,096 | yes |
| genimage-sd14-test real | dataset | FPR | 0.1 [0.0, 0.4] | 1,002 | 1,002 | yes |
| openfake-core-v2 real | dataset | FPR | 1.0 [0.9, 1.1] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 2.5 [0.0, 5.3] | 120 | 120 |  |
| 1 JPEG | degradation | TPR | 66.7 [65.1, 68.5] | 5,017 | 4,287 | yes |
| 2 JPEG | degradation | TPR | 51.3 [49.8, 53.4] | 4,916 | 4,236 | yes |
| 3 JPEG | degradation | TPR | 44.1 [42.4, 46.1] | 5,023 | 4,350 | yes |
| blur | degradation | TPR | 53.8 [52.2, 55.9] | 3,791 | 3,356 | yes |
| color | degradation | TPR | 52.1 [50.7, 54.0] | 5,954 | 5,021 | yes |
| crop | degradation | TPR | 41.7 [39.9, 43.7] | 4,451 | 3,897 | yes |
| last JPEG q50-64 | degradation | TPR | 46.2 [44.5, 48.1] | 4,861 | 4,203 | yes |
| last JPEG q65-79 | degradation | TPR | 53.5 [51.9, 55.3] | 4,803 | 4,136 | yes |
| last JPEG q80-95 | degradation | TPR | 61.7 [60.1, 63.6] | 5,292 | 4,519 | yes |
| noise | degradation | TPR | 50.7 [48.9, 52.6] | 4,516 | 3,946 | yes |
| resize | degradation | TPR | 49.4 [47.8, 51.5] | 5,911 | 5,019 | yes |
| screenshot | degradation | TPR | 54.3 [51.6, 56.9] | 1,496 | 1,421 | yes |
| sharpen | degradation | TPR | 56.1 [53.7, 59.1] | 1,610 | 1,521 | yes |
| 1 JPEG | degradation | FPR | 2.1 [1.8, 2.3] | 4,762 | 4,762 | yes |
| 2 JPEG | degradation | FPR | 0.6 [0.4, 0.8] | 4,811 | 4,811 | yes |
| 3 JPEG | degradation | FPR | 0.3 [0.1, 0.5] | 4,787 | 4,787 | yes |
| blur | degradation | FPR | 1.0 [0.7, 1.3] | 3,563 | 3,563 | yes |
| color | degradation | FPR | 1.0 [0.8, 1.2] | 5,679 | 5,679 | yes |
| crop | degradation | FPR | 0.7 [0.5, 0.9] | 4,395 | 4,395 | yes |
| last JPEG q50-64 | degradation | FPR | 0.5 [0.3, 0.6] | 4,666 | 4,666 | yes |
| last JPEG q65-79 | degradation | FPR | 0.8 [0.6, 1.1] | 4,702 | 4,702 | yes |
| last JPEG q80-95 | degradation | FPR | 1.7 [1.4, 1.9] | 4,992 | 4,992 | yes |
| noise | degradation | FPR | 0.8 [0.6, 1.1] | 4,257 | 4,257 | yes |
| resize | degradation | FPR | 1.1 [0.8, 1.2] | 5,851 | 5,851 | yes |
| screenshot | degradation | FPR | 0.8 [0.5, 1.5] | 1,418 | 1,418 | yes |
| sharpen | degradation | FPR | 1.7 [1.2, 2.4] | 1,631 | 1,631 | yes |
