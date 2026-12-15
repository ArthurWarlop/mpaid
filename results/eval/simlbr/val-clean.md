## simlbr: val, clean track

Benchmark 2.0.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images. Excluded (contamination): genimage-sd14-test.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 58.9 [57.5, 60.2] | 27,923 | 24,341 |
| Macro TPR at 1% FPR, seen families, % | 61.3 [59.3, 63.0] | 19,373 | 17,449 |
| Macro TPR at 1% FPR, unseen families, % | 56.2 [54.8, 57.8] | 21,908 | 20,727 |
| Macro TPR at 0.1% FPR, % | 46.7 [38.6, 52.0] | 27,923 | 24,341 |
| ROC-AUC (main pool) | 0.858 [0.853, 0.863] | 28,064 | 24,388 |
| Balanced accuracy at the threshold | 0.756 [0.750, 0.761] | 28,064 | 24,388 |
| ECE | 0.093 [0.089, 0.098] | 28,064 | 24,388 |
| Brier score | 0.161 [0.157, 0.164] | 28,064 | 24,388 |
| Threshold | 0.921 [0.909, 0.932] | 13,358 | 13,358 |
| ROC-AUC, aigi-26 | 0.887 [0.875, 0.899] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.795 [0.779, 0.811] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.905 [0.893, 0.917] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 74.8 [66.9, 82.0] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 59.4 [56.2, 62.7] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 64.0 [59.4, 68.5] | 467 | 461 |  |
| firefly (seen) | family | TPR | 39.4 [34.2, 44.3] | 383 | 383 |  |
| flux (seen) | family | TPR | 43.3 [40.2, 46.4] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 29.5 [21.4, 36.8] | 132 | 132 |  |
| got (seen) | family | TPR | 81.9 [73.8, 88.8] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 53.0 [50.8, 55.3] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 29.8 [20.4, 38.8] | 94 | 94 |  |
| hidream (seen) | family | TPR | 78.7 [66.0, 89.7] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 82.2 [78.6, 86.1] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 33.1 [29.3, 37.2] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 75.6 [70.5, 81.0] | 250 | 250 |  |
| imagen (seen) | family | TPR | 59.3 [54.0, 64.0] | 388 | 388 |  |
| infinity (seen) | family | TPR | 46.7 [36.5, 56.1] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 39.1 [34.3, 44.3] | 404 | 404 |  |
| lumina (seen) | family | TPR | 70.8 [64.5, 77.3] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 66.6 [63.2, 69.6] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 29.5 [27.4, 31.8] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 79.0 [70.5, 86.3] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 90.5 [84.6, 95.7] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 85.5 [81.8, 89.2] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 40.7 [37.2, 44.3] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 37.3 [33.5, 40.9] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 62.7 [56.8, 68.8] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 81.7 [78.5, 84.7] | 732 | 183 | yes |
| veo (unseen) | family | TPR | 55.6 [51.4, 60.0] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 77.0 [71.9, 82.1] | 261 | 261 |  |
| z-image (seen) | family | TPR | 31.2 [26.8, 36.0] | 413 | 413 |  |
| seen fake | role | TPR | 57.0 [55.3, 58.4] | 6,062 | 4,138 | yes |
| unseen fake | role | TPR | 48.7 [47.6, 50.1] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 0.5 [0.3, 0.6] | 6,968 | 6,968 | yes |
| unseen real | role | FPR | 1.6 [1.4, 1.7] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.6 [1.4, 1.7] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.3 [0.2, 0.5] | 4,752 | 4,752 | yes |
| laion (seen) | source | FPR | 0.8 [0.4, 1.2] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 3.3 [2.1, 5.0] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 1.4 [0.8, 2.0] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 1.1 [0.5, 1.7] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 2.0 [1.0, 3.2] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 1.9 [0.8, 3.2] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 1.1 [0.2, 2.3] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 6.0 [1.8, 10.7] | 100 | 100 |  |
| render | hard-negative | FPR | 0.4 [0.0, 0.9] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.4 [0.0, 0.8] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.2] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.3 [0.0, 0.9] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 59.4 [56.8, 62.2] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 38.6 [35.8, 41.5] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 67.2 [64.2, 69.7] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 1.2 [0.7, 2.0] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 1.5 [0.8, 2.2] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 1.3 [0.7, 1.9] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 49.6 [46.8, 52.2] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 73.0 [68.1, 77.3] | 525 | 105 | yes |
| openfake-core-v2 fake | dataset | TPR | 55.5 [53.9, 57.2] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 51.6 [48.0, 55.4] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 72.7 [70.4, 74.7] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 21.6 [18.4, 24.8] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 46.7 [45.2, 48.5] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 0.8 [0.4, 1.2] | 2,096 | 2,096 | yes |
| openfake-core-v2 real | dataset | FPR | 1.0 [1.0, 1.1] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
