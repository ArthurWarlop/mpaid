## aligned: val, clean track

Benchmark 2.0.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 7.5 [6.7, 8.4] | 29,175 | 25,593 |
| Macro TPR at 1% FPR, seen families, % | 6.8 [5.9, 7.7] | 20,625 | 18,701 |
| Macro TPR at 1% FPR, unseen families, % | 8.3 [7.2, 9.4] | 22,910 | 21,729 |
| Macro TPR at 0.1% FPR, % | 3.7 [3.1, 4.1] | 29,175 | 25,593 |
| ROC-AUC (main pool) | 0.655 [0.649, 0.661] | 29,316 | 25,640 |
| Balanced accuracy at the threshold | 0.535 [0.531, 0.539] | 29,316 | 25,640 |
| ECE | 0.109 [0.104, 0.113] | 29,316 | 25,640 |
| Brier score | 0.253 [0.252, 0.254] | 29,316 | 25,640 |
| Threshold | 0.451 [0.447, 0.454] | 14,360 | 14,360 |
| ROC-AUC, aigi-26 | 0.722 [0.702, 0.739] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.593 [0.572, 0.613] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.563 [0.542, 0.584] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 59.2 [51.3, 67.1] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 1.1 [0.4, 2.7] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 12.8 [9.8, 16.7] | 467 | 461 |  |
| firefly (seen) | family | TPR | 0.5 [0.0, 1.3] | 383 | 383 |  |
| flux (seen) | family | TPR | 1.6 [0.8, 2.5] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 1.5 [0.0, 3.7] | 132 | 132 |  |
| got (seen) | family | TPR | 3.8 [0.0, 8.5] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 6.1 [4.8, 7.7] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 1.1 [0.0, 3.7] | 94 | 94 |  |
| hidream (seen) | family | TPR | 8.5 [2.0, 17.5] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 2.0 [0.7, 3.6] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 2.4 [1.2, 3.6] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 1.2 [0.0, 2.6] | 250 | 250 |  |
| imagen (seen) | family | TPR | 2.1 [0.8, 3.7] | 388 | 388 |  |
| infinity (seen) | family | TPR | 1.9 [0.0, 4.8] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 2.5 [1.0, 4.2] | 404 | 404 |  |
| lumina (seen) | family | TPR | 2.1 [0.0, 4.0] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 1.7 [0.8, 2.6] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 5.1 [4.0, 6.4] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 12.4 [5.5, 18.2] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 2.9 [0.0, 7.1] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 0.3 [0.0, 0.9] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 3.6 [2.0, 5.7] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 4.6 [3.1, 6.6] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 1.2 [0.0, 3.2] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 58.2 [56.6, 60.5] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 5.9 [3.7, 8.1] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 3.1 [1.2, 5.2] | 261 | 261 |  |
| z-image (seen) | family | TPR | 3.4 [1.5, 5.5] | 413 | 413 |  |
| seen fake | role | TPR | 10.8 [10.0, 11.8] | 6,312 | 4,388 | yes |
| unseen fake | role | TPR | 5.8 [5.0, 6.9] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 1.3 [1.1, 1.4] | 7,970 | 7,970 | yes |
| unseen real | role | FPR | 0.7 [0.5, 0.8] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 0.7 [0.5, 0.8] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 1.5 [1.3, 1.7] | 5,754 | 5,754 | yes |
| laion (seen) | source | FPR | 0.7 [0.4, 1.2] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 0.8 [0.0, 2.9] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 0.7 [0.2, 1.5] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 1.0 [0.5, 1.6] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 0.8 [0.3, 1.3] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 1.3 [0.4, 2.7] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 0.3 [0.0, 0.9] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 0.4 [0.0, 1.0] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 0.0 [0.0, 0.0] | 100 | 100 |  |
| render | hard-negative | FPR | 0.1 [0.0, 0.5] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 1.5 [0.8, 2.8] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 6.7 [5.2, 8.3] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.2 [0.0, 0.5] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 30.7 [28.5, 33.6] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 4.7 [3.4, 6.2] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 4.5 [3.1, 5.9] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 3.9 [2.8, 5.1] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 1.8 [1.0, 3.0] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 0.9 [0.5, 1.5] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 1.2 [0.6, 1.8] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 4.2 [2.3, 6.4] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 78.4 [73.4, 84.1] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 6.5 [5.6, 7.8] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 4.6 [3.1, 6.5] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 26.5 [25.8, 27.5] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 6.3 [4.7, 8.1] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 2.9 [2.1, 3.6] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 0.7 [0.4, 1.2] | 2,096 | 2,096 | yes |
| genimage-sd14-test real | dataset | FPR | 1.0 [0.4, 1.6] | 1,002 | 1,002 | yes |
| openfake-core-v2 real | dataset | FPR | 1.1 [1.0, 1.1] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 0.8 [0.0, 2.9] | 120 | 120 |  |
