## veritaspp: val, metadata track

Benchmark 2.0.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 82.4 [81.0, 83.6] | 30,144 | 26,379 |
| Macro TPR at 1% FPR, seen families, % | 83.4 [82.1, 84.7] | 21,592 | 19,485 |
| Macro TPR at 1% FPR, unseen families, % | 81.2 [79.3, 82.8] | 23,696 | 22,515 |
| Macro TPR at 0.1% FPR, % | 63.7 [59.8, 68.2] | 30,144 | 26,379 |
| ROC-AUC (main pool) | 0.974 [0.973, 0.976] | 30,285 | 26,426 |
| Balanced accuracy at the threshold | 0.895 [0.888, 0.901] | 30,285 | 26,426 |
| ECE | 0.067 [0.064, 0.070] | 30,285 | 26,426 |
| Brier score | 0.067 [0.065, 0.069] | 30,285 | 26,426 |
| Threshold | 0.606 [0.583, 0.634] | 15,144 | 15,144 |
| ROC-AUC, aigi-26 | 0.877 [0.863, 0.889] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.836 [0.821, 0.849] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.882 [0.870, 0.894] | 3,000 | 3,000 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 80.3 [71.4, 86.5] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 86.1 [83.6, 88.5] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 89.9 [87.1, 92.4] | 467 | 461 |  |
| firefly (seen) | family | TPR | 62.1 [57.5, 67.1] | 383 | 383 |  |
| flux (seen) | family | TPR | 75.0 [71.9, 77.8] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 68.2 [59.1, 76.4] | 132 | 132 |  |
| glide (seen) | family | TPR | 37.2 [30.5, 45.3] | 183 | 183 |  |
| got (seen) | family | TPR | 100.0 [99.0, 100.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 84.2 [82.5, 86.0] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 56.4 [43.7, 65.1] | 94 | 94 |  |
| hidream (seen) | family | TPR | 93.6 [85.7, 100.0] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 98.8 [97.7, 99.8] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 79.1 [75.8, 82.8] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 98.4 [96.6, 99.6] | 250 | 250 |  |
| imagen (seen) | family | TPR | 84.8 [80.4, 88.5] | 388 | 388 |  |
| infinity (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 66.8 [62.1, 71.5] | 404 | 404 |  |
| lumina (seen) | family | TPR | 97.4 [95.2, 99.5] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 76.7 [73.5, 79.8] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 76.5 [74.5, 78.7] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 98.1 [94.9, 100.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 96.8 [95.0, 98.4] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 75.5 [72.1, 78.8] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 65.0 [61.2, 69.0] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 85.9 [81.3, 90.2] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 81.1 [78.2, 83.4] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 76.8 [73.3, 80.8] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 91.2 [86.8, 94.2] | 261 | 261 |  |
| z-image (seen) | family | TPR | 75.3 [70.5, 79.9] | 413 | 413 |  |
| seen fake | role | TPR | 79.8 [78.0, 81.3] | 6,495 | 4,388 | yes |
| unseen fake | role | TPR | 80.0 [78.6, 81.2] | 8,646 | 7,371 | yes |
| seen real | role | FPR | 0.5 [0.4, 0.6] | 8,754 | 8,754 | yes |
| unseen real | role | FPR | 1.7 [1.5, 1.8] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.7 [1.5, 1.8] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.1 [0.0, 0.1] | 6,333 | 6,333 | yes |
| laion (seen) | source | FPR | 1.7 [1.2, 2.2] | 2,301 | 2,301 | yes |
| raise (seen) | source | FPR | 0.8 [0.0, 2.7] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 0.8 [0.2, 1.6] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 8.4 [6.0, 10.5] | 2,100 | 2,100 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 11.6 [8.1, 14.8] | 1,400 | 1,400 | yes |
| human-art (wikiart) | hard-negative | FPR | 2.0 [1.0, 3.2] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 3.8 [2.0, 5.5] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 4.7 [2.5, 6.7] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 0.0 [0.0, 0.0] | 100 | 100 |  |
| render | hard-negative | FPR | 15.9 [12.0, 20.9] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.1 [0.0, 0.5] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.0 [0.0, 0.0] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 69.5 [66.8, 72.6] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 54.3 [51.0, 57.3] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 66.6 [64.3, 69.0] | 1,500 | 1,500 | yes |
| aigi-26 real | reference | FPR | 10.3 [8.2, 11.9] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 8.1 [6.6, 9.9] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 5.9 [4.7, 7.6] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 89.4 [87.8, 91.0] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 99.6 [98.9, 100.0] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 86.0 [81.5, 90.5] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 80.5 [78.7, 81.9] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 83.7 [80.7, 86.1] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 69.2 [66.4, 71.9] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 89.3 [87.0, 91.6] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 73.7 [71.6, 75.5] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 1.7 [1.2, 2.2] | 2,301 | 2,301 | yes |
| genimage-sd14-test real | dataset | FPR | 0.1 [0.0, 0.4] | 1,037 | 1,037 | yes |
| openfake-core-v2 real | dataset | FPR | 0.9 [0.8, 1.0] | 11,686 | 11,686 | yes |
| raise-1k real | dataset | FPR | 0.8 [0.0, 2.7] | 120 | 120 |  |
