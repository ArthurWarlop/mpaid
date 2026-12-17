## omniaid: val, robust track

Benchmark 2.0.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images. Excluded (contamination): genimage-sd14-test.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 19.1 [17.3, 20.8] | 27,923 | 24,341 |
| Macro TPR at 1% FPR, seen families, % | 16.8 [14.8, 18.5] | 19,373 | 17,449 |
| Macro TPR at 1% FPR, unseen families, % | 21.6 [19.4, 23.7] | 21,908 | 20,727 |
| Macro TPR at 0.1% FPR, % | 6.2 [4.3, 8.1] | 27,923 | 24,341 |
| ROC-AUC (main pool) | 0.746 [0.740, 0.753] | 28,064 | 24,388 |
| Balanced accuracy at the threshold | 0.586 [0.579, 0.594] | 28,064 | 24,388 |
| ECE | 0.270 [0.264, 0.275] | 28,064 | 24,388 |
| Brier score | 0.276 [0.272, 0.281] | 28,064 | 24,388 |
| Threshold | 0.647 [0.628, 0.667] | 13,358 | 13,358 |
| ROC-AUC, aigi-26 | 0.693 [0.674, 0.710] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.590 [0.566, 0.610] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.677 [0.659, 0.698] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 7.5 [3.5, 12.1] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 21.3 [17.9, 24.4] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 38.5 [34.1, 43.6] | 467 | 461 |  |
| firefly (seen) | family | TPR | 12.5 [9.1, 16.3] | 383 | 383 |  |
| flux (seen) | family | TPR | 10.6 [8.5, 12.6] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 9.8 [4.1, 15.2] | 132 | 132 |  |
| got (seen) | family | TPR | 25.7 [18.1, 33.9] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 28.4 [25.8, 31.1] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 10.6 [5.0, 17.2] | 94 | 94 |  |
| hidream (seen) | family | TPR | 14.9 [5.5, 27.7] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 25.9 [21.4, 30.8] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 7.5 [5.0, 9.6] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 43.6 [36.3, 49.5] | 250 | 250 |  |
| imagen (seen) | family | TPR | 12.6 [9.2, 16.5] | 388 | 388 |  |
| infinity (seen) | family | TPR | 8.6 [3.8, 14.3] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 14.6 [11.0, 18.2] | 404 | 404 |  |
| lumina (seen) | family | TPR | 21.5 [15.5, 27.8] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 13.3 [10.8, 15.6] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 13.0 [11.3, 14.9] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 20.0 [12.6, 28.7] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 14.3 [7.8, 22.0] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 27.6 [22.6, 33.3] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 8.9 [6.6, 11.3] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 15.8 [12.9, 18.9] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 24.3 [18.9, 30.9] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 7.4 [5.3, 9.8] | 732 | 183 | yes |
| veo (unseen) | family | TPR | 24.4 [19.6, 28.7] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 42.1 [34.8, 49.0] | 261 | 261 |  |
| z-image (seen) | family | TPR | 16.2 [12.4, 19.9] | 413 | 413 |  |
| seen fake | role | TPR | 14.4 [12.8, 15.7] | 6,062 | 4,138 | yes |
| unseen fake | role | TPR | 21.0 [19.2, 22.8] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 1.3 [1.1, 1.4] | 6,968 | 6,968 | yes |
| unseen real | role | FPR | 0.7 [0.5, 0.8] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 0.7 [0.5, 0.8] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.7 [0.5, 0.9] | 4,752 | 4,752 | yes |
| laion (seen) | source | FPR | 2.7 [2.2, 3.3] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 0.8 [0.0, 3.3] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 0.3 [0.0, 0.9] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 7.5 [5.5, 9.1] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 7.8 [5.6, 9.7] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 6.9 [4.7, 9.0] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 0.3 [0.0, 0.9] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 0.4 [0.0, 1.1] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 0.0 [0.0, 0.0] | 100 | 100 |  |
| render | hard-negative | FPR | 0.7 [0.1, 1.4] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.3 [0.0, 0.7] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 4.7 [3.3, 6.2] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 2.1 [1.0, 3.3] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 12.6 [10.4, 14.2] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 6.5 [4.7, 8.3] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 8.8 [7.0, 10.6] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 1.9 [1.2, 2.6] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 1.5 [0.8, 2.4] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 1.1 [0.5, 1.8] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 14.0 [11.6, 16.0] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 17.0 [13.0, 21.4] | 525 | 105 | yes |
| openfake-core-v2 fake | dataset | TPR | 25.4 [23.2, 27.3] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 7.6 [5.8, 9.8] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 10.5 [8.7, 12.0] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 10.5 [8.3, 12.8] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 17.8 [16.0, 19.8] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 2.7 [2.2, 3.3] | 2,096 | 2,096 | yes |
| openfake-core-v2 real | dataset | FPR | 0.7 [0.6, 0.8] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 0.8 [0.0, 3.3] | 120 | 120 |  |
| 1 JPEG | degradation | TPR | 21.8 [19.9, 24.1] | 4,922 | 4,192 | yes |
| 2 JPEG | degradation | TPR | 17.7 [16.2, 19.2] | 4,845 | 4,165 | yes |
| 3 JPEG | degradation | TPR | 15.3 [13.3, 16.8] | 4,939 | 4,266 | yes |
| blur | degradation | TPR | 14.1 [12.4, 15.7] | 3,722 | 3,287 | yes |
| color | degradation | TPR | 18.2 [16.5, 19.7] | 5,844 | 4,911 | yes |
| crop | degradation | TPR | 13.9 [12.5, 15.2] | 4,370 | 3,816 | yes |
| last JPEG q50-64 | degradation | TPR | 16.3 [14.5, 17.7] | 4,775 | 4,117 | yes |
| last JPEG q65-79 | degradation | TPR | 18.3 [16.7, 20.1] | 4,722 | 4,055 | yes |
| last JPEG q80-95 | degradation | TPR | 20.1 [18.1, 21.9] | 5,209 | 4,436 | yes |
| noise | degradation | TPR | 17.3 [15.5, 19.0] | 4,442 | 3,872 | yes |
| resize | degradation | TPR | 14.8 [13.3, 16.3] | 5,802 | 4,910 | yes |
| screenshot | degradation | TPR | 20.7 [17.9, 22.9] | 1,464 | 1,389 | yes |
| sharpen | degradation | TPR | 21.8 [19.5, 24.6] | 1,581 | 1,492 | yes |
| 1 JPEG | degradation | FPR | 1.4 [1.1, 1.6] | 4,438 | 4,438 | yes |
| 2 JPEG | degradation | FPR | 1.0 [0.7, 1.3] | 4,496 | 4,496 | yes |
| 3 JPEG | degradation | FPR | 0.6 [0.4, 0.8] | 4,424 | 4,424 | yes |
| blur | degradation | FPR | 1.3 [1.0, 1.7] | 3,303 | 3,303 | yes |
| color | degradation | FPR | 1.0 [0.8, 1.3] | 5,276 | 5,276 | yes |
| crop | degradation | FPR | 0.7 [0.5, 1.0] | 4,110 | 4,110 | yes |
| last JPEG q50-64 | degradation | FPR | 0.7 [0.5, 1.0] | 4,335 | 4,335 | yes |
| last JPEG q65-79 | degradation | FPR | 1.0 [0.8, 1.3] | 4,377 | 4,377 | yes |
| last JPEG q80-95 | degradation | FPR | 1.2 [1.0, 1.5] | 4,646 | 4,646 | yes |
| noise | degradation | FPR | 0.8 [0.5, 1.0] | 3,969 | 3,969 | yes |
| resize | degradation | FPR | 0.9 [0.7, 1.1] | 5,443 | 5,443 | yes |
| screenshot | degradation | FPR | 1.2 [0.7, 1.8] | 1,313 | 1,313 | yes |
| sharpen | degradation | FPR | 1.1 [0.6, 1.5] | 1,505 | 1,505 | yes |
