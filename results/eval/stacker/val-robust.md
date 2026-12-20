## stacker: val, robust track

Benchmark 2.0.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 49.5 [47.6, 51.2] | 29,175 | 25,593 |
| Macro TPR at 1% FPR, seen families, % | 54.7 [52.5, 56.9] | 20,625 | 18,701 |
| Macro TPR at 1% FPR, unseen families, % | 43.9 [41.8, 45.8] | 22,910 | 21,729 |
| Macro TPR at 0.1% FPR, % | 28.9 [25.0, 35.5] | 29,175 | 25,593 |
| ROC-AUC (main pool) | 0.830 [0.825, 0.835] | 29,316 | 25,640 |
| Balanced accuracy at the threshold | 0.710 [0.701, 0.717] | 29,316 | 25,640 |
| ECE | 0.040 [0.036, 0.044] | 29,316 | 25,640 |
| Brier score | 0.158 [0.155, 0.161] | 29,316 | 25,640 |
| Threshold | 0.865 [0.848, 0.881] | 14,360 | 14,360 |
| ROC-AUC, aigi-26 | 0.848 [0.832, 0.863] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.757 [0.739, 0.772] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.837 [0.820, 0.853] | 2,740 | 2,740 |

Tri-state verdicts on the main pool, from the fusion's own thresholds:

| Verdict metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| Coverage (not inconclusive), % | 14.9 [14.5, 15.4] | 29,316 | 25,640 |
| Accuracy on decided images, % | 99.5 [99.3, 99.7] | 4,381 | 3,606 |
| Fakes called AI, % | 28.8 [28.0, 29.6] | 14,956 | 11,280 |
| Real images called AI, % | 0.1 [0.0, 0.1] | 14,360 | 14,360 |
| Fakes called real, % | 0.1 [0.0, 0.1] | 14,956 | 11,280 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 29.9 [22.6, 37.0] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 54.7 [51.8, 58.1] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 62.7 [58.3, 67.2] | 467 | 461 |  |
| firefly (seen) | family | TPR | 42.0 [37.0, 47.0] | 383 | 383 |  |
| flux (seen) | family | TPR | 32.6 [29.5, 35.6] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 25.8 [18.5, 33.3] | 132 | 132 |  |
| got (seen) | family | TPR | 77.1 [68.6, 84.6] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 47.7 [44.7, 50.5] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 22.3 [14.5, 31.1] | 94 | 94 |  |
| hidream (seen) | family | TPR | 68.1 [54.3, 81.6] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 74.6 [69.9, 79.1] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 25.3 [21.3, 29.3] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 62.8 [55.5, 69.1] | 250 | 250 |  |
| imagen (seen) | family | TPR | 39.9 [35.1, 45.4] | 388 | 388 |  |
| infinity (seen) | family | TPR | 55.2 [44.3, 65.4] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 44.1 [39.2, 49.4] | 404 | 404 |  |
| lumina (seen) | family | TPR | 69.7 [63.1, 76.0] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 40.0 [36.4, 44.6] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 20.0 [17.9, 22.2] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 82.9 [74.5, 89.9] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 88.6 [81.7, 93.9] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 63.3 [57.4, 67.9] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 30.7 [27.1, 34.0] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 29.8 [26.0, 33.8] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 33.7 [26.9, 41.0] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 70.6 [67.3, 73.6] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 41.4 [37.1, 45.8] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 67.0 [60.7, 72.7] | 261 | 261 |  |
| z-image (seen) | family | TPR | 24.2 [20.5, 28.6] | 413 | 413 |  |
| seen fake | role | TPR | 47.4 [45.5, 49.4] | 6,312 | 4,388 | yes |
| unseen fake | role | TPR | 39.6 [37.7, 41.3] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 0.7 [0.6, 0.9] | 7,970 | 7,970 | yes |
| unseen real | role | FPR | 1.3 [1.2, 1.5] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.3 [1.2, 1.5] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.7 [0.5, 0.9] | 5,754 | 5,754 | yes |
| laion (seen) | source | FPR | 0.8 [0.4, 1.1] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 2.2 [1.0, 3.4] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 2.9 [2.1, 3.9] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 2.8 [1.8, 3.8] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 3.1 [1.9, 4.6] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 1.4 [0.5, 2.3] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 1.7 [0.6, 2.8] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 0.0 [0.0, 0.0] | 100 | 100 |  |
| render | hard-negative | FPR | 0.4 [0.0, 0.8] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 1.9 [1.0, 3.2] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.6 [0.1, 1.2] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 56.0 [53.1, 59.5] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 41.5 [38.6, 44.9] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 51.2 [47.9, 54.1] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 2.0 [1.4, 2.8] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 3.7 [2.7, 4.8] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 2.7 [1.8, 3.5] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 43.9 [41.1, 46.6] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 69.3 [64.6, 73.9] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 72.0 [66.5, 78.0] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 43.2 [41.2, 45.4] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 34.0 [30.5, 37.9] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 57.4 [54.6, 60.2] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 18.7 [16.0, 21.7] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 39.6 [37.2, 41.6] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 0.8 [0.4, 1.1] | 2,096 | 2,096 | yes |
| genimage-sd14-test real | dataset | FPR | 0.7 [0.2, 1.3] | 1,002 | 1,002 | yes |
| openfake-core-v2 real | dataset | FPR | 1.1 [1.0, 1.2] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
| 1 JPEG | degradation | TPR | 45.1 [43.1, 47.2] | 5,017 | 4,287 | yes |
| 2 JPEG | degradation | TPR | 41.7 [39.7, 43.7] | 4,916 | 4,236 | yes |
| 3 JPEG | degradation | TPR | 41.8 [39.5, 43.8] | 5,023 | 4,350 | yes |
| blur | degradation | TPR | 47.1 [44.6, 49.4] | 3,791 | 3,356 | yes |
| color | degradation | TPR | 42.4 [40.5, 44.4] | 5,954 | 5,021 | yes |
| crop | degradation | TPR | 39.3 [37.0, 41.2] | 4,451 | 3,897 | yes |
| last JPEG q50-64 | degradation | TPR | 38.3 [36.4, 40.2] | 4,861 | 4,203 | yes |
| last JPEG q65-79 | degradation | TPR | 41.9 [39.7, 43.9] | 4,803 | 4,136 | yes |
| last JPEG q80-95 | degradation | TPR | 48.0 [46.0, 50.0] | 5,292 | 4,519 | yes |
| noise | degradation | TPR | 42.6 [40.6, 44.7] | 4,516 | 3,946 | yes |
| resize | degradation | TPR | 38.3 [36.4, 40.0] | 5,911 | 5,019 | yes |
| screenshot | degradation | TPR | 36.5 [33.8, 39.2] | 1,496 | 1,421 | yes |
| sharpen | degradation | TPR | 33.9 [31.3, 36.9] | 1,610 | 1,521 | yes |
| 1 JPEG | degradation | FPR | 1.2 [0.9, 1.4] | 4,762 | 4,762 | yes |
| 2 JPEG | degradation | FPR | 0.9 [0.6, 1.1] | 4,811 | 4,811 | yes |
| 3 JPEG | degradation | FPR | 0.9 [0.7, 1.2] | 4,787 | 4,787 | yes |
| blur | degradation | FPR | 1.8 [1.5, 2.1] | 3,563 | 3,563 | yes |
| color | degradation | FPR | 1.1 [0.9, 1.3] | 5,679 | 5,679 | yes |
| crop | degradation | FPR | 0.8 [0.6, 1.1] | 4,395 | 4,395 | yes |
| last JPEG q50-64 | degradation | FPR | 0.6 [0.3, 0.8] | 4,666 | 4,666 | yes |
| last JPEG q65-79 | degradation | FPR | 0.9 [0.6, 1.1] | 4,702 | 4,702 | yes |
| last JPEG q80-95 | degradation | FPR | 1.5 [1.3, 1.8] | 4,992 | 4,992 | yes |
| noise | degradation | FPR | 1.2 [0.9, 1.4] | 4,257 | 4,257 | yes |
| resize | degradation | FPR | 0.7 [0.5, 0.9] | 5,851 | 5,851 | yes |
| screenshot | degradation | FPR | 0.4 [0.1, 0.7] | 1,418 | 1,418 | yes |
| sharpen | degradation | FPR | 0.2 [0.1, 0.5] | 1,631 | 1,631 | yes |
