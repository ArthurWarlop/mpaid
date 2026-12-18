## ladder_3: val, metadata track

Benchmark 2.0.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 86.6 [85.5, 87.8] | 30,144 | 26,379 |
| Macro TPR at 1% FPR, seen families, % | 89.6 [88.5, 90.8] | 21,592 | 19,485 |
| Macro TPR at 1% FPR, unseen families, % | 83.1 [81.6, 84.5] | 23,696 | 22,515 |
| Macro TPR at 0.1% FPR, % | 71.6 [65.7, 76.5] | 30,144 | 26,379 |
| ROC-AUC (main pool) | 0.987 [0.986, 0.988] | 30,285 | 26,426 |
| Balanced accuracy at the threshold | 0.904 [0.898, 0.911] | 30,285 | 26,426 |
| ECE | 0.059 [0.056, 0.061] | 30,285 | 26,426 |
| Brier score | 0.052 [0.050, 0.054] | 30,285 | 26,426 |
| Threshold | 0.976 [0.971, 0.979] | 15,144 | 15,144 |
| ROC-AUC, aigi-26 | 0.929 [0.919, 0.939] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.888 [0.876, 0.900] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.887 [0.875, 0.900] | 3,000 | 3,000 |

Tri-state verdicts on the main pool, from the fusion's own thresholds:

| Verdict metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| Coverage (not inconclusive), % | 56.0 [55.4, 56.7] | 30,285 | 26,426 |
| Accuracy on decided images, % | 99.8 [99.7, 99.9] | 16,970 | 14,723 |
| Fakes called AI, % | 61.6 [60.7, 62.5] | 15,141 | 11,282 |
| Real images called AI, % | 0.1 [0.0, 0.1] | 15,144 | 15,144 |
| Fakes called real, % | 0.2 [0.1, 0.2] | 15,141 | 11,282 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 91.8 [87.2, 96.0] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 84.0 [81.2, 87.1] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 82.2 [78.3, 86.4] | 467 | 461 |  |
| firefly (seen) | family | TPR | 89.8 [86.7, 93.0] | 383 | 383 |  |
| flux (seen) | family | TPR | 79.1 [76.4, 81.7] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 83.3 [76.9, 89.4] | 132 | 132 |  |
| glide (seen) | family | TPR | 78.1 [72.0, 83.7] | 183 | 183 |  |
| got (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 86.0 [84.3, 88.1] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 74.5 [65.8, 82.8] | 94 | 94 |  |
| hidream (seen) | family | TPR | 80.9 [69.7, 91.7] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 99.0 [97.7, 99.8] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 90.8 [88.5, 93.1] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 98.4 [96.6, 99.6] | 250 | 250 |  |
| imagen (seen) | family | TPR | 92.3 [89.7, 95.1] | 388 | 388 |  |
| infinity (seen) | family | TPR | 89.5 [82.7, 94.7] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 84.7 [81.1, 88.2] | 404 | 404 |  |
| lumina (seen) | family | TPR | 96.9 [94.1, 99.0] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 91.9 [89.8, 93.8] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 57.4 [54.7, 60.4] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 93.3 [88.0, 98.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 98.4 [97.0, 99.5] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 67.6 [62.9, 72.3] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 78.5 [74.7, 81.9] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 79.2 [74.0, 84.4] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 97.9 [96.8, 98.8] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 77.9 [73.6, 81.6] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 93.9 [90.5, 96.8] | 261 | 261 |  |
| z-image (seen) | family | TPR | 62.2 [57.2, 67.5] | 413 | 413 |  |
| seen fake | role | TPR | 88.0 [86.9, 89.2] | 6,495 | 4,388 | yes |
| unseen fake | role | TPR | 77.3 [75.7, 79.0] | 8,646 | 7,371 | yes |
| seen real | role | FPR | 0.5 [0.4, 0.6] | 8,754 | 8,754 | yes |
| unseen real | role | FPR | 1.6 [1.5, 1.8] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.6 [1.5, 1.8] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.1 [0.0, 0.2] | 6,333 | 6,333 | yes |
| laion (seen) | source | FPR | 1.2 [0.8, 1.6] | 2,301 | 2,301 | yes |
| raise (seen) | source | FPR | 9.2 [4.9, 14.7] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 12.8 [10.0, 16.4] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 2.2 [1.5, 3.2] | 2,100 | 2,100 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 1.7 [1.0, 2.6] | 1,400 | 1,400 | yes |
| human-art (wikiart) | hard-negative | FPR | 3.3 [1.9, 4.9] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 2.1 [0.9, 3.4] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 2.1 [0.8, 3.5] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 2.0 [0.0, 5.4] | 100 | 100 |  |
| render | hard-negative | FPR | 6.7 [4.9, 9.2] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 5.0 [3.4, 7.0] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.0 [0.0, 0.0] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 74.7 [71.8, 77.4] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 65.8 [63.1, 68.6] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 66.9 [64.2, 69.6] | 1,500 | 1,500 | yes |
| aigi-26 real | reference | FPR | 4.9 [3.6, 6.5] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 4.8 [3.7, 6.1] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 5.9 [4.7, 7.4] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 88.9 [87.3, 90.7] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 96.6 [94.8, 98.0] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 98.0 [95.9, 99.6] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 80.6 [78.8, 82.6] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 89.2 [86.3, 91.5] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 93.4 [92.0, 94.8] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 50.8 [46.7, 54.7] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 79.8 [78.4, 81.4] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 1.2 [0.8, 1.6] | 2,301 | 2,301 | yes |
| genimage-sd14-test real | dataset | FPR | 0.4 [0.1, 0.8] | 1,037 | 1,037 | yes |
| openfake-core-v2 real | dataset | FPR | 0.9 [0.8, 1.0] | 11,686 | 11,686 | yes |
| raise-1k real | dataset | FPR | 9.2 [4.9, 14.7] | 120 | 120 |  |
