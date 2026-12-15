## unsigned_metadata: val, clean track

Benchmark 2.0.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 0.0 [0.0, 0.0] | 29,175 | 25,593 |
| Macro TPR at 1% FPR, seen families, % | 0.0 [0.0, 0.0] | 20,625 | 18,701 |
| Macro TPR at 1% FPR, unseen families, % | 0.0 [0.0, 0.0] | 22,910 | 21,729 |
| Macro TPR at 0.1% FPR, % | 0.0 [0.0, 0.0] | 29,175 | 25,593 |
| ROC-AUC (main pool) | 0.500 [0.500, 0.500] | 29,316 | 25,640 |
| Balanced accuracy at the threshold | 0.500 [0.500, 0.500] | 29,316 | 25,640 |
| ECE | 0.010 [0.005, 0.015] | 29,316 | 25,640 |
| Brier score | 0.250 [0.250, 0.250] | 29,316 | 25,640 |
| Threshold | 0.500 [0.500, 0.500] | 14,360 | 14,360 |
| ROC-AUC, aigi-26 | 0.500 [0.500, 0.500] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.500 [0.500, 0.500] | 2,735 | 2,735 |
| ROC-AUC, rrdataset | 0.500 [0.500, 0.500] | 2,740 | 2,740 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 0.0 [0.0, 0.0] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 0.0 [0.0, 0.0] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 0.0 [0.0, 0.0] | 467 | 461 |  |
| firefly (seen) | family | TPR | 0.0 [0.0, 0.0] | 383 | 383 |  |
| flux (seen) | family | TPR | 0.0 [0.0, 0.0] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 0.0 [0.0, 0.0] | 132 | 132 |  |
| got (seen) | family | TPR | 0.0 [0.0, 0.0] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 0.0 [0.0, 0.0] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 0.0 [0.0, 0.0] | 94 | 94 |  |
| hidream (seen) | family | TPR | 0.0 [0.0, 0.0] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 0.0 [0.0, 0.0] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 0.0 [0.0, 0.0] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 0.0 [0.0, 0.0] | 250 | 250 |  |
| imagen (seen) | family | TPR | 0.0 [0.0, 0.0] | 388 | 388 |  |
| infinity (seen) | family | TPR | 0.0 [0.0, 0.0] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 0.0 [0.0, 0.0] | 404 | 404 |  |
| lumina (seen) | family | TPR | 0.0 [0.0, 0.0] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 0.0 [0.0, 0.0] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 0.0 [0.0, 0.0] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 0.0 [0.0, 0.0] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 0.0 [0.0, 0.0] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 0.0 [0.0, 0.0] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 0.0 [0.0, 0.0] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 0.0 [0.0, 0.0] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 0.0 [0.0, 0.0] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 0.0 [0.0, 0.0] | 982 | 433 | yes |
| veo (unseen) | family | TPR | 0.0 [0.0, 0.0] | 558 | 558 | yes |
| wan (unseen) | family | TPR | 0.0 [0.0, 0.0] | 261 | 261 |  |
| z-image (seen) | family | TPR | 0.0 [0.0, 0.0] | 413 | 413 |  |
| seen fake | role | TPR | 0.0 [0.0, 0.0] | 6,312 | 4,388 | yes |
| unseen fake | role | TPR | 0.0 [0.0, 0.0] | 8,644 | 7,369 | yes |
| seen real | role | FPR | 0.0 [0.0, 0.0] | 7,970 | 7,970 | yes |
| unseen real | role | FPR | 0.0 [0.0, 0.0] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 0.0 [0.0, 0.0] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.0 [0.0, 0.0] | 5,754 | 5,754 | yes |
| laion (seen) | source | FPR | 0.0 [0.0, 0.0] | 2,096 | 2,096 | yes |
| raise (seen) | source | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 0.0 [0.0, 0.0] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 0.0 [0.0, 0.0] | 1,823 | 1,823 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 0.0 [0.0, 0.0] | 1,123 | 1,123 | yes |
| human-art (wikiart) | hard-negative | FPR | 0.0 [0.0, 0.0] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 0.0 [0.0, 0.0] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 0.0 [0.0, 0.0] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 0.0 [0.0, 0.0] | 100 | 100 |  |
| render | hard-negative | FPR | 0.0 [0.0, 0.0] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.0 [0.0, 0.0] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.0 [0.0, 0.0] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 0.0 [0.0, 0.0] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 0.0 [0.0, 0.0] | 1,369 | 1,369 | yes |
| rrdataset fake | reference | TPR | 0.0 [0.0, 0.0] | 1,244 | 1,244 | yes |
| aigi-26 real | reference | FPR | 0.0 [0.0, 0.0] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 0.0 [0.0, 0.0] | 1,366 | 1,366 | yes |
| rrdataset real | reference | FPR | 0.0 [0.0, 0.0] | 1,496 | 1,496 | yes |
| community-forensics-eval fake | dataset | TPR | 0.0 [0.0, 0.0] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 0.0 [0.0, 0.0] | 525 | 105 | yes |
| genimage-sd14-test fake | dataset | TPR | 0.0 [0.0, 0.0] | 250 | 250 |  |
| openfake-core-v2 fake | dataset | TPR | 0.0 [0.0, 0.0] | 5,242 | 4,547 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 0.0 [0.0, 0.0] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 0.0 [0.0, 0.0] | 1,464 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 0.0 [0.0, 0.0] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 0.0 [0.0, 0.0] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 0.0 [0.0, 0.0] | 2,096 | 2,096 | yes |
| genimage-sd14-test real | dataset | FPR | 0.0 [0.0, 0.0] | 1,002 | 1,002 | yes |
| openfake-core-v2 real | dataset | FPR | 0.0 [0.0, 0.0] | 11,142 | 11,142 | yes |
| raise-1k real | dataset | FPR | 0.0 [0.0, 0.0] | 120 | 120 |  |
