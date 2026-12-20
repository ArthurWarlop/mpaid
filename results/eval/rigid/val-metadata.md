## rigid: val, metadata track

Benchmark 2.1.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 1.3 [1.0, 1.8] | 30,144 | 26,379 |
| Macro TPR at 1% FPR, seen families, % | 2.1 [1.5, 2.9] | 21,592 | 19,485 |
| Macro TPR at 1% FPR, unseen families, % | 0.4 [0.2, 0.6] | 23,696 | 22,515 |
| Macro TPR at 0.1% FPR, % | 0.1 [0.0, 0.2] | 30,144 | 26,379 |
| ROC-AUC (main pool) | 0.630 [0.624, 0.637] | 30,285 | 26,426 |
| Balanced accuracy at the threshold | 0.500 [0.498, 0.501] | 30,285 | 26,426 |
| ECE | 0.490 [0.484, 0.495] | 30,285 | 26,426 |
| Brier score | 0.489 [0.484, 0.494] | 30,285 | 26,426 |
| Threshold | 0.075 [0.068, 0.085] | 15,144 | 15,144 |
| ROC-AUC, aigi-26 | 0.620 [0.599, 0.639] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.510 [0.489, 0.530] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.351 [0.331, 0.371] | 3,000 | 3,000 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 0.0 [0.0, 0.0] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 0.4 [0.0, 1.0] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 0.4 [0.0, 1.1] | 467 | 461 |  |
| firefly (seen) | family | TPR | 0.0 [0.0, 0.8] | 383 | 383 |  |
| flux (seen) | family | TPR | 1.8 [0.9, 2.9] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 0.0 [0.0, 1.8] | 132 | 132 |  |
| glide (seen) | family | TPR | 19.7 [13.3, 27.9] | 183 | 183 |  |
| got (seen) | family | TPR | 0.0 [0.0, 0.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 0.5 [0.2, 0.9] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 1.1 [0.0, 3.5] | 94 | 94 |  |
| hidream (seen) | family | TPR | 2.1 [0.0, 7.0] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 0.2 [0.0, 1.0] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 1.7 [0.6, 2.8] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 4.0 [1.6, 7.6] | 250 | 250 |  |
| imagen (seen) | family | TPR | 1.3 [0.3, 2.5] | 388 | 388 |  |
| infinity (seen) | family | TPR | 0.0 [0.0, 0.0] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 0.0 [0.0, 0.7] | 404 | 404 |  |
| lumina (seen) | family | TPR | 1.0 [0.0, 2.4] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 0.8 [0.3, 1.5] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 0.8 [0.3, 1.4] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 1.0 [0.0, 3.1] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 0.0 [0.0, 0.0] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 0.5 [0.0, 1.5] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 0.1 [0.0, 0.4] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 0.3 [0.0, 0.7] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 0.8 [0.0, 2.1] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 0.3 [0.0, 0.9] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 0.5 [0.0, 1.2] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 0.4 [0.0, 1.5] | 261 | 261 |  |
| z-image (seen) | family | TPR | 0.0 [0.0, 0.0] | 413 | 413 |  |
| seen fake | role | TPR | 1.5 [1.0, 2.0] | 6,495 | 4,388 | yes |
| unseen fake | role | TPR | 0.5 [0.3, 0.7] | 8,646 | 7,371 | yes |
| seen real | role | FPR | 1.3 [1.2, 1.4] | 8,754 | 8,754 | yes |
| unseen real | role | FPR | 0.6 [0.4, 0.8] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 0.6 [0.4, 0.8] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.1 [0.0, 0.1] | 6,333 | 6,333 | yes |
| laion (seen) | source | FPR | 4.8 [4.2, 5.2] | 2,301 | 2,301 | yes |
| raise (seen) | source | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 0.3 [0.0, 0.9] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 0.9 [0.5, 1.5] | 2,100 | 2,100 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 1.2 [0.6, 1.9] | 1,400 | 1,400 | yes |
| human-art (wikiart) | hard-negative | FPR | 0.3 [0.0, 1.0] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 0.3 [0.0, 1.1] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 0.2 [0.0, 0.7] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 1.0 [0.0, 4.8] | 100 | 100 |  |
| render | hard-negative | FPR | 17.4 [13.9, 21.7] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.9 [0.3, 2.0] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 15.6 [12.4, 18.9] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 50.5 [44.3, 56.9] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 3.3 [1.9, 4.9] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 0.7 [0.3, 1.2] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 0.1 [0.0, 0.4] | 1,500 | 1,500 | yes |
| aigi-26 real | reference | FPR | 0.1 [0.0, 0.3] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 0.9 [0.4, 1.5] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 0.6 [0.2, 1.0] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 1.9 [1.0, 2.9] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 0.2 [0.0, 0.9] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 0.0 [0.0, 0.0] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 0.6 [0.4, 0.9] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 0.1 [0.0, 0.4] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 2.5 [1.8, 3.6] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 1.2 [0.4, 2.3] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 0.5 [0.3, 0.8] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 4.8 [4.2, 5.2] | 2,301 | 2,301 | yes |
| genimage-sd14-test real | dataset | FPR | 0.1 [0.0, 0.3] | 1,037 | 1,037 | yes |
| openfake-core-v2 real | dataset | FPR | 0.3 [0.3, 0.4] | 11,686 | 11,686 | yes |
| raise-1k real | dataset | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
