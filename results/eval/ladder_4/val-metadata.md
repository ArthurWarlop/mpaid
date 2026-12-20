## ladder_4: val, metadata track

Benchmark 2.2.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 92.9 [92.1, 93.6] | 30,144 | 26,379 |
| Macro TPR at 1% FPR, seen families, % | 94.7 [93.8, 95.4] | 21,592 | 19,485 |
| Macro TPR at 1% FPR, unseen families, % | 90.8 [89.9, 91.8] | 23,696 | 22,515 |
| Macro TPR at 0.1% FPR, % | 84.8 [82.8, 88.2] | 30,144 | 26,379 |
| ROC-AUC (main pool) | 0.994 [0.994, 0.995] | 30,285 | 26,426 |
| Balanced accuracy at the threshold | 0.946 [0.942, 0.950] | 30,285 | 26,426 |
| ECE | 0.044 [0.042, 0.046] | 30,285 | 26,426 |
| Brier score | 0.034 [0.032, 0.035] | 30,285 | 26,426 |
| Threshold | 0.937 [0.928, 0.944] | 15,144 | 15,144 |
| ROC-AUC, aigi-26 | 0.962 [0.956, 0.968] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.918 [0.907, 0.929] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.929 [0.919, 0.938] | 3,000 | 3,000 |

Tri-state verdicts on the main pool, from the fusion's own thresholds:

| Verdict metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| Coverage (not inconclusive), % | 68.7 [68.1, 69.3] | 30,285 | 26,426 |
| Accuracy on decided images, % | 99.9 [99.9, 100.0] | 20,815 | 18,054 |
| Fakes called AI, % | 77.4 [76.6, 78.1] | 15,141 | 11,282 |
| Real images called AI, % | 0.0 [0.0, 0.1] | 15,144 | 15,144 |
| Fakes called real, % | 0.1 [0.0, 0.1] | 15,141 | 11,282 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 98.0 [95.3, 100.0] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 84.2 [81.4, 86.7] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 98.3 [97.1, 99.3] | 467 | 461 |  |
| firefly (seen) | family | TPR | 92.7 [89.8, 95.2] | 383 | 383 |  |
| flux (seen) | family | TPR | 92.1 [90.4, 93.8] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 90.2 [84.6, 95.1] | 132 | 132 |  |
| glide (seen) | family | TPR | 82.0 [75.0, 87.7] | 183 | 183 |  |
| got (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 95.9 [95.0, 96.8] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 86.2 [78.7, 92.9] | 94 | 94 |  |
| hidream (seen) | family | TPR | 93.6 [85.7, 100.0] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 100.0 [100.0, 100.0] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 96.9 [95.5, 98.3] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 100.0 [100.0, 100.0] | 250 | 250 |  |
| imagen (seen) | family | TPR | 97.7 [96.1, 99.0] | 388 | 388 |  |
| infinity (seen) | family | TPR | 97.1 [93.3, 100.0] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 93.6 [90.9, 96.4] | 404 | 404 |  |
| lumina (seen) | family | TPR | 99.0 [96.0, 100.0] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 96.1 [94.8, 97.4] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 74.7 [72.4, 76.9] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 97.1 [93.5, 100.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 99.5 [98.6, 100.0] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 69.5 [65.7, 73.2] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 87.9 [85.5, 90.7] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 88.2 [83.6, 91.7] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 99.5 [99.0, 99.9] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 88.9 [85.9, 91.5] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 96.2 [93.7, 98.3] | 261 | 261 |  |
| z-image (seen) | family | TPR | 86.2 [82.5, 89.2] | 413 | 413 |  |
| seen fake | role | TPR | 94.0 [93.2, 94.6] | 6,495 | 4,388 | yes |
| unseen fake | role | TPR | 87.4 [86.4, 88.5] | 8,646 | 7,371 | yes |
| seen real | role | FPR | 0.5 [0.4, 0.7] | 8,754 | 8,754 | yes |
| unseen real | role | FPR | 1.6 [1.4, 1.8] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.6 [1.4, 1.8] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.2 [0.1, 0.4] | 6,333 | 6,333 | yes |
| laion (seen) | source | FPR | 1.0 [0.6, 1.3] | 2,301 | 2,301 | yes |
| raise (seen) | source | FPR | 8.3 [3.7, 13.3] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 9.6 [6.3, 12.5] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 2.8 [2.0, 3.6] | 2,100 | 2,100 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 1.4 [0.9, 2.4] | 1,400 | 1,400 | yes |
| human-art (wikiart) | hard-negative | FPR | 5.4 [3.4, 7.1] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 1.6 [0.4, 2.6] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 1.7 [0.4, 2.9] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 1.0 [0.0, 3.7] | 100 | 100 |  |
| render | hard-negative | FPR | 6.2 [4.5, 8.3] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 3.5 [1.9, 4.8] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.2 [0.0, 0.5] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 86.3 [84.3, 88.1] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 76.8 [74.4, 78.9] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 77.1 [75.0, 79.3] | 1,500 | 1,500 | yes |
| aigi-26 real | reference | FPR | 5.7 [4.5, 7.2] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 7.2 [5.8, 8.6] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 5.2 [4.0, 7.0] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 94.4 [93.2, 95.6] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 98.9 [97.6, 99.8] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 99.6 [98.7, 100.0] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 90.4 [89.3, 91.2] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 95.1 [93.6, 96.8] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 93.2 [91.8, 94.5] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 72.1 [68.5, 75.3] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 89.3 [88.2, 90.4] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 1.0 [0.6, 1.3] | 2,301 | 2,301 | yes |
| genimage-sd14-test real | dataset | FPR | 0.7 [0.2, 1.3] | 1,037 | 1,037 | yes |
| openfake-core-v2 real | dataset | FPR | 1.0 [0.9, 1.0] | 11,686 | 11,686 | yes |
| raise-1k real | dataset | FPR | 8.3 [3.7, 13.3] | 120 | 120 |  |
