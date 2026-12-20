## stacker: val, robust track

Benchmark 2.1.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images. Excluded (contamination): genimage-sd14-test.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 49.3 [47.1, 50.9] | 27,923 | 24,341 |
| Macro TPR at 1% FPR, seen families, % | 54.6 [52.0, 56.7] | 19,373 | 17,449 |
| Macro TPR at 1% FPR, unseen families, % | 43.6 [41.3, 45.5] | 21,908 | 20,727 |
| Macro TPR at 0.1% FPR, % | 28.1 [23.2, 34.8] | 27,923 | 24,341 |
| ROC-AUC (main pool) | 0.828 [0.822, 0.833] | 28,064 | 24,388 |
| Balanced accuracy at the threshold | 0.706 [0.696, 0.714] | 28,064 | 24,388 |
| ECE | 0.047 [0.043, 0.051] | 28,064 | 24,388 |
| Brier score | 0.161 [0.158, 0.164] | 28,064 | 24,388 |
| Threshold | 0.890 [0.875, 0.908] | 13,358 | 13,358 |
| ROC-AUC, aigi-26 | 0.847 [0.831, 0.862] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.757 [0.739, 0.772] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.837 [0.821, 0.853] | 2,740 | 2,740 |

Tri-state verdicts on the main pool, from the fusion's own thresholds:

| Verdict metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| Coverage (not inconclusive), % | 7.0 [6.7, 7.4] | 28,064 | 24,388 |
| Accuracy on decided images, % | 96.7 [95.9, 97.5] | 1,976 | 1,543 |
| Fakes called AI, % | 12.9 [12.3, 13.5] | 14,706 | 11,030 |
| Real images called AI, % | 0.4 [0.3, 0.6] | 13,358 | 13,358 |
| Fakes called real, % | 0.0 [0.0, 0.1] | 14,706 | 11,030 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 29.9 [22.5, 36.9] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 54.5 [51.4, 57.8] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 62.5 [58.0, 66.8] | 467 | 461 |  |
| firefly (seen) | family | TPR | 42.0 [36.9, 46.9] | 383 | 383 |  |
| flux (seen) | family | TPR | 32.4 [29.1, 35.3] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 25.0 [17.7, 32.6] | 132 | 132 |  |
| got (seen) | family | TPR | 77.1 [68.6, 84.6] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 47.6 [44.1, 50.3] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 22.3 [14.5, 31.1] | 94 | 94 |  |
| hidream (seen) | family | TPR | 68.1 [53.7, 81.3] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 74.6 [69.7, 78.8] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 25.3 [21.1, 29.2] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 62.4 [55.1, 68.8] | 250 | 250 |  |
| imagen (seen) | family | TPR | 39.7 [34.5, 44.8] | 388 | 388 |  |
| infinity (seen) | family | TPR | 55.2 [44.0, 65.3] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 43.8 [38.9, 49.1] | 404 | 404 |  |
| lumina (seen) | family | TPR | 70.3 [63.4, 76.2] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 39.8 [35.8, 44.0] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 19.9 [17.7, 22.0] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 82.9 [74.3, 89.5] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 88.6 [81.7, 93.9] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 62.5 [56.5, 67.2] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 30.7 [26.9, 33.9] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 29.6 [25.5, 33.4] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 32.5 [25.7, 39.9] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 70.1 [66.0, 73.5] | 732 | 183 | yes |
| veo (unseen) | family | TPR | 40.9 [36.5, 45.2] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 67.0 [60.6, 72.7] | 261 | 261 |  |
| z-image (seen) | family | TPR | 24.2 [20.2, 28.4] | 413 | 413 |  |
| seen fake | role | TPR | 46.3 [44.0, 48.2] | 6,062 | 4,138 | yes |
| unseen fake | role | TPR | 39.4 [37.2, 41.1] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 0.7 [0.5, 0.9] | 6,968 | 6,968 | yes |
| unseen real | role | FPR | 1.3 [1.1, 1.5] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.3 [1.1, 1.5] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.7 [0.5, 0.9] | 4,752 | 4,752 | yes |
| laion (seen) | source | FPR | 0.7 [0.4, 1.1] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 2.3 [1.2, 3.6] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 3.0 [2.1, 3.9] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 2.8 [1.9, 3.8] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 3.1 [1.8, 4.5] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 1.4 [0.4, 2.2] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 1.7 [0.4, 2.7] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 0.0 [0.0, 0.0] | 100 | 100 |  |
| render | hard-negative | FPR | 0.4 [0.0, 0.8] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 1.9 [1.0, 3.1] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.6 [0.1, 1.2] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 55.9 [52.6, 59.1] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 41.6 [38.4, 44.7] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 51.2 [47.4, 54.0] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 2.0 [1.3, 2.8] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 3.7 [2.6, 4.8] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 2.7 [1.7, 3.5] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 43.7 [40.8, 46.4] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 69.3 [64.3, 73.7] | 525 | 105 | yes |
| openfake-core-v2 fake | dataset | TPR | 43.0 [40.6, 45.1] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 34.0 [30.2, 37.8] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 57.4 [54.3, 59.9] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 18.7 [15.9, 21.6] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 39.4 [36.6, 41.4] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 0.7 [0.4, 1.1] | 2,096 | 2,096 | yes |
| openfake-core-v2 real | dataset | FPR | 1.1 [1.0, 1.1] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
| 1 JPEG | degradation | TPR | 44.1 [41.8, 46.0] | 4,922 | 4,192 | yes |
| 2 JPEG | degradation | TPR | 41.2 [39.1, 43.1] | 4,845 | 4,165 | yes |
| 3 JPEG | degradation | TPR | 41.4 [38.9, 43.3] | 4,939 | 4,266 | yes |
| blur | degradation | TPR | 46.5 [43.6, 48.6] | 3,722 | 3,287 | yes |
| color | degradation | TPR | 41.8 [39.4, 43.7] | 5,844 | 4,911 | yes |
| crop | degradation | TPR | 38.9 [36.2, 40.8] | 4,370 | 3,816 | yes |
| last JPEG q50-64 | degradation | TPR | 37.7 [35.4, 39.6] | 4,775 | 4,117 | yes |
| last JPEG q65-79 | degradation | TPR | 41.2 [38.7, 43.2] | 4,722 | 4,055 | yes |
| last JPEG q80-95 | degradation | TPR | 47.3 [45.1, 49.3] | 5,209 | 4,436 | yes |
| noise | degradation | TPR | 42.1 [39.6, 44.0] | 4,442 | 3,872 | yes |
| resize | degradation | TPR | 37.6 [35.6, 39.4] | 5,802 | 4,910 | yes |
| screenshot | degradation | TPR | 35.1 [32.0, 37.6] | 1,464 | 1,389 | yes |
| sharpen | degradation | TPR | 33.1 [30.1, 36.1] | 1,581 | 1,492 | yes |
| 1 JPEG | degradation | FPR | 1.2 [1.0, 1.5] | 4,438 | 4,438 | yes |
| 2 JPEG | degradation | FPR | 0.8 [0.6, 1.1] | 4,496 | 4,496 | yes |
| 3 JPEG | degradation | FPR | 0.9 [0.7, 1.2] | 4,424 | 4,424 | yes |
| blur | degradation | FPR | 1.8 [1.5, 2.2] | 3,303 | 3,303 | yes |
| color | degradation | FPR | 1.1 [0.9, 1.4] | 5,276 | 5,276 | yes |
| crop | degradation | FPR | 0.8 [0.6, 1.0] | 4,110 | 4,110 | yes |
| last JPEG q50-64 | degradation | FPR | 0.5 [0.3, 0.7] | 4,335 | 4,335 | yes |
| last JPEG q65-79 | degradation | FPR | 0.9 [0.6, 1.1] | 4,377 | 4,377 | yes |
| last JPEG q80-95 | degradation | FPR | 1.6 [1.3, 1.9] | 4,646 | 4,646 | yes |
| noise | degradation | FPR | 1.2 [0.9, 1.4] | 3,969 | 3,969 | yes |
| resize | degradation | FPR | 0.7 [0.5, 0.9] | 5,443 | 5,443 | yes |
| screenshot | degradation | FPR | 0.5 [0.1, 0.9] | 1,313 | 1,313 | yes |
| sharpen | degradation | FPR | 0.2 [0.0, 0.5] | 1,505 | 1,505 | yes |
