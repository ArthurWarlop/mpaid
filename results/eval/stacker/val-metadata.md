## stacker: val, metadata track

Benchmark 2.0.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 96.8 [96.2, 97.2] | 30,144 | 26,379 |
| Macro TPR at 1% FPR, seen families, % | 97.4 [96.7, 97.9] | 21,592 | 19,485 |
| Macro TPR at 1% FPR, unseen families, % | 96.1 [95.4, 96.7] | 23,696 | 22,515 |
| Macro TPR at 0.1% FPR, % | 88.7 [86.9, 90.4] | 30,144 | 26,379 |
| ROC-AUC (main pool) | 0.997 [0.996, 0.997] | 30,285 | 26,426 |
| Balanced accuracy at the threshold | 0.975 [0.971, 0.977] | 30,285 | 26,426 |
| ECE | 0.034 [0.033, 0.036] | 30,285 | 26,426 |
| Brier score | 0.023 [0.022, 0.024] | 30,285 | 26,426 |
| Threshold | 0.787 [0.756, 0.825] | 15,144 | 15,144 |
| ROC-AUC, aigi-26 | 0.984 [0.980, 0.987] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.940 [0.931, 0.948] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.959 [0.952, 0.965] | 3,000 | 3,000 |

Tri-state verdicts on the main pool, from the fusion's own thresholds:

| Verdict metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| Coverage (not inconclusive), % | 77.6 [77.1, 78.1] | 30,285 | 26,426 |
| Accuracy on decided images, % | 99.7 [99.7, 99.8] | 23,513 | 20,226 |
| Fakes called AI, % | 87.1 [86.5, 87.6] | 15,141 | 11,282 |
| Real images called AI, % | 0.1 [0.0, 0.1] | 15,144 | 15,144 |
| Fakes called real, % | 0.3 [0.2, 0.4] | 15,141 | 11,282 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 99.3 [97.9, 100.0] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 94.4 [92.6, 96.1] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 99.8 [99.3, 100.0] | 467 | 461 |  |
| firefly (seen) | family | TPR | 96.6 [93.5, 98.1] | 383 | 383 |  |
| flux (seen) | family | TPR | 94.1 [92.7, 95.7] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 91.7 [86.7, 96.1] | 132 | 132 |  |
| glide (seen) | family | TPR | 86.3 [79.7, 91.3] | 183 | 183 |  |
| got (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 97.4 [96.7, 98.1] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 91.5 [85.7, 96.8] | 94 | 94 |  |
| hidream (seen) | family | TPR | 100.0 [100.0, 100.0] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 100.0 [100.0, 100.0] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 99.1 [98.2, 99.8] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 100.0 [100.0, 100.0] | 250 | 250 |  |
| imagen (seen) | family | TPR | 99.5 [98.7, 100.0] | 388 | 388 |  |
| infinity (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 98.8 [97.6, 99.8] | 404 | 404 |  |
| lumina (seen) | family | TPR | 100.0 [100.0, 100.0] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 96.9 [95.5, 97.9] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 92.7 [90.8, 94.1] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 100.0 [100.0, 100.0] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 84.4 [80.8, 87.4] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 96.2 [94.6, 97.5] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 93.7 [90.2, 96.3] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 100.0 [100.0, 100.0] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 96.4 [94.7, 97.9] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 98.9 [97.4, 100.0] | 261 | 261 |  |
| z-image (seen) | family | TPR | 93.7 [91.1, 96.5] | 413 | 413 |  |
| seen fake | role | TPR | 96.9 [96.3, 97.5] | 6,495 | 4,388 | yes |
| unseen fake | role | TPR | 95.2 [94.4, 95.8] | 8,646 | 7,371 | yes |
| seen real | role | FPR | 0.5 [0.4, 0.6] | 8,754 | 8,754 | yes |
| unseen real | role | FPR | 1.7 [1.5, 1.9] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.7 [1.5, 1.9] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.3 [0.2, 0.4] | 6,333 | 6,333 | yes |
| laion (seen) | source | FPR | 1.0 [0.7, 1.5] | 2,301 | 2,301 | yes |
| raise (seen) | source | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 0.8 [0.2, 1.7] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 9.7 [8.0, 11.3] | 2,100 | 2,100 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 2.6 [1.7, 3.7] | 1,400 | 1,400 | yes |
| human-art (wikiart) | hard-negative | FPR | 23.9 [19.8, 27.6] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 1.0 [0.3, 2.1] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 0.8 [0.2, 1.9] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 2.0 [0.0, 5.2] | 100 | 100 |  |
| render | hard-negative | FPR | 4.4 [2.7, 6.2] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.3 [0.0, 0.7] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.2 [0.0, 0.6] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 95.2 [93.9, 96.2] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 83.5 [81.0, 85.4] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 79.5 [77.3, 81.8] | 1,500 | 1,500 | yes |
| aigi-26 real | reference | FPR | 10.2 [8.2, 11.9] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 9.1 [7.5, 10.9] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 3.2 [2.1, 4.3] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 98.2 [97.2, 98.8] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 100.0 [100.0, 100.0] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 100.0 [100.0, 100.0] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 94.9 [94.1, 95.6] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 98.7 [97.7, 99.4] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 96.7 [95.7, 97.5] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 94.4 [92.2, 95.8] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 95.2 [94.3, 96.0] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 1.0 [0.7, 1.5] | 2,301 | 2,301 | yes |
| genimage-sd14-test real | dataset | FPR | 0.6 [0.2, 1.1] | 1,037 | 1,037 | yes |
| openfake-core-v2 real | dataset | FPR | 1.0 [0.9, 1.1] | 11,686 | 11,686 | yes |
| raise-1k real | dataset | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
