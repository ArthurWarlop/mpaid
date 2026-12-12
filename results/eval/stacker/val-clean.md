## stacker: val, clean track

Benchmark 1.2.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images. Excluded (contamination): genimage-sd14-test.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 60.6 [58.3, 62.3] | 20,365 | 17,496 |
| Macro TPR at 1% FPR, seen families, % | 68.6 [66.4, 70.2] | 14,961 | 13,080 |
| Macro TPR at 1% FPR, unseen families, % | 49.5 [46.4, 52.2] | 15,219 | 14,382 |
| Macro TPR at 0.1% FPR, % | 35.0 [21.6, 40.7] | 20,365 | 17,496 |
| ROC-AUC (main pool) | 0.862 [0.857, 0.868] | 20,506 | 17,543 |
| Balanced accuracy at the threshold | 0.761 [0.748, 0.770] | 20,506 | 17,543 |
| ECE | 0.050 [0.045, 0.054] | 20,506 | 17,543 |
| Brier score | 0.139 [0.136, 0.143] | 20,506 | 17,543 |
| Threshold | 0.874 [0.844, 0.909] | 9,815 | 9,815 |
| ROC-AUC, ntire-2026-robust-aigi | 0.829 [0.814, 0.845] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.872 [0.857, 0.888] | 2,740 | 2,740 |

Tri-state verdicts on the main pool, from the fusion's own thresholds:

| Verdict metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| Coverage (not inconclusive), % | 16.7 [16.0, 17.4] | 20,506 | 17,543 |
| Accuracy on decided images, % | 98.8 [98.5, 99.2] | 3,429 | 2,168 |
| Fakes called AI, % | 31.7 [30.5, 32.8] | 10,691 | 7,728 |
| Real images called AI, % | 0.4 [0.3, 0.5] | 9,815 | 9,815 |
| Fakes called real, % | 0.0 [0.0, 0.0] | 10,691 | 7,728 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 62.6 [53.7, 70.2] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 67.2 [64.0, 70.4] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 66.2 [61.3, 70.6] | 467 | 461 |  |
| firefly (seen) | family | TPR | 46.5 [41.1, 51.5] | 383 | 383 |  |
| flux (seen) | family | TPR | 41.4 [37.9, 44.9] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 27.3 [18.7, 35.0] | 132 | 132 |  |
| got (seen) | family | TPR | 97.1 [92.2, 100.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 55.3 [49.4, 59.4] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 35.1 [24.6, 44.4] | 94 | 94 |  |
| hidream (seen) | family | TPR | 80.9 [69.2, 92.3] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 31.9 [26.7, 35.6] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 76.4 [70.2, 81.7] | 250 | 250 |  |
| imagen (seen) | family | TPR | 45.1 [36.0, 53.8] | 142 | 142 |  |
| infinity (seen) | family | TPR | 73.3 [65.1, 82.2] | 105 | 105 |  |
| lumina (seen) | family | TPR | 89.2 [84.5, 93.4] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 61.0 [56.1, 65.1] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 23.1 [19.9, 25.8] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 97.1 [93.6, 100.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 99.0 [96.9, 100.0] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 32.7 [28.6, 37.1] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 45.4 [39.2, 51.4] | 269 | 269 |  |
| sora (unseen) | family | TPR | 52.5 [45.2, 59.0] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 95.2 [93.4, 96.8] | 732 | 183 | yes |
| veo (unseen) | family | TPR | 50.9 [45.7, 55.3] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 79.3 [73.9, 84.0] | 261 | 261 |  |
| z-image (seen) | family | TPR | 39.2 [32.5, 45.4] | 250 | 250 |  |
| seen fake | role | TPR | 62.3 [60.1, 64.1] | 5,193 | 3,312 | yes |
| unseen fake | role | TPR | 44.7 [41.5, 47.1] | 5,498 | 4,567 | yes |
| seen real | role | FPR | 0.3 [0.1, 0.4] | 5,082 | 5,082 | yes |
| unseen real | role | FPR | 1.8 [1.6, 1.9] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 1.8 [1.6, 1.9] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 0.2 [0.1, 0.4] | 3,533 | 3,533 | yes |
| laion (seen) | source | FPR | 0.3 [0.1, 0.7] | 1,549 | 1,549 | yes |
| computational-photo | hard-negative | FPR | 1.8 [0.7, 2.9] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 1.9 [1.0, 3.1] | 1,006 | 1,006 | yes |
| render | hard-negative | FPR | 0.3 [0.0, 0.8] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 1.0 [0.4, 1.8] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.2 [0.0, 0.5] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 58.2 [54.8, 61.2] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 58.8 [54.9, 61.9] | 1,244 | 1,244 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 3.7 [2.6, 4.9] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 1.7 [0.8, 2.5] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 55.7 [52.7, 58.4] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 86.7 [83.3, 89.5] | 525 | 105 | yes |
| openfake-core-v2 fake | dataset | TPR | 51.1 [47.7, 53.7] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 43.6 [39.2, 47.2] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 76.2 [74.2, 78.1] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 19.1 [15.8, 21.9] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 0.3 [0.1, 0.7] | 1,549 | 1,549 | yes |
| openfake-core-v2 real | dataset | FPR | 1.1 [1.1, 1.2] | 8,266 | 8,266 | yes |
