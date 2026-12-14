## probe_resnet50: val, clean track

Benchmark 1.3.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images. Excluded (contamination): genimage-sd14-test.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 7.7 [6.6, 9.2] | 20,365 | 17,496 |
| Macro TPR at 1% FPR, seen families, % | 10.3 [8.9, 12.3] | 14,961 | 13,080 |
| Macro TPR at 1% FPR, unseen families, % | 4.0 [3.0, 5.1] | 15,219 | 14,382 |
| Macro TPR at 0.1% FPR, % | 2.3 [1.3, 2.9] | 20,365 | 17,496 |
| ROC-AUC (main pool) | 0.677 [0.669, 0.685] | 20,506 | 17,543 |
| Balanced accuracy at the threshold | 0.523 [0.519, 0.528] | 20,506 | 17,543 |
| ECE | 0.308 [0.303, 0.315] | 20,506 | 17,543 |
| Brier score | 0.338 [0.333, 0.343] | 20,506 | 17,543 |
| Threshold | 0.985 [0.978, 0.989] | 9,815 | 9,815 |
| ROC-AUC, ntire-2026-robust-aigi | 0.638 [0.616, 0.658] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.724 [0.704, 0.742] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 6.8 [3.2, 11.4] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 4.8 [3.3, 6.4] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 2.4 [1.0, 3.6] | 467 | 461 |  |
| firefly (seen) | family | TPR | 2.3 [1.0, 4.1] | 383 | 383 |  |
| flux (seen) | family | TPR | 6.0 [4.1, 7.6] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 6.8 [2.8, 11.9] | 132 | 132 |  |
| got (seen) | family | TPR | 23.8 [15.8, 33.6] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 2.7 [1.9, 3.8] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 2.1 [0.0, 5.3] | 94 | 94 |  |
| hidream (seen) | family | TPR | 8.5 [1.8, 17.8] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 5.2 [3.4, 7.1] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 0.4 [0.0, 1.6] | 250 | 250 |  |
| imagen (seen) | family | TPR | 2.8 [0.0, 6.2] | 142 | 142 |  |
| infinity (seen) | family | TPR | 9.5 [4.5, 15.6] | 105 | 105 |  |
| lumina (seen) | family | TPR | 11.8 [7.3, 16.6] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 4.3 [2.8, 6.2] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 2.0 [1.2, 2.8] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 11.4 [6.4, 18.6] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 39.0 [30.2, 49.1] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 4.1 [2.5, 5.7] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 4.1 [1.8, 6.6] | 269 | 269 |  |
| sora (unseen) | family | TPR | 5.5 [2.9, 8.6] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 19.8 [16.6, 24.1] | 732 | 183 | yes |
| veo (unseen) | family | TPR | 3.2 [1.8, 5.0] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 1.9 [0.4, 3.8] | 261 | 261 |  |
| z-image (seen) | family | TPR | 3.2 [1.2, 5.9] | 250 | 250 |  |
| seen fake | role | TPR | 8.2 [7.2, 9.6] | 5,193 | 3,312 | yes |
| unseen fake | role | TPR | 3.1 [2.4, 3.9] | 5,498 | 4,567 | yes |
| seen real | role | FPR | 0.6 [0.4, 0.7] | 5,082 | 5,082 | yes |
| unseen real | role | FPR | 1.5 [1.3, 1.6] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 1.5 [1.3, 1.6] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 0.5 [0.3, 0.7] | 3,533 | 3,533 | yes |
| laion (seen) | source | FPR | 0.8 [0.4, 1.2] | 1,549 | 1,549 | yes |
| computational-photo | hard-negative | FPR | 3.5 [2.2, 5.3] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 0.8 [0.3, 1.6] | 1,006 | 1,006 | yes |
| render | hard-negative | FPR | 2.8 [1.6, 4.2] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 1.5 [0.7, 2.7] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.3 [0.0, 0.8] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 6.4 [5.0, 8.1] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 4.7 [3.7, 6.6] | 1,244 | 1,244 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 1.9 [1.2, 2.8] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 0.8 [0.4, 1.3] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 6.1 [4.6, 7.3] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 17.9 [14.4, 22.0] | 525 | 105 | yes |
| openfake-core-v2 fake | dataset | TPR | 3.5 [2.8, 4.3] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 3.8 [2.5, 5.6] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 11.8 [10.0, 14.5] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 1.7 [0.9, 2.5] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 0.8 [0.4, 1.2] | 1,549 | 1,549 | yes |
| openfake-core-v2 real | dataset | FPR | 1.0 [1.0, 1.1] | 8,266 | 8,266 | yes |
