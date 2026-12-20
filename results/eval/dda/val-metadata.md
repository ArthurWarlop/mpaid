## dda: val, metadata track

Benchmark 2.2.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 64.0 [61.8, 65.7] | 30,144 | 26,379 |
| Macro TPR at 1% FPR, seen families, % | 68.6 [66.3, 70.5] | 21,592 | 19,485 |
| Macro TPR at 1% FPR, unseen families, % | 58.7 [56.3, 60.8] | 23,696 | 22,515 |
| Macro TPR at 0.1% FPR, % | 44.6 [41.2, 47.6] | 30,144 | 26,379 |
| ROC-AUC (main pool) | 0.929 [0.926, 0.932] | 30,285 | 26,426 |
| Balanced accuracy at the threshold | 0.783 [0.772, 0.792] | 30,285 | 26,426 |
| ECE | 0.038 [0.035, 0.041] | 30,285 | 26,426 |
| Brier score | 0.107 [0.104, 0.109] | 30,285 | 26,426 |
| Threshold | 0.966 [0.961, 0.971] | 15,144 | 15,144 |
| ROC-AUC, aigi-26 | 0.912 [0.901, 0.922] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.792 [0.775, 0.807] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.811 [0.796, 0.826] | 3,000 | 3,000 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 74.8 [68.3, 81.9] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 67.2 [63.1, 71.2] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 60.8 [56.0, 65.4] | 467 | 461 |  |
| firefly (seen) | family | TPR | 65.8 [60.3, 70.6] | 383 | 383 |  |
| flux (seen) | family | TPR | 45.1 [41.6, 48.4] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 51.5 [43.0, 60.0] | 132 | 132 |  |
| glide (seen) | family | TPR | 18.0 [12.0, 24.1] | 183 | 183 |  |
| got (seen) | family | TPR | 90.5 [83.7, 95.5] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 28.3 [25.9, 30.9] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 61.7 [51.0, 70.8] | 94 | 94 |  |
| hidream (seen) | family | TPR | 48.9 [33.3, 63.5] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 98.8 [97.8, 99.8] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 77.7 [74.3, 81.5] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 90.4 [86.6, 94.1] | 250 | 250 |  |
| imagen (seen) | family | TPR | 51.3 [44.6, 56.6] | 388 | 388 |  |
| infinity (seen) | family | TPR | 85.7 [78.8, 92.5] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 70.3 [65.2, 75.1] | 404 | 404 |  |
| lumina (seen) | family | TPR | 71.8 [65.5, 77.8] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 51.0 [47.4, 54.3] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 59.7 [56.5, 63.0] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 93.3 [87.1, 97.3] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 91.4 [85.6, 96.4] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 99.2 [98.0, 100.0] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 32.4 [26.8, 36.8] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 63.7 [59.3, 67.7] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 12.5 [8.2, 16.9] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 93.0 [91.1, 94.8] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 48.9 [44.4, 53.4] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 62.1 [55.8, 68.0] | 261 | 261 |  |
| z-image (seen) | family | TPR | 36.8 [31.4, 42.1] | 413 | 413 |  |
| seen fake | role | TPR | 64.3 [62.0, 66.3] | 6,495 | 4,388 | yes |
| unseen fake | role | TPR | 52.5 [50.2, 54.6] | 8,646 | 7,371 | yes |
| seen real | role | FPR | 0.1 [0.0, 0.1] | 8,754 | 8,754 | yes |
| unseen real | role | FPR | 2.3 [2.2, 2.3] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 2.3 [2.2, 2.3] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.0 [0.0, 0.0] | 6,333 | 6,333 | yes |
| laion (seen) | source | FPR | 0.1 [0.0, 0.3] | 2,301 | 2,301 | yes |
| raise (seen) | source | FPR | 2.5 [0.0, 5.4] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 0.5 [0.0, 1.2] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 8.6 [6.6, 10.0] | 2,100 | 2,100 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 0.8 [0.4, 1.3] | 1,400 | 1,400 | yes |
| human-art (wikiart) | hard-negative | FPR | 24.3 [18.8, 27.9] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 3.8 [2.2, 5.6] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 3.8 [2.1, 5.7] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 4.0 [0.0, 7.9] | 100 | 100 |  |
| render | hard-negative | FPR | 2.6 [1.1, 3.7] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.9 [0.3, 1.6] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.0 [0.0, 0.0] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 49.5 [45.6, 52.5] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 33.8 [31.2, 36.5] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 31.0 [28.1, 33.8] | 1,500 | 1,500 | yes |
| aigi-26 real | reference | FPR | 1.1 [0.6, 1.7] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 2.9 [2.0, 3.7] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 0.1 [0.0, 0.3] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 70.9 [67.7, 73.9] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 83.4 [79.1, 86.5] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 90.4 [86.6, 94.2] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 43.4 [40.8, 45.4] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 39.4 [34.9, 44.1] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 76.0 [73.6, 78.0] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 80.4 [76.7, 83.6] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 55.1 [52.7, 57.6] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 0.1 [0.0, 0.3] | 2,301 | 2,301 | yes |
| genimage-sd14-test real | dataset | FPR | 0.1 [0.0, 0.3] | 1,037 | 1,037 | yes |
| openfake-core-v2 real | dataset | FPR | 1.2 [1.2, 1.3] | 11,686 | 11,686 | yes |
| raise-1k real | dataset | FPR | 2.5 [0.0, 5.4] | 120 | 120 |  |
