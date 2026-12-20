## fiser: val, metadata track

Benchmark 2.1.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 78.9 [77.5, 80.6] | 30,144 | 26,379 |
| Macro TPR at 1% FPR, seen families, % | 81.6 [79.9, 83.5] | 21,592 | 19,485 |
| Macro TPR at 1% FPR, unseen families, % | 75.8 [74.2, 77.8] | 23,696 | 22,515 |
| Macro TPR at 0.1% FPR, % | 41.0 [30.9, 48.2] | 30,144 | 26,379 |
| ROC-AUC (main pool) | 0.973 [0.971, 0.974] | 30,285 | 26,426 |
| Balanced accuracy at the threshold | 0.863 [0.856, 0.873] | 30,285 | 26,426 |
| ECE | 0.230 [0.227, 0.234] | 30,285 | 26,426 |
| Brier score | 0.120 [0.119, 0.121] | 30,285 | 26,426 |
| Threshold | 0.671 [0.662, 0.678] | 15,144 | 15,144 |
| ROC-AUC, aigi-26 | 0.915 [0.905, 0.925] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.892 [0.880, 0.903] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.865 [0.851, 0.879] | 3,000 | 3,000 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 86.4 [80.4, 91.9] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 73.6 [70.3, 77.2] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 79.9 [76.0, 84.1] | 467 | 461 |  |
| firefly (seen) | family | TPR | 66.8 [60.6, 71.8] | 383 | 383 |  |
| flux (seen) | family | TPR | 73.2 [70.4, 76.5] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 57.6 [48.9, 66.2] | 132 | 132 |  |
| glide (seen) | family | TPR | 65.0 [57.5, 73.4] | 183 | 183 |  |
| got (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 73.7 [70.8, 76.9] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 63.8 [53.7, 73.3] | 94 | 94 |  |
| hidream (seen) | family | TPR | 80.9 [68.9, 91.5] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 97.1 [95.4, 98.7] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 71.1 [66.4, 75.3] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 96.8 [94.5, 98.9] | 250 | 250 |  |
| imagen (seen) | family | TPR | 86.1 [82.7, 90.0] | 388 | 388 |  |
| infinity (seen) | family | TPR | 73.3 [64.4, 81.9] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 71.8 [67.3, 76.9] | 404 | 404 |  |
| lumina (seen) | family | TPR | 93.3 [89.4, 96.6] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 88.7 [86.6, 90.8] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 47.5 [44.8, 51.0] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 93.3 [88.3, 98.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 95.7 [93.4, 97.6] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 69.5 [65.7, 73.0] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 65.0 [61.0, 69.1] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 78.0 [73.3, 83.7] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 92.0 [89.9, 94.2] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 75.4 [71.7, 79.4] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 88.1 [84.4, 92.4] | 261 | 261 |  |
| z-image (seen) | family | TPR | 50.4 [45.1, 55.4] | 413 | 413 |  |
| seen fake | role | TPR | 79.5 [78.0, 81.4] | 6,495 | 4,388 | yes |
| unseen fake | role | TPR | 69.2 [67.5, 71.4] | 8,646 | 7,371 | yes |
| seen real | role | FPR | 0.6 [0.5, 0.7] | 8,754 | 8,754 | yes |
| unseen real | role | FPR | 1.5 [1.4, 1.7] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.5 [1.4, 1.7] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.3 [0.2, 0.5] | 6,333 | 6,333 | yes |
| laion (seen) | source | FPR | 0.9 [0.5, 1.3] | 2,301 | 2,301 | yes |
| raise (seen) | source | FPR | 7.5 [3.3, 12.4] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 11.3 [8.2, 14.7] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 1.7 [1.1, 2.6] | 2,100 | 2,100 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 1.6 [0.9, 2.6] | 1,400 | 1,400 | yes |
| human-art (wikiart) | hard-negative | FPR | 1.9 [1.0, 3.2] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 3.3 [1.9, 5.0] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 3.8 [2.1, 5.8] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 1.0 [0.0, 3.8] | 100 | 100 |  |
| render | hard-negative | FPR | 4.8 [3.4, 6.7] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 4.6 [3.0, 6.3] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.0 [0.0, 0.0] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 53.9 [50.1, 58.5] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 61.3 [58.6, 64.3] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 63.9 [60.8, 66.6] | 1,500 | 1,500 | yes |
| aigi-26 real | reference | FPR | 4.5 [3.3, 5.8] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 3.3 [2.4, 4.3] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 5.9 [4.7, 7.7] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 77.9 [75.3, 80.6] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 93.1 [90.9, 95.4] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 92.0 [88.5, 95.5] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 76.4 [74.7, 78.4] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 69.8 [66.0, 73.3] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 83.2 [80.4, 85.8] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 38.5 [34.8, 42.9] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 70.6 [68.7, 73.1] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 0.9 [0.5, 1.3] | 2,301 | 2,301 | yes |
| genimage-sd14-test real | dataset | FPR | 0.7 [0.3, 1.3] | 1,037 | 1,037 | yes |
| openfake-core-v2 real | dataset | FPR | 1.0 [0.9, 1.1] | 11,686 | 11,686 | yes |
| raise-1k real | dataset | FPR | 7.5 [3.3, 12.4] | 120 | 120 |  |
