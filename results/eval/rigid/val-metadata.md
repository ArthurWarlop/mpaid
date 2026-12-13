## rigid: val, metadata track

Benchmark 1.3.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 1.4 [1.0, 2.0] | 22,114 | 19,062 |
| Macro TPR at 1% FPR, seen families, % | 2.1 [1.5, 3.0] | 16,708 | 14,644 |
| Macro TPR at 1% FPR, unseen families, % | 0.4 [0.2, 0.6] | 16,535 | 15,698 |
| Macro TPR at 0.1% FPR, % | 0.1 [0.0, 0.2] | 22,114 | 19,062 |
| ROC-AUC (main pool) | 0.651 [0.644, 0.659] | 22,255 | 19,109 |
| Balanced accuracy at the threshold | 0.500 [0.499, 0.502] | 22,255 | 19,109 |
| ECE | 0.489 [0.483, 0.496] | 22,255 | 19,109 |
| Brier score | 0.488 [0.482, 0.495] | 22,255 | 19,109 |
| Threshold | 0.077 [0.069, 0.087] | 11,129 | 11,129 |
| ROC-AUC, ntire-2026-robust-aigi | 0.510 [0.490, 0.530] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.351 [0.331, 0.370] | 3,000 | 3,000 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 0.0 [0.0, 0.0] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 0.4 [0.0, 1.0] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 0.4 [0.0, 1.1] | 467 | 461 |  |
| firefly (seen) | family | TPR | 0.0 [0.0, 0.6] | 383 | 383 |  |
| flux (seen) | family | TPR | 1.7 [0.6, 3.0] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 0.0 [0.0, 1.6] | 132 | 132 |  |
| glide (seen) | family | TPR | 19.1 [13.0, 28.0] | 183 | 183 |  |
| got (seen) | family | TPR | 0.0 [0.0, 0.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 0.3 [0.1, 0.7] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 1.1 [0.0, 3.4] | 94 | 94 |  |
| hidream (seen) | family | TPR | 2.1 [0.0, 7.0] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 1.6 [0.5, 2.8] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 4.0 [1.3, 7.5] | 250 | 250 |  |
| imagen (seen) | family | TPR | 2.1 [0.0, 4.5] | 142 | 142 |  |
| infinity (seen) | family | TPR | 0.0 [0.0, 0.0] | 105 | 105 |  |
| lumina (seen) | family | TPR | 0.5 [0.0, 2.3] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 0.9 [0.3, 1.8] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 1.1 [0.4, 1.9] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 1.0 [0.0, 3.1] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 0.0 [0.0, 0.0] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 0.1 [0.0, 0.4] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 0.0 [0.0, 0.0] | 269 | 269 |  |
| sora (unseen) | family | TPR | 0.8 [0.0, 1.9] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 0.3 [0.0, 0.9] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 0.5 [0.0, 1.2] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 0.4 [0.0, 1.5] | 261 | 261 |  |
| z-image (seen) | family | TPR | 0.0 [0.0, 0.0] | 250 | 250 |  |
| seen fake | role | TPR | 1.5 [1.0, 2.2] | 5,626 | 3,562 | yes |
| unseen fake | role | TPR | 0.5 [0.3, 0.8] | 5,500 | 4,569 | yes |
| seen real | role | FPR | 1.3 [1.2, 1.5] | 6,396 | 6,396 | yes |
| unseen real | role | FPR | 0.5 [0.4, 0.8] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 0.5 [0.4, 0.8] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 0.1 [0.0, 0.2] | 4,691 | 4,691 | yes |
| laion (seen) | source | FPR | 4.8 [4.1, 5.3] | 1,705 | 1,705 | yes |
| computational-photo | hard-negative | FPR | 0.3 [0.0, 0.8] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 1.3 [0.6, 2.1] | 1,272 | 1,272 | yes |
| render | hard-negative | FPR | 17.0 [13.1, 21.2] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.8 [0.1, 1.8] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 14.9 [12.0, 18.5] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 49.7 [42.4, 56.5] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 0.7 [0.3, 1.2] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 0.1 [0.0, 0.3] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 0.9 [0.4, 1.4] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 0.5 [0.2, 1.1] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 1.8 [0.9, 2.8] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 0.2 [0.0, 0.8] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 0.0 [0.0, 0.0] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 0.6 [0.4, 0.8] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 0.1 [0.0, 0.4] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 2.4 [1.7, 3.6] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 1.2 [0.5, 2.2] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 4.8 [4.1, 5.3] | 1,705 | 1,705 | yes |
| genimage-sd14-test real | dataset | FPR | 0.1 [0.0, 0.4] | 768 | 768 | yes |
| openfake-core-v2 real | dataset | FPR | 0.3 [0.2, 0.4] | 8,656 | 8,656 | yes |
