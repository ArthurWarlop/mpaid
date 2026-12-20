## probe_resnet50: val, robust track

Benchmark 2.2.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images. Excluded (contamination): genimage-sd14-test.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 5.0 [4.2, 5.9] | 27,923 | 24,341 |
| Macro TPR at 1% FPR, seen families, % | 7.3 [5.9, 8.6] | 19,373 | 17,449 |
| Macro TPR at 1% FPR, unseen families, % | 2.6 [2.0, 3.3] | 21,908 | 20,727 |
| Macro TPR at 0.1% FPR, % | 1.0 [0.7, 1.6] | 27,923 | 24,341 |
| ROC-AUC (main pool) | 0.557 [0.550, 0.563] | 28,064 | 24,388 |
| Balanced accuracy at the threshold | 0.512 [0.509, 0.515] | 28,064 | 24,388 |
| ECE | 0.427 [0.422, 0.432] | 28,064 | 24,388 |
| Brier score | 0.440 [0.436, 0.445] | 28,064 | 24,388 |
| Threshold | 0.958 [0.948, 0.967] | 13,358 | 13,358 |
| ROC-AUC, aigi-26 | 0.572 [0.550, 0.591] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.529 [0.507, 0.549] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.575 [0.554, 0.596] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 3.4 [0.7, 6.7] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 2.5 [1.2, 3.8] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 2.4 [0.9, 3.7] | 467 | 461 |  |
| firefly (seen) | family | TPR | 2.6 [1.1, 4.3] | 383 | 383 |  |
| flux (seen) | family | TPR | 3.0 [1.8, 4.1] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 4.5 [0.9, 8.3] | 132 | 132 |  |
| got (seen) | family | TPR | 19.0 [12.0, 26.8] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 2.9 [2.0, 3.7] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 2.1 [0.0, 5.7] | 94 | 94 |  |
| hidream (seen) | family | TPR | 6.4 [0.0, 14.6] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 2.7 [1.2, 4.6] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 4.4 [2.7, 6.0] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 2.4 [0.8, 4.5] | 250 | 250 |  |
| imagen (seen) | family | TPR | 3.9 [2.1, 6.0] | 388 | 388 |  |
| infinity (seen) | family | TPR | 6.7 [2.1, 11.8] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 4.7 [2.9, 7.1] | 404 | 404 |  |
| lumina (seen) | family | TPR | 10.8 [6.6, 15.4] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 2.4 [1.4, 3.6] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 2.0 [1.2, 2.6] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 9.5 [4.0, 16.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 21.9 [13.8, 30.0] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 1.3 [0.3, 2.7] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 1.7 [0.8, 3.1] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 0.9 [0.3, 1.7] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 2.7 [0.8, 4.6] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 9.8 [7.1, 12.7] | 732 | 183 | yes |
| veo (unseen) | family | TPR | 2.7 [1.4, 4.3] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 2.3 [0.8, 4.8] | 261 | 261 |  |
| z-image (seen) | family | TPR | 3.1 [1.6, 5.0] | 413 | 413 |  |
| seen fake | role | TPR | 4.9 [4.0, 5.7] | 6,062 | 4,138 | yes |
| unseen fake | role | TPR | 2.4 [1.8, 2.8] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 0.4 [0.3, 0.6] | 6,968 | 6,968 | yes |
| unseen real | role | FPR | 1.6 [1.4, 1.8] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.6 [1.4, 1.8] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.4 [0.2, 0.5] | 4,752 | 4,752 | yes |
| laion (seen) | source | FPR | 0.6 [0.3, 0.9] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 0.8 [0.0, 2.5] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 2.0 [0.9, 3.1] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 0.9 [0.5, 1.5] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 1.5 [0.8, 2.3] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 0.0 [0.0, 0.3] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 3.0 [1.6, 4.7] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 3.0 [1.4, 4.9] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 3.0 [0.0, 6.7] | 100 | 100 |  |
| render | hard-negative | FPR | 1.2 [0.5, 2.0] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 1.5 [0.7, 2.4] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.1 [0.0, 0.3] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.3 [0.0, 0.8] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 6.7 [5.2, 8.2] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 4.1 [3.0, 5.2] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 3.0 [2.0, 4.1] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 1.5 [0.8, 2.2] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 1.9 [1.2, 2.7] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 0.7 [0.3, 1.2] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 4.2 [3.0, 5.1] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 12.2 [9.1, 15.4] | 525 | 105 | yes |
| openfake-core-v2 fake | dataset | TPR | 2.6 [2.0, 3.3] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 1.8 [0.9, 2.9] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 6.1 [4.5, 7.8] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 1.7 [1.0, 2.5] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 2.8 [2.1, 3.5] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 0.6 [0.3, 0.9] | 2,096 | 2,096 | yes |
| openfake-core-v2 real | dataset | FPR | 1.1 [1.0, 1.1] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 0.8 [0.0, 2.5] | 120 | 120 |  |
| 1 JPEG | degradation | TPR | 4.4 [3.5, 5.2] | 4,922 | 4,192 | yes |
| 2 JPEG | degradation | TPR | 3.3 [2.6, 4.0] | 4,845 | 4,165 | yes |
| 3 JPEG | degradation | TPR | 2.6 [2.0, 3.1] | 4,939 | 4,266 | yes |
| blur | degradation | TPR | 4.1 [3.2, 4.9] | 3,722 | 3,287 | yes |
| color | degradation | TPR | 3.7 [2.9, 4.4] | 5,844 | 4,911 | yes |
| crop | degradation | TPR | 1.4 [0.9, 1.7] | 4,370 | 3,816 | yes |
| last JPEG q50-64 | degradation | TPR | 2.7 [2.1, 3.3] | 4,775 | 4,117 | yes |
| last JPEG q65-79 | degradation | TPR | 3.4 [2.5, 4.1] | 4,722 | 4,055 | yes |
| last JPEG q80-95 | degradation | TPR | 4.1 [3.3, 4.9] | 5,209 | 4,436 | yes |
| noise | degradation | TPR | 3.1 [2.3, 3.8] | 4,442 | 3,872 | yes |
| resize | degradation | TPR | 2.3 [1.8, 2.8] | 5,802 | 4,910 | yes |
| screenshot | degradation | TPR | 2.3 [1.3, 3.0] | 1,464 | 1,389 | yes |
| sharpen | degradation | TPR | 2.7 [1.8, 3.9] | 1,581 | 1,492 | yes |
| 1 JPEG | degradation | FPR | 1.4 [1.2, 1.7] | 4,438 | 4,438 | yes |
| 2 JPEG | degradation | FPR | 0.9 [0.7, 1.1] | 4,496 | 4,496 | yes |
| 3 JPEG | degradation | FPR | 0.6 [0.4, 0.8] | 4,424 | 4,424 | yes |
| blur | degradation | FPR | 1.6 [1.2, 1.9] | 3,303 | 3,303 | yes |
| color | degradation | FPR | 1.2 [1.0, 1.4] | 5,276 | 5,276 | yes |
| crop | degradation | FPR | 0.3 [0.2, 0.5] | 4,110 | 4,110 | yes |
| last JPEG q50-64 | degradation | FPR | 0.9 [0.6, 1.1] | 4,335 | 4,335 | yes |
| last JPEG q65-79 | degradation | FPR | 0.9 [0.7, 1.2] | 4,377 | 4,377 | yes |
| last JPEG q80-95 | degradation | FPR | 1.1 [0.9, 1.4] | 4,646 | 4,646 | yes |
| noise | degradation | FPR | 0.6 [0.4, 0.8] | 3,969 | 3,969 | yes |
| resize | degradation | FPR | 0.7 [0.5, 0.9] | 5,443 | 5,443 | yes |
| screenshot | degradation | FPR | 0.5 [0.2, 1.0] | 1,313 | 1,313 | yes |
| sharpen | degradation | FPR | 0.6 [0.3, 1.0] | 1,505 | 1,505 | yes |
