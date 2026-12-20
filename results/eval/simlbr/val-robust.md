## simlbr: val, robust track

Benchmark 2.1.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images. Excluded (contamination): genimage-sd14-test.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 32.6 [31.2, 34.1] | 27,923 | 24,341 |
| Macro TPR at 1% FPR, seen families, % | 33.8 [31.7, 36.0] | 19,373 | 17,449 |
| Macro TPR at 1% FPR, unseen families, % | 31.4 [29.9, 33.0] | 21,908 | 20,727 |
| Macro TPR at 0.1% FPR, % | 25.5 [23.0, 27.3] | 27,923 | 24,341 |
| ROC-AUC (main pool) | 0.773 [0.768, 0.779] | 28,064 | 24,388 |
| Balanced accuracy at the threshold | 0.643 [0.637, 0.649] | 28,064 | 24,388 |
| ECE | 0.194 [0.190, 0.200] | 28,064 | 24,388 |
| Brier score | 0.242 [0.238, 0.247] | 28,064 | 24,388 |
| Threshold | 0.878 [0.863, 0.892] | 13,358 | 13,358 |
| ROC-AUC, aigi-26 | 0.803 [0.787, 0.819] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.694 [0.675, 0.713] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.818 [0.801, 0.836] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 27.9 [21.1, 34.7] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 43.3 [40.3, 46.5] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 47.1 [42.0, 51.9] | 467 | 461 |  |
| firefly (seen) | family | TPR | 24.5 [20.4, 29.7] | 383 | 383 |  |
| flux (seen) | family | TPR | 19.7 [17.1, 22.2] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 12.9 [7.5, 18.9] | 132 | 132 |  |
| got (seen) | family | TPR | 43.8 [34.0, 52.9] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 34.4 [32.3, 36.7] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 16.0 [9.4, 24.0] | 94 | 94 |  |
| hidream (seen) | family | TPR | 46.8 [33.3, 61.2] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 51.5 [46.6, 56.3] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 11.3 [8.9, 15.1] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 51.6 [45.0, 57.6] | 250 | 250 |  |
| imagen (seen) | family | TPR | 31.4 [26.8, 35.9] | 388 | 388 |  |
| infinity (seen) | family | TPR | 16.2 [9.2, 23.7] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 19.3 [15.8, 23.3] | 404 | 404 |  |
| lumina (seen) | family | TPR | 46.2 [39.1, 52.7] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 30.0 [27.1, 33.6] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 16.8 [15.1, 18.6] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 40.0 [29.8, 49.6] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 47.6 [38.5, 57.8] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 50.9 [46.1, 56.4] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 18.1 [15.4, 20.8] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 14.6 [12.0, 17.5] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 34.1 [28.7, 40.4] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 50.4 [45.8, 54.9] | 732 | 183 | yes |
| veo (unseen) | family | TPR | 31.2 [27.1, 35.6] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 49.0 [42.6, 55.0] | 261 | 261 |  |
| z-image (seen) | family | TPR | 17.4 [13.5, 20.8] | 413 | 413 |  |
| seen fake | role | TPR | 31.4 [29.8, 33.2] | 6,062 | 4,138 | yes |
| unseen fake | role | TPR | 28.3 [27.1, 29.6] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 0.4 [0.3, 0.6] | 6,968 | 6,968 | yes |
| unseen real | role | FPR | 1.6 [1.4, 1.7] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.6 [1.4, 1.7] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.2 [0.1, 0.4] | 4,752 | 4,752 | yes |
| laion (seen) | source | FPR | 1.0 [0.6, 1.4] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 3.0 [1.4, 4.3] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 1.4 [0.8, 2.0] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 1.5 [0.8, 2.2] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 1.1 [0.4, 2.3] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 2.8 [1.5, 4.4] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 1.7 [0.8, 3.1] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 8.0 [2.9, 13.7] | 100 | 100 |  |
| render | hard-negative | FPR | 0.1 [0.0, 0.4] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.6 [0.1, 1.3] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.6 [0.1, 1.6] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 1.2 [0.5, 2.1] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 37.9 [35.4, 40.3] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 18.6 [16.5, 20.8] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 46.8 [44.1, 49.8] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 0.5 [0.2, 1.0] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 1.5 [0.9, 2.2] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 0.9 [0.4, 1.6] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 24.9 [22.5, 27.8] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 34.7 [28.8, 40.6] | 525 | 105 | yes |
| openfake-core-v2 fake | dataset | TPR | 32.4 [30.9, 34.1] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 22.8 [19.9, 26.1] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 46.4 [43.5, 49.5] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 13.0 [10.8, 15.5] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 26.6 [25.3, 28.2] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 1.0 [0.6, 1.4] | 2,096 | 2,096 | yes |
| openfake-core-v2 real | dataset | FPR | 1.0 [0.9, 1.1] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
| 1 JPEG | degradation | TPR | 33.4 [31.8, 35.1] | 4,922 | 4,192 | yes |
| 2 JPEG | degradation | TPR | 28.4 [26.8, 29.8] | 4,845 | 4,165 | yes |
| 3 JPEG | degradation | TPR | 27.0 [25.6, 28.6] | 4,939 | 4,266 | yes |
| blur | degradation | TPR | 24.9 [23.2, 26.7] | 3,722 | 3,287 | yes |
| color | degradation | TPR | 29.1 [27.7, 30.7] | 5,844 | 4,911 | yes |
| crop | degradation | TPR | 26.5 [25.0, 28.0] | 4,370 | 3,816 | yes |
| last JPEG q50-64 | degradation | TPR | 23.6 [22.2, 25.3] | 4,775 | 4,117 | yes |
| last JPEG q65-79 | degradation | TPR | 29.4 [27.8, 31.0] | 4,722 | 4,055 | yes |
| last JPEG q80-95 | degradation | TPR | 35.2 [33.8, 36.9] | 5,209 | 4,436 | yes |
| noise | degradation | TPR | 25.6 [24.1, 27.2] | 4,442 | 3,872 | yes |
| resize | degradation | TPR | 24.7 [23.3, 26.3] | 5,802 | 4,910 | yes |
| screenshot | degradation | TPR | 23.2 [20.8, 25.3] | 1,464 | 1,389 | yes |
| sharpen | degradation | TPR | 28.0 [25.8, 30.9] | 1,581 | 1,492 | yes |
| 1 JPEG | degradation | FPR | 0.9 [0.7, 1.1] | 4,438 | 4,438 | yes |
| 2 JPEG | degradation | FPR | 1.0 [0.7, 1.2] | 4,496 | 4,496 | yes |
| 3 JPEG | degradation | FPR | 1.1 [0.9, 1.4] | 4,424 | 4,424 | yes |
| blur | degradation | FPR | 0.9 [0.6, 1.2] | 3,303 | 3,303 | yes |
| color | degradation | FPR | 1.0 [0.8, 1.3] | 5,276 | 5,276 | yes |
| crop | degradation | FPR | 0.9 [0.7, 1.2] | 4,110 | 4,110 | yes |
| last JPEG q50-64 | degradation | FPR | 0.9 [0.7, 1.2] | 4,335 | 4,335 | yes |
| last JPEG q65-79 | degradation | FPR | 0.8 [0.5, 1.0] | 4,377 | 4,377 | yes |
| last JPEG q80-95 | degradation | FPR | 1.3 [1.1, 1.5] | 4,646 | 4,646 | yes |
| noise | degradation | FPR | 0.7 [0.5, 0.9] | 3,969 | 3,969 | yes |
| resize | degradation | FPR | 1.0 [0.8, 1.2] | 5,443 | 5,443 | yes |
| screenshot | degradation | FPR | 0.5 [0.2, 1.0] | 1,313 | 1,313 | yes |
| sharpen | degradation | FPR | 0.9 [0.4, 1.4] | 1,505 | 1,505 | yes |
