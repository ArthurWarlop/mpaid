## patchcraft: val, metadata track

Benchmark 2.1.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 33.0 [30.7, 34.9] | 30,144 | 26,379 |
| Macro TPR at 1% FPR, seen families, % | 34.1 [31.4, 36.4] | 21,592 | 19,485 |
| Macro TPR at 1% FPR, unseen families, % | 31.8 [29.4, 33.3] | 23,696 | 22,515 |
| Macro TPR at 0.1% FPR, % | 12.1 [5.1, 15.4] | 30,144 | 26,379 |
| ROC-AUC (main pool) | 0.825 [0.821, 0.830] | 30,285 | 26,426 |
| Balanced accuracy at the threshold | 0.681 [0.669, 0.691] | 30,285 | 26,426 |
| ECE | 0.145 [0.141, 0.151] | 30,285 | 26,426 |
| Brier score | 0.192 [0.189, 0.196] | 30,285 | 26,426 |
| Threshold | 0.983 [0.976, 0.990] | 15,144 | 15,144 |
| ROC-AUC, aigi-26 | 0.663 [0.644, 0.681] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.535 [0.514, 0.555] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.693 [0.673, 0.711] | 3,000 | 3,000 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 15.0 [5.6, 20.0] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 36.2 [31.5, 40.8] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 13.3 [10.0, 16.3] | 467 | 461 |  |
| firefly (seen) | family | TPR | 12.0 [6.7, 15.5] | 383 | 383 |  |
| flux (seen) | family | TPR | 30.2 [26.1, 33.5] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 93.2 [87.7, 97.4] | 132 | 132 |  |
| glide (seen) | family | TPR | 33.9 [26.3, 41.2] | 183 | 183 |  |
| got (seen) | family | TPR | 0.0 [0.0, 0.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 47.3 [43.2, 51.1] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 50.0 [37.0, 60.0] | 94 | 94 |  |
| hidream (seen) | family | TPR | 6.4 [0.0, 14.5] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 75.4 [68.8, 81.3] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 89.0 [85.5, 91.8] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 20.4 [15.2, 25.3] | 250 | 250 |  |
| imagen (seen) | family | TPR | 32.7 [27.9, 37.7] | 388 | 388 |  |
| infinity (seen) | family | TPR | 45.7 [33.7, 55.1] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 29.7 [24.3, 34.4] | 404 | 404 |  |
| lumina (seen) | family | TPR | 44.6 [37.3, 52.1] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 45.6 [41.6, 49.4] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 34.4 [30.5, 37.4] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 1.0 [0.0, 4.4] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 0.0 [0.0, 0.0] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 98.4 [96.7, 99.5] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 0.0 [0.0, 0.0] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 1.8 [0.6, 2.8] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 5.1 [2.5, 8.2] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 83.3 [79.6, 86.3] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 0.0 [0.0, 0.5] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 0.4 [0.0, 1.1] | 261 | 261 |  |
| z-image (seen) | family | TPR | 36.3 [31.7, 42.3] | 413 | 413 |  |
| seen fake | role | TPR | 44.5 [41.6, 46.9] | 6,495 | 4,388 | yes |
| unseen fake | role | TPR | 31.9 [29.3, 33.9] | 8,646 | 7,371 | yes |
| seen real | role | FPR | 1.5 [1.5, 1.6] | 8,754 | 8,754 | yes |
| unseen real | role | FPR | 0.3 [0.1, 0.4] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 0.3 [0.1, 0.4] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 1.0 [0.8, 1.2] | 6,333 | 6,333 | yes |
| laion (seen) | source | FPR | 1.5 [1.0, 2.0] | 2,301 | 2,301 | yes |
| raise (seen) | source | FPR | 30.8 [23.5, 40.0] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 8.0 [4.7, 10.6] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 0.7 [0.3, 1.0] | 2,100 | 2,100 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 1.0 [0.5, 1.5] | 1,400 | 1,400 | yes |
| human-art (wikiart) | hard-negative | FPR | 0.0 [0.0, 0.0] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 5.2 [3.3, 7.4] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 4.4 [2.5, 6.7] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 9.0 [3.5, 15.1] | 100 | 100 |  |
| render | hard-negative | FPR | 5.1 [3.1, 6.9] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 7.4 [5.0, 9.6] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.0 [0.0, 0.5] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 0.4 [0.1, 0.8] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 2.9 [1.7, 4.2] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 17.6 [15.5, 19.7] | 1,500 | 1,500 | yes |
| aigi-26 real | reference | FPR | 0.1 [0.0, 0.2] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 3.3 [2.0, 4.5] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 1.3 [0.7, 1.9] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 61.3 [57.6, 64.7] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 10.7 [7.8, 13.3] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 81.2 [75.6, 86.0] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 21.8 [19.8, 23.5] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 29.4 [25.3, 33.6] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 49.8 [45.5, 52.7] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 26.2 [19.6, 31.6] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 47.6 [45.1, 49.9] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 1.5 [1.0, 2.0] | 2,301 | 2,301 | yes |
| genimage-sd14-test real | dataset | FPR | 0.7 [0.2, 1.2] | 1,037 | 1,037 | yes |
| openfake-core-v2 real | dataset | FPR | 0.6 [0.5, 0.7] | 11,686 | 11,686 | yes |
| raise-1k real | dataset | FPR | 30.8 [23.5, 40.0] | 120 | 120 |  |
