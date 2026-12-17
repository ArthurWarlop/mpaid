## fiser: val, clean track

Benchmark 2.0.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 82.9 [81.4, 84.1] | 29,175 | 25,593 |
| Macro TPR at 1% FPR, seen families, % | 85.7 [84.3, 87.0] | 20,625 | 18,701 |
| Macro TPR at 1% FPR, unseen families, % | 79.8 [77.9, 81.3] | 22,910 | 21,729 |
| Macro TPR at 0.1% FPR, % | 50.6 [47.0, 59.4] | 29,175 | 25,593 |
| ROC-AUC (main pool) | 0.976 [0.975, 0.978] | 29,316 | 25,640 |
| Balanced accuracy at the threshold | 0.882 [0.874, 0.889] | 29,316 | 25,640 |
| ECE | 0.222 [0.220, 0.225] | 29,316 | 25,640 |
| Brier score | 0.112 [0.111, 0.113] | 29,316 | 25,640 |
| Threshold | 0.679 [0.673, 0.686] | 14,360 | 14,360 |
| ROC-AUC, aigi-26 | 0.946 [0.938, 0.954] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.912 [0.901, 0.922] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.934 [0.924, 0.944] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 85.7 [79.2, 91.6] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 70.7 [67.2, 73.9] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 88.7 [85.3, 91.7] | 467 | 461 |  |
| firefly (seen) | family | TPR | 77.3 [72.2, 81.5] | 383 | 383 |  |
| flux (seen) | family | TPR | 77.6 [74.9, 80.2] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 69.7 [61.5, 77.4] | 132 | 132 |  |
| got (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 81.8 [79.4, 83.7] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 57.4 [47.6, 68.3] | 94 | 94 |  |
| hidream (seen) | family | TPR | 83.0 [71.4, 93.2] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 97.8 [96.3, 99.1] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 67.6 [63.3, 71.8] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 99.2 [98.0, 100.0] | 250 | 250 |  |
| imagen (seen) | family | TPR | 84.0 [79.9, 87.7] | 388 | 388 |  |
| infinity (seen) | family | TPR | 85.7 [78.6, 92.7] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 81.4 [76.9, 85.7] | 404 | 404 |  |
| lumina (seen) | family | TPR | 94.4 [90.6, 97.4] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 83.2 [80.0, 85.4] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 53.4 [49.8, 56.4] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 92.4 [87.2, 97.1] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 96.2 [94.1, 98.0] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 66.0 [62.0, 69.6] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 76.4 [72.4, 79.7] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 78.8 [72.8, 83.7] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 97.1 [95.7, 98.2] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 71.1 [66.2, 75.7] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 90.4 [86.6, 93.8] | 261 | 261 |  |
| z-image (seen) | family | TPR | 70.7 [66.0, 75.2] | 413 | 413 |  |
| seen fake | role | TPR | 82.2 [80.5, 83.5] | 6,312 | 4,388 | yes |
| unseen fake | role | TPR | 74.0 [71.9, 75.7] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 0.2 [0.1, 0.3] | 7,970 | 7,970 | yes |
| unseen real | role | FPR | 2.0 [1.9, 2.1] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 2.0 [1.9, 2.1] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.1 [0.0, 0.1] | 5,754 | 5,754 | yes |
| laion (seen) | source | FPR | 0.7 [0.3, 1.0] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 4.5 [2.6, 6.5] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 3.1 [2.1, 4.0] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 2.3 [1.4, 3.4] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 4.3 [2.5, 5.8] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 2.4 [1.1, 3.7] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 2.5 [1.1, 4.0] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 2.0 [0.0, 5.2] | 100 | 100 |  |
| render | hard-negative | FPR | 1.9 [1.0, 3.0] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 2.2 [1.2, 3.3] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.6 [0.1, 1.3] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 52.4 [48.9, 55.4] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 63.1 [59.7, 65.6] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 76.8 [73.9, 79.5] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 2.1 [1.3, 3.0] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 2.7 [1.9, 3.8] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 3.7 [2.7, 4.8] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 76.7 [73.9, 78.9] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 95.4 [93.7, 97.1] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 99.6 [98.3, 100.0] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 79.8 [77.7, 81.4] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 75.4 [71.2, 78.5] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 86.8 [84.6, 88.6] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 47.0 [41.8, 50.9] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 76.0 [74.3, 77.7] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 0.7 [0.3, 1.0] | 2,096 | 2,096 | yes |
| genimage-sd14-test real | dataset | FPR | 0.1 [0.0, 0.4] | 1,002 | 1,002 | yes |
| openfake-core-v2 real | dataset | FPR | 1.1 [1.1, 1.2] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
