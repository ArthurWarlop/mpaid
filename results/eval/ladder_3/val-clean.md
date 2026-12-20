## ladder_3: val, clean track

Benchmark 2.1.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 78.6 [76.5, 81.0] | 29,175 | 25,593 |
| Macro TPR at 1% FPR, seen families, % | 82.5 [80.6, 84.8] | 20,625 | 18,701 |
| Macro TPR at 1% FPR, unseen families, % | 74.3 [71.9, 77.1] | 22,910 | 21,729 |
| Macro TPR at 0.1% FPR, % | 43.4 [39.9, 48.6] | 29,175 | 25,593 |
| ROC-AUC (main pool) | 0.973 [0.971, 0.975] | 29,316 | 25,640 |
| Balanced accuracy at the threshold | 0.850 [0.837, 0.865] | 29,316 | 25,640 |
| ECE | 0.015 [0.012, 0.018] | 29,316 | 25,640 |
| Brier score | 0.061 [0.059, 0.063] | 29,316 | 25,640 |
| Threshold | 0.961 [0.953, 0.965] | 14,360 | 14,360 |
| ROC-AUC, aigi-26 | 0.943 [0.935, 0.952] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.905 [0.894, 0.916] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.933 [0.923, 0.942] | 2,740 | 2,740 |

Tri-state verdicts on the main pool, from the fusion's own thresholds:

| Verdict metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| Coverage (not inconclusive), % | 43.9 [43.3, 44.5] | 29,316 | 25,640 |
| Accuracy on decided images, % | 97.4 [97.2, 97.7] | 12,869 | 12,476 |
| Fakes called AI, % | 15.7 [15.0, 16.3] | 14,956 | 11,280 |
| Real images called AI, % | 0.0 [0.0, 0.0] | 14,360 | 14,360 |
| Fakes called real, % | 2.2 [2.0, 2.4] | 14,956 | 11,280 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 83.0 [76.6, 89.5] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 72.2 [68.3, 76.1] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 78.6 [74.1, 83.5] | 467 | 461 |  |
| firefly (seen) | family | TPR | 75.2 [70.5, 81.1] | 383 | 383 |  |
| flux (seen) | family | TPR | 68.3 [63.7, 73.2] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 64.4 [56.0, 73.6] | 132 | 132 |  |
| got (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 74.5 [71.4, 78.0] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 55.3 [46.0, 66.3] | 94 | 94 |  |
| hidream (seen) | family | TPR | 83.0 [71.4, 93.3] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 95.1 [92.7, 97.6] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 61.8 [56.9, 67.9] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 99.2 [98.0, 100.0] | 250 | 250 |  |
| imagen (seen) | family | TPR | 72.4 [67.8, 78.6] | 388 | 388 |  |
| infinity (seen) | family | TPR | 83.8 [76.9, 90.6] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 72.3 [67.5, 77.6] | 404 | 404 |  |
| lumina (seen) | family | TPR | 92.3 [88.5, 96.7] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 73.7 [68.4, 78.4] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 39.1 [35.0, 44.1] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 97.1 [93.6, 100.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 100.0 [100.0, 100.0] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 93.8 [90.5, 96.7] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 60.4 [56.5, 65.4] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 70.2 [65.6, 74.6] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 73.7 [67.9, 80.8] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 95.7 [93.4, 97.6] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 69.4 [64.8, 73.8] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 91.2 [87.1, 94.3] | 261 | 261 |  |
| z-image (seen) | family | TPR | 63.7 [57.2, 69.6] | 413 | 413 |  |
| seen fake | role | TPR | 77.4 [74.8, 80.4] | 6,312 | 4,388 | yes |
| unseen fake | role | TPR | 66.3 [63.7, 69.5] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 0.2 [0.1, 0.3] | 7,970 | 7,970 | yes |
| unseen real | role | FPR | 2.0 [1.9, 2.1] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 2.0 [1.9, 2.1] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.0 [0.0, 0.1] | 5,754 | 5,754 | yes |
| laion (seen) | source | FPR | 0.6 [0.3, 0.9] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 1.7 [0.0, 4.3] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 3.6 [2.1, 5.5] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 3.5 [2.7, 4.6] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 2.4 [1.6, 3.5] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 5.3 [3.7, 7.3] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 1.7 [0.7, 3.3] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 1.5 [0.4, 2.8] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 3.0 [0.0, 7.9] | 100 | 100 |  |
| render | hard-negative | FPR | 1.7 [0.8, 2.8] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 2.5 [1.4, 3.8] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.6 [0.1, 1.3] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 67.2 [63.6, 71.4] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 59.6 [56.6, 63.6] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 63.8 [59.4, 69.0] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 2.4 [1.6, 3.3] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 3.0 [2.1, 4.1] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 3.0 [2.2, 4.3] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 72.7 [69.5, 76.6] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 96.0 [94.5, 97.5] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 99.2 [98.3, 100.0] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 74.6 [72.0, 77.6] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 66.0 [62.0, 71.5] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 85.5 [82.5, 88.6] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 30.7 [25.5, 36.6] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 66.7 [63.7, 70.2] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 0.6 [0.3, 0.9] | 2,096 | 2,096 | yes |
| genimage-sd14-test real | dataset | FPR | 0.0 [0.0, 0.0] | 1,002 | 1,002 | yes |
| openfake-core-v2 real | dataset | FPR | 1.1 [1.1, 1.2] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 1.7 [0.0, 4.3] | 120 | 120 |  |
