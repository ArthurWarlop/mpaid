## stacker: val, metadata track

Benchmark 2.1.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images. Excluded (contamination): genimage-sd14-test.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 87.1 [85.8, 89.4] | 28,857 | 25,092 |
| Macro TPR at 1% FPR, seen families, % | 90.0 [88.9, 91.6] | 20,305 | 18,198 |
| Macro TPR at 1% FPR, unseen families, % | 83.9 [81.8, 86.8] | 22,659 | 21,478 |
| Macro TPR at 0.1% FPR, % | 70.0 [68.1, 73.4] | 28,857 | 25,092 |
| ROC-AUC (main pool) | 0.981 [0.980, 0.983] | 28,998 | 25,139 |
| Balanced accuracy at the threshold | 0.902 [0.893, 0.920] | 28,998 | 25,139 |
| ECE | 0.063 [0.061, 0.065] | 28,998 | 25,139 |
| Brier score | 0.056 [0.054, 0.058] | 28,998 | 25,139 |
| Threshold | 0.956 [0.948, 0.964] | 14,107 | 14,107 |
| ROC-AUC, aigi-26 | 0.957 [0.949, 0.964] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.901 [0.889, 0.913] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.896 [0.884, 0.907] | 3,000 | 3,000 |

Tri-state verdicts on the main pool, from the fusion's own thresholds:

| Verdict metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| Coverage (not inconclusive), % | 62.7 [62.1, 63.3] | 28,998 | 25,139 |
| Accuracy on decided images, % | 97.0 [96.8, 97.3] | 18,179 | 14,669 |
| Fakes called AI, % | 90.2 [89.7, 90.7] | 14,891 | 11,032 |
| Real images called AI, % | 3.4 [3.2, 3.8] | 14,107 | 14,107 |
| Fakes called real, % | 0.3 [0.3, 0.4] | 14,891 | 11,032 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 98.6 [96.4, 100.0] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 96.8 [95.4, 98.2] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 82.2 [78.3, 95.4] | 467 | 461 |  |
| firefly (seen) | family | TPR | 91.4 [88.3, 94.1] | 383 | 383 |  |
| flux (seen) | family | TPR | 70.2 [67.2, 73.4] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 85.6 [77.8, 91.5] | 132 | 132 |  |
| glide (seen) | family | TPR | 71.0 [63.6, 78.3] | 183 | 183 |  |
| got (seen) | family | TPR | 99.0 [96.8, 100.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 71.7 [68.2, 82.9] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 83.0 [75.3, 90.5] | 94 | 94 |  |
| hidream (seen) | family | TPR | 80.9 [68.3, 91.7] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 99.8 [99.2, 100.0] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 93.7 [91.4, 96.0] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 97.2 [95.1, 99.6] | 250 | 250 |  |
| imagen (seen) | family | TPR | 83.8 [79.5, 87.2] | 388 | 388 |  |
| infinity (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 98.0 [96.2, 99.5] | 404 | 404 |  |
| lumina (seen) | family | TPR | 99.0 [97.3, 100.0] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 82.1 [78.7, 87.4] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 68.4 [64.0, 71.2] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 98.9 [97.6, 99.7] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 71.9 [68.1, 75.6] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 81.4 [77.5, 84.6] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 57.3 [49.8, 63.6] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 99.9 [99.5, 100.0] | 732 | 183 | yes |
| veo (unseen) | family | TPR | 81.6 [77.5, 84.9] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 94.6 [91.5, 97.1] | 261 | 261 |  |
| z-image (seen) | family | TPR | 65.9 [60.4, 72.1] | 413 | 413 |  |
| seen fake | role | TPR | 86.6 [85.3, 88.7] | 6,245 | 4,138 | yes |
| unseen fake | role | TPR | 77.7 [75.2, 82.3] | 8,646 | 7,371 | yes |
| seen real | role | FPR | 0.2 [0.1, 0.3] | 7,717 | 7,717 | yes |
| unseen real | role | FPR | 2.0 [1.9, 2.1] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 2.0 [1.9, 2.1] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.1 [0.0, 0.2] | 5,296 | 5,296 | yes |
| laion (seen) | source | FPR | 0.4 [0.2, 0.7] | 2,301 | 2,301 | yes |
| raise (seen) | source | FPR | 0.0 [0.0, 0.7] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 0.8 [0.2, 1.7] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 11.2 [9.4, 12.8] | 2,100 | 2,100 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 2.8 [1.8, 3.7] | 1,400 | 1,400 | yes |
| human-art (wikiart) | hard-negative | FPR | 28.0 [23.8, 32.1] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 2.8 [1.4, 4.4] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 2.8 [1.3, 4.5] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 3.0 [0.0, 6.6] | 100 | 100 |  |
| render | hard-negative | FPR | 2.3 [1.2, 4.1] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 1.2 [0.4, 2.2] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.0 [0.0, 0.0] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 85.3 [82.9, 87.0] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 66.1 [62.8, 69.2] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 58.7 [55.2, 61.3] | 1,500 | 1,500 | yes |
| aigi-26 real | reference | FPR | 3.7 [2.6, 4.8] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 5.5 [4.2, 6.7] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 0.8 [0.3, 1.4] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 94.9 [93.6, 95.9] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 99.2 [98.3, 100.0] | 525 | 105 | yes |
| openfake-core-v2 fake | dataset | TPR | 75.2 [72.7, 82.6] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 83.0 [79.7, 88.7] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 95.4 [94.3, 96.5] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 75.0 [70.0, 78.5] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 77.5 [75.0, 79.2] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 0.4 [0.2, 0.7] | 2,301 | 2,301 | yes |
| openfake-core-v2 real | dataset | FPR | 1.1 [1.1, 1.2] | 11,686 | 11,686 | yes |
| raise-1k real | dataset | FPR | 0.0 [0.0, 0.7] | 120 | 120 |  |
