## c2pa: val, metadata track

Benchmark 1.1.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 5.7 [5.4, 6.1] | 22,114 | 19,062 |
| Macro TPR at 1% FPR, seen families, % | 3.8 [3.4, 4.1] | 16,708 | 14,644 |
| Macro TPR at 1% FPR, unseen families, % | 8.6 [8.0, 9.3] | 16,535 | 15,698 |
| Macro TPR at 0.1% FPR, % | 5.7 [5.4, 6.1] | 22,114 | 19,062 |
| ROC-AUC (main pool) | 0.547 [0.544, 0.549] | 22,255 | 19,109 |
| Balanced accuracy at the threshold | 0.547 [0.544, 0.549] | 22,255 | 19,109 |
| ECE | 0.026 [0.018, 0.032] | 22,255 | 19,109 |
| Brier score | 0.239 [0.238, 0.239] | 22,255 | 19,109 |
| Threshold | 0.500 [0.500, 0.500] | 11,129 | 11,129 |
| ROC-AUC, ntire-2026-robust-aigi | 0.500 [0.500, 0.500] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.500 [0.500, 0.500] | 3,000 | 3,000 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 0.0 [0.0, 0.0] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 0.0 [0.0, 0.0] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 0.0 [0.0, 0.0] | 467 | 461 |  |
| firefly (seen) | family | TPR | 47.8 [42.8, 52.6] | 383 | 383 |  |
| flux (seen) | family | TPR | 6.7 [5.0, 8.6] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 0.0 [0.0, 0.0] | 132 | 132 |  |
| glide (seen) | family | TPR | 0.0 [0.0, 0.0] | 183 | 183 |  |
| got (seen) | family | TPR | 0.0 [0.0, 0.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 53.7 [51.0, 56.3] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 0.0 [0.0, 0.0] | 94 | 94 |  |
| hidream (seen) | family | TPR | 0.0 [0.0, 0.0] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 1.2 [0.4, 2.1] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 0.0 [0.0, 0.0] | 250 | 250 |  |
| imagen (seen) | family | TPR | 0.7 [0.0, 2.3] | 142 | 142 |  |
| infinity (seen) | family | TPR | 0.0 [0.0, 0.0] | 105 | 105 |  |
| lumina (seen) | family | TPR | 0.0 [0.0, 0.0] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 0.0 [0.0, 0.0] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 3.4 [2.5, 4.4] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 0.0 [0.0, 0.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 0.0 [0.0, 0.0] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 0.0 [0.0, 0.0] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 13.4 [9.4, 17.5] | 269 | 269 |  |
| sora (unseen) | family | TPR | 15.7 [11.5, 19.9] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 0.0 [0.0, 0.0] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 0.0 [0.0, 0.0] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 0.0 [0.0, 0.0] | 261 | 261 |  |
| z-image (seen) | family | TPR | 0.0 [0.0, 0.0] | 250 | 250 |  |
| seen fake | role | TPR | 4.4 [4.0, 4.7] | 5,626 | 3,562 | yes |
| unseen fake | role | TPR | 14.4 [13.4, 15.3] | 5,500 | 4,569 | yes |
| seen real | role | FPR | 0.0 [0.0, 0.0] | 6,396 | 6,396 | yes |
| unseen real | role | FPR | 0.0 [0.0, 0.0] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 0.0 [0.0, 0.0] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 0.0 [0.0, 0.0] | 4,691 | 4,691 | yes |
| laion (seen) | source | FPR | 0.0 [0.0, 0.0] | 1,705 | 1,705 | yes |
| computational-photo | hard-negative | FPR | 0.0 [0.0, 0.0] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 0.0 [0.0, 0.0] | 1,272 | 1,272 | yes |
| render | hard-negative | FPR | 0.0 [0.0, 0.0] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.0 [0.0, 0.0] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.0 [0.0, 0.0] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 0.0 [0.0, 0.0] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 0.0 [0.0, 0.0] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 0.0 [0.0, 0.0] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 0.0 [0.0, 0.0] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 0.0 [0.0, 0.0] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 0.0 [0.0, 0.0] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 0.0 [0.0, 0.0] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 9.7 [8.8, 10.5] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 46.0 [42.4, 49.4] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 11.1 [11.1, 11.1] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 0.0 [0.0, 0.0] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 0.0 [0.0, 0.0] | 1,705 | 1,705 | yes |
| genimage-sd14-test real | dataset | FPR | 0.0 [0.0, 0.0] | 768 | 768 | yes |
| openfake-core-v2 real | dataset | FPR | 0.0 [0.0, 0.0] | 8,656 | 8,656 | yes |
