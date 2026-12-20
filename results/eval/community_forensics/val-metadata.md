## community_forensics: val, metadata track

Benchmark 2.1.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 74.2 [72.7, 75.7] | 30,144 | 26,379 |
| Macro TPR at 1% FPR, seen families, % | 84.7 [83.3, 85.8] | 21,592 | 19,485 |
| Macro TPR at 1% FPR, unseen families, % | 62.2 [60.2, 64.5] | 23,696 | 22,515 |
| Macro TPR at 0.1% FPR, % | 53.7 [51.3, 57.8] | 30,144 | 26,379 |
| ROC-AUC (main pool) | 0.955 [0.953, 0.957] | 30,285 | 26,426 |
| Balanced accuracy at the threshold | 0.816 [0.806, 0.825] | 30,285 | 26,426 |
| ECE | 0.230 [0.227, 0.235] | 30,285 | 26,426 |
| Brier score | 0.204 [0.200, 0.208] | 30,285 | 26,426 |
| Threshold | 0.150 [0.122, 0.186] | 15,144 | 15,144 |
| ROC-AUC, aigi-26 | 0.856 [0.844, 0.870] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.813 [0.796, 0.828] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.783 [0.766, 0.798] | 3,000 | 3,000 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 86.4 [80.0, 91.8] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 91.3 [88.8, 93.6] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 42.2 [37.3, 47.3] | 467 | 461 |  |
| firefly (seen) | family | TPR | 79.4 [74.6, 83.5] | 383 | 383 |  |
| flux (seen) | family | TPR | 63.5 [60.4, 66.3] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 72.7 [65.7, 80.5] | 132 | 132 |  |
| glide (seen) | family | TPR | 99.5 [98.2, 100.0] | 183 | 183 |  |
| got (seen) | family | TPR | 96.2 [92.5, 100.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 39.0 [35.9, 42.4] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 77.7 [69.0, 86.5] | 94 | 94 |  |
| hidream (seen) | family | TPR | 59.6 [45.4, 76.3] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 94.4 [91.6, 96.6] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 85.9 [82.6, 89.4] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 88.4 [84.2, 92.5] | 250 | 250 |  |
| imagen (seen) | family | TPR | 60.1 [54.7, 64.7] | 388 | 388 |  |
| infinity (seen) | family | TPR | 96.2 [92.2, 100.0] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 85.9 [82.5, 89.7] | 404 | 404 |  |
| lumina (seen) | family | TPR | 94.4 [90.9, 97.3] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 67.0 [63.1, 70.7] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 41.7 [38.4, 44.6] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 98.1 [94.9, 100.0] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 80.2 [75.4, 84.8] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 59.8 [55.2, 63.7] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 60.6 [56.3, 64.6] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 31.8 [26.0, 38.6] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 99.4 [98.8, 99.8] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 44.1 [39.4, 48.9] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 69.3 [63.5, 74.5] | 261 | 261 |  |
| z-image (seen) | family | TPR | 51.1 [45.4, 55.5] | 413 | 413 |  |
| seen fake | role | TPR | 79.5 [77.7, 80.9] | 6,495 | 4,388 | yes |
| unseen fake | role | TPR | 52.7 [50.4, 55.0] | 8,646 | 7,371 | yes |
| seen real | role | FPR | 0.6 [0.5, 0.7] | 8,754 | 8,754 | yes |
| unseen real | role | FPR | 1.5 [1.3, 1.7] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.5 [1.3, 1.7] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.2 [0.1, 0.3] | 6,333 | 6,333 | yes |
| laion (seen) | source | FPR | 0.9 [0.5, 1.2] | 2,301 | 2,301 | yes |
| raise (seen) | source | FPR | 15.8 [9.8, 22.5] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 4.5 [2.9, 6.3] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 7.3 [6.1, 8.7] | 2,100 | 2,100 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 2.9 [1.8, 4.0] | 1,400 | 1,400 | yes |
| human-art (wikiart) | hard-negative | FPR | 16.3 [13.3, 19.3] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 5.9 [4.0, 8.5] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 5.1 [3.0, 7.8] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 10.0 [4.2, 16.3] | 100 | 100 |  |
| render | hard-negative | FPR | 5.5 [3.9, 7.3] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 16.8 [14.1, 20.3] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.2 [0.0, 0.5] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.6 [0.0, 1.2] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 73.5 [70.9, 75.9] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 50.1 [47.5, 53.4] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 49.1 [46.3, 51.7] | 1,500 | 1,500 | yes |
| aigi-26 real | reference | FPR | 17.1 [14.6, 19.6] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 6.4 [5.1, 7.8] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 2.8 [1.9, 3.8] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 87.2 [85.1, 89.1] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 93.9 [91.8, 96.0] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 100.0 [100.0, 100.0] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 52.0 [49.5, 54.3] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 50.2 [46.1, 54.3] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 95.7 [94.3, 96.8] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 41.6 [37.6, 45.4] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 60.4 [57.8, 62.7] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 0.9 [0.5, 1.2] | 2,301 | 2,301 | yes |
| genimage-sd14-test real | dataset | FPR | 0.2 [0.0, 0.5] | 1,037 | 1,037 | yes |
| openfake-core-v2 real | dataset | FPR | 0.9 [0.8, 1.0] | 11,686 | 11,686 | yes |
| raise-1k real | dataset | FPR | 15.8 [9.8, 22.5] | 120 | 120 |  |
