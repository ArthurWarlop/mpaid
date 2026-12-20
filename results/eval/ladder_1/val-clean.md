## ladder_1: val, clean track

Benchmark 2.2.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 27.3 [25.2, 29.6] | 29,175 | 25,593 |
| Macro TPR at 1% FPR, seen families, % | 31.4 [28.8, 34.3] | 20,625 | 18,701 |
| Macro TPR at 1% FPR, unseen families, % | 22.8 [20.7, 25.2] | 22,910 | 21,729 |
| Macro TPR at 0.1% FPR, % | 9.9 [7.2, 12.0] | 29,175 | 25,593 |
| ROC-AUC (main pool) | 0.785 [0.780, 0.791] | 29,316 | 25,640 |
| Balanced accuracy at the threshold | 0.591 [0.584, 0.601] | 29,316 | 25,640 |
| ECE | 0.160 [0.155, 0.165] | 29,316 | 25,640 |
| Brier score | 0.220 [0.218, 0.223] | 29,316 | 25,640 |
| Threshold | 0.605 [0.594, 0.615] | 14,360 | 14,360 |
| ROC-AUC, aigi-26 | 0.648 [0.629, 0.668] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.679 [0.659, 0.699] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.706 [0.685, 0.725] | 2,740 | 2,740 |

Tri-state verdicts on the main pool, from the fusion's own thresholds:

| Verdict metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| Coverage (not inconclusive), % | 9.3 [9.0, 9.7] | 29,316 | 25,640 |
| Accuracy on decided images, % | 86.0 [84.7, 87.3] | 2,741 | 2,717 |
| Fakes called AI, % | 0.1 [0.1, 0.2] | 14,956 | 11,280 |
| Real images called AI, % | 0.0 [0.0, 0.0] | 14,360 | 14,360 |
| Fakes called real, % | 2.6 [2.3, 2.8] | 14,956 | 11,280 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 17.7 [11.9, 25.0] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 23.0 [20.1, 26.4] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 27.0 [23.2, 31.6] | 467 | 461 |  |
| firefly (seen) | family | TPR | 18.3 [14.2, 22.9] | 383 | 383 |  |
| flux (seen) | family | TPR | 21.6 [19.0, 24.9] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 15.9 [9.8, 23.0] | 132 | 132 |  |
| got (seen) | family | TPR | 78.1 [69.3, 86.2] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 15.7 [13.6, 18.2] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 14.9 [7.1, 22.5] | 94 | 94 |  |
| hidream (seen) | family | TPR | 51.1 [37.3, 65.6] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 39.3 [34.4, 44.6] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 12.7 [10.1, 16.6] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 32.8 [26.4, 39.6] | 250 | 250 |  |
| imagen (seen) | family | TPR | 19.3 [15.2, 23.3] | 388 | 388 |  |
| infinity (seen) | family | TPR | 33.3 [23.7, 42.2] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 11.4 [7.9, 15.2] | 404 | 404 |  |
| lumina (seen) | family | TPR | 44.6 [37.8, 51.3] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 15.7 [13.2, 19.1] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 8.6 [7.3, 10.2] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 49.5 [40.5, 60.4] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 69.5 [59.1, 78.4] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 42.9 [37.2, 48.8] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 12.9 [10.4, 15.4] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 15.2 [12.0, 18.7] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 28.2 [22.6, 35.1] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 7.4 [5.8, 9.1] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 26.2 [22.6, 30.7] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 34.9 [28.6, 41.6] | 261 | 261 |  |
| z-image (seen) | family | TPR | 14.3 [10.6, 18.0] | 413 | 413 |  |
| seen fake | role | TPR | 20.8 [19.1, 22.9] | 6,312 | 4,388 | yes |
| unseen fake | role | TPR | 18.1 [16.5, 20.0] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 1.3 [1.1, 1.4] | 7,970 | 7,970 | yes |
| unseen real | role | FPR | 0.6 [0.5, 0.8] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 0.6 [0.5, 0.8] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 1.1 [0.9, 1.3] | 5,754 | 5,754 | yes |
| laion (seen) | source | FPR | 2.0 [1.4, 2.4] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 0.3 [0.0, 0.8] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 1.6 [1.1, 2.2] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 1.7 [0.9, 2.4] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 1.6 [0.7, 2.5] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 0.2 [0.0, 0.7] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 0.0 [0.0, 0.0] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 1.0 [0.0, 4.4] | 100 | 100 |  |
| render | hard-negative | FPR | 0.7 [0.3, 1.8] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 1.3 [0.5, 2.2] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 1.7 [0.8, 3.0] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 18.0 [15.9, 21.4] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 19.4 [17.0, 22.5] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 14.1 [12.0, 16.6] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 5.3 [4.1, 6.9] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 4.8 [3.7, 6.2] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 1.4 [0.9, 2.3] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 23.7 [21.4, 26.6] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 57.1 [50.8, 63.1] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 4.8 [2.2, 7.8] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 20.9 [19.2, 23.1] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 17.4 [14.4, 20.6] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 11.1 [9.4, 13.3] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 4.7 [3.3, 6.5] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 18.3 [16.4, 20.6] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 2.0 [1.4, 2.4] | 2,096 | 2,096 | yes |
| genimage-sd14-test real | dataset | FPR | 0.8 [0.3, 1.4] | 1,002 | 1,002 | yes |
| openfake-core-v2 real | dataset | FPR | 0.8 [0.8, 1.0] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
