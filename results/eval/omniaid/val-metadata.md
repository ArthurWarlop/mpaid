## omniaid: val, metadata track

Benchmark 2.0.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images. Excluded (contamination): genimage-sd14-test.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 45.8 [42.6, 47.7] | 28,857 | 25,092 |
| Macro TPR at 1% FPR, seen families, % | 45.2 [41.7, 47.7] | 20,305 | 18,198 |
| Macro TPR at 1% FPR, unseen families, % | 46.4 [43.5, 48.5] | 22,659 | 21,478 |
| Macro TPR at 0.1% FPR, % | 18.8 [11.6, 23.3] | 28,857 | 25,092 |
| ROC-AUC (main pool) | 0.910 [0.906, 0.913] | 28,998 | 25,139 |
| Balanced accuracy at the threshold | 0.711 [0.697, 0.720] | 28,998 | 25,139 |
| ECE | 0.165 [0.161, 0.169] | 28,998 | 25,139 |
| Brier score | 0.155 [0.153, 0.158] | 28,998 | 25,139 |
| Threshold | 0.687 [0.670, 0.710] | 14,107 | 14,107 |
| ROC-AUC, aigi-26 | 0.794 [0.778, 0.811] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.739 [0.723, 0.756] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.803 [0.787, 0.817] | 3,000 | 3,000 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 33.3 [25.6, 41.2] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 74.4 [71.0, 77.5] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 43.9 [38.6, 48.5] | 467 | 461 |  |
| firefly (seen) | family | TPR | 19.1 [15.3, 23.3] | 383 | 383 |  |
| flux (seen) | family | TPR | 48.8 [45.4, 52.1] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 45.5 [36.4, 55.5] | 132 | 132 |  |
| glide (seen) | family | TPR | 57.4 [49.4, 65.1] | 183 | 183 |  |
| got (seen) | family | TPR | 20.0 [10.9, 31.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 31.7 [27.9, 34.5] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 45.7 [36.6, 59.6] | 94 | 94 |  |
| hidream (seen) | family | TPR | 74.5 [58.8, 88.1] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 82.2 [77.6, 86.0] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 35.7 [30.5, 40.3] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 41.6 [34.7, 47.4] | 250 | 250 |  |
| imagen (seen) | family | TPR | 25.5 [20.5, 31.4] | 388 | 388 |  |
| infinity (seen) | family | TPR | 37.1 [25.2, 45.5] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 38.4 [33.2, 43.2] | 404 | 404 |  |
| lumina (seen) | family | TPR | 78.5 [72.1, 83.7] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 40.4 [35.7, 44.3] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 29.1 [26.1, 32.2] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 47.6 [36.6, 57.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 25.7 [17.5, 33.7] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 82.0 [76.7, 85.8] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 27.4 [23.0, 31.2] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 23.9 [19.5, 27.0] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 37.6 [29.9, 43.6] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 72.7 [68.4, 76.5] | 732 | 183 | yes |
| veo (unseen) | family | TPR | 50.5 [46.0, 55.4] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 78.2 [72.4, 83.6] | 261 | 261 |  |
| z-image (seen) | family | TPR | 53.0 [47.8, 58.3] | 413 | 413 |  |
| seen fake | role | TPR | 49.2 [46.2, 51.2] | 6,245 | 4,138 | yes |
| unseen fake | role | TPR | 38.8 [35.9, 40.8] | 8,646 | 7,371 | yes |
| seen real | role | FPR | 1.7 [1.6, 1.8] | 7,717 | 7,717 | yes |
| unseen real | role | FPR | 0.1 [0.1, 0.3] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 0.1 [0.1, 0.3] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.3 [0.2, 0.5] | 5,296 | 5,296 | yes |
| laion (seen) | source | FPR | 4.8 [4.3, 5.2] | 2,301 | 2,301 | yes |
| raise (seen) | source | FPR | 3.3 [0.8, 7.1] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 0.0 [0.0, 0.0] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 6.4 [5.2, 7.9] | 2,100 | 2,100 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 7.1 [5.6, 8.9] | 1,400 | 1,400 | yes |
| human-art (wikiart) | hard-negative | FPR | 5.1 [3.5, 6.8] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 0.5 [0.0, 1.2] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 0.6 [0.0, 1.4] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 0.0 [0.0, 0.0] | 100 | 100 |  |
| render | hard-negative | FPR | 3.8 [2.3, 5.3] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.8 [0.2, 1.5] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 6.5 [4.7, 8.3] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 4.9 [2.9, 6.8] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 49.7 [46.1, 52.5] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 30.1 [27.0, 32.9] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 35.6 [32.9, 38.9] | 1,500 | 1,500 | yes |
| aigi-26 real | reference | FPR | 7.7 [5.8, 9.8] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 7.0 [5.4, 8.6] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 1.8 [1.1, 2.5] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 63.1 [59.8, 65.9] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 28.6 [21.7, 33.8] | 525 | 105 | yes |
| openfake-core-v2 fake | dataset | TPR | 40.1 [37.0, 42.4] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 29.0 [24.5, 32.7] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 61.1 [57.5, 64.3] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 30.4 [26.9, 34.5] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 39.6 [36.5, 41.8] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 4.8 [4.3, 5.2] | 2,301 | 2,301 | yes |
| openfake-core-v2 real | dataset | FPR | 0.2 [0.1, 0.3] | 11,686 | 11,686 | yes |
| raise-1k real | dataset | FPR | 3.3 [0.8, 7.1] | 120 | 120 |  |
