## simlbr: val, metadata track

Benchmark 2.2.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images. Excluded (contamination): genimage-sd14-test.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 69.8 [68.6, 71.1] | 28,857 | 25,092 |
| Macro TPR at 1% FPR, seen families, % | 74.3 [72.8, 75.8] | 20,305 | 18,198 |
| Macro TPR at 1% FPR, unseen families, % | 64.5 [63.0, 66.2] | 22,659 | 21,478 |
| Macro TPR at 0.1% FPR, % | 62.0 [60.1, 63.7] | 28,857 | 25,092 |
| ROC-AUC (main pool) | 0.909 [0.905, 0.913] | 28,998 | 25,139 |
| Balanced accuracy at the threshold | 0.806 [0.801, 0.813] | 28,998 | 25,139 |
| ECE | 0.061 [0.057, 0.065] | 28,998 | 25,139 |
| Brier score | 0.125 [0.123, 0.128] | 28,998 | 25,139 |
| Threshold | 0.928 [0.920, 0.935] | 14,107 | 14,107 |
| ROC-AUC, aigi-26 | 0.904 [0.894, 0.915] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.806 [0.790, 0.821] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.859 [0.845, 0.873] | 3,000 | 3,000 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 83.7 [77.5, 89.4] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 78.1 [75.1, 81.3] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 69.2 [64.7, 73.5] | 467 | 461 |  |
| firefly (seen) | family | TPR | 60.1 [54.4, 64.9] | 383 | 383 |  |
| flux (seen) | family | TPR | 56.5 [53.2, 59.7] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 41.7 [33.1, 50.8] | 132 | 132 |  |
| glide (seen) | family | TPR | 80.3 [74.7, 86.0] | 183 | 183 |  |
| got (seen) | family | TPR | 92.4 [87.0, 97.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 60.9 [58.8, 63.2] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 48.9 [37.7, 58.6] | 94 | 94 |  |
| hidream (seen) | family | TPR | 83.0 [71.7, 93.2] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 90.7 [87.8, 93.5] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 47.9 [43.8, 52.4] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 82.8 [77.7, 87.1] | 250 | 250 |  |
| imagen (seen) | family | TPR | 68.8 [64.4, 74.3] | 388 | 388 |  |
| infinity (seen) | family | TPR | 61.0 [51.8, 69.7] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 60.4 [56.0, 65.6] | 404 | 404 |  |
| lumina (seen) | family | TPR | 83.1 [77.3, 88.2] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 73.8 [70.6, 76.8] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 35.8 [33.6, 38.2] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 95.2 [90.4, 99.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 99.0 [96.8, 100.0] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 91.2 [88.5, 94.1] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 46.4 [42.8, 50.4] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 50.0 [46.1, 54.0] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 65.5 [60.0, 71.8] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 93.7 [91.7, 95.6] | 732 | 183 | yes |
| veo (unseen) | family | TPR | 62.7 [58.6, 66.4] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 80.8 [76.0, 85.5] | 261 | 261 |  |
| z-image (seen) | family | TPR | 41.9 [37.2, 46.7] | 413 | 413 |  |
| seen fake | role | TPR | 69.9 [68.4, 71.4] | 6,245 | 4,138 | yes |
| unseen fake | role | TPR | 56.7 [55.5, 58.2] | 8,646 | 7,371 | yes |
| seen real | role | FPR | 0.4 [0.2, 0.5] | 7,717 | 7,717 | yes |
| unseen real | role | FPR | 1.8 [1.6, 1.9] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.8 [1.6, 1.9] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.1 [0.0, 0.2] | 5,296 | 5,296 | yes |
| laion (seen) | source | FPR | 1.0 [0.6, 1.4] | 2,301 | 2,301 | yes |
| raise (seen) | source | FPR | 1.7 [0.0, 4.3] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 5.6 [3.6, 7.5] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 1.8 [1.3, 2.5] | 2,100 | 2,100 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 1.0 [0.5, 1.8] | 1,400 | 1,400 | yes |
| human-art (wikiart) | hard-negative | FPR | 3.4 [2.0, 4.7] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 3.3 [2.0, 5.3] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 2.5 [1.2, 4.3] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 7.0 [2.6, 13.5] | 100 | 100 |  |
| render | hard-negative | FPR | 1.7 [0.9, 2.8] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 1.5 [0.7, 2.5] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 1.0 [0.3, 2.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 2.9 [1.5, 4.4] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 64.2 [61.6, 66.9] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 46.7 [43.8, 49.3] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 61.5 [58.9, 64.1] | 1,500 | 1,500 | yes |
| aigi-26 real | reference | FPR | 1.8 [1.2, 2.6] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 2.9 [2.1, 4.0] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 2.1 [1.3, 2.8] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 65.6 [63.2, 68.3] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 86.9 [83.4, 89.8] | 525 | 105 | yes |
| openfake-core-v2 fake | dataset | TPR | 62.5 [61.0, 64.2] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 58.9 [55.5, 62.7] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 86.5 [84.8, 87.9] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 26.8 [23.4, 30.3] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 57.4 [55.7, 59.3] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 1.0 [0.6, 1.4] | 2,301 | 2,301 | yes |
| openfake-core-v2 real | dataset | FPR | 1.0 [0.9, 1.1] | 11,686 | 11,686 | yes |
| raise-1k real | dataset | FPR | 1.7 [0.0, 4.3] | 120 | 120 |  |
