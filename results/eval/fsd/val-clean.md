## fsd: val, clean track

Benchmark 2.1.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 1.1 [0.8, 1.5] | 29,175 | 25,593 |
| Macro TPR at 1% FPR, seen families, % | 1.2 [0.8, 1.8] | 20,625 | 18,701 |
| Macro TPR at 1% FPR, unseen families, % | 1.0 [0.7, 1.4] | 22,910 | 21,729 |
| Macro TPR at 0.1% FPR, % | 0.1 [0.0, 0.2] | 29,175 | 25,593 |
| ROC-AUC (main pool) | 0.519 [0.513, 0.526] | 29,316 | 25,640 |
| Balanced accuracy at the threshold | 0.500 [0.499, 0.501] | 29,316 | 25,640 |
| ECE | 0.391 [0.386, 0.397] | 29,316 | 25,640 |
| Brier score | 0.405 [0.401, 0.409] | 29,316 | 25,640 |
| Threshold | 0.968 [0.967, 0.969] | 14,360 | 14,360 |
| ROC-AUC, aigi-26 | 0.506 [0.485, 0.528] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.515 [0.495, 0.537] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.520 [0.499, 0.542] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 2.0 [0.0, 4.7] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 0.6 [0.0, 1.1] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 1.1 [0.0, 2.2] | 467 | 461 |  |
| firefly (seen) | family | TPR | 1.3 [0.2, 2.5] | 383 | 383 |  |
| flux (seen) | family | TPR | 0.6 [0.1, 1.0] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 0.0 [0.0, 0.0] | 132 | 132 |  |
| got (seen) | family | TPR | 1.0 [0.0, 3.6] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 0.7 [0.4, 1.2] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 0.0 [0.0, 0.0] | 94 | 94 |  |
| hidream (seen) | family | TPR | 0.0 [0.0, 0.0] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 0.0 [0.0, 0.5] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 0.5 [0.0, 1.2] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 0.8 [0.0, 2.1] | 250 | 250 |  |
| imagen (seen) | family | TPR | 1.3 [0.3, 2.7] | 388 | 388 |  |
| infinity (seen) | family | TPR | 0.0 [0.0, 0.0] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 2.2 [0.8, 3.8] | 404 | 404 |  |
| lumina (seen) | family | TPR | 0.5 [0.0, 2.2] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 1.1 [0.3, 1.8] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 0.6 [0.3, 1.0] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 4.8 [1.1, 9.4] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 1.9 [0.0, 4.8] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 2.7 [1.1, 4.5] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 1.1 [0.4, 1.9] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 1.6 [0.7, 2.7] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 0.4 [0.0, 1.5] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 1.2 [0.6, 2.2] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 0.4 [0.0, 1.0] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 0.0 [0.0, 0.0] | 261 | 261 |  |
| z-image (seen) | family | TPR | 1.9 [0.7, 3.4] | 413 | 413 |  |
| seen fake | role | TPR | 1.0 [0.7, 1.4] | 6,312 | 4,388 | yes |
| unseen fake | role | TPR | 0.9 [0.7, 1.2] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 1.1 [0.9, 1.2] | 7,970 | 7,970 | yes |
| unseen real | role | FPR | 0.9 [0.7, 1.1] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 0.9 [0.7, 1.1] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.9 [0.7, 1.1] | 5,754 | 5,754 | yes |
| laion (seen) | source | FPR | 1.6 [1.1, 2.0] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 2.5 [0.0, 5.6] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 0.7 [0.1, 1.3] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 0.7 [0.3, 1.2] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 0.8 [0.3, 1.4] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 0.6 [0.1, 1.2] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 0.9 [0.2, 1.7] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 0.4 [0.0, 1.1] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 3.0 [0.0, 7.1] | 100 | 100 |  |
| render | hard-negative | FPR | 1.9 [1.0, 3.0] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 1.3 [0.5, 2.1] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.6 [0.2, 1.2] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 2.5 [1.4, 3.7] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 1.7 [1.0, 2.4] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 1.3 [0.7, 2.1] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 1.0 [0.4, 1.5] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 1.6 [1.0, 2.2] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 1.0 [0.4, 1.7] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 1.7 [1.1, 2.5] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 1.0 [0.4, 1.4] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 1.9 [0.9, 3.2] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 1.6 [0.4, 3.5] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 1.0 [0.7, 1.3] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 0.4 [0.0, 1.3] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 1.2 [0.5, 1.8] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 0.3 [0.0, 0.7] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 0.9 [0.6, 1.3] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 1.6 [1.1, 2.0] | 2,096 | 2,096 | yes |
| genimage-sd14-test real | dataset | FPR | 1.2 [0.6, 1.9] | 1,002 | 1,002 | yes |
| openfake-core-v2 real | dataset | FPR | 0.9 [0.8, 1.0] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 2.5 [0.0, 5.6] | 120 | 120 |  |
