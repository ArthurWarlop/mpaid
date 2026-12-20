## cure: val, metadata track

Benchmark 2.1.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images. Excluded (contamination): genimage-sd14-test.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 67.0 [64.4, 68.5] | 28,857 | 25,092 |
| Macro TPR at 1% FPR, seen families, % | 71.5 [68.9, 73.3] | 20,305 | 18,198 |
| Macro TPR at 1% FPR, unseen families, % | 61.8 [58.7, 63.6] | 22,659 | 21,478 |
| Macro TPR at 0.1% FPR, % | 27.6 [16.2, 36.4] | 28,857 | 25,092 |
| ROC-AUC (main pool) | 0.924 [0.920, 0.927] | 28,998 | 25,139 |
| Balanced accuracy at the threshold | 0.785 [0.770, 0.793] | 28,998 | 25,139 |
| ECE | 0.137 [0.133, 0.142] | 28,998 | 25,139 |
| Brier score | 0.140 [0.136, 0.144] | 28,998 | 25,139 |
| Threshold | 0.981 [0.975, 0.987] | 14,107 | 14,107 |
| ROC-AUC, aigi-26 | 0.930 [0.920, 0.940] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.887 [0.875, 0.899] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.893 [0.882, 0.905] | 3,000 | 3,000 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 77.6 [69.9, 83.7] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 70.9 [66.4, 74.5] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 62.7 [56.8, 67.7] | 467 | 461 |  |
| firefly (seen) | family | TPR | 51.7 [46.6, 56.8] | 383 | 383 |  |
| flux (seen) | family | TPR | 50.0 [46.2, 53.5] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 40.2 [32.5, 49.3] | 132 | 132 |  |
| glide (seen) | family | TPR | 59.6 [51.4, 66.5] | 183 | 183 |  |
| got (seen) | family | TPR | 99.0 [96.8, 100.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 54.0 [50.4, 56.3] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 41.5 [30.6, 51.4] | 94 | 94 |  |
| hidream (seen) | family | TPR | 78.7 [64.3, 89.5] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 95.1 [91.2, 96.9] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 40.6 [34.6, 44.8] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 76.4 [68.9, 81.0] | 250 | 250 |  |
| imagen (seen) | family | TPR | 51.0 [45.6, 56.1] | 388 | 388 |  |
| infinity (seen) | family | TPR | 88.6 [81.7, 94.8] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 70.0 [63.8, 74.5] | 404 | 404 |  |
| lumina (seen) | family | TPR | 88.7 [83.9, 92.9] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 63.6 [59.4, 67.0] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 31.6 [28.3, 33.9] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 92.4 [87.1, 97.3] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 99.0 [96.9, 100.0] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 92.0 [87.8, 94.6] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 42.6 [38.1, 46.2] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 47.2 [42.2, 51.1] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 45.5 [38.6, 51.7] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 95.9 [93.5, 97.5] | 732 | 183 | yes |
| veo (unseen) | family | TPR | 64.6 [59.9, 68.3] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 80.5 [73.8, 85.3] | 261 | 261 |  |
| z-image (seen) | family | TPR | 45.0 [39.1, 49.8] | 413 | 413 |  |
| seen fake | role | TPR | 64.5 [61.6, 66.6] | 6,245 | 4,138 | yes |
| unseen fake | role | TPR | 53.2 [50.2, 54.9] | 8,646 | 7,371 | yes |
| seen real | role | FPR | 0.1 [0.1, 0.2] | 7,717 | 7,717 | yes |
| unseen real | role | FPR | 2.0 [1.9, 2.1] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 2.0 [1.9, 2.1] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.0 [0.0, 0.1] | 5,296 | 5,296 | yes |
| laion (seen) | source | FPR | 0.4 [0.2, 0.7] | 2,301 | 2,301 | yes |
| raise (seen) | source | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 0.7 [0.2, 1.5] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 3.8 [2.9, 4.7] | 2,100 | 2,100 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 1.5 [0.9, 2.2] | 1,400 | 1,400 | yes |
| human-art (wikiart) | hard-negative | FPR | 8.4 [6.2, 10.4] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 0.9 [0.0, 1.8] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 0.8 [0.0, 1.7] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 1.0 [0.0, 4.3] | 100 | 100 |  |
| render | hard-negative | FPR | 0.3 [0.0, 0.7] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.3 [0.0, 0.7] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.2 [0.0, 0.5] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 53.4 [49.1, 56.8] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 56.9 [53.1, 59.7] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 52.9 [49.2, 55.9] | 1,500 | 1,500 | yes |
| aigi-26 real | reference | FPR | 1.9 [1.3, 2.6] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 3.5 [2.5, 4.5] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 2.1 [1.2, 2.9] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 64.6 [60.8, 67.5] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 90.3 [86.7, 93.4] | 525 | 105 | yes |
| openfake-core-v2 fake | dataset | TPR | 55.8 [52.6, 57.7] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 45.2 [40.2, 48.9] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 76.4 [73.9, 78.7] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 28.5 [24.4, 31.7] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 56.4 [52.8, 58.5] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 0.4 [0.2, 0.7] | 2,301 | 2,301 | yes |
| openfake-core-v2 real | dataset | FPR | 1.1 [1.1, 1.2] | 11,686 | 11,686 | yes |
| raise-1k real | dataset | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
