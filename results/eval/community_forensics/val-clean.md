## community_forensics: val, clean track

Benchmark 2.1.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 21.1 [19.8, 22.9] | 29,175 | 25,593 |
| Macro TPR at 1% FPR, seen families, % | 32.4 [30.3, 34.9] | 20,625 | 18,701 |
| Macro TPR at 1% FPR, unseen families, % | 9.0 [7.8, 10.4] | 22,910 | 21,729 |
| Macro TPR at 0.1% FPR, % | 8.9 [7.2, 10.9] | 29,175 | 25,593 |
| ROC-AUC (main pool) | 0.718 [0.712, 0.724] | 29,316 | 25,640 |
| Balanced accuracy at the threshold | 0.563 [0.558, 0.569] | 29,316 | 25,640 |
| ECE | 0.400 [0.396, 0.404] | 29,316 | 25,640 |
| Brier score | 0.399 [0.395, 0.404] | 29,316 | 25,640 |
| Threshold | 0.825 [0.768, 0.857] | 14,360 | 14,360 |
| ROC-AUC, aigi-26 | 0.749 [0.733, 0.767] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.723 [0.705, 0.742] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.670 [0.651, 0.689] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 21.8 [15.6, 28.5] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 24.0 [20.2, 28.0] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 7.5 [5.1, 10.0] | 467 | 461 |  |
| firefly (seen) | family | TPR | 17.5 [13.5, 21.4] | 383 | 383 |  |
| flux (seen) | family | TPR | 6.2 [4.6, 7.8] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 9.1 [4.3, 15.0] | 132 | 132 |  |
| got (seen) | family | TPR | 55.2 [45.9, 65.5] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 1.8 [1.2, 2.4] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 9.6 [4.4, 17.2] | 94 | 94 |  |
| hidream (seen) | family | TPR | 27.7 [16.0, 40.9] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 15.4 [11.8, 19.2] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 4.4 [2.6, 6.1] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 35.6 [30.4, 42.3] | 250 | 250 |  |
| imagen (seen) | family | TPR | 4.9 [2.7, 7.5] | 388 | 388 |  |
| infinity (seen) | family | TPR | 25.7 [18.0, 35.9] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 9.4 [6.6, 12.4] | 404 | 404 |  |
| lumina (seen) | family | TPR | 40.0 [32.1, 46.8] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 4.2 [3.0, 6.0] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 1.8 [1.2, 2.5] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 82.9 [75.0, 91.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 76.2 [67.7, 85.4] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 10.7 [7.8, 15.0] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 5.5 [3.7, 7.4] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 6.2 [4.3, 8.3] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 2.4 [0.8, 4.4] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 72.9 [69.8, 76.2] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 8.2 [6.0, 10.9] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 16.9 [12.4, 22.1] | 261 | 261 |  |
| z-image (seen) | family | TPR | 3.9 [2.1, 5.9] | 413 | 413 |  |
| seen fake | role | TPR | 24.6 [23.0, 26.3] | 6,312 | 4,388 | yes |
| unseen fake | role | TPR | 5.6 [5.0, 6.4] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 0.7 [0.6, 0.9] | 7,970 | 7,970 | yes |
| unseen real | role | FPR | 1.3 [1.2, 1.5] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.3 [1.2, 1.5] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 1.0 [0.7, 1.2] | 5,754 | 5,754 | yes |
| laion (seen) | source | FPR | 0.0 [0.0, 0.1] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 0.8 [0.0, 3.5] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 1.8 [0.8, 3.0] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 1.9 [1.2, 2.5] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 0.7 [0.3, 1.2] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 3.7 [2.3, 5.1] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 1.4 [0.5, 2.4] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 1.1 [0.2, 2.0] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 3.0 [0.0, 6.5] | 100 | 100 |  |
| render | hard-negative | FPR | 0.5 [0.1, 1.1] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.9 [0.3, 1.7] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.2 [0.0, 0.5] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 49.0 [46.6, 51.9] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 12.1 [10.3, 14.3] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 8.7 [7.0, 10.5] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 3.5 [2.5, 4.8] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 1.0 [0.5, 1.6] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 1.1 [0.5, 1.8] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 11.5 [9.8, 13.6] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 50.1 [45.8, 55.4] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 91.2 [87.4, 94.6] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 8.6 [7.6, 9.8] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 5.9 [4.2, 7.6] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 42.7 [40.2, 45.4] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 0.1 [0.0, 0.4] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 5.8 [5.0, 6.8] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 0.0 [0.0, 0.1] | 2,096 | 2,096 | yes |
| genimage-sd14-test real | dataset | FPR | 1.1 [0.5, 1.7] | 1,002 | 1,002 | yes |
| openfake-core-v2 real | dataset | FPR | 1.2 [1.1, 1.2] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 0.8 [0.0, 3.5] | 120 | 120 |  |
