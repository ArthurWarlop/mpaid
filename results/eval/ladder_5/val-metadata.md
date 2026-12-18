## ladder_5: val, metadata track

Benchmark 2.0.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images. Excluded (contamination): genimage-sd14-test.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 94.1 [93.5, 94.7] | 28,857 | 25,092 |
| Macro TPR at 1% FPR, seen families, % | 95.8 [95.1, 96.4] | 20,305 | 18,198 |
| Macro TPR at 1% FPR, unseen families, % | 92.1 [91.2, 92.9] | 22,659 | 21,478 |
| Macro TPR at 0.1% FPR, % | 84.1 [82.9, 85.9] | 28,857 | 25,092 |
| ROC-AUC (main pool) | 0.993 [0.993, 0.994] | 28,998 | 25,139 |
| Balanced accuracy at the threshold | 0.950 [0.946, 0.954] | 28,998 | 25,139 |
| ECE | 0.040 [0.038, 0.042] | 28,998 | 25,139 |
| Brier score | 0.035 [0.033, 0.036] | 28,998 | 25,139 |
| Threshold | 0.929 [0.915, 0.940] | 14,107 | 14,107 |
| ROC-AUC, aigi-26 | 0.973 [0.967, 0.978] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.936 [0.927, 0.944] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.936 [0.928, 0.945] | 3,000 | 3,000 |

Tri-state verdicts on the main pool, from the fusion's own thresholds:

| Verdict metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| Coverage (not inconclusive), % | 70.5 [69.9, 71.0] | 28,998 | 25,139 |
| Accuracy on decided images, % | 99.9 [99.8, 99.9] | 20,430 | 17,561 |
| Fakes called AI, % | 79.0 [78.3, 79.7] | 14,891 | 11,032 |
| Real images called AI, % | 0.0 [0.0, 0.1] | 14,107 | 14,107 |
| Fakes called real, % | 0.1 [0.1, 0.2] | 14,891 | 11,032 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 98.6 [96.4, 100.0] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 91.6 [89.4, 93.5] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 98.5 [97.3, 99.5] | 467 | 461 |  |
| firefly (seen) | family | TPR | 95.0 [92.8, 97.3] | 383 | 383 |  |
| flux (seen) | family | TPR | 89.8 [87.9, 91.7] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 90.9 [85.9, 95.6] | 132 | 132 |  |
| glide (seen) | family | TPR | 85.2 [80.0, 90.2] | 183 | 183 |  |
| got (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 95.3 [94.4, 96.3] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 83.0 [75.0, 89.9] | 94 | 94 |  |
| hidream (seen) | family | TPR | 93.6 [85.4, 100.0] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 100.0 [100.0, 100.0] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 96.7 [94.9, 98.0] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 100.0 [100.0, 100.0] | 250 | 250 |  |
| imagen (seen) | family | TPR | 96.6 [94.5, 98.4] | 388 | 388 |  |
| infinity (seen) | family | TPR | 100.0 [97.1, 100.0] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 97.0 [94.6, 98.5] | 404 | 404 |  |
| lumina (seen) | family | TPR | 99.5 [98.4, 100.0] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 97.0 [95.8, 98.1] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 74.7 [72.2, 77.0] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 100.0 [98.0, 100.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 99.5 [98.6, 100.0] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 75.8 [72.4, 79.0] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 88.9 [86.4, 91.5] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 88.6 [84.2, 92.3] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 100.0 [100.0, 100.0] | 732 | 183 | yes |
| veo (unseen) | family | TPR | 92.3 [89.9, 94.5] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 97.3 [95.0, 99.2] | 261 | 261 |  |
| z-image (seen) | family | TPR | 86.2 [82.7, 89.5] | 413 | 413 |  |
| seen fake | role | TPR | 94.7 [94.0, 95.3] | 6,245 | 4,138 | yes |
| unseen fake | role | TPR | 88.4 [87.3, 89.2] | 8,646 | 7,371 | yes |
| seen real | role | FPR | 0.3 [0.2, 0.4] | 7,717 | 7,717 | yes |
| unseen real | role | FPR | 1.8 [1.7, 1.9] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.8 [1.7, 1.9] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.1 [0.0, 0.1] | 5,296 | 5,296 | yes |
| laion (seen) | source | FPR | 0.7 [0.4, 1.0] | 2,301 | 2,301 | yes |
| raise (seen) | source | FPR | 5.0 [1.6, 9.3] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 3.6 [2.3, 5.7] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 4.8 [3.8, 6.0] | 2,100 | 2,100 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 2.8 [1.9, 3.8] | 1,400 | 1,400 | yes |
| human-art (wikiart) | hard-negative | FPR | 8.9 [6.8, 11.3] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 0.9 [0.2, 1.8] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 0.8 [0.2, 2.0] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 1.0 [0.0, 3.4] | 100 | 100 |  |
| render | hard-negative | FPR | 6.5 [4.2, 8.6] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 1.3 [0.5, 2.6] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.0 [0.0, 0.0] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 88.9 [87.2, 90.6] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 81.8 [79.5, 83.8] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 80.3 [78.0, 82.5] | 1,500 | 1,500 | yes |
| aigi-26 real | reference | FPR | 5.3 [4.3, 6.7] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 6.9 [5.8, 8.5] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 5.0 [3.8, 6.4] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 96.0 [94.9, 97.1] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 100.0 [99.3, 100.0] | 525 | 105 | yes |
| openfake-core-v2 fake | dataset | TPR | 91.5 [90.6, 92.4] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 95.7 [94.1, 97.2] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 95.9 [94.8, 96.8] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 72.0 [68.6, 75.5] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 89.2 [88.0, 90.2] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 0.7 [0.4, 1.0] | 2,301 | 2,301 | yes |
| openfake-core-v2 real | dataset | FPR | 1.0 [0.9, 1.1] | 11,686 | 11,686 | yes |
| raise-1k real | dataset | FPR | 5.0 [1.6, 9.3] | 120 | 120 |  |
