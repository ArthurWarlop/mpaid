## nonescape_mini: val, metadata track

Benchmark 2.2.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 30.6 [28.4, 32.7] | 30,144 | 26,379 |
| Macro TPR at 1% FPR, seen families, % | 31.3 [28.6, 33.8] | 21,592 | 19,485 |
| Macro TPR at 1% FPR, unseen families, % | 29.8 [27.7, 32.0] | 23,696 | 22,515 |
| Macro TPR at 0.1% FPR, % | 14.2 [12.1, 16.4] | 30,144 | 26,379 |
| ROC-AUC (main pool) | 0.874 [0.870, 0.878] | 30,285 | 26,426 |
| Balanced accuracy at the threshold | 0.622 [0.613, 0.630] | 30,285 | 26,426 |
| ECE | 0.086 [0.082, 0.091] | 30,285 | 26,426 |
| Brier score | 0.154 [0.151, 0.157] | 30,285 | 26,426 |
| Threshold | 0.991 [0.989, 0.992] | 15,144 | 15,144 |
| ROC-AUC, aigi-26 | 0.682 [0.664, 0.701] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.715 [0.698, 0.734] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.747 [0.730, 0.765] | 3,000 | 3,000 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 17.7 [11.5, 23.7] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 35.8 [32.4, 38.9] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 36.4 [32.2, 41.2] | 467 | 461 |  |
| firefly (seen) | family | TPR | 28.7 [24.3, 33.5] | 383 | 383 |  |
| flux (seen) | family | TPR | 33.1 [29.4, 36.2] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 20.5 [14.0, 28.4] | 132 | 132 |  |
| glide (seen) | family | TPR | 9.3 [4.5, 13.3] | 183 | 183 |  |
| got (seen) | family | TPR | 69.5 [60.7, 78.6] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 25.8 [23.1, 28.4] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 21.3 [13.2, 29.9] | 94 | 94 |  |
| hidream (seen) | family | TPR | 55.3 [41.0, 71.1] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 54.9 [50.1, 60.7] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 20.2 [16.6, 23.8] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 39.6 [32.9, 45.9] | 250 | 250 |  |
| imagen (seen) | family | TPR | 25.0 [20.6, 30.3] | 388 | 388 |  |
| infinity (seen) | family | TPR | 19.0 [11.4, 26.7] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 17.8 [14.1, 21.5] | 404 | 404 |  |
| lumina (seen) | family | TPR | 47.7 [40.6, 54.7] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 16.8 [14.1, 19.9] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 13.8 [11.9, 15.6] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 29.5 [21.2, 39.2] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 70.5 [60.7, 81.2] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 70.2 [65.5, 75.0] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 15.2 [12.4, 17.6] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 16.4 [12.7, 19.8] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 23.9 [18.7, 30.1] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 8.0 [6.3, 10.0] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 29.5 [25.0, 33.5] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 45.6 [39.7, 52.2] | 261 | 261 |  |
| z-image (seen) | family | TPR | 16.9 [13.3, 20.8] | 413 | 413 |  |
| seen fake | role | TPR | 25.5 [23.5, 27.3] | 6,495 | 4,388 | yes |
| unseen fake | role | TPR | 25.2 [23.4, 26.9] | 8,646 | 7,371 | yes |
| seen real | role | FPR | 1.4 [1.2, 1.5] | 8,754 | 8,754 | yes |
| unseen real | role | FPR | 0.5 [0.3, 0.6] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 0.5 [0.3, 0.6] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 1.4 [1.1, 1.6] | 6,333 | 6,333 | yes |
| laion (seen) | source | FPR | 1.4 [0.9, 1.9] | 2,301 | 2,301 | yes |
| raise (seen) | source | FPR | 0.8 [0.0, 2.9] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 0.7 [0.2, 1.4] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 1.3 [0.8, 1.8] | 2,100 | 2,100 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 1.0 [0.4, 1.6] | 1,400 | 1,400 | yes |
| human-art (wikiart) | hard-negative | FPR | 1.9 [0.9, 2.9] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 0.3 [0.0, 0.9] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 0.4 [0.0, 1.1] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 0.0 [0.0, 0.0] | 100 | 100 |  |
| render | hard-negative | FPR | 1.1 [0.4, 1.9] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.3 [0.0, 0.7] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 1.1 [0.3, 2.0] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 14.7 [12.6, 17.1] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 20.7 [17.9, 24.0] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 29.9 [27.0, 32.9] | 1,500 | 1,500 | yes |
| aigi-26 real | reference | FPR | 3.0 [2.0, 3.9] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 4.2 [2.7, 5.5] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 1.7 [1.1, 2.7] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 35.2 [32.4, 37.8] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 48.6 [42.7, 54.6] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 7.6 [4.3, 11.4] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 24.9 [22.9, 26.9] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 23.7 [19.9, 27.5] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 15.8 [13.8, 18.1] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 9.3 [7.0, 11.4] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 28.5 [26.5, 30.7] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 1.4 [0.9, 1.9] | 2,301 | 2,301 | yes |
| genimage-sd14-test real | dataset | FPR | 0.9 [0.4, 1.4] | 1,037 | 1,037 | yes |
| openfake-core-v2 real | dataset | FPR | 0.9 [0.8, 1.0] | 11,686 | 11,686 | yes |
| raise-1k real | dataset | FPR | 0.8 [0.0, 2.9] | 120 | 120 |  |
