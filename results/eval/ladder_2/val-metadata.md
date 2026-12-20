## ladder_2: val, metadata track

Benchmark 2.1.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 84.3 [83.1, 85.4] | 30,144 | 26,379 |
| Macro TPR at 1% FPR, seen families, % | 90.4 [89.4, 91.2] | 21,592 | 19,485 |
| Macro TPR at 1% FPR, unseen families, % | 77.3 [75.6, 79.0] | 23,696 | 22,515 |
| Macro TPR at 0.1% FPR, % | 70.1 [68.2, 72.7] | 30,144 | 26,379 |
| ROC-AUC (main pool) | 0.976 [0.974, 0.977] | 30,285 | 26,426 |
| Balanced accuracy at the threshold | 0.886 [0.878, 0.893] | 30,285 | 26,426 |
| ECE | 0.126 [0.123, 0.129] | 30,285 | 26,426 |
| Brier score | 0.082 [0.081, 0.084] | 30,285 | 26,426 |
| Threshold | 0.802 [0.790, 0.814] | 15,144 | 15,144 |
| ROC-AUC, aigi-26 | 0.861 [0.848, 0.874] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.822 [0.806, 0.836] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.831 [0.817, 0.846] | 3,000 | 3,000 |

Tri-state verdicts on the main pool, from the fusion's own thresholds:

| Verdict metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| Coverage (not inconclusive), % | 28.7 [28.1, 29.3] | 30,285 | 26,426 |
| Accuracy on decided images, % | 100.0 [99.9, 100.0] | 8,694 | 6,984 |
| Fakes called AI, % | 50.1 [49.2, 50.9] | 15,141 | 11,282 |
| Real images called AI, % | 0.0 [0.0, 0.0] | 15,144 | 15,144 |
| Fakes called real, % | 0.0 [0.0, 0.0] | 15,141 | 11,282 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 87.1 [81.2, 92.6] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 92.4 [90.1, 94.4] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 86.3 [82.9, 89.4] | 467 | 461 |  |
| firefly (seen) | family | TPR | 88.5 [85.4, 91.8] | 383 | 383 |  |
| flux (seen) | family | TPR | 71.2 [68.3, 73.9] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 84.8 [78.0, 90.5] | 132 | 132 |  |
| glide (seen) | family | TPR | 98.4 [96.2, 100.0] | 183 | 183 |  |
| got (seen) | family | TPR | 100.0 [98.0, 100.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 80.4 [78.2, 82.5] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 75.5 [66.7, 84.6] | 94 | 94 |  |
| hidream (seen) | family | TPR | 72.3 [59.6, 84.3] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 98.5 [96.8, 99.5] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 94.6 [92.1, 96.3] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 99.2 [98.1, 100.0] | 250 | 250 |  |
| imagen (seen) | family | TPR | 72.9 [67.8, 77.5] | 388 | 388 |  |
| infinity (seen) | family | TPR | 98.1 [94.9, 100.0] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 88.9 [85.6, 91.9] | 404 | 404 |  |
| lumina (seen) | family | TPR | 97.4 [93.9, 99.1] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 78.5 [75.9, 81.6] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 53.1 [49.6, 56.2] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 95.7 [93.4, 97.6] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 59.0 [54.5, 63.4] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 78.0 [74.4, 81.4] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 54.1 [48.1, 61.0] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 99.3 [98.7, 99.8] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 61.3 [56.4, 66.4] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 77.8 [72.5, 82.9] | 261 | 261 |  |
| z-image (seen) | family | TPR | 66.1 [61.6, 71.0] | 413 | 413 |  |
| seen fake | role | TPR | 86.2 [84.9, 87.3] | 6,495 | 4,388 | yes |
| unseen fake | role | TPR | 72.1 [70.1, 73.9] | 8,646 | 7,371 | yes |
| seen real | role | FPR | 0.9 [0.7, 1.0] | 8,754 | 8,754 | yes |
| unseen real | role | FPR | 1.2 [1.0, 1.3] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.2 [1.0, 1.3] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.2 [0.1, 0.4] | 6,333 | 6,333 | yes |
| laion (seen) | source | FPR | 2.0 [1.5, 2.5] | 2,301 | 2,301 | yes |
| raise (seen) | source | FPR | 13.3 [8.5, 20.0] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 6.1 [4.0, 8.5] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 7.2 [5.9, 8.5] | 2,100 | 2,100 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 2.9 [1.9, 3.9] | 1,400 | 1,400 | yes |
| human-art (wikiart) | hard-negative | FPR | 15.9 [12.8, 18.8] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 3.5 [2.1, 5.2] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 3.2 [1.7, 4.9] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 5.0 [1.0, 9.6] | 100 | 100 |  |
| render | hard-negative | FPR | 4.3 [2.7, 6.1] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 11.7 [9.3, 14.9] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.0 [0.0, 0.3] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 75.3 [72.6, 78.0] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 57.0 [53.9, 60.0] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 55.9 [53.3, 58.6] | 1,500 | 1,500 | yes |
| aigi-26 real | reference | FPR | 18.8 [16.3, 21.9] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 8.1 [6.5, 9.8] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 2.9 [2.0, 4.1] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 91.6 [89.7, 92.9] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 97.3 [95.9, 98.6] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 100.0 [100.0, 100.0] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 73.9 [72.2, 75.7] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 84.5 [81.4, 86.8] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 97.0 [95.9, 97.8] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 52.6 [47.2, 57.4] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 72.0 [70.1, 74.0] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 2.0 [1.5, 2.5] | 2,301 | 2,301 | yes |
| genimage-sd14-test real | dataset | FPR | 0.4 [0.1, 0.8] | 1,037 | 1,037 | yes |
| openfake-core-v2 real | dataset | FPR | 0.7 [0.6, 0.8] | 11,686 | 11,686 | yes |
| raise-1k real | dataset | FPR | 13.3 [8.5, 20.0] | 120 | 120 |  |
