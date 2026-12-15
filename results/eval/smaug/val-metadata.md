## smaug: val, metadata track

Benchmark 2.0.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 83.1 [82.0, 84.2] | 30,144 | 26,379 |
| Macro TPR at 1% FPR, seen families, % | 82.5 [81.2, 83.8] | 21,592 | 19,485 |
| Macro TPR at 1% FPR, unseen families, % | 83.8 [82.4, 85.3] | 23,696 | 22,515 |
| Macro TPR at 0.1% FPR, % | 63.5 [61.1, 68.2] | 30,144 | 26,379 |
| ROC-AUC (main pool) | 0.978 [0.976, 0.979] | 30,285 | 26,426 |
| Balanced accuracy at the threshold | 0.903 [0.897, 0.910] | 30,285 | 26,426 |
| ECE | 0.075 [0.072, 0.079] | 30,285 | 26,426 |
| Brier score | 0.075 [0.072, 0.079] | 30,285 | 26,426 |
| Threshold | 0.821 [0.717, 0.891] | 15,144 | 15,144 |
| ROC-AUC, aigi-26 | 0.947 [0.939, 0.954] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.913 [0.902, 0.924] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.937 [0.929, 0.945] | 3,000 | 3,000 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 98.0 [95.3, 100.0] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 69.1 [66.4, 72.0] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 92.7 [89.6, 94.9] | 467 | 461 |  |
| firefly (seen) | family | TPR | 35.5 [30.6, 40.6] | 383 | 383 |  |
| flux (seen) | family | TPR | 90.2 [88.4, 92.0] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 51.5 [43.2, 60.7] | 132 | 132 |  |
| glide (seen) | family | TPR | 51.9 [44.3, 60.1] | 183 | 183 |  |
| got (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 89.2 [87.6, 90.6] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 59.6 [49.5, 69.7] | 94 | 94 |  |
| hidream (seen) | family | TPR | 97.9 [93.3, 100.0] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 98.3 [97.1, 99.3] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 70.9 [67.0, 75.0] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 100.0 [100.0, 100.0] | 250 | 250 |  |
| imagen (seen) | family | TPR | 89.4 [86.2, 92.5] | 388 | 388 |  |
| infinity (seen) | family | TPR | 92.4 [86.7, 97.1] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 83.9 [79.3, 87.5] | 404 | 404 |  |
| lumina (seen) | family | TPR | 94.9 [91.7, 97.7] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 79.1 [75.7, 82.4] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 80.5 [77.6, 83.0] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 90.5 [84.5, 95.6] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 99.7 [99.1, 100.0] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 43.5 [39.8, 47.3] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 79.8 [76.3, 83.0] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 87.5 [83.0, 91.5] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 89.3 [86.7, 91.5] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 85.0 [81.5, 88.6] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 99.2 [97.7, 100.0] | 261 | 261 |  |
| z-image (seen) | family | TPR | 84.5 [80.3, 87.8] | 413 | 413 |  |
| seen fake | role | TPR | 80.7 [79.2, 82.1] | 6,495 | 4,388 | yes |
| unseen fake | role | TPR | 82.5 [80.8, 83.9] | 8,646 | 7,371 | yes |
| seen real | role | FPR | 1.4 [1.3, 1.5] | 8,754 | 8,754 | yes |
| unseen real | role | FPR | 0.4 [0.3, 0.6] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 0.4 [0.3, 0.6] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 1.7 [1.5, 1.8] | 6,333 | 6,333 | yes |
| laion (seen) | source | FPR | 0.8 [0.5, 1.2] | 2,301 | 2,301 | yes |
| raise (seen) | source | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 0.2 [0.0, 0.5] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 1.9 [1.3, 2.6] | 2,100 | 2,100 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 0.5 [0.1, 0.9] | 1,400 | 1,400 | yes |
| human-art (wikiart) | hard-negative | FPR | 4.7 [3.1, 6.5] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 0.0 [0.0, 0.3] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 0.0 [0.0, 0.0] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 0.0 [0.0, 1.9] | 100 | 100 |  |
| render | hard-negative | FPR | 0.4 [0.0, 1.0] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.1 [0.0, 0.4] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.6 [0.0, 1.4] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 84.1 [81.8, 86.3] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 72.9 [69.9, 75.6] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 72.7 [70.2, 75.0] | 1,500 | 1,500 | yes |
| aigi-26 real | reference | FPR | 8.6 [6.8, 10.9] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 9.0 [7.3, 10.8] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 2.1 [1.3, 3.0] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 81.7 [79.4, 83.7] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 96.4 [94.6, 97.8] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 96.8 [94.2, 98.8] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 82.4 [80.9, 84.0] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 76.4 [73.2, 79.4] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 67.8 [65.4, 70.2] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 80.0 [76.3, 82.9] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 85.1 [83.3, 86.7] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 0.8 [0.5, 1.2] | 2,301 | 2,301 | yes |
| genimage-sd14-test real | dataset | FPR | 1.6 [0.9, 2.4] | 1,037 | 1,037 | yes |
| openfake-core-v2 real | dataset | FPR | 1.0 [0.9, 1.1] | 11,686 | 11,686 | yes |
| raise-1k real | dataset | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
