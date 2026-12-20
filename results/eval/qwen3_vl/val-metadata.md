## qwen3_vl: val, metadata track

Benchmark 2.1.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 72.4 [71.3, 73.4] | 30,144 | 26,379 |
| Macro TPR at 1% FPR, seen families, % | 73.1 [71.8, 74.4] | 21,592 | 19,485 |
| Macro TPR at 1% FPR, unseen families, % | 71.6 [70.1, 73.0] | 23,696 | 22,515 |
| Macro TPR at 0.1% FPR, % | 60.9 [59.3, 63.9] | 30,144 | 26,379 |
| ROC-AUC (main pool) | 0.924 [0.921, 0.927] | 30,285 | 26,426 |
| Balanced accuracy at the threshold | 0.822 [0.816, 0.827] | 30,285 | 26,426 |
| ECE | 0.061 [0.057, 0.064] | 30,285 | 26,426 |
| Brier score | 0.112 [0.109, 0.114] | 30,285 | 26,426 |
| Threshold | 0.964 [0.958, 0.971] | 15,144 | 15,144 |
| ROC-AUC, aigi-26 | 0.782 [0.764, 0.799] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.755 [0.738, 0.772] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.855 [0.841, 0.868] | 3,000 | 3,000 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 83.0 [76.7, 89.1] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 68.7 [65.9, 71.5] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 79.0 [74.5, 82.7] | 467 | 461 |  |
| firefly (seen) | family | TPR | 46.2 [41.2, 51.3] | 383 | 383 |  |
| flux (seen) | family | TPR | 67.4 [64.4, 70.0] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 58.3 [50.0, 66.9] | 132 | 132 |  |
| glide (seen) | family | TPR | 59.0 [51.7, 66.7] | 183 | 183 |  |
| got (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 70.7 [68.4, 72.6] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 48.9 [38.6, 58.2] | 94 | 94 |  |
| hidream (seen) | family | TPR | 89.4 [80.3, 97.4] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 92.9 [90.4, 95.1] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 56.8 [52.9, 60.9] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 94.8 [92.1, 97.4] | 250 | 250 |  |
| imagen (seen) | family | TPR | 68.6 [64.0, 73.2] | 388 | 388 |  |
| infinity (seen) | family | TPR | 96.2 [90.9, 99.1] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 50.5 [45.6, 55.1] | 404 | 404 |  |
| lumina (seen) | family | TPR | 96.4 [93.6, 98.7] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 61.6 [58.1, 64.7] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 57.7 [55.4, 60.0] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 88.6 [81.7, 94.4] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 95.2 [93.0, 97.1] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 52.5 [48.9, 56.4] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 52.7 [48.5, 56.4] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 80.4 [75.7, 85.7] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 42.4 [39.0, 45.7] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 71.8 [67.6, 75.0] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 86.6 [82.5, 90.7] | 261 | 261 |  |
| z-image (seen) | family | TPR | 50.6 [45.6, 55.2] | 413 | 413 |  |
| seen fake | role | TPR | 63.5 [61.9, 64.9] | 6,495 | 4,388 | yes |
| unseen fake | role | TPR | 66.8 [65.5, 68.0] | 8,646 | 7,371 | yes |
| seen real | role | FPR | 0.9 [0.8, 1.1] | 8,754 | 8,754 | yes |
| unseen real | role | FPR | 1.1 [0.9, 1.3] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.1 [0.9, 1.3] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.2 [0.1, 0.3] | 6,333 | 6,333 | yes |
| laion (seen) | source | FPR | 3.0 [2.5, 3.5] | 2,301 | 2,301 | yes |
| raise (seen) | source | FPR | 0.0 [0.0, 2.1] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 0.7 [0.2, 1.4] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 2.8 [1.9, 3.6] | 2,100 | 2,100 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 4.1 [2.9, 5.4] | 1,400 | 1,400 | yes |
| human-art (wikiart) | hard-negative | FPR | 0.0 [0.0, 0.0] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 1.4 [0.5, 2.6] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 1.1 [0.2, 2.1] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 3.0 [0.0, 6.9] | 100 | 100 |  |
| render | hard-negative | FPR | 65.7 [60.9, 69.3] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.0 [0.0, 0.0] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.2 [0.0, 0.5] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 4.0 [2.4, 5.4] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 55.5 [52.1, 58.3] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 40.7 [37.9, 43.2] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 59.5 [57.0, 62.0] | 1,500 | 1,500 | yes |
| aigi-26 real | reference | FPR | 4.3 [3.1, 5.5] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 9.5 [7.8, 11.2] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 5.4 [4.2, 6.6] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 74.7 [72.6, 76.9] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 97.0 [95.1, 98.4] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 39.2 [33.0, 45.3] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 70.8 [69.1, 72.2] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 67.7 [64.4, 70.8] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 47.1 [44.4, 49.6] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 66.4 [62.8, 69.7] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 58.8 [57.0, 60.3] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 3.0 [2.5, 3.5] | 2,301 | 2,301 | yes |
| genimage-sd14-test real | dataset | FPR | 0.4 [0.1, 0.8] | 1,037 | 1,037 | yes |
| openfake-core-v2 real | dataset | FPR | 0.7 [0.6, 0.8] | 11,686 | 11,686 | yes |
| raise-1k real | dataset | FPR | 0.0 [0.0, 2.1] | 120 | 120 |  |
