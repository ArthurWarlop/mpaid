## ladder_4: val, robust track

Benchmark 2.1.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 63.7 [61.8, 65.3] | 29,175 | 25,593 |
| Macro TPR at 1% FPR, seen families, % | 62.9 [60.4, 65.0] | 20,625 | 18,701 |
| Macro TPR at 1% FPR, unseen families, % | 64.6 [62.5, 66.5] | 22,910 | 21,729 |
| Macro TPR at 0.1% FPR, % | 45.5 [39.3, 48.1] | 29,175 | 25,593 |
| ROC-AUC (main pool) | 0.918 [0.915, 0.921] | 29,316 | 25,640 |
| Balanced accuracy at the threshold | 0.792 [0.783, 0.799] | 29,316 | 25,640 |
| ECE | 0.063 [0.059, 0.067] | 29,316 | 25,640 |
| Brier score | 0.117 [0.114, 0.120] | 29,316 | 25,640 |
| Threshold | 0.784 [0.762, 0.811] | 14,360 | 14,360 |
| ROC-AUC, aigi-26 | 0.898 [0.886, 0.910] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.846 [0.832, 0.860] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.903 [0.891, 0.916] | 2,740 | 2,740 |

Tri-state verdicts on the main pool, from the fusion's own thresholds:

| Verdict metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| Coverage (not inconclusive), % | 28.3 [27.7, 28.8] | 29,316 | 25,640 |
| Accuracy on decided images, % | 96.2 [95.8, 96.6] | 8,302 | 7,853 |
| Fakes called AI, % | 26.8 [26.1, 27.6] | 14,956 | 11,280 |
| Real images called AI, % | 0.0 [0.0, 0.1] | 14,360 | 14,360 |
| Fakes called real, % | 2.1 [1.8, 2.3] | 14,956 | 11,280 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 52.4 [44.4, 60.7] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 58.1 [54.8, 61.0] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 81.2 [77.0, 84.9] | 467 | 461 |  |
| firefly (seen) | family | TPR | 54.8 [49.5, 60.3] | 383 | 383 |  |
| flux (seen) | family | TPR | 59.7 [56.0, 63.2] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 46.2 [37.2, 54.2] | 132 | 132 |  |
| got (seen) | family | TPR | 87.6 [81.4, 94.1] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 70.6 [68.2, 72.7] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 36.2 [27.4, 46.5] | 94 | 94 |  |
| hidream (seen) | family | TPR | 83.0 [71.9, 93.0] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 85.9 [81.9, 88.9] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 39.4 [35.0, 43.4] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 93.6 [90.5, 96.7] | 250 | 250 |  |
| imagen (seen) | family | TPR | 61.1 [55.4, 65.7] | 388 | 388 |  |
| infinity (seen) | family | TPR | 47.6 [36.9, 57.1] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 64.4 [59.7, 69.2] | 404 | 404 |  |
| lumina (seen) | family | TPR | 75.9 [69.8, 81.7] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 48.0 [44.4, 52.0] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 42.5 [39.7, 45.6] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 59.0 [49.0, 68.8] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 87.6 [80.5, 93.6] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 86.6 [82.9, 90.1] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 45.3 [41.5, 49.2] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 58.3 [54.3, 61.9] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 67.8 [61.2, 73.9] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 55.1 [50.7, 59.1] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 58.2 [53.8, 62.5] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 80.5 [75.1, 85.5] | 261 | 261 |  |
| z-image (seen) | family | TPR | 52.8 [47.1, 57.4] | 413 | 413 |  |
| seen fake | role | TPR | 57.4 [55.1, 59.3] | 6,312 | 4,388 | yes |
| unseen fake | role | TPR | 60.7 [58.9, 62.5] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 0.5 [0.3, 0.6] | 7,970 | 7,970 | yes |
| unseen real | role | FPR | 1.7 [1.5, 1.8] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.7 [1.5, 1.8] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.2 [0.1, 0.3] | 5,754 | 5,754 | yes |
| laion (seen) | source | FPR | 1.2 [0.8, 1.7] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 0.8 [0.0, 2.7] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 3.5 [2.1, 5.3] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 4.7 [3.5, 6.2] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 3.0 [2.1, 4.6] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 7.4 [4.8, 9.6] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 1.6 [0.7, 2.7] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 1.5 [0.4, 2.7] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 2.0 [0.0, 5.1] | 100 | 100 |  |
| render | hard-negative | FPR | 1.3 [0.7, 2.3] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 1.8 [0.9, 2.8] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.5 [0.1, 1.1] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 1.1 [0.5, 2.4] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 58.1 [55.2, 61.0] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 44.9 [41.6, 47.6] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 62.0 [58.7, 64.8] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 1.8 [1.1, 2.4] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 2.9 [2.0, 4.0] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 1.7 [1.1, 2.7] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 56.5 [53.4, 59.3] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 70.5 [65.8, 75.3] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 54.8 [47.6, 61.0] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 64.6 [62.5, 66.6] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 54.2 [50.0, 57.7] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 53.8 [50.3, 56.8] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 37.8 [33.9, 42.1] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 61.0 [59.0, 62.7] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 1.2 [0.8, 1.7] | 2,096 | 2,096 | yes |
| genimage-sd14-test real | dataset | FPR | 0.0 [0.0, 0.2] | 1,002 | 1,002 | yes |
| openfake-core-v2 real | dataset | FPR | 1.1 [1.0, 1.1] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 0.8 [0.0, 2.7] | 120 | 120 |  |
| 1 JPEG | degradation | TPR | 69.9 [67.8, 71.6] | 5,017 | 4,287 | yes |
| 2 JPEG | degradation | TPR | 56.7 [54.7, 58.5] | 4,916 | 4,236 | yes |
| 3 JPEG | degradation | TPR | 51.3 [49.0, 53.5] | 5,023 | 4,350 | yes |
| blur | degradation | TPR | 59.3 [56.9, 61.1] | 3,791 | 3,356 | yes |
| color | degradation | TPR | 57.6 [55.4, 59.3] | 5,954 | 5,021 | yes |
| crop | degradation | TPR | 51.4 [48.7, 53.4] | 4,451 | 3,897 | yes |
| last JPEG q50-64 | degradation | TPR | 51.5 [49.1, 53.5] | 4,861 | 4,203 | yes |
| last JPEG q65-79 | degradation | TPR | 57.9 [55.6, 59.9] | 4,803 | 4,136 | yes |
| last JPEG q80-95 | degradation | TPR | 67.8 [65.9, 69.5] | 5,292 | 4,519 | yes |
| noise | degradation | TPR | 54.4 [52.3, 56.4] | 4,516 | 3,946 | yes |
| resize | degradation | TPR | 57.2 [55.3, 59.0] | 5,911 | 5,019 | yes |
| screenshot | degradation | TPR | 58.4 [55.5, 61.4] | 1,496 | 1,421 | yes |
| sharpen | degradation | TPR | 60.9 [58.1, 64.2] | 1,610 | 1,521 | yes |
| 1 JPEG | degradation | FPR | 2.0 [1.8, 2.3] | 4,762 | 4,762 | yes |
| 2 JPEG | degradation | FPR | 0.6 [0.4, 0.8] | 4,811 | 4,811 | yes |
| 3 JPEG | degradation | FPR | 0.4 [0.2, 0.6] | 4,787 | 4,787 | yes |
| blur | degradation | FPR | 1.2 [0.8, 1.5] | 3,563 | 3,563 | yes |
| color | degradation | FPR | 0.9 [0.7, 1.1] | 5,679 | 5,679 | yes |
| crop | degradation | FPR | 0.9 [0.7, 1.2] | 4,395 | 4,395 | yes |
| last JPEG q50-64 | degradation | FPR | 0.3 [0.1, 0.4] | 4,666 | 4,666 | yes |
| last JPEG q65-79 | degradation | FPR | 0.5 [0.3, 0.7] | 4,702 | 4,702 | yes |
| last JPEG q80-95 | degradation | FPR | 2.1 [1.9, 2.3] | 4,992 | 4,992 | yes |
| noise | degradation | FPR | 0.8 [0.6, 1.1] | 4,257 | 4,257 | yes |
| resize | degradation | FPR | 1.1 [0.9, 1.3] | 5,851 | 5,851 | yes |
| screenshot | degradation | FPR | 0.6 [0.2, 1.0] | 1,418 | 1,418 | yes |
| sharpen | degradation | FPR | 2.0 [1.4, 2.6] | 1,631 | 1,631 | yes |
