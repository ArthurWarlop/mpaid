## fiser: val, metadata track

Benchmark 2.0.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 80.1 [78.6, 81.8] | 30,144 | 26,379 |
| Macro TPR at 1% FPR, seen families, % | 81.8 [80.0, 83.6] | 21,592 | 19,485 |
| Macro TPR at 1% FPR, unseen families, % | 78.1 [76.3, 79.9] | 23,696 | 22,515 |
| Macro TPR at 0.1% FPR, % | 41.7 [33.0, 51.6] | 30,144 | 26,379 |
| ROC-AUC (main pool) | 0.977 [0.975, 0.978] | 30,285 | 26,426 |
| Balanced accuracy at the threshold | 0.872 [0.865, 0.881] | 30,285 | 26,426 |
| ECE | 0.242 [0.240, 0.245] | 30,285 | 26,426 |
| Brier score | 0.118 [0.117, 0.119] | 30,285 | 26,426 |
| Threshold | 0.647 [0.634, 0.654] | 15,144 | 15,144 |
| ROC-AUC, aigi-26 | 0.921 [0.911, 0.931] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.900 [0.888, 0.911] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.868 [0.854, 0.882] | 3,000 | 3,000 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 88.4 [82.5, 93.1] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 68.6 [65.5, 71.9] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 83.1 [78.9, 86.4] | 467 | 461 |  |
| firefly (seen) | family | TPR | 64.5 [58.9, 70.4] | 383 | 383 |  |
| flux (seen) | family | TPR | 75.6 [72.8, 78.7] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 58.3 [50.3, 67.0] | 132 | 132 |  |
| glide (seen) | family | TPR | 63.4 [56.1, 70.4] | 183 | 183 |  |
| got (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 78.0 [75.7, 80.2] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 59.6 [48.9, 69.8] | 94 | 94 |  |
| hidream (seen) | family | TPR | 85.1 [73.8, 94.3] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 96.8 [95.0, 98.5] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 75.4 [70.8, 80.0] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 98.8 [96.8, 100.0] | 250 | 250 |  |
| imagen (seen) | family | TPR | 88.9 [85.5, 92.9] | 388 | 388 |  |
| infinity (seen) | family | TPR | 70.5 [59.6, 78.1] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 73.5 [69.4, 78.9] | 404 | 404 |  |
| lumina (seen) | family | TPR | 94.4 [90.9, 97.6] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 87.9 [85.8, 90.2] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 51.2 [48.0, 54.4] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 93.3 [87.5, 97.9] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 97.3 [95.2, 98.7] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 70.6 [67.2, 74.2] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 67.1 [62.2, 71.3] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 81.6 [77.0, 86.2] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 90.8 [88.4, 93.2] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 77.0 [73.3, 81.1] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 92.7 [89.4, 95.8] | 261 | 261 |  |
| z-image (seen) | family | TPR | 55.0 [50.0, 60.3] | 413 | 413 |  |
| seen fake | role | TPR | 79.8 [78.3, 81.7] | 6,495 | 4,388 | yes |
| unseen fake | role | TPR | 72.0 [70.3, 73.9] | 8,646 | 7,371 | yes |
| seen real | role | FPR | 0.6 [0.5, 0.8] | 8,754 | 8,754 | yes |
| unseen real | role | FPR | 1.5 [1.3, 1.7] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.5 [1.3, 1.7] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.4 [0.2, 0.5] | 6,333 | 6,333 | yes |
| laion (seen) | source | FPR | 1.2 [0.8, 1.6] | 2,301 | 2,301 | yes |
| raise (seen) | source | FPR | 2.5 [0.0, 5.7] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 1.3 [0.5, 2.8] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 2.5 [1.8, 3.5] | 2,100 | 2,100 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 2.3 [1.5, 3.4] | 1,400 | 1,400 | yes |
| human-art (wikiart) | hard-negative | FPR | 3.0 [1.6, 4.3] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 0.9 [0.2, 1.7] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 0.6 [0.0, 1.5] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 2.0 [0.0, 5.3] | 100 | 100 |  |
| render | hard-negative | FPR | 6.9 [5.1, 9.1] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 2.3 [1.2, 3.5] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.0 [0.0, 0.0] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 60.1 [56.6, 65.4] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 64.1 [61.5, 67.0] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 64.0 [61.6, 66.8] | 1,500 | 1,500 | yes |
| aigi-26 real | reference | FPR | 5.5 [4.2, 6.8] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 3.1 [2.3, 4.4] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 7.3 [5.9, 8.8] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 79.8 [77.6, 82.4] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 92.4 [89.6, 94.4] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 92.8 [89.6, 96.3] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 78.9 [77.3, 80.6] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 69.3 [65.4, 73.5] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 79.3 [76.5, 81.7] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 44.4 [40.3, 48.2] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 73.3 [71.3, 75.6] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 1.2 [0.8, 1.6] | 2,301 | 2,301 | yes |
| genimage-sd14-test real | dataset | FPR | 0.9 [0.4, 1.5] | 1,037 | 1,037 | yes |
| openfake-core-v2 real | dataset | FPR | 0.9 [0.9, 1.0] | 11,686 | 11,686 | yes |
| raise-1k real | dataset | FPR | 2.5 [0.0, 5.7] | 120 | 120 |  |
