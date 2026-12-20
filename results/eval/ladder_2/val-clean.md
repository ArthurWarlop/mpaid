## ladder_2: val, clean track

Benchmark 2.2.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 36.7 [35.2, 38.3] | 29,175 | 25,593 |
| Macro TPR at 1% FPR, seen families, % | 49.6 [47.8, 51.4] | 20,625 | 18,701 |
| Macro TPR at 1% FPR, unseen families, % | 22.7 [21.0, 24.5] | 22,910 | 21,729 |
| Macro TPR at 0.1% FPR, % | 21.7 [19.1, 23.9] | 29,175 | 25,593 |
| ROC-AUC (main pool) | 0.810 [0.805, 0.815] | 29,316 | 25,640 |
| Balanced accuracy at the threshold | 0.620 [0.614, 0.627] | 29,316 | 25,640 |
| ECE | 0.099 [0.095, 0.104] | 29,316 | 25,640 |
| Brier score | 0.187 [0.185, 0.190] | 29,316 | 25,640 |
| Threshold | 0.793 [0.781, 0.803] | 14,360 | 14,360 |
| ROC-AUC, aigi-26 | 0.758 [0.740, 0.776] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.752 [0.736, 0.770] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.737 [0.717, 0.754] | 2,740 | 2,740 |

Tri-state verdicts on the main pool, from the fusion's own thresholds:

| Verdict metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| Coverage (not inconclusive), % | 11.1 [10.7, 11.5] | 29,316 | 25,640 |
| Accuracy on decided images, % | 88.3 [87.1, 89.4] | 3,259 | 3,168 |
| Fakes called AI, % | 4.7 [4.4, 5.1] | 14,956 | 11,280 |
| Real images called AI, % | 0.0 [0.0, 0.0] | 14,360 | 14,360 |
| Fakes called real, % | 2.5 [2.3, 2.8] | 14,956 | 11,280 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 31.3 [24.0, 38.0] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 40.2 [36.4, 44.1] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 22.1 [18.4, 25.9] | 467 | 461 |  |
| firefly (seen) | family | TPR | 28.5 [24.1, 33.3] | 383 | 383 |  |
| flux (seen) | family | TPR | 21.6 [18.7, 24.2] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 21.2 [12.4, 27.0] | 132 | 132 |  |
| got (seen) | family | TPR | 95.2 [90.9, 99.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 8.7 [7.3, 10.3] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 23.4 [15.4, 32.9] | 94 | 94 |  |
| hidream (seen) | family | TPR | 48.9 [34.0, 63.0] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 38.3 [33.9, 43.4] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 14.1 [11.4, 17.3] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 63.6 [57.5, 70.2] | 250 | 250 |  |
| imagen (seen) | family | TPR | 17.8 [13.9, 21.6] | 388 | 388 |  |
| infinity (seen) | family | TPR | 55.2 [44.8, 64.3] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 23.3 [18.9, 28.0] | 404 | 404 |  |
| lumina (seen) | family | TPR | 66.2 [58.8, 72.8] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 15.7 [13.1, 18.7] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 6.0 [5.0, 7.1] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 97.1 [94.1, 100.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 94.3 [88.8, 98.1] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 34.3 [29.7, 39.3] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 15.8 [13.3, 19.0] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 18.4 [15.3, 21.4] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 13.3 [9.1, 18.0] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 73.1 [69.7, 76.2] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 24.6 [20.7, 28.5] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 38.3 [32.7, 45.7] | 261 | 261 |  |
| z-image (seen) | family | TPR | 11.9 [8.9, 14.9] | 413 | 413 |  |
| seen fake | role | TPR | 37.3 [35.5, 39.1] | 6,312 | 4,388 | yes |
| unseen fake | role | TPR | 16.1 [15.0, 17.5] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 0.7 [0.6, 0.9] | 7,970 | 7,970 | yes |
| unseen real | role | FPR | 1.3 [1.1, 1.5] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.3 [1.1, 1.5] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.9 [0.7, 1.1] | 5,754 | 5,754 | yes |
| laion (seen) | source | FPR | 0.4 [0.1, 0.7] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 1.2 [0.4, 2.2] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 2.4 [1.6, 3.1] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 1.3 [0.6, 2.0] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 4.0 [2.5, 5.7] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 1.2 [0.5, 2.1] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 0.6 [0.0, 1.4] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 4.0 [0.9, 8.3] | 100 | 100 |  |
| render | hard-negative | FPR | 0.9 [0.3, 1.7] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 1.3 [0.5, 2.1] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.3 [0.0, 0.8] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 54.5 [52.0, 57.1] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 24.6 [22.1, 27.2] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 20.3 [17.8, 22.4] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 10.1 [8.3, 12.0] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 2.6 [1.5, 3.4] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 1.7 [1.1, 2.5] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 28.7 [26.0, 31.5] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 78.7 [74.7, 82.2] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 90.8 [87.1, 94.5] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 21.4 [19.8, 23.1] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 16.1 [13.6, 19.1] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 47.9 [45.2, 50.4] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 1.2 [0.5, 2.0] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 16.9 [15.7, 18.4] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 0.4 [0.1, 0.7] | 2,096 | 2,096 | yes |
| genimage-sd14-test real | dataset | FPR | 0.9 [0.4, 1.6] | 1,002 | 1,002 | yes |
| openfake-core-v2 real | dataset | FPR | 1.1 [1.0, 1.2] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
