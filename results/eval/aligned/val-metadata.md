## aligned: val, metadata track

Benchmark 2.2.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 46.6 [44.8, 47.9] | 30,144 | 26,379 |
| Macro TPR at 1% FPR, seen families, % | 48.7 [46.2, 50.6] | 21,592 | 19,485 |
| Macro TPR at 1% FPR, unseen families, % | 44.1 [42.7, 45.3] | 23,696 | 22,515 |
| Macro TPR at 0.1% FPR, % | 31.5 [29.2, 34.4] | 30,144 | 26,379 |
| ROC-AUC (main pool) | 0.878 [0.874, 0.882] | 30,285 | 26,426 |
| Balanced accuracy at the threshold | 0.741 [0.734, 0.748] | 30,285 | 26,426 |
| ECE | 0.165 [0.161, 0.170] | 30,285 | 26,426 |
| Brier score | 0.187 [0.186, 0.188] | 30,285 | 26,426 |
| Threshold | 0.496 [0.492, 0.502] | 15,144 | 15,144 |
| ROC-AUC, aigi-26 | 0.762 [0.745, 0.778] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.767 [0.748, 0.783] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.807 [0.790, 0.822] | 3,000 | 3,000 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 98.0 [95.5, 100.0] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 29.1 [25.5, 32.8] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 48.0 [43.6, 52.9] | 467 | 461 |  |
| firefly (seen) | family | TPR | 42.6 [37.2, 47.8] | 383 | 383 |  |
| flux (seen) | family | TPR | 22.2 [18.8, 25.2] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 2.3 [0.0, 5.3] | 132 | 132 |  |
| glide (seen) | family | TPR | 12.0 [7.1, 16.8] | 183 | 183 |  |
| got (seen) | family | TPR | 19.0 [10.4, 26.2] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 22.0 [19.2, 24.7] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 12.8 [6.2, 20.0] | 94 | 94 |  |
| hidream (seen) | family | TPR | 23.4 [11.4, 36.0] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 100.0 [100.0, 100.0] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 96.2 [94.6, 97.9] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 74.8 [68.5, 80.4] | 250 | 250 |  |
| imagen (seen) | family | TPR | 87.4 [84.2, 91.4] | 388 | 388 |  |
| infinity (seen) | family | TPR | 70.5 [61.2, 79.4] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 7.4 [4.6, 10.0] | 404 | 404 |  |
| lumina (seen) | family | TPR | 20.5 [14.5, 26.5] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 37.8 [34.6, 41.0] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 82.6 [80.6, 84.5] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 45.7 [35.5, 54.5] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 59.0 [48.7, 67.7] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 78.6 [72.6, 82.6] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 31.0 [27.4, 34.6] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 76.7 [73.3, 79.8] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 7.5 [4.1, 10.7] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 99.7 [99.3, 100.0] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 5.2 [3.2, 7.2] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 14.6 [10.8, 18.9] | 261 | 261 |  |
| z-image (seen) | family | TPR | 13.8 [10.1, 17.2] | 413 | 413 |  |
| seen fake | role | TPR | 51.4 [49.7, 52.7] | 6,495 | 4,388 | yes |
| unseen fake | role | TPR | 47.7 [45.8, 49.2] | 8,646 | 7,371 | yes |
| seen real | role | FPR | 0.4 [0.3, 0.5] | 8,754 | 8,754 | yes |
| unseen real | role | FPR | 1.8 [1.7, 2.0] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.8 [1.7, 2.0] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.3 [0.2, 0.5] | 6,333 | 6,333 | yes |
| laion (seen) | source | FPR | 0.5 [0.3, 0.8] | 2,301 | 2,301 | yes |
| raise (seen) | source | FPR | 0.8 [0.0, 2.6] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 0.7 [0.2, 1.6] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 12.5 [10.9, 14.2] | 2,100 | 2,100 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 0.7 [0.3, 1.2] | 1,400 | 1,400 | yes |
| human-art (wikiart) | hard-negative | FPR | 36.0 [31.5, 40.2] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 4.4 [2.9, 6.2] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 4.2 [2.6, 6.2] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 5.0 [1.3, 10.6] | 100 | 100 |  |
| render | hard-negative | FPR | 0.9 [0.3, 1.7] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.5 [0.0, 1.0] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.2 [0.0, 0.5] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.6 [0.0, 1.2] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 56.8 [53.5, 59.6] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 18.9 [16.6, 21.4] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 25.9 [23.5, 28.6] | 1,500 | 1,500 | yes |
| aigi-26 real | reference | FPR | 20.0 [17.1, 22.8] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 1.6 [1.0, 2.3] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 1.9 [1.2, 2.6] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 66.2 [63.4, 68.7] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 39.4 [33.7, 43.9] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 100.0 [100.0, 100.0] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 27.6 [25.7, 29.3] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 39.9 [36.1, 43.3] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 58.7 [57.8, 59.4] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 93.2 [91.2, 95.1] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 55.1 [52.9, 57.0] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 0.5 [0.3, 0.8] | 2,301 | 2,301 | yes |
| genimage-sd14-test real | dataset | FPR | 0.0 [0.0, 0.0] | 1,037 | 1,037 | yes |
| openfake-core-v2 real | dataset | FPR | 1.2 [1.1, 1.2] | 11,686 | 11,686 | yes |
| raise-1k real | dataset | FPR | 0.8 [0.0, 2.6] | 120 | 120 |  |
