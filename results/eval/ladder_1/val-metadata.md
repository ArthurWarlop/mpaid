## ladder_1: val, metadata track

Benchmark 2.0.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 49.3 [47.3, 51.3] | 30,144 | 26,379 |
| Macro TPR at 1% FPR, seen families, % | 50.9 [48.3, 53.5] | 21,592 | 19,485 |
| Macro TPR at 1% FPR, unseen families, % | 47.6 [45.5, 49.4] | 23,696 | 22,515 |
| Macro TPR at 0.1% FPR, % | 31.0 [27.6, 34.8] | 30,144 | 26,379 |
| ROC-AUC (main pool) | 0.929 [0.926, 0.932] | 30,285 | 26,426 |
| Balanced accuracy at the threshold | 0.736 [0.727, 0.745] | 30,285 | 26,426 |
| ECE | 0.162 [0.158, 0.165] | 30,285 | 26,426 |
| Brier score | 0.139 [0.138, 0.140] | 30,285 | 26,426 |
| Threshold | 0.754 [0.749, 0.761] | 15,144 | 15,144 |
| ROC-AUC, aigi-26 | 0.710 [0.692, 0.728] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.700 [0.683, 0.719] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.795 [0.780, 0.811] | 3,000 | 3,000 |

Tri-state verdicts on the main pool, from the fusion's own thresholds:

| Verdict metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| Coverage (not inconclusive), % | 13.7 [13.3, 14.0] | 30,285 | 26,426 |
| Accuracy on decided images, % | 99.6 [99.4, 99.8] | 4,140 | 3,890 |
| Fakes called AI, % | 25.2 [24.5, 26.0] | 15,141 | 11,282 |
| Real images called AI, % | 0.1 [0.1, 0.2] | 15,144 | 15,144 |
| Fakes called real, % | 0.0 [0.0, 0.0] | 15,141 | 11,282 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 29.3 [21.1, 36.2] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 40.2 [36.6, 44.0] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 80.7 [77.3, 84.5] | 467 | 461 |  |
| firefly (seen) | family | TPR | 68.7 [63.8, 73.3] | 383 | 383 |  |
| flux (seen) | family | TPR | 45.9 [42.7, 49.7] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 58.3 [49.3, 66.4] | 132 | 132 |  |
| glide (seen) | family | TPR | 26.8 [20.0, 32.9] | 183 | 183 |  |
| got (seen) | family | TPR | 53.3 [43.7, 63.2] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 72.9 [70.5, 75.3] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 43.6 [33.0, 52.9] | 94 | 94 |  |
| hidream (seen) | family | TPR | 61.7 [47.5, 74.2] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 84.4 [80.5, 87.8] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 70.2 [65.2, 74.8] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 92.0 [88.5, 95.4] | 250 | 250 |  |
| imagen (seen) | family | TPR | 40.7 [34.5, 46.4] | 388 | 388 |  |
| infinity (seen) | family | TPR | 43.8 [33.0, 53.3] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 34.9 [30.1, 39.7] | 404 | 404 |  |
| lumina (seen) | family | TPR | 64.1 [57.1, 71.2] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 50.8 [47.6, 54.3] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 27.8 [25.1, 30.7] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 20.0 [12.5, 27.8] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 58.1 [47.6, 68.2] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 95.4 [93.3, 97.3] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 7.6 [5.6, 10.0] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 30.7 [27.0, 34.3] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 36.9 [31.1, 44.1] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 43.1 [39.2, 47.9] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 23.9 [19.2, 27.5] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 36.0 [29.9, 41.8] | 261 | 261 |  |
| z-image (seen) | family | TPR | 45.3 [39.5, 50.1] | 413 | 413 |  |
| seen fake | role | TPR | 50.4 [48.2, 52.8] | 6,495 | 4,388 | yes |
| unseen fake | role | TPR | 46.6 [44.8, 48.4] | 8,646 | 7,371 | yes |
| seen real | role | FPR | 1.5 [1.4, 1.6] | 8,754 | 8,754 | yes |
| unseen real | role | FPR | 0.4 [0.2, 0.5] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 0.4 [0.2, 0.5] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 1.4 [1.2, 1.6] | 6,333 | 6,333 | yes |
| laion (seen) | source | FPR | 1.6 [1.1, 2.0] | 2,301 | 2,301 | yes |
| raise (seen) | source | FPR | 3.3 [0.8, 7.0] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 1.0 [0.3, 1.8] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 1.3 [0.8, 1.8] | 2,100 | 2,100 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 0.9 [0.4, 1.5] | 1,400 | 1,400 | yes |
| human-art (wikiart) | hard-negative | FPR | 2.0 [1.0, 3.1] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 0.3 [0.0, 0.9] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 0.4 [0.0, 1.1] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 0.0 [0.0, 0.0] | 100 | 100 |  |
| render | hard-negative | FPR | 2.4 [1.5, 3.7] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.8 [0.1, 1.5] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.8 [0.2, 1.5] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 14.5 [11.8, 17.3] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 20.8 [18.0, 24.0] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 30.2 [27.8, 33.0] | 1,500 | 1,500 | yes |
| aigi-26 real | reference | FPR | 1.9 [1.1, 2.6] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 5.3 [3.9, 6.6] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 1.3 [0.7, 2.0] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 60.9 [58.3, 64.2] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 44.0 [38.2, 49.9] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 40.8 [35.2, 49.6] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 51.1 [48.9, 52.7] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 67.5 [64.1, 70.9] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 43.0 [39.8, 46.3] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 18.6 [15.7, 22.4] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 46.7 [44.5, 49.0] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 1.6 [1.1, 2.0] | 2,301 | 2,301 | yes |
| genimage-sd14-test real | dataset | FPR | 0.8 [0.3, 1.3] | 1,037 | 1,037 | yes |
| openfake-core-v2 real | dataset | FPR | 0.9 [0.8, 1.0] | 11,686 | 11,686 | yes |
| raise-1k real | dataset | FPR | 3.3 [0.8, 7.0] | 120 | 120 |  |
