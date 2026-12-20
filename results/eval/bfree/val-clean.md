## bfree: val, clean track

Benchmark 2.2.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 11.1 [10.0, 12.1] | 29,175 | 25,593 |
| Macro TPR at 1% FPR, seen families, % | 17.7 [15.9, 19.3] | 20,625 | 18,701 |
| Macro TPR at 1% FPR, unseen families, % | 4.0 [3.3, 4.7] | 22,910 | 21,729 |
| Macro TPR at 0.1% FPR, % | 4.0 [3.3, 5.6] | 29,175 | 25,593 |
| ROC-AUC (main pool) | 0.582 [0.574, 0.589] | 29,316 | 25,640 |
| Balanced accuracy at the threshold | 0.533 [0.529, 0.536] | 29,316 | 25,640 |
| ECE | 0.368 [0.363, 0.373] | 29,316 | 25,640 |
| Brier score | 0.392 [0.388, 0.396] | 29,316 | 25,640 |
| Threshold | 0.948 [0.938, 0.957] | 14,360 | 14,360 |
| ROC-AUC, aigi-26 | 0.739 [0.721, 0.757] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.613 [0.592, 0.633] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.514 [0.492, 0.538] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 10.2 [5.8, 15.3] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 24.0 [20.9, 27.6] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 1.3 [0.4, 2.4] | 467 | 461 |  |
| firefly (seen) | family | TPR | 14.1 [10.4, 17.5] | 383 | 383 |  |
| flux (seen) | family | TPR | 1.7 [0.9, 2.4] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 2.3 [0.0, 5.0] | 132 | 132 |  |
| got (seen) | family | TPR | 24.8 [16.3, 33.3] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 1.5 [0.9, 2.1] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 5.3 [1.1, 10.6] | 94 | 94 |  |
| hidream (seen) | family | TPR | 6.4 [0.0, 14.9] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 1.0 [0.2, 2.4] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 4.2 [2.7, 6.0] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 10.0 [6.2, 13.5] | 250 | 250 |  |
| imagen (seen) | family | TPR | 2.3 [0.9, 4.0] | 388 | 388 |  |
| infinity (seen) | family | TPR | 6.7 [2.1, 12.3] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 2.5 [1.0, 4.1] | 404 | 404 |  |
| lumina (seen) | family | TPR | 20.0 [14.4, 26.2] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 4.5 [3.1, 6.2] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 1.3 [0.8, 1.8] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 74.3 [65.8, 83.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 22.9 [15.0, 30.3] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 1.9 [0.8, 3.4] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 5.7 [4.0, 7.5] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 1.8 [0.9, 3.0] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 4.7 [2.0, 7.9] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 36.0 [32.0, 40.4] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 8.8 [6.3, 11.5] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 9.2 [5.7, 12.7] | 261 | 261 |  |
| z-image (seen) | family | TPR | 2.7 [1.3, 4.4] | 413 | 413 |  |
| seen fake | role | TPR | 14.0 [12.5, 15.3] | 6,312 | 4,388 | yes |
| unseen fake | role | TPR | 2.9 [2.4, 3.3] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 1.0 [0.9, 1.2] | 7,970 | 7,970 | yes |
| unseen real | role | FPR | 1.0 [0.8, 1.2] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.0 [0.8, 1.2] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.6 [0.4, 0.7] | 5,754 | 5,754 | yes |
| laion (seen) | source | FPR | 2.2 [1.7, 2.8] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 1.2 [0.3, 2.2] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 4.6 [3.4, 5.8] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 5.7 [4.2, 7.5] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 2.9 [1.6, 4.0] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 0.5 [0.0, 1.2] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 0.4 [0.0, 1.1] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 1.0 [0.0, 3.2] | 100 | 100 |  |
| render | hard-negative | FPR | 1.1 [0.4, 1.9] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 1.2 [0.4, 2.0] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.2 [0.0, 0.6] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 1.2 [0.5, 2.1] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 33.1 [30.3, 36.6] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 11.0 [9.4, 13.2] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 6.0 [4.7, 7.7] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 1.6 [1.0, 2.2] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 2.3 [1.5, 3.1] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 1.3 [0.7, 2.0] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 10.9 [9.3, 12.6] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 26.3 [22.4, 29.9] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 43.6 [37.3, 50.4] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 5.2 [4.4, 5.9] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 2.9 [1.7, 4.1] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 24.2 [20.9, 27.6] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 0.3 [0.0, 0.7] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 1.4 [1.1, 1.9] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 2.2 [1.7, 2.8] | 2,096 | 2,096 | yes |
| genimage-sd14-test real | dataset | FPR | 1.0 [0.4, 1.7] | 1,002 | 1,002 | yes |
| openfake-core-v2 real | dataset | FPR | 0.8 [0.6, 0.9] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
