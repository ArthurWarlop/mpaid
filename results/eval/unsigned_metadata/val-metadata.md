## unsigned_metadata: val, metadata track

Benchmark 2.0.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 8.7 [8.4, 9.0] | 30,144 | 26,379 |
| Macro TPR at 1% FPR, seen families, % | 9.4 [8.9, 9.9] | 21,592 | 19,485 |
| Macro TPR at 1% FPR, unseen families, % | 7.8 [7.4, 8.2] | 23,696 | 22,515 |
| Macro TPR at 0.1% FPR, % | 8.7 [8.4, 9.0] | 30,144 | 26,379 |
| ROC-AUC (main pool) | 0.542 [0.540, 0.545] | 30,285 | 26,426 |
| Balanced accuracy at the threshold | 0.542 [0.540, 0.545] | 30,285 | 26,426 |
| ECE | 0.023 [0.017, 0.029] | 30,285 | 26,426 |
| Brier score | 0.240 [0.239, 0.240] | 30,285 | 26,426 |
| Threshold | 0.500 [0.500, 0.500] | 15,144 | 15,144 |
| ROC-AUC, aigi-26 | 0.500 [0.500, 0.500] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.500 [0.500, 0.500] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.501 [0.500, 0.503] | 3,000 | 3,000 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 0.0 [0.0, 0.0] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 0.0 [0.0, 0.0] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 76.0 [72.3, 80.0] | 467 | 461 |  |
| firefly (seen) | family | TPR | 0.0 [0.0, 0.0] | 383 | 383 |  |
| flux (seen) | family | TPR | 0.2 [0.0, 0.5] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 0.0 [0.0, 0.0] | 132 | 132 |  |
| glide (seen) | family | TPR | 0.0 [0.0, 0.0] | 183 | 183 |  |
| got (seen) | family | TPR | 0.0 [0.0, 0.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 10.8 [9.5, 12.2] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 0.0 [0.0, 0.0] | 94 | 94 |  |
| hidream (seen) | family | TPR | 0.0 [0.0, 0.0] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 0.0 [0.0, 0.0] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 5.7 [4.0, 7.7] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 83.2 [78.3, 87.6] | 250 | 250 |  |
| imagen (seen) | family | TPR | 1.5 [0.5, 3.0] | 388 | 388 |  |
| infinity (seen) | family | TPR | 0.0 [0.0, 0.0] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 0.0 [0.0, 0.0] | 404 | 404 |  |
| lumina (seen) | family | TPR | 0.0 [0.0, 0.0] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 28.5 [25.6, 31.4] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 0.6 [0.3, 0.9] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 0.0 [0.0, 0.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 0.0 [0.0, 0.0] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 0.0 [0.0, 0.0] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 0.0 [0.0, 0.0] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 13.0 [10.5, 15.5] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 1.2 [0.0, 2.8] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 0.0 [0.0, 0.0] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 0.0 [0.0, 0.0] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 0.0 [0.0, 0.0] | 261 | 261 |  |
| z-image (seen) | family | TPR | 21.5 [17.6, 25.6] | 413 | 413 |  |
| seen fake | role | TPR | 9.2 [8.5, 9.9] | 6,495 | 4,388 | yes |
| unseen fake | role | TPR | 7.8 [7.2, 8.4] | 8,646 | 7,371 | yes |
| seen real | role | FPR | 0.0 [0.0, 0.0] | 8,754 | 8,754 | yes |
| unseen real | role | FPR | 0.0 [0.0, 0.0] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 0.0 [0.0, 0.0] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.0 [0.0, 0.0] | 6,333 | 6,333 | yes |
| laion (seen) | source | FPR | 0.0 [0.0, 0.0] | 2,301 | 2,301 | yes |
| raise (seen) | source | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 0.0 [0.0, 0.0] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 0.0 [0.0, 0.0] | 2,100 | 2,100 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 0.0 [0.0, 0.0] | 1,400 | 1,400 | yes |
| human-art (wikiart) | hard-negative | FPR | 0.0 [0.0, 0.0] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 0.0 [0.0, 0.0] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 0.0 [0.0, 0.0] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 0.0 [0.0, 0.0] | 100 | 100 |  |
| render | hard-negative | FPR | 0.0 [0.0, 0.0] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.0 [0.0, 0.0] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.0 [0.0, 0.0] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 0.0 [0.0, 0.0] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 0.0 [0.0, 0.0] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 0.3 [0.1, 0.5] | 1,500 | 1,500 | yes |
| aigi-26 real | reference | FPR | 0.0 [0.0, 0.0] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 0.0 [0.0, 0.0] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 0.0 [0.0, 0.0] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 0.0 [0.0, 0.0] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 0.0 [0.0, 0.0] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 0.0 [0.0, 0.0] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 23.4 [22.1, 24.7] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 5.1 [3.7, 6.9] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 0.5 [0.2, 0.8] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 0.0 [0.0, 0.0] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 0.0 [0.0, 0.0] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 0.0 [0.0, 0.0] | 2,301 | 2,301 | yes |
| genimage-sd14-test real | dataset | FPR | 0.0 [0.0, 0.0] | 1,037 | 1,037 | yes |
| openfake-core-v2 real | dataset | FPR | 0.0 [0.0, 0.0] | 11,686 | 11,686 | yes |
| raise-1k real | dataset | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
