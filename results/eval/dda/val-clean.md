## dda: val, clean track

Benchmark 2.0.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 8.2 [7.2, 9.5] | 29,175 | 25,593 |
| Macro TPR at 1% FPR, seen families, % | 11.8 [10.4, 13.9] | 20,625 | 18,701 |
| Macro TPR at 1% FPR, unseen families, % | 4.2 [3.4, 5.1] | 22,910 | 21,729 |
| Macro TPR at 0.1% FPR, % | 2.4 [1.9, 3.2] | 29,175 | 25,593 |
| ROC-AUC (main pool) | 0.627 [0.619, 0.634] | 29,316 | 25,640 |
| Balanced accuracy at the threshold | 0.529 [0.525, 0.533] | 29,316 | 25,640 |
| ECE | 0.233 [0.228, 0.238] | 29,316 | 25,640 |
| Brier score | 0.301 [0.298, 0.305] | 29,316 | 25,640 |
| Threshold | 0.937 [0.929, 0.943] | 14,360 | 14,360 |
| ROC-AUC, aigi-26 | 0.691 [0.672, 0.710] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.656 [0.635, 0.677] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.617 [0.595, 0.638] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 15.0 [7.7, 20.8] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 10.9 [8.4, 13.9] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 0.4 [0.0, 1.1] | 467 | 461 |  |
| firefly (seen) | family | TPR | 11.5 [8.1, 14.7] | 383 | 383 |  |
| flux (seen) | family | TPR | 1.5 [0.8, 2.5] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 1.5 [0.0, 4.0] | 132 | 132 |  |
| got (seen) | family | TPR | 1.9 [0.0, 4.8] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 0.2 [0.0, 0.5] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 2.1 [0.0, 4.9] | 94 | 94 |  |
| hidream (seen) | family | TPR | 0.0 [0.0, 0.0] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 7.8 [5.1, 10.6] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 3.8 [2.3, 5.5] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 10.4 [6.5, 15.0] | 250 | 250 |  |
| imagen (seen) | family | TPR | 1.0 [0.3, 2.4] | 388 | 388 |  |
| infinity (seen) | family | TPR | 1.9 [0.0, 8.2] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 0.5 [0.0, 1.3] | 404 | 404 |  |
| lumina (seen) | family | TPR | 3.6 [1.2, 6.8] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 7.5 [5.7, 9.9] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 1.3 [0.8, 1.8] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 50.5 [40.7, 62.4] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 14.3 [7.5, 22.2] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 1.3 [0.3, 2.6] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 3.5 [2.2, 4.9] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 1.2 [0.4, 2.1] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 3.1 [1.2, 5.3] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 46.7 [42.2, 51.0] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 8.8 [6.7, 11.6] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 10.3 [6.8, 14.7] | 261 | 261 |  |
| z-image (seen) | family | TPR | 0.0 [0.0, 0.7] | 413 | 413 |  |
| seen fake | role | TPR | 12.6 [11.2, 14.3] | 6,312 | 4,388 | yes |
| unseen fake | role | TPR | 2.5 [2.1, 2.9] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 0.5 [0.4, 0.7] | 7,970 | 7,970 | yes |
| unseen real | role | FPR | 1.6 [1.4, 1.7] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.6 [1.4, 1.7] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.4 [0.2, 0.6] | 5,754 | 5,754 | yes |
| laion (seen) | source | FPR | 0.9 [0.5, 1.3] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 0.0 [0.0, 2.9] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 0.3 [0.0, 0.9] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 1.6 [1.0, 2.4] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 1.7 [0.9, 2.5] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 1.6 [0.7, 2.7] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 1.2 [0.4, 2.2] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 0.6 [0.0, 1.4] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 4.0 [0.9, 8.4] | 100 | 100 |  |
| render | hard-negative | FPR | 0.0 [0.0, 0.4] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.6 [0.1, 1.3] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.2 [0.0, 0.5] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 35.4 [32.9, 38.1] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 13.3 [11.6, 15.3] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 3.5 [2.3, 4.8] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 2.7 [1.9, 3.8] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 1.6 [1.0, 2.5] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 0.5 [0.1, 0.9] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 6.4 [5.1, 8.0] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 13.7 [10.9, 17.8] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 26.4 [19.3, 33.3] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 4.0 [3.3, 4.8] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 0.9 [0.3, 1.6] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 33.7 [30.7, 36.6] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 0.1 [0.0, 0.3] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 1.4 [1.1, 1.9] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 0.9 [0.5, 1.3] | 2,096 | 2,096 | yes |
| genimage-sd14-test real | dataset | FPR | 0.5 [0.1, 0.9] | 1,002 | 1,002 | yes |
| openfake-core-v2 real | dataset | FPR | 1.1 [1.0, 1.1] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 0.0 [0.0, 2.9] | 120 | 120 |  |
