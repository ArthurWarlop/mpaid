## fsd: val, clean track

Benchmark 1.2.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 1.2 [0.9, 1.8] | 21,355 | 18,486 |
| Macro TPR at 1% FPR, seen families, % | 1.4 [1.0, 2.2] | 15,951 | 14,070 |
| Macro TPR at 1% FPR, unseen families, % | 0.9 [0.6, 1.4] | 15,959 | 15,122 |
| Macro TPR at 0.1% FPR, % | 0.1 [0.0, 0.2] | 21,355 | 18,486 |
| ROC-AUC (main pool) | 0.516 [0.508, 0.523] | 21,496 | 18,533 |
| Balanced accuracy at the threshold | 0.500 [0.498, 0.502] | 21,496 | 18,533 |
| ECE | 0.392 [0.386, 0.399] | 21,496 | 18,533 |
| Brier score | 0.406 [0.401, 0.411] | 21,496 | 18,533 |
| Threshold | 0.967 [0.966, 0.969] | 10,555 | 10,555 |
| ROC-AUC, ntire-2026-robust-aigi | 0.515 [0.493, 0.537] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.521 [0.498, 0.542] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, ideogram, illustrious, imagen, infinity, lumina, midjourney, nano-banana, nova, omnigen, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 2.0 [0.0, 4.4] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 0.6 [0.1, 1.2] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 1.1 [0.2, 2.7] | 467 | 461 |  |
| firefly (seen) | family | TPR | 1.3 [0.2, 2.5] | 383 | 383 |  |
| flux (seen) | family | TPR | 0.5 [0.0, 1.0] | 817 | 816 | yes |
| frames (unseen) | family | TPR | 0.0 [0.0, 0.0] | 132 | 132 |  |
| got (seen) | family | TPR | 1.0 [0.0, 3.9] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 1.0 [0.5, 1.7] | 1,253 | 1,252 | yes |
| halfmoon (unseen) | family | TPR | 0.0 [0.0, 0.0] | 94 | 94 |  |
| hidream (seen) | family | TPR | 0.0 [0.0, 0.0] | 47 | 47 |  |
| ideogram (seen) | family | TPR | 0.5 [0.0, 1.3] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 0.8 [0.0, 2.1] | 250 | 250 |  |
| imagen (seen) | family | TPR | 2.1 [0.0, 4.8] | 142 | 142 |  |
| infinity (seen) | family | TPR | 0.0 [0.0, 0.0] | 105 | 105 |  |
| lumina (seen) | family | TPR | 0.5 [0.0, 2.6] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 1.5 [0.5, 2.5] | 657 | 657 | yes |
| nano-banana (unseen) | family | TPR | 0.5 [0.2, 1.1] | 1,310 | 777 | yes |
| nova (seen) | family | TPR | 4.8 [1.2, 10.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 1.9 [0.0, 5.1] | 105 | 105 |  |
| recraft (unseen) | family | TPR | 1.1 [0.4, 2.2] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 2.2 [0.7, 4.3] | 269 | 269 |  |
| sora (unseen) | family | TPR | 0.4 [0.0, 1.7] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 1.3 [0.6, 2.3] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 0.5 [0.0, 1.1] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 0.0 [0.0, 0.0] | 261 | 261 |  |
| z-image (seen) | family | TPR | 3.2 [1.3, 5.9] | 250 | 250 |  |
| seen fake | role | TPR | 1.1 [0.8, 1.6] | 5,443 | 3,562 | yes |
| unseen fake | role | TPR | 0.8 [0.5, 1.3] | 5,498 | 4,567 | yes |
| seen real | role | FPR | 1.0 [0.9, 1.2] | 5,822 | 5,822 | yes |
| unseen real | role | FPR | 1.0 [0.7, 1.1] | 4,733 | 4,733 | yes |
| docci (unseen) | source | FPR | 1.0 [0.7, 1.1] | 4,733 | 4,733 | yes |
| imagenet (seen) | source | FPR | 0.9 [0.7, 1.1] | 4,273 | 4,273 | yes |
| laion (seen) | source | FPR | 1.4 [0.9, 1.9] | 1,549 | 1,549 | yes |
| computational-photo | hard-negative | FPR | 0.7 [0.0, 1.3] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 0.9 [0.4, 1.8] | 1,006 | 1,006 | yes |
| render | hard-negative | FPR | 2.0 [1.0, 3.4] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 1.3 [0.5, 2.2] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.6 [0.2, 1.2] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 2.5 [1.4, 3.9] | 652 | 652 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 1.5 [0.8, 2.4] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 1.0 [0.4, 1.6] | 1,244 | 1,244 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 1.0 [0.4, 2.0] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 1.9 [1.2, 2.7] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 1.0 [0.4, 1.5] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 1.9 [0.9, 3.4] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 1.6 [0.4, 3.4] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 1.0 [0.7, 1.4] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 0.4 [0.0, 1.7] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 1.2 [0.6, 2.0] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 0.2 [0.0, 0.6] | 1,066 | 533 | yes |
| community-forensics-eval real | dataset | FPR | 1.4 [0.9, 1.9] | 1,549 | 1,549 | yes |
| genimage-sd14-test real | dataset | FPR | 1.1 [0.4, 1.7] | 740 | 740 | yes |
| openfake-core-v2 real | dataset | FPR | 0.9 [0.8, 1.0] | 8,266 | 8,266 | yes |
