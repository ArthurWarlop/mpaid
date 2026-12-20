## probe_resnet50: val, metadata track

Benchmark 2.2.0; 95% intervals from 1,000 group resamples; threshold at 1% FPR on the main pool's real images. Excluded (contamination): genimage-sd14-test.

| Metric | Value [95% CI] | n | Groups |
|---|---|---:|---:|
| **Macro TPR at 1% FPR** (primary), % | 30.7 [28.6, 32.4] | 28,857 | 25,092 |
| Macro TPR at 1% FPR, seen families, % | 38.7 [36.4, 41.0] | 20,305 | 18,198 |
| Macro TPR at 1% FPR, unseen families, % | 21.5 [19.4, 23.1] | 22,659 | 21,478 |
| Macro TPR at 0.1% FPR, % | 17.0 [13.1, 18.7] | 28,857 | 25,092 |
| ROC-AUC (main pool) | 0.799 [0.794, 0.804] | 28,998 | 25,139 |
| Balanced accuracy at the threshold | 0.635 [0.626, 0.642] | 28,998 | 25,139 |
| ECE | 0.188 [0.184, 0.193] | 28,998 | 25,139 |
| Brier score | 0.237 [0.233, 0.240] | 28,998 | 25,139 |
| Threshold | 0.897 [0.886, 0.914] | 14,107 | 14,107 |
| ROC-AUC, aigi-26 | 0.593 [0.572, 0.613] | 3,000 | 3,000 |
| ROC-AUC, ntire-2026-robust-aigi | 0.716 [0.698, 0.734] | 3,000 | 3,000 |
| ROC-AUC, rrdataset | 0.743 [0.724, 0.760] | 3,000 | 3,000 |

Families in the macro-average (at least 100 images): aurora, dall-e, ernie-image, firefly, flux, frames, glide, got, gpt-image, hunyuan-image, ideogram, illustrious, imagen, infinity, longcat-image, lumina, midjourney, nano-banana, nova, omnigen, qwen-image, recraft, seedream, sora, stable-diffusion, veo, wan, z-image.

| Slice | Kind | Rate | Value, % [95% CI] | n | Groups | Gate |
|---|---|---|---|---:|---:|:---:|
| aurora (unseen) | family | TPR | 70.1 [62.1, 76.9] | 147 | 147 |  |
| dall-e (seen) | family | TPR | 37.9 [34.3, 41.8] | 726 | 541 | yes |
| ernie-image (unseen) | family | TPR | 37.7 [32.5, 42.9] | 467 | 461 |  |
| firefly (seen) | family | TPR | 5.7 [3.5, 8.5] | 383 | 383 |  |
| flux (seen) | family | TPR | 25.4 [22.3, 28.1] | 1,030 | 1,029 | yes |
| frames (unseen) | family | TPR | 6.1 [1.6, 9.9] | 132 | 132 |  |
| glide (seen) | family | TPR | 9.8 [5.6, 14.3] | 183 | 183 |  |
| got (seen) | family | TPR | 67.6 [58.1, 76.3] | 105 | 105 |  |
| gpt-image (unseen) | family | TPR | 4.7 [3.7, 5.6] | 2,034 | 2,011 | yes |
| halfmoon (unseen) | family | TPR | 12.8 [6.1, 20.7] | 94 | 94 |  |
| hidream (seen) | family | TPR | 46.8 [32.5, 62.8] | 47 | 47 |  |
| hunyuan-image (unseen) | family | TPR | 45.6 [39.8, 50.8] | 410 | 410 |  |
| ideogram (seen) | family | TPR | 73.3 [69.5, 77.0] | 574 | 570 | yes |
| illustrious (seen) | family | TPR | 19.6 [13.7, 24.7] | 250 | 250 |  |
| imagen (seen) | family | TPR | 55.2 [50.0, 60.7] | 388 | 388 |  |
| infinity (seen) | family | TPR | 22.9 [15.1, 33.7] | 105 | 105 |  |
| longcat-image (unseen) | family | TPR | 3.7 [1.9, 5.5] | 404 | 404 |  |
| lumina (seen) | family | TPR | 26.7 [20.9, 34.1] | 195 | 195 |  |
| midjourney (seen) | family | TPR | 29.2 [26.0, 32.1] | 904 | 904 | yes |
| nano-banana (unseen) | family | TPR | 27.1 [24.1, 29.7] | 2,079 | 1,535 | yes |
| nova (seen) | family | TPR | 30.5 [20.9, 38.9] | 105 | 105 |  |
| omnigen (seen) | family | TPR | 80.0 [71.5, 88.6] | 105 | 105 |  |
| qwen-image (unseen) | family | TPR | 11.5 [7.0, 15.8] | 373 | 373 |  |
| recraft (unseen) | family | TPR | 16.2 [13.1, 19.3] | 752 | 752 | yes |
| seedream (unseen) | family | TPR | 39.7 [35.8, 43.7] | 678 | 678 | yes |
| sora (unseen) | family | TPR | 2.4 [0.7, 4.3] | 255 | 255 |  |
| stable-diffusion (seen) | family | TPR | 92.6 [90.7, 94.5] | 732 | 183 | yes |
| veo (unseen) | family | TPR | 6.4 [4.3, 8.8] | 560 | 560 | yes |
| wan (unseen) | family | TPR | 8.4 [4.9, 12.7] | 261 | 261 |  |
| z-image (seen) | family | TPR | 3.6 [1.9, 6.1] | 413 | 413 |  |
| seen fake | role | TPR | 40.1 [38.2, 41.8] | 6,245 | 4,138 | yes |
| unseen fake | role | TPR | 19.2 [17.4, 20.6] | 8,646 | 7,371 | yes |
| seen real | role | FPR | 0.6 [0.4, 0.7] | 7,717 | 7,717 | yes |
| unseen real | role | FPR | 1.5 [1.3, 1.7] | 6,390 | 6,390 | yes |
| docci (unseen) | source | FPR | 1.5 [1.3, 1.7] | 6,390 | 6,390 | yes |
| imagenet (seen) | source | FPR | 0.2 [0.1, 0.3] | 5,296 | 5,296 | yes |
| laion (seen) | source | FPR | 1.4 [0.9, 1.8] | 2,301 | 2,301 | yes |
| raise (seen) | source | FPR | 2.5 [0.0, 5.9] | 120 | 120 |  |
| computational-photo | hard-negative | FPR | 0.0 [0.0, 0.0] | 603 | 603 | yes |
| human-art | hard-negative | FPR | 0.5 [0.2, 1.0] | 2,100 | 2,100 | yes |
| human-art (domainnet-art) | hard-negative | FPR | 0.8 [0.4, 1.4] | 1,400 | 1,400 | yes |
| human-art (wikiart) | hard-negative | FPR | 0.0 [0.0, 0.3] | 700 | 700 | yes |
| phone-photo | hard-negative | FPR | 2.6 [1.4, 3.9] | 572 | 572 | yes |
| phone-photo (commons-phone-photos) | hard-negative | FPR | 1.9 [0.7, 3.1] | 472 | 472 |  |
| phone-photo (scmi30-iitrpr) | hard-negative | FPR | 6.0 [2.0, 11.3] | 100 | 100 |  |
| render | hard-negative | FPR | 3.0 [1.6, 4.3] | 743 | 743 | yes |
| retouched-photo | hard-negative | FPR | 0.5 [0.0, 1.1] | 775 | 775 | yes |
| scanned-document | hard-negative | FPR | 0.0 [0.0, 0.0] | 976 | 976 | yes |
| screenshot | hard-negative | FPR | 0.0 [0.0, 0.0] | 652 | 652 | yes |
| aigi-26 fake | reference | TPR | 22.8 [20.4, 25.1] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi fake | reference | TPR | 20.5 [18.1, 23.5] | 1,500 | 1,500 | yes |
| rrdataset fake | reference | TPR | 24.0 [21.3, 26.2] | 1,500 | 1,500 | yes |
| aigi-26 real | reference | FPR | 9.7 [7.7, 11.5] | 1,500 | 1,500 | yes |
| ntire-2026-robust-aigi real | reference | FPR | 2.9 [2.2, 4.0] | 1,500 | 1,500 | yes |
| rrdataset real | reference | FPR | 1.3 [0.8, 1.9] | 1,500 | 1,500 | yes |
| community-forensics-eval fake | dataset | TPR | 49.7 [46.9, 52.1] | 1,635 | 1,601 | yes |
| evalgen fake | dataset | TPR | 48.6 [42.8, 54.2] | 525 | 105 | yes |
| openfake-core-v2 fake | dataset | TPR | 14.6 [12.9, 16.2] | 5,244 | 4,549 | yes |
| so-fake-ood-v3 fake | dataset | TPR | 28.9 [25.6, 32.6] | 759 | 759 | yes |
| synthbuster fake | dataset | TPR | 56.7 [55.2, 58.2] | 1,647 | 183 | yes |
| t2i-corebench-images fake | dataset | TPR | 29.5 [25.1, 33.3] | 1,054 | 527 | yes |
| treasure-2026 fake | dataset | TPR | 21.4 [19.4, 23.0] | 4,027 | 3,308 | yes |
| community-forensics-eval real | dataset | FPR | 1.4 [0.9, 1.8] | 2,301 | 2,301 | yes |
| openfake-core-v2 real | dataset | FPR | 0.9 [0.8, 1.0] | 11,686 | 11,686 | yes |
| raise-1k real | dataset | FPR | 2.5 [0.0, 5.9] | 120 | 120 |  |
