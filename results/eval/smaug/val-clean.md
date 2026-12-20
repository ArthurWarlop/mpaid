## smaug: val, clean track

Benchmark 2.1.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 53.4 [51.8, 55.1] | 29,175 | 25,593 |
| Macro TPR at 1% FPR, seen families, % | 56.0 [53.9, 58.3] | 20,625 | 18,701 |
| Macro TPR at 1% FPR, unseen families, % | 50.5 [48.8, 52.3] | 22,910 | 21,729 |
| Macro TPR at 0.1% FPR, % | 43.8 [42.2, 46.3] | 29,175 | 25,593 |
| ROC-AUC (main pool) | 0.890 [0.886, 0.893] | 29,316 | 25,640 |
| Balanced accuracy at the threshold | 0.719 [0.713, 0.726] | 29,316 | 25,640 |
| ECE | 0.193 [0.189, 0.198] | 29,316 | 25,640 |
| Brier score | 0.200 [0.196, 0.205] | 29,316 | 25,640 |
| Threshold | 1.000 [1.000, 1.000] | 14,360 | 14,360 |
| ROC-AUC, aigi-26 | 0.927 [0.918, 0.935] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.861 [0.847, 0.873] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.929 [0.920, 0.938] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 61.2 [53.0, 68.8] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 51.2 [48.5, 54.1] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 62.7 [58.3, 67.3] | 467 | 461 |  |
| firefly (seen) | family | TPR | 27.9 [23.4, 32.0] | 383 | 383 |  |
| flux (seen) | family | TPR | 43.6 [40.3, 46.8] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 19.7 [13.0, 27.5] | 132 | 132 |  |
| got (seen) | family | TPR | 86.7 [80.0, 93.6] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 45.7 [43.3, 48.4] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 27.7 [18.1, 36.4] | 94 | 94 |  |
| hidream (seen) | family | TPR | 85.1 [72.9, 94.1] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 82.4 [78.2, 86.0] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 21.1 [17.8, 24.8] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 98.0 [96.4, 99.6] | 250 | 250 |  |
| imagen (seen) | family | TPR | 53.1 [47.9, 58.2] | 388 | 388 |  |
| infinity (seen) | family | TPR | 50.5 [40.0, 61.0] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 43.6 [38.8, 48.6] | 404 | 404 |  |
| lumina (seen) | family | TPR | 80.0 [73.8, 85.6] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 35.0 [31.5, 38.3] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 27.0 [24.7, 29.2] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 48.6 [38.3, 58.9] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 92.4 [86.9, 97.0] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 88.5 [85.1, 91.4] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 19.1 [16.4, 22.3] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 30.8 [27.3, 34.5] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 65.9 [59.6, 71.4] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 55.7 [52.1, 59.5] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 37.6 [33.3, 41.4] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 72.4 [66.4, 78.4] | 261 | 261 |  |
| z-image (seen) | family | TPR | 40.7 [35.6, 45.3] | 413 | 413 |  |
| seen fake | role | TPR | 47.8 [46.3, 49.6] | 6,312 | 4,388 | yes |
| unseen fake | role | TPR | 42.7 [41.4, 44.1] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 0.2 [0.1, 0.4] | 7,970 | 7,970 | yes |
| unseen real | role | FPR | 1.9 [1.8, 2.1] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.9 [1.8, 2.1] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.3 [0.2, 0.5] | 5,754 | 5,754 | yes |
| laion (seen) | source | FPR | 0.0 [0.0, 0.1] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 0.5 [0.0, 1.1] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 2.7 [1.8, 3.5] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 1.8 [1.0, 2.6] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 4.1 [2.4, 5.6] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 0.9 [0.2, 1.8] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 0.8 [0.2, 1.8] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 1.0 [0.0, 3.4] | 100 | 100 |  |
| render | hard-negative | FPR | 0.4 [0.0, 0.8] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.4 [0.0, 0.9] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.0 [0.0, 0.0] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 45.4 [42.7, 48.3] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 32.9 [30.2, 35.4] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 43.5 [40.6, 46.7] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 0.1 [0.0, 0.4] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 1.5 [0.9, 2.2] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 0.3 [0.1, 0.6] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 46.8 [44.1, 49.3] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 71.6 [66.9, 77.1] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 58.8 [52.4, 65.3] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 47.3 [45.6, 49.1] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 37.5 [34.0, 41.3] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 43.0 [40.4, 45.6] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 21.3 [18.2, 24.4] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 44.7 [42.9, 46.6] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 0.0 [0.0, 0.1] | 2,096 | 2,096 | yes |
| genimage-sd14-test real | dataset | FPR | 0.3 [0.0, 0.6] | 1,002 | 1,002 | yes |
| openfake-core-v2 real | dataset | FPR | 1.2 [1.2, 1.3] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
