## probe_resnet50: val, metadata track

Benchmark 1.3.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images. Excluded (contamination): genimage-sd14-test.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 32.1 [29.9, 34.1] | 21,096 | 18,044 |
| Macro TPR at 1% FPR, seen families, % | 40.4 [37.6, 42.9] | 15,690 | 13,626 |
| Macro TPR at 1% FPR, unseen families, % | 19.6 [17.7, 21.4] | 15,767 | 14,930 |
| Macro TPR at 0.1% FPR, % | 17.3 [13.0, 19.5] | 21,096 | 18,044 |
| ROC-AUC (main pool) | 0.798 [0.792, 0.804] | 21,237 | 18,091 |
| Balanced accuracy at the threshold | 0.647 [0.638, 0.656] | 21,237 | 18,091 |
| ECE | 0.183 [0.179, 0.189] | 21,237 | 18,091 |
| Brier score | 0.234 [0.230, 0.238] | 21,237 | 18,091 |
| Threshold | 0.897 [0.880, 0.914] | 10,361 | 10,361 |
| ROC-AUC, ntire-2026-robust-aigi | 0.716 [0.697, 0.734] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.743 [0.724, 0.762] | 3,000 | 3,000 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 70.1 [62.8, 77.8] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 37.9 [34.4, 42.0] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 37.9 [32.6, 43.0] | 467 | 461 |  |
| firefly (seen) | family | TPR | 5.7 [3.6, 8.7] | 383 | 383 |  |
| flux (seen) | family | TPR | 30.5 [27.2, 33.9] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 6.1 [1.6, 9.9] | 132 | 132 |  |
| glide (seen) | family | TPR | 9.8 [5.8, 14.4] | 183 | 183 |  |
| got (seen) | family | TPR | 67.6 [58.7, 77.5] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 4.7 [3.5, 5.9] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 12.8 [6.2, 19.8] | 94 | 94 |  |
| hidream (seen) | family | TPR | 46.8 [33.3, 63.0] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 73.3 [69.9, 77.3] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 20.0 [13.9, 25.3] | 250 | 250 |  |
| imagen (seen) | family | TPR | 61.3 [52.7, 71.1] | 142 | 142 |  |
| infinity (seen) | family | TPR | 23.8 [14.8, 33.3] | 105 | 105 |  |
| lumina (seen) | family | TPR | 27.7 [21.5, 34.5] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 38.7 [34.5, 42.2] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 27.9 [24.4, 31.5] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 31.4 [21.5, 40.3] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 80.0 [71.1, 88.2] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 16.2 [13.3, 19.3] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 15.6 [11.4, 20.3] | 269 | 269 |  |
| sora (unseen) | family | TPR | 2.4 [0.8, 4.4] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 92.6 [90.9, 94.8] | 732 | 183 | yes |
| veo (unseen) | family | TPR | 6.6 [4.3, 8.6] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 8.8 [5.1, 13.2] | 261 | 261 |  |
| z-image (seen) | family | TPR | 6.0 [3.1, 9.6] | 250 | 250 |  |
| seen fake | role | TPR | 43.9 [41.8, 45.9] | 5,376 | 3,312 | yes |
| unseen fake | role | TPR | 17.4 [15.5, 19.1] | 5,500 | 4,569 | yes |
| seen real | role | FPR | 0.6 [0.4, 0.7] | 5,628 | 5,628 | yes |
| unseen real | role | FPR | 1.5 [1.3, 1.7] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 1.5 [1.3, 1.7] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 0.2 [0.1, 0.3] | 3,923 | 3,923 | yes |
| laion (seen) | source | FPR | 1.5 [1.0, 2.0] | 1,705 | 1,705 | yes |
| computational-photo | hard-negative | FPR | 0.0 [0.0, 0.0] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 0.8 [0.4, 1.6] | 1,272 | 1,272 | yes |
| render | hard-negative | FPR | 3.0 [1.7, 4.4] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.5 [0.1, 1.1] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.0 [0.0, 0.0] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 20.7 [18.2, 24.0] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 24.0 [21.4, 26.6] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 3.0 [2.1, 3.9] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 1.3 [0.8, 2.0] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 49.7 [46.8, 52.3] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 49.0 [43.1, 55.0] | 525 | 105 | yes |
| openfake-core-v2 fake | dataset | TPR | 14.8 [13.2, 16.3] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 28.9 [26.0, 32.9] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 56.7 [55.2, 58.6] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 29.6 [25.7, 33.8] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 1.5 [1.0, 2.0] | 1,705 | 1,705 | yes |
| openfake-core-v2 real | dataset | FPR | 0.9 [0.8, 1.0] | 8,656 | 8,656 | yes |
