## fsd: val, metadata track

Benchmark 2.0.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 48.4 [45.3, 52.2] | 30,144 | 26,379 |
| Macro TPR at 1% FPR, seen families, % | 59.2 [55.8, 63.7] | 21,592 | 19,485 |
| Macro TPR at 1% FPR, unseen families, % | 35.9 [32.7, 39.5] | 23,696 | 22,515 |
| Macro TPR at 0.1% FPR, % | 10.2 [1.2, 13.7] | 30,144 | 26,379 |
| ROC-AUC (main pool) | 0.924 [0.921, 0.927] | 30,285 | 26,426 |
| Balanced accuracy at the threshold | 0.721 [0.705, 0.741] | 30,285 | 26,426 |
| ECE | 0.106 [0.103, 0.110] | 30,285 | 26,426 |
| Brier score | 0.111 [0.110, 0.113] | 30,285 | 26,426 |
| Threshold | 0.852 [0.840, 0.859] | 15,144 | 15,144 |
| ROC-AUC, aigi-26 | 0.506 [0.486, 0.527] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.539 [0.519, 0.560] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.711 [0.693, 0.730] | 3,000 | 3,000 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 15.0 [9.9, 21.6] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 42.0 [36.7, 49.7] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 26.3 [21.8, 31.9] | 467 | 461 |  |
| firefly (seen) | family | TPR | 67.9 [63.4, 72.4] | 383 | 383 |  |
| flux (seen) | family | TPR | 41.9 [38.1, 47.2] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 95.5 [88.7, 99.2] | 132 | 132 |  |
| glide (seen) | family | TPR | 97.8 [95.9, 100.0] | 183 | 183 |  |
| got (seen) | family | TPR | 86.7 [79.8, 94.7] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 75.2 [71.7, 79.7] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 20.2 [11.7, 28.6] | 94 | 94 |  |
| hidream (seen) | family | TPR | 61.7 [47.2, 75.6] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 74.6 [66.6, 84.0] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 33.3 [28.4, 38.4] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 39.6 [33.6, 46.3] | 250 | 250 |  |
| imagen (seen) | family | TPR | 28.1 [22.5, 34.8] | 388 | 388 |  |
| infinity (seen) | family | TPR | 62.9 [53.7, 74.1] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 43.1 [37.7, 48.5] | 404 | 404 |  |
| lumina (seen) | family | TPR | 58.5 [50.2, 68.0] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 42.7 [38.0, 48.3] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 39.6 [34.8, 44.7] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 79.0 [67.0, 86.8] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 87.6 [81.0, 94.7] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 19.3 [14.3, 24.7] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 12.1 [9.9, 15.2] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 7.1 [4.9, 9.8] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 34.9 [28.5, 42.4] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 67.0 [63.6, 71.5] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 12.7 [9.9, 16.2] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 11.1 [7.1, 14.8] | 261 | 261 |  |
| z-image (seen) | family | TPR | 53.8 [48.6, 60.8] | 413 | 413 |  |
| seen fake | role | TPR | 51.1 [47.9, 55.4] | 6,495 | 4,388 | yes |
| unseen fake | role | TPR | 40.7 [37.4, 44.6] | 8,646 | 7,371 | yes |
| seen real | role | FPR | 1.1 [0.9, 1.2] | 8,754 | 8,754 | yes |
| unseen real | role | FPR | 0.9 [0.8, 1.1] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 0.9 [0.8, 1.1] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.2 [0.1, 0.3] | 6,333 | 6,333 | yes |
| laion (seen) | source | FPR | 3.4 [2.7, 3.8] | 2,301 | 2,301 | yes |
| raise (seen) | source | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 0.5 [0.0, 1.1] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 1.7 [1.2, 2.3] | 2,100 | 2,100 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 2.2 [1.5, 3.0] | 1,400 | 1,400 | yes |
| human-art (wikiart) | hard-negative | FPR | 0.6 [0.1, 1.2] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 0.7 [0.2, 1.4] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 0.6 [0.0, 1.4] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 1.0 [0.0, 3.4] | 100 | 100 |  |
| render | hard-negative | FPR | 6.3 [4.5, 8.8] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.0 [0.0, 0.0] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 9.9 [7.8, 12.5] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 51.4 [46.7, 57.1] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 40.5 [37.0, 44.2] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 7.1 [5.9, 8.9] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 40.3 [36.6, 44.8] | 1,500 | 1,500 | yes |
| aigi-26 real | reference | FPR | 40.1 [37.2, 43.9] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 4.3 [3.3, 5.7] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 10.1 [8.5, 12.0] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 46.4 [42.4, 51.5] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 78.7 [73.1, 84.8] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 85.6 [81.0, 90.6] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 35.2 [32.6, 38.8] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 41.2 [35.0, 50.1] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 61.1 [58.1, 65.6] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 46.8 [40.4, 53.1] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 44.6 [41.2, 48.3] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 3.4 [2.7, 3.8] | 2,301 | 2,301 | yes |
| genimage-sd14-test real | dataset | FPR | 0.2 [0.0, 0.5] | 1,037 | 1,037 | yes |
| openfake-core-v2 real | dataset | FPR | 0.6 [0.5, 0.7] | 11,686 | 11,686 | yes |
| raise-1k real | dataset | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
