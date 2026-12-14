## clide: val, clean track

Benchmark 1.4.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 1.0 [0.7, 1.2] | 21,355 | 18,486 |
| Macro TPR at 1% FPR, seen families, % | 0.7 [0.4, 0.9] | 15,951 | 14,070 |
| Macro TPR at 1% FPR, unseen families, % | 1.4 [0.9, 1.9] | 15,959 | 15,122 |
| Macro TPR at 0.1% FPR, % | 0.1 [0.0, 0.2] | 21,355 | 18,486 |
| ROC-AUC (main pool) | 0.461 [0.451, 0.470] | 21,496 | 18,533 |
| Balanced accuracy at the threshold | 0.500 [0.499, 0.502] | 21,496 | 18,533 |
| ECE | 0.281 [0.274, 0.288] | 21,496 | 18,533 |
| Brier score | 0.334 [0.330, 0.338] | 21,496 | 18,533 |
| Threshold | 0.864 [0.863, 0.866] | 10,555 | 10,555 |
| ROC-AUC, ntire-2026-robust-aigi | 0.505 [0.482, 0.526] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.701 [0.680, 0.720] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 0.0 [0.0, 0.0] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 0.1 [0.0, 0.4] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 1.9 [0.7, 3.4] | 467 | 461 |  |
| firefly (seen) | family | TPR | 0.0 [0.0, 0.0] | 383 | 383 |  |
| flux (seen) | family | TPR | 0.9 [0.2, 1.5] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 0.0 [0.0, 0.0] | 132 | 132 |  |
| got (seen) | family | TPR | 0.0 [0.0, 0.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 2.6 [1.6, 3.7] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 1.1 [0.0, 3.5] | 94 | 94 |  |
| hidream (seen) | family | TPR | 0.0 [0.0, 0.0] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 1.0 [0.3, 2.0] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 2.8 [0.8, 5.0] | 250 | 250 |  |
| imagen (seen) | family | TPR | 0.7 [0.0, 2.2] | 142 | 142 |  |
| infinity (seen) | family | TPR | 0.0 [0.0, 0.0] | 105 | 105 |  |
| lumina (seen) | family | TPR | 0.0 [0.0, 0.9] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 0.5 [0.0, 1.0] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 1.1 [0.6, 1.9] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 0.0 [0.0, 0.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 0.0 [0.0, 0.0] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 0.0 [0.0, 0.0] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 3.7 [1.6, 6.2] | 269 | 269 |  |
| sora (unseen) | family | TPR | 1.6 [0.0, 3.3] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 0.1 [0.0, 0.3] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 1.6 [0.5, 2.8] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 1.5 [0.4, 3.3] | 261 | 261 |  |
| z-image (seen) | family | TPR | 3.2 [1.2, 5.6] | 250 | 250 |  |
| seen fake | role | TPR | 0.6 [0.4, 0.8] | 5,443 | 3,562 | yes |
| unseen fake | role | TPR | 1.5 [1.1, 2.0] | 5,498 | 4,567 | yes |
| seen real | role | FPR | 1.4 [1.2, 1.5] | 5,822 | 5,822 | yes |
| unseen real | role | FPR | 0.5 [0.4, 0.7] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 0.5 [0.4, 0.7] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 1.3 [1.1, 1.6] | 4,273 | 4,273 | yes |
| laion (seen) | source | FPR | 1.4 [0.9, 2.1] | 1,549 | 1,549 | yes |
| computational-photo | hard-negative | FPR | 0.0 [0.0, 0.0] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 0.4 [0.1, 0.9] | 1,006 | 1,006 | yes |
| render | hard-negative | FPR | 0.0 [0.0, 0.0] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.0 [0.0, 0.0] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.6 [0.2, 1.3] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 2.8 [1.4, 4.2] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 0.6 [0.2, 1.1] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 0.2 [0.0, 0.5] | 1,244 | 1,244 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 0.6 [0.2, 1.0] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 0.0 [0.0, 0.0] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 0.7 [0.3, 1.1] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 0.0 [0.0, 0.0] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 0.4 [0.0, 1.3] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 1.6 [1.2, 2.1] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 1.3 [0.6, 2.3] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 0.0 [0.0, 0.0] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 0.9 [0.4, 1.6] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 1.4 [0.9, 2.1] | 1,549 | 1,549 | yes |
| genimage-sd14-test real | dataset | FPR | 0.3 [0.0, 0.7] | 740 | 740 | yes |
| openfake-core-v2 real | dataset | FPR | 1.0 [0.9, 1.1] | 8,266 | 8,266 | yes |
