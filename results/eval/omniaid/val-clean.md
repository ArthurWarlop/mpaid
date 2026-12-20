## omniaid: val, clean track

Benchmark 2.2.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images. Excluded (contamination): genimage-sd14-test.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 36.5 [34.4, 39.4] | 27,923 | 24,341 |
| Macro TPR at 1% FPR, seen families, % | 35.0 [32.3, 38.3] | 19,373 | 17,449 |
| Macro TPR at 1% FPR, unseen families, % | 38.0 [35.9, 40.8] | 21,908 | 20,727 |
| Macro TPR at 0.1% FPR, % | 12.9 [10.2, 15.1] | 27,923 | 24,341 |
| ROC-AUC (main pool) | 0.851 [0.846, 0.856] | 28,064 | 24,388 |
| Balanced accuracy at the threshold | 0.656 [0.649, 0.668] | 28,064 | 24,388 |
| ECE | 0.202 [0.197, 0.207] | 28,064 | 24,388 |
| Brier score | 0.205 [0.201, 0.208] | 28,064 | 24,388 |
| Threshold | 0.672 [0.645, 0.685] | 13,358 | 13,358 |
| ROC-AUC, aigi-26 | 0.770 [0.753, 0.788] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.669 [0.649, 0.690] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.717 [0.699, 0.738] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 23.8 [16.2, 31.7] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 41.0 [37.3, 45.0] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 59.7 [55.1, 64.3] | 467 | 461 |  |
| firefly (seen) | family | TPR | 30.8 [26.6, 36.6] | 383 | 383 |  |
| flux (seen) | family | TPR | 18.5 [16.1, 21.8] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 18.2 [11.7, 26.4] | 132 | 132 |  |
| got (seen) | family | TPR | 48.6 [39.6, 60.4] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 38.9 [36.4, 42.0] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 24.5 [15.5, 33.0] | 94 | 94 |  |
| hidream (seen) | family | TPR | 53.2 [39.2, 68.0] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 54.1 [49.3, 59.8] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 17.2 [14.0, 20.7] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 78.0 [72.7, 83.1] | 250 | 250 |  |
| imagen (seen) | family | TPR | 27.3 [22.7, 31.9] | 388 | 388 |  |
| infinity (seen) | family | TPR | 29.5 [20.7, 38.5] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 28.2 [24.1, 32.6] | 404 | 404 |  |
| lumina (seen) | family | TPR | 41.5 [34.1, 50.0] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 24.0 [21.0, 27.2] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 20.2 [18.2, 22.7] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 52.4 [41.4, 62.6] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 28.6 [21.5, 38.2] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 47.2 [41.0, 52.9] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 16.4 [13.5, 19.7] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 29.9 [26.2, 33.8] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 41.2 [34.0, 47.6] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 24.5 [20.8, 29.0] | 732 | 183 | yes |
| veo (unseen) | family | TPR | 44.4 [40.2, 49.8] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 71.6 [66.3, 77.9] | 261 | 261 |  |
| z-image (seen) | family | TPR | 28.3 [23.4, 33.0] | 413 | 413 |  |
| seen fake | role | TPR | 29.6 [27.7, 32.0] | 6,062 | 4,138 | yes |
| unseen fake | role | TPR | 34.1 [32.5, 36.4] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 1.4 [1.2, 1.5] | 6,968 | 6,968 | yes |
| unseen real | role | FPR | 0.6 [0.4, 0.8] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 0.6 [0.4, 0.8] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.6 [0.4, 0.8] | 4,752 | 4,752 | yes |
| laion (seen) | source | FPR | 3.2 [2.6, 3.7] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 0.7 [0.1, 1.4] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 10.4 [8.7, 12.9] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 7.8 [6.1, 9.9] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 14.6 [11.6, 18.5] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 0.3 [0.0, 0.9] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 0.0 [0.0, 0.0] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 2.0 [0.0, 5.2] | 100 | 100 |  |
| render | hard-negative | FPR | 1.5 [0.7, 2.3] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.4 [0.0, 0.8] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.9 [0.4, 1.9] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 5.2 [3.4, 7.3] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 42.2 [39.0, 45.4] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 15.1 [12.9, 17.6] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 21.6 [18.6, 25.0] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 6.0 [4.7, 7.6] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 3.5 [2.5, 4.5] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 3.2 [2.3, 4.1] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 28.7 [26.3, 32.0] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 37.0 [31.4, 43.8] | 525 | 105 | yes |
| openfake-core-v2 fake | dataset | TPR | 41.9 [39.8, 44.6] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 15.5 [12.8, 18.3] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 26.2 [23.7, 29.3] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 15.5 [12.7, 18.6] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 30.3 [28.4, 32.6] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 3.2 [2.6, 3.7] | 2,096 | 2,096 | yes |
| openfake-core-v2 real | dataset | FPR | 0.6 [0.5, 0.7] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
