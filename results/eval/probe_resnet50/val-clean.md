## probe_resnet50: val, clean track

Benchmark 2.2.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images. Excluded (contamination): genimage-sd14-test.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 7.1 [6.3, 8.4] | 27,923 | 24,341 |
| Macro TPR at 1% FPR, seen families, % | 10.3 [8.9, 12.2] | 19,373 | 17,449 |
| Macro TPR at 1% FPR, unseen families, % | 3.8 [3.1, 4.7] | 21,908 | 20,727 |
| Macro TPR at 0.1% FPR, % | 2.2 [1.6, 2.9] | 27,923 | 24,341 |
| ROC-AUC (main pool) | 0.670 [0.663, 0.677] | 28,064 | 24,388 |
| Balanced accuracy at the threshold | 0.519 [0.516, 0.523] | 28,064 | 24,388 |
| ECE | 0.314 [0.309, 0.319] | 28,064 | 24,388 |
| Brier score | 0.343 [0.339, 0.347] | 28,064 | 24,388 |
| Threshold | 0.985 [0.981, 0.987] | 13,358 | 13,358 |
| ROC-AUC, aigi-26 | 0.658 [0.639, 0.678] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.638 [0.616, 0.657] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.724 [0.704, 0.743] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 6.8 [3.0, 11.3] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 4.8 [3.2, 6.5] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 2.1 [1.0, 3.7] | 467 | 461 |  |
| firefly (seen) | family | TPR | 2.3 [1.1, 4.2] | 383 | 383 |  |
| flux (seen) | family | TPR | 5.0 [3.5, 6.3] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 6.8 [2.7, 11.5] | 132 | 132 |  |
| got (seen) | family | TPR | 23.8 [16.8, 34.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 2.7 [2.0, 3.7] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 2.1 [0.0, 5.7] | 94 | 94 |  |
| hidream (seen) | family | TPR | 8.5 [2.1, 18.4] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 3.2 [1.5, 5.5] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 5.2 [3.4, 7.1] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 0.4 [0.0, 1.3] | 250 | 250 |  |
| imagen (seen) | family | TPR | 3.6 [1.9, 5.9] | 388 | 388 |  |
| infinity (seen) | family | TPR | 9.5 [4.8, 16.3] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 6.2 [4.0, 8.6] | 404 | 404 |  |
| lumina (seen) | family | TPR | 11.8 [7.2, 16.4] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 4.1 [3.0, 5.6] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 2.0 [1.3, 2.6] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 11.4 [6.1, 18.8] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 39.0 [29.8, 48.3] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 1.3 [0.3, 2.6] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 3.9 [2.6, 5.6] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 3.2 [1.9, 4.9] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 5.5 [2.7, 8.5] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 19.8 [16.6, 23.9] | 732 | 183 | yes |
| veo (unseen) | family | TPR | 3.2 [1.9, 5.1] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 1.9 [0.4, 3.8] | 261 | 261 |  |
| z-image (seen) | family | TPR | 3.1 [1.6, 5.1] | 413 | 413 |  |
| seen fake | role | TPR | 7.4 [6.6, 8.5] | 6,062 | 4,138 | yes |
| unseen fake | role | TPR | 3.0 [2.5, 3.7] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 0.5 [0.4, 0.6] | 6,968 | 6,968 | yes |
| unseen real | role | FPR | 1.5 [1.4, 1.7] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.5 [1.4, 1.7] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.4 [0.2, 0.6] | 4,752 | 4,752 | yes |
| laion (seen) | source | FPR | 0.7 [0.4, 1.1] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 0.8 [0.0, 2.8] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 3.5 [2.2, 5.1] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 0.4 [0.2, 0.8] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 0.6 [0.3, 1.3] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 0.0 [0.0, 0.0] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 2.6 [1.4, 4.1] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 2.8 [1.4, 4.3] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 2.0 [0.0, 5.2] | 100 | 100 |  |
| render | hard-negative | FPR | 2.8 [1.6, 4.3] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 1.5 [0.7, 2.6] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.3 [0.0, 0.8] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 12.5 [10.4, 14.8] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 6.4 [4.9, 8.1] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 4.7 [3.6, 6.2] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 1.0 [0.5, 1.7] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 1.8 [1.2, 2.6] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 0.8 [0.3, 1.2] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 6.1 [4.7, 7.3] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 17.9 [14.6, 22.1] | 525 | 105 | yes |
| openfake-core-v2 fake | dataset | TPR | 3.4 [2.9, 4.1] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 3.8 [2.6, 5.5] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 11.8 [9.9, 14.2] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 1.8 [1.0, 2.7] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 2.9 [2.3, 3.8] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 0.7 [0.4, 1.1] | 2,096 | 2,096 | yes |
| openfake-core-v2 real | dataset | FPR | 1.1 [1.0, 1.1] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 0.8 [0.0, 2.8] | 120 | 120 |  |
