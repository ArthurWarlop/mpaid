## bfree: val, metadata track

Benchmark 2.2.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 58.2 [57.0, 59.5] | 30,144 | 26,379 |
| Macro TPR at 1% FPR, seen families, % | 72.1 [70.9, 73.4] | 21,592 | 19,485 |
| Macro TPR at 1% FPR, unseen families, % | 42.0 [40.6, 43.9] | 23,696 | 22,515 |
| Macro TPR at 0.1% FPR, % | 45.0 [42.0, 47.0] | 30,144 | 26,379 |
| ROC-AUC (main pool) | 0.837 [0.831, 0.842] | 30,285 | 26,426 |
| Balanced accuracy at the threshold | 0.727 [0.720, 0.735] | 30,285 | 26,426 |
| ECE | 0.130 [0.125, 0.135] | 30,285 | 26,426 |
| Brier score | 0.178 [0.174, 0.182] | 30,285 | 26,426 |
| Threshold | 0.948 [0.940, 0.953] | 15,144 | 15,144 |
| ROC-AUC, aigi-26 | 0.872 [0.858, 0.887] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.796 [0.780, 0.812] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.731 [0.714, 0.749] | 3,000 | 3,000 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 24.5 [17.8, 31.8] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 81.7 [78.7, 84.8] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 37.7 [33.1, 42.7] | 467 | 461 |  |
| firefly (seen) | family | TPR | 86.9 [82.5, 90.6] | 383 | 383 |  |
| flux (seen) | family | TPR | 19.1 [16.8, 21.8] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 14.4 [9.0, 21.8] | 132 | 132 |  |
| glide (seen) | family | TPR | 44.3 [36.9, 51.7] | 183 | 183 |  |
| got (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 9.2 [7.8, 10.5] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 42.6 [32.2, 52.4] | 94 | 94 |  |
| hidream (seen) | family | TPR | 78.7 [66.7, 90.9] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 99.3 [98.4, 100.0] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 70.0 [65.7, 74.7] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 96.4 [94.1, 98.5] | 250 | 250 |  |
| imagen (seen) | family | TPR | 28.6 [24.0, 33.7] | 388 | 388 |  |
| infinity (seen) | family | TPR | 95.2 [90.3, 98.9] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 43.1 [38.2, 48.3] | 404 | 404 |  |
| lumina (seen) | family | TPR | 90.8 [86.2, 94.2] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 48.0 [44.8, 51.4] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 21.5 [19.1, 24.0] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 99.0 [96.9, 100.0] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 79.4 [75.1, 83.7] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 43.2 [39.4, 47.1] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 67.0 [63.5, 70.6] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 19.6 [14.5, 24.8] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 99.4 [98.8, 99.9] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 34.6 [30.6, 39.2] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 53.3 [47.6, 59.2] | 261 | 261 |  |
| z-image (seen) | family | TPR | 22.5 [18.3, 26.7] | 413 | 413 |  |
| seen fake | role | TPR | 63.0 [61.3, 64.7] | 6,495 | 4,388 | yes |
| unseen fake | role | TPR | 34.1 [32.7, 35.7] | 8,646 | 7,371 | yes |
| seen real | role | FPR | 0.9 [0.8, 1.0] | 8,754 | 8,754 | yes |
| unseen real | role | FPR | 1.1 [0.9, 1.3] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.1 [0.9, 1.3] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.4 [0.3, 0.6] | 6,333 | 6,333 | yes |
| laion (seen) | source | FPR | 2.2 [1.8, 2.8] | 2,301 | 2,301 | yes |
| raise (seen) | source | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 0.2 [0.0, 0.5] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 16.7 [14.6, 18.6] | 2,100 | 2,100 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 8.6 [7.0, 10.3] | 1,400 | 1,400 | yes |
| human-art (wikiart) | hard-negative | FPR | 32.7 [28.9, 36.8] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 1.0 [0.4, 2.2] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 1.1 [0.2, 2.3] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 1.0 [0.0, 4.1] | 100 | 100 |  |
| render | hard-negative | FPR | 1.5 [0.7, 2.6] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.0 [0.0, 0.0] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.6 [0.1, 1.2] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 59.9 [57.4, 62.5] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 39.9 [37.1, 42.4] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 33.1 [30.8, 35.6] | 1,500 | 1,500 | yes |
| aigi-26 real | reference | FPR | 0.5 [0.2, 0.9] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 2.3 [1.6, 3.2] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 0.3 [0.1, 0.6] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 65.9 [63.0, 68.4] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 85.9 [83.7, 87.9] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 100.0 [100.0, 100.0] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 35.4 [33.9, 37.3] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 32.3 [29.1, 36.1] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 86.6 [84.8, 88.5] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 19.1 [15.9, 22.2] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 37.8 [36.1, 39.7] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 2.2 [1.8, 2.8] | 2,301 | 2,301 | yes |
| genimage-sd14-test real | dataset | FPR | 0.2 [0.0, 0.5] | 1,037 | 1,037 | yes |
| openfake-core-v2 real | dataset | FPR | 0.8 [0.7, 0.9] | 11,686 | 11,686 | yes |
| raise-1k real | dataset | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
