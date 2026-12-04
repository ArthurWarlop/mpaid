# Zero-shot and training-free detectors (`zero_shot`)

_Surveyed 2026-12-03 and 2026-12-04. Links opened and licenses read on those dates; commits are the
default-branch HEAD when checked. Numbers are self-reported unless marked otherwise: "independent"
means a study with no author overlap with the method, "third-party" means a competing method's paper
re-running it. Times per image are estimates unless a measurement is cited._

**Role in MPAID.** A `zero_shot` pass scores an image with public weights used in a fixed way: a
generator's autoencoder or diffusion model (reconstruction distance, inversion trajectory), a vision
foundation model (how much its features move under small perturbations), a lossless coder or a
likelihood model, or a forensic model that its authors fitted on real images only. MPAID trains
nothing here; the only fitting is a threshold or score standardisation on real `calib` images, which
the stacker absorbs. These passes do not depend on which generators were in someone's training set,
but every independent test found shows them fragile at a strict false-positive rate.

**Bottom line.**

- Independent evidence is thin and sobering. None of these methods appears in AIGIBench, the 2026
  benchmark of open detectors (arXiv 2602.07814), AIGI-26 or the NTIRE 2026 challenge. The two
  neutral studies found (Deja VAE, arXiv 2611.31036, run on an Apple M5; a controlled audit, arXiv
  2606.20488) show AEROBLADE and RIGID catching 5-9% of Chameleon and Synthbuster fakes at a 5% FPR
  threshold set on real images, while flagging 16-48% of mildly degraded real photos; RIGID's score
  even flips direction with its noise level.
- First try: Forensic Self-Descriptions (CVPR 2025). Its released weights are tiny, it was fitted on
  real images only, and its forensic-residual signal is unlike any other planned pass. Its
  CC BY-NC-SA 4.0 license is flagged non-commercial.
- Worth one shared pass each, with the variant chosen on `val`: (a) DINOv2 perturbation stability
  (RIGID first; WePe, ConV, DEnD, WaRPAD as variants): cheap, Apache-2.0 backbone, weak alone, and
  it shares DINOv2 with likely `vfm` passes; (b) autoencoder reconstruction distance
  (AEROBLADE-style, HFI/RDD debiasing as a variant) over a bank of permissively licensed VAEs:
  strong only on images decoded by an autoencoder in the bank and not resized or recompressed since.
- Second tier: CLIDE (non-commercial, patent reservation), Denoising Trajectory Biases (best
  self-reported results on FLUX, SD3 and DALL-E 3, but tens of seconds per image and no license),
  ZED (re-implementation on the MIT SReC coder), Deja VAE-TF (DINOv3 License). Skip Manifold Induced
  Biases (7B captioner, weak third-party results) and EIRES (needs an image editor at test time).
  The RAW-RGB alignment detector (CVPR 2026, the "RAW-RGB" seed) is blocked: no code or weights.
- AEROBLADE belongs here, not in `reconstruction`: it trains nothing. For MPAID the line that
  matters is whether a pass needs released detector weights (`reconstruction` page) or only public
  generator and backbone weights (this page). Whatever the label, the autoencoder-based passes
  (AEROBLADE, HFI/RDD, EIRES, Deja VAE-TF) share autoencoders and should count as one architecture
  for the quorum rule, as should all DINOv2 perturbation variants.
- "Trained on real images only" (FSD, RAW-RGB) counts as zero-shot for MPAID when the authors'
  released weights are used as-is: MPAID trains no detector, and the model never saw a generated
  image. Refitting FSD's Gaussian mixture on MPAID's own real images is a borderline case (open
  question).

## Summary

| Candidate | Venue | Code | Weights | License (code / weights) | 24 GB mps | Verdict (G/D/E) |
|---|---|---|---|---|---|---|
| Forensic Self-Descriptions (FSD) | CVPR 2025 | ductai199x/Forensic-Self-Descriptions-CVPR25 | GitHub release v1.2.0, .pt (pickle), 57 MB for detection | CC BY-NC-SA 4.0 / no separate statement | yes (float64 step on CPU) | try, 3/5/1 |
| RIGID | TMLR 2026 | none official | DINOv2 ViT-L/14 | - / Apache-2.0 | yes, 106 ms on an M5 (per Deja VAE) | maybe, 2/3/1 |
| WePe | NeurIPS 2025 | tmlr-group/WePe | DINOv2 ViT-L/14 | MIT / Apache-2.0 | yes | maybe, 2/3/1 |
| ConV | NeurIPS 2025 | tmlr-group/ConV | DINOv2 ViT-L/14 (F-ConV flow not released) | MIT / Apache-2.0 | yes, ~21 passes | maybe, 2/3/2 |
| DEnD | NeurIPS 2025 | dav-joy-thon/DEnD-Detection | DINOv2 ViT-L/14 | MIT / Apache-2.0 | yes, needs a reference batch | maybe, 2/3/2 |
| WaRPAD | NeurIPS 2025 | sungikchoi/WaRPAD | DINOv2 ViT-L/14 | none (all rights reserved) / Apache-2.0 | yes, 16-36 crops | maybe, 2/3/2 |
| AEROBLADE | CVPR 2024 | jonasricker/aeroblade | public VAEs + LPIPS VGG | none (all rights reserved) / OpenRAIL-M, Apache-2.0, MIT | yes, 699 ms on an M5 (per Deja VAE) | maybe, 2/4/2 |
| HFI and RDD | arXiv 2024; CVPR 2026 | none | public VAEs (+ SD U-Net for RDD) | - / OpenRAIL-M, Apache-2.0, one unverified | yes | maybe, 2/3/3 |
| Deja VAE, training-free (TF) | arXiv 2026 | iamsaugatpandey/deja-vae | DINOv3 ViT-L/16 + sd-vae-ft-mse | MIT / DINOv3 License, MIT | yes | maybe, 2/3/2 |
| CLIDE | WACV 2026 | FujitsuResearch/domain-adaptive-image-detection | CLIP ViT-L/14 + 5,000 COCO reals | CC BY-NC 4.0 + patent notice / see entry | yes | maybe, 3/3/2 |
| Denoising Trajectory Biases (DTB) | NeurIPS 2025 | Eleven4AI/DTAD | SD 1.5 + BLIP + CLIP ViT-L/14 | none (all rights reserved) / OpenRAIL-M, BSD-3-Clause, MIT | slow, deep only | maybe (later), 3/3/4 |
| ZED | ECCV 2024 | grip-unina/ZED (placeholder) | SReC coder, .pth (pickle), 18 MB | GRIP-UNINA non-commercial / MIT (SReC) | yes | maybe, 2/5/3 |
| Manifold Induced Biases (MIB) | ICLR 2025 | JonathanBrok/Manifold-Induced-Biases-... | SD 1.4 + LLaVA-1.5-7B + CLIP | none (all rights reserved) / OpenRAIL-M, Llama 2 | tight, deep only | skip, 2/3/4 |
| EIRES | CVPR 2026 Findings | jiangw-0/ERIES | SD 1.5 AE + an image editor | MIT (with unlicensed AEROBLADE parts) / varies | heavy | skip, 2/3/4 |
| RAW-RGB alignment | CVPR 2026 | none | none | - / - | - | blocked, 2/5/5 |

## Candidates

### Forensic Self-Descriptions (CVPR 2025)

- **Idea.** Learns, from real images only, a set of small predictive filters whose residuals capture
  an image's forensic microstructure. For each test image it solves for the image's own
  "self-description" and scores it under a Gaussian mixture fitted on descriptions of real images;
  low likelihood means synthetic. The same descriptions support open-set source attribution and
  clustering.
- **Reported results.** Average AUC 0.960 for zero-shot detection across 24 generators (GANs,
  diffusion and commercial models), ahead of the zero-shot baselines it re-runs (AEROBLADE 0.674,
  ZED 0.723 in its tables); it also reports results under JPEG compression (self).
- **Unseen generators and degradations.** No independent benchmark found. The RAW-RGB alignment
  paper (third-party) re-runs it at 0.683 average pairwise AUC under that paper's non-standard
  protocol. A shift in the real-image distribution (phone pipelines, heavy editing) is the obvious
  risk for any real-only model and is untested.
- **Code and weights.** [repo](https://github.com/ductai199x/Forensic-Self-Descriptions-CVPR25) at
  `50f2eae` (last commit 2026-03-15), inference code yes. Weights in [release
  v1.2.0](https://github.com/ductai199x/Forensic-Self-Descriptions-CVPR25/releases/tag/v1.2.0):
  `fre.pt` 9.9 kB, `fsd_transforms.pt` 42.2 MB, `gmm.pt` 14.8 MB, `config.json` (threshold z = -2.0,
  max image size 1024); attribution files 26.3 MB and 207 MB. All `.pt` files are pickle; the repo
  loads them with `weights_only=True`. What the released transforms were fitted on is not stated
  (unverified).
- **License.** Code: CC BY-NC-SA 4.0 (LICENSE read). Weights: no separate statement, so the repo
  license presumably applies. Flags: non-commercial, copyleft (share-alike).
- **Compute.** Eight constrained 15 x 15 convolution filters, then a per-image constrained least
  squares solve in float64 and a GMM z-score. MPS has no float64 and the code's device "auto" picks
  CUDA or CPU, so on the Mac it runs on CPU. Fast profile; time per image unmeasured.
- **Zero-shot for MPAID?** Yes, if used as released: the authors fitted it on real images only, it
  never saw a generated image, and MPAID trains nothing. MPAID only sets the threshold on `calib`.
- **Verdict.** try. G/D/E = 3/5/1. Drop-in weights and a signal no other planned pass gives; its
  license is flagged non-commercial.
- **Registry.** papers `forensic-self-descriptions-2025`; repos
  `gh-ductai199x-forensic-self-descriptions-cvpr25`.

### RIGID (TMLR 2026)

- **Idea.** Real images' DINOv2 embeddings move less than generated images' when tiny Gaussian
  noise is added to the pixels; the score is the cosine distance between the embeddings of the image
  and of its noisy copy. No training; a threshold is needed.
- **Reported results.** Self-reported numbers not re-checked here (TMLR version not read; arXiv
  2405.20112, 2024, under a different title). Third-party re-runs: ImageNet AUROC 83.73,
  LSUN-Bedroom 85.25, GenImage accuracy 78.96, Sora/Open-Sora AUROC 78.67 (DEnD paper); ImageNet
  AUROC 83.58 (WePe paper).
- **Unseen generators and degradations.** Independent, Deja VAE Table 2 (thresholds by split
  conformal calibration on real images): DINOv2 with pixel noise reaches TPR 32.1% at 5% FPR on
  GenImage, 4.6% on Chameleon and 5.4% on Synthbuster, and flags 16-20% of mildly degraded real
  photos; a DINOv3 variant reaches 36.6/29.5/26.6% (Chameleon falls to 15.0% on a size-matched
  version). Independent audit (arXiv 2606.20488): the score's direction depends on the noise level
  (AUROC below 0.5 on SD1.5 and Wukong at sigma = 0.05), and a pooled AUROC of 0.692 hides
  per-generator values from 0.408 to 0.931.
- **Code and weights.** No official code. A re-implementation is a few lines; Deja VAE's MIT code
  includes RIGID variants and per-image scores to check one against. Weights: DINOv2 ViT-L/14.
- **License.** Code: n/a (re-implement). Weights: DINOv2, Apache-2.0.
- **Compute.** Two DINOv2-L passes (about 300M parameters, 0.6 GB in bf16); 106 ms per image
  measured on an Apple M5 by Deja VAE. Fast/standard profile.
- **Verdict.** maybe. G/D/E = 2/3/1. Cheapest member of the DINOv2 perturbation group and the only
  one with independent numbers; weak at strict FPR. Fix noise level and score sign on `calib`/`val`.
- **Registry.** papers `rigid-2026`; repos none.

### WePe (NeurIPS 2025)

- **Idea.** Epistemic uncertainty by weight perturbation: add small noise to DINOv2's weights
  (scaled by each parameter's mean magnitude, first 19 blocks) and measure how far an image's
  embedding moves; images unlike DINOv2's natural training data move more. No training.
- **Reported results.** ImageNet AUROC 87.99, GenImage accuracy 80.84, DRCT-2M accuracy 70.92;
  4.5 s per 100 images (self). The paper notes failures on cartoons and unusual natural images.
- **Unseen generators and degradations.** No independent or third-party evaluation found.
- **Code and weights.** [repo](https://github.com/tmlr-group/WePe) at `51fafc0` (last commit
  2026-02-03): one script, `wepe.py`, no README. It loads DINOv2 ViT-L/14 twice through `torch.hub`
  (banned by MPAID's lint; load from a pinned checkpoint instead) and picks the best threshold on
  the test labels (an oracle; MPAID must use a `calib` threshold).
- **License.** Code: MIT. Weights: DINOv2, Apache-2.0.
- **Compute.** Two DINOv2-L copies (about 1.2 GB in bf16), two passes per image; fast/standard.
- **Verdict.** maybe. G/D/E = 2/3/1. A variant of the shared DINOv2 stability pass.
- **Registry.** papers `wepe-2025`; repos `gh-tmlr-group-wepe`.

### ConV (NeurIPS 2025)

- **Idea.** Consistency verification: an image is suspect when DINOv2's representation changes
  under the mild augmentations DINOv2 was trained to ignore (flip, colour jitter, blur; 20 random
  transforms per image). F-ConV adds a normalizing flow on DINOv2 features which, despite the
  paper's "natural images only" framing, is trained with generated images too; it is not released.
- **Reported results.** ConV (training-free): ImageNet AUROC 87.13, LSUN-Bedroom 87.25, GenImage
  accuracy 80.08, DRCT-2M accuracy 76.84, Sora/Open-Sora AUROC 85.29 (self). The threshold is chosen
  to maximise separation on the evaluated data (oracle).
- **Unseen generators and degradations.** No independent evaluation found. Self-reported curves
  under JPEG, blur and noise, no numbers in the text.
- **Code and weights.** [repo](https://github.com/tmlr-group/ConV) at `e86054a` (last commit
  2025-12-17; an identical copy is at junnie00/ConV). ConV and F-ConV scripts; `.cuda()` and fp16
  hard-coded; DINOv2 through `torch.hub`. No F-ConV weights.
- **License.** Code: MIT. Weights: DINOv2, Apache-2.0.
- **Compute.** About 21 DINOv2-L passes per image, roughly 1 s on the M5 by extrapolation from
  RIGID's timing (unmeasured). Standard profile.
- **Verdict.** maybe. G/D/E = 2/3/2. Variant of the DINOv2 stability pass; ten times RIGID's cost.
- **Registry.** papers `conv-2025`; repos `gh-tmlr-group-conv`.

### DEnD (NeurIPS 2025)

- **Idea.** Differential energy: compares DINOv2's contrastive (InfoNCE-style) energy for an image
  and its noisy copy (Gaussian noise, variance 0.04) against the other images of a batch (N = 128,
  temperature 0.6). The authors argue self-supervised training minimises this score on natural
  images, so high values indicate generated ones. No training.
- **Reported results.** ImageNet AUROC 94.81 (RIGID 83.73, AEROBLADE 57.87 in the same table),
  LSUN-Bedroom 96.05, GenImage accuracy 89.37 (weakest on SD V1.5, 71.88), AIGCDetectBenchmark
  accuracy 89.82, Sora/Open-Sora AUROC 89.07; about 0.5 s per batch of 128 on an RTX 4090 (self).
- **Unseen generators and degradations.** No independent evaluation found. Caveat from the code:
  each image's score depends on the other images of its batch, and the released `detect.py` builds
  batches from the real folder and the fake folder separately, so every batch holds one class.
  Single-image use needs a fixed reference batch of real images; how that changes accuracy is
  unverified. Accuracy also varies with batch size (ImageNet AUROC 89.53 at N = 16).
- **Code and weights.** [repo](https://github.com/dav-joy-thon/DEnD-Detection) at `2bb0b2e` (last
  commit 2026-05-12): one script; `.cuda()` and fp16 hard-coded; DINOv2 through `torch.hub`; best
  threshold picked on test labels (oracle).
- **License.** Code: MIT. Weights: DINOv2, Apache-2.0.
- **Compute.** Two DINOv2-L passes per image plus cached features of the reference batch;
  fast/standard.
- **Verdict.** maybe. G/D/E = 2/3/2. Best self-reported numbers of the DINOv2 group, but the
  batch-relative score must be re-validated with a fixed real reference set before it is trusted.
- **Registry.** papers `dend-2025`; repos `gh-dav-joy-thon-dend-detection`.

### WaRPAD (NeurIPS 2025)

- **Idea.** Measures how sensitive DINOv2's embedding is to perturbations along Haar-wavelet
  high-frequency directions, on 16-36 rescaled patches of the image, averaged; real images are more
  robust. No training.
- **Reported results.** AUROC Synthbuster 0.834, GenImage 0.946, Deepfake-LSUN-Bedroom 0.934, and
  0.765 on an AI-art set (self).
- **Unseen generators and degradations.** No independent evaluation found; the comparisons in the
  HFI and RDD papers come from the same group (Choi, Lee, Lee). Third-party (a competing method's
  preprint, arXiv 2603.21619): mean AUROC 0.658 on OpenFake, 0.779 on Semi-Truths and 0.956 on
  GenImage, with a runtime 45-60 times theirs on an A100. JPEG robustness is not measured by
  anyone.
- **Code and weights.** [repo](https://github.com/sungikchoi/WaRPAD) at `59f2b38` (last commit
  2026-01-14): GenImage replication scripts; DINOv2 through `torch.hub`, `pytorch_wavelets`,
  `.cuda()` hard-coded.
- **License.** Code: none (all rights reserved), so MPAID would re-implement from the paper.
  Weights: DINOv2, Apache-2.0.
- **Compute.** Two DINOv2-L passes per patch, 16-36 patches (batched); about 1-3 s per image on the
  M5 (estimate). Standard profile.
- **Verdict.** maybe. G/D/E = 2/3/2. Best self-reported Synthbuster result of the DINOv2 group;
  needs a clean-room re-implementation.
- **Registry.** papers `warpad-2025`; repos `gh-sungikchoi-warpad`.

### AEROBLADE (CVPR 2024)

- **Idea.** A latent-diffusion image has already passed through its generator's autoencoder, so
  encoding and decoding it again changes it very little. AEROBLADE takes the LPIPS distance (VGG,
  second layer) between the image and its reconstruction, minimised over several autoencoders (SD1,
  SD2, Kandinsky 2.1); a low distance means generated. No training; a threshold is needed.
- **Family decision.** Listed here, not under `reconstruction`, because it trains nothing: MPAID
  needs only public autoencoders and LPIPS weights, and it is judged like any training-free pass
  (threshold calibration, robustness). The `reconstruction` page points here.
- **Reported results.** AP 0.978-0.999 on SD1.1, SD1.5, SD2.1, Kandinsky 2.1 and Midjourney
  4/5/5.1 against LAION reals (self). Latent-diffusion models only, by design.
- **Unseen generators and degradations.** Independent, Deja VAE (4,000-image subsets, real-only
  split-conformal thresholds): TPR at 5% FPR 56.8% on GenImage (worst generator 10.0%, TPR at 1%
  FPR 25.1%) while 48.0% of mildly degraded real photos are flagged; Chameleon 5.2% (22.9%
  degraded-real FPR); Synthbuster 8.9% (worst generator 0%; 25.0%). Independent audit: switching
  the LPIPS backbone from AlexNet to VGG-16 moves AUROC by 0.085, resize versus native preprocessing
  moves per-generator AUROC by up to 0.38, and without identical re-encoding JPEG-50 images score
  higher than clean ones. Third-party re-runs agree it fails outside latent diffusion: ForenSynths
  (GANs) accuracy 45.7% (DTB paper), LSUN-Bedroom AUROC 0.476 (RDD paper). Its own authors show it
  is vulnerable to adversarial examples (arXiv 2608.16646).
- **Code and weights.** [repo](https://github.com/jonasricker/aeroblade) at `50fc2b2` (last commit
  2024-12-09), inference code yes (diffusers, fp16, CUDA or CPU device options). Autoencoders:
  `CompVis/stable-diffusion-v1-1`, `stabilityai/stable-diffusion-2-base` (no longer downloadable:
  the Hugging Face API returns 401 for Stability's SD 2.x repos),
  `kandinsky-community/kandinsky-2-1` (MoVQ). LPIPS weights from richzhang/PerceptualSimilarity.
- **License.** Code: none (all rights reserved), so MPAID would re-implement (short). Weights: SD1
  CreativeML OpenRAIL-M (custom, use-based restrictions); Kandinsky 2.1 Apache-2.0; LPIPS
  BSD-2-Clause. Permissive autoencoders for a bank: `stabilityai/sd-vae-ft-mse` and `sdxl-vae`
  (MIT), FLUX.1-schnell and FLUX.2-klein-4B autoencoders (Apache-2.0), Qwen-Image VAE (Apache-2.0).
  SD3 and SD3.5 autoencoders are gated under Stability's non-commercial or community licenses;
  FLUX.1-dev and FLUX.2-dev are non-commercial.
- **Compute.** One encode-decode per autoencoder at native resolution plus LPIPS; 699 ms per image
  measured on an Apple M5 by Deja VAE. Under 2 GB of memory. Standard profile.
- **Verdict.** maybe. G/D/E = 2/4/2. A genuinely different signal (the exact-decoder trace), strong
  on unprocessed images from open latent-diffusion models and nearly useless after resizing or for
  closed models; needs thresholds calibrated on degraded real images.
- **Registry.** papers `aeroblade-2024`; repos `gh-jonasricker-aeroblade`,
  `gh-richzhang-perceptualsimilarity`.

### HFI and RDD (arXiv 2024; CVPR 2026)

- **Idea.** Same group. HFI ("high-frequency influence") replaces the raw autoencoder
  reconstruction distance with a measure of how the autoencoder distorts the image's high-frequency
  content, reducing the bias that image complexity puts on AEROBLADE-style scores; it also serves as
  an implicit watermark for a known model. RDD ("A Debiased Reconstruction-based Framework", CVPR
  2026) adds a debiased latent-space score from the diffusion U-Net (one step, t = 0.05). No
  training; thresholds needed.
- **Reported results.** HFI: GenImage AUPR 0.977, Synthbuster 0.825, 0.255 s per sample (self).
  RDD: GenImage AUROC 0.981, Deepfake-LSUN-Bedroom 0.940, 0.292 s per sample for the image-space
  score (self).
- **Unseen generators and degradations.** No independent evaluation found. They inherit
  AEROBLADE's dependence on the generator's exact autoencoder (see Deja VAE below).
- **Code and weights.** No code linked from the arXiv or CVF pages. Autoencoders: SD1.4, SD2-base,
  Kandinsky 2.1 and MiniSD (MiniSD license unverified); RDD also needs an SD U-Net.
- **License.** Paper only. Weights as for AEROBLADE.
- **Compute.** AEROBLADE's cost plus one U-Net pass for RDD; standard profile.
- **Verdict.** maybe. G/D/E = 2/3/3. Implement as a variant of the autoencoder pass only if that
  pass helps on `val`.
- **Registry.** papers `hfi-2024`, `rdd-2026`; repos none.

### Deja VAE, training-free variant (arXiv 2026)

- **Idea.** A study of when autoencoder traces reveal generated images. The training-free score
  (TF) compares mid-layer (8-18) DINOv3 features of the image and of its copy through the SD
  autoencoder (ft-MSE decoder), on a native-resolution centre crop of at most 256 px. Its stronger
  heads (I, P) are small classifiers trained on real images and their autoencoder copies only; the
  paper does not say their weights are released.
- **Reported results.** Real-only split-conformal thresholds, TPR at 5% FPR (Table 2): TF 43.6% on
  GenImage, 27.7% on Chameleon, 23.5% on Synthbuster, while flagging only 5.5/0.8/4.1% of degraded
  real photos; head I 87.5/33.9/84.5%; head P 78.6/49.2/74.7%; head P fused with SimLBR
  91.5/87.1/91.9% (self).
- **Unseen generators and degradations.** Self-reported for its own method (single author), but
  it is the most careful test of the family: the trace is strongest under the exact decoder
  (near-identical decoder versions detect 7-42% of images, the exact one 94-100%); one resize with
  JPEG re-save, or a mild blur, costs the trained detectors 19-27 points; no autoencoder in its bank
  restores the training-free signal on Chameleon; pixel-space generators (DALL-E 2, GLIDE) are
  weakly detected; Chameleon scores shrink on a size-matched version (head P 49.2 to 37.6%).
- **Code and weights.** [repo](https://github.com/iamsaugatpandey/deja-vae) at `6cf130e` (last
  commit 2026-12-03): experiment code run on an Apple M5 with MPS, per-image scores of every method
  (useful to check MPAID's harness), size-matching lists; includes robustness-evaluation scripts.
  Weights: DINOv3 ViT-L/16 and `stabilityai/sd-vae-ft-mse`.
- **License.** Code: MIT. Weights: DINOv3 License (custom, gated; see the `vfm` page) and MIT (VAE).
- **Compute.** One autoencoder copy plus two DINOv3-L passes per image; head I without a copy runs
  at 58 ms per image (self, Apple M5). Standard profile.
- **Verdict.** maybe. G/D/E = 2/3/2. Its selling point is the low false-positive rate on degraded
  real photos; it overlaps the autoencoder pass and DINOv3 `vfm` passes. The real-only heads would
  fall under MPAID's last-resort "tiny head" rule (open question).
- **Registry.** papers `deja-vae-2026`; repos `gh-iamsaugatpandey-deja-vae`.

### CLIDE (WACV 2026)

- **Idea.** Scores the conditional likelihood of an image's CLIP ViT-L/14 embedding given its
  nearest neighbours in a reference set of real images (5,000 COCO images; k = 500 and m = 400 in
  the paper's notation). A domain-specific variant swaps in in-domain real references. No training;
  threshold = mean + 1 standard deviation of real scores.
- **Reported results.** Average AUC 0.91 over 20 generators and above 0.8 under the perturbations
  tested; 0.25 s per image (self). Its tables put RIGID at 0.51, AEROBLADE at 0.52 and ZED at 0.69.
- **Unseen generators and degradations.** No independent evaluation found. The paper shares
  authors with Manifold Induced Biases, so its MIB comparison is not independent.
- **Code and weights.** [repo](https://github.com/FujitsuResearch/domain-adaptive-image-detection)
  at `9ce640e` (last commit 2026-01-18), inference code yes; it also contains an unofficial ZED
  implementation built on SReC. Weights: `openai/clip-vit-large-patch14`; reference images: COCO
  (MPAID could use its own `calib` reals instead).
- **License.** Code: CC BY-NC 4.0 plus a notice that commercial use is prohibited and patent rights
  are reserved. Weights: the CLIP model card states no license; OpenAI's CLIP code repository is
  MIT. Flags: non-commercial, custom (patent reservation).
- **Compute.** One CLIP-L pass plus a nearest-neighbour search over 5,000 cached embeddings;
  fast/standard.
- **Verdict.** maybe. G/D/E = 3/3/2. Simple and claimed robust; flagged non-commercial, with patent
  rights reserved. Whether a reference-set fit counts as calibration is an open question.
- **Registry.** papers `clide-2026`; repos `gh-fujitsuresearch-domain-adaptive-image-detection`.

### Denoising Trajectory Biases (NeurIPS 2025)

- **Idea.** Inverts the image with 50 DDIM steps of Stable Diffusion 1.5 (prompted with a BLIP
  caption), collects the predicted clean images along the denoising trajectory, and sums their CLIP
  ViT-L/14 similarity to the input: generated images converge to themselves earlier. No training;
  fixed threshold 0.75.
- **Reported results.** Over 21 generators, accuracy 90.6% and AP 97.5% (self): ForenSynths (GANs)
  89.9/97.4, GenImage 89.6/97.3, and a new-generator set (DALL-E 3, Firefly, Midjourney v5, SDXL,
  FLUX, SD3) 92.9/97.8. Average AP under perturbations: blur 81.3, crop 98.1, JPEG 80.7, resize
  95.5 (clean 97.3). Same tables: AEROBLADE 67.9/73.5, MIB 65.0/73.9, ZeroFake 62.3/65.5.
- **Unseen generators and degradations.** No independent evaluation found. The authors note
  degradation under heavy compression or blur.
- **Code and weights.** [repo](https://github.com/Eleven4AI/DTAD) at `da050e7` (last commit
  2026-02-03): inversion and evaluation scripts, vendored diffusers 0.11.1 and BLIP code, `.cuda()`
  hard-coded; the new-generator test set is on Zenodo (record 15468713). Weights:
  `runwayml/stable-diffusion-v1-5` (now redirects to the
  `stable-diffusion-v1-5/stable-diffusion-v1-5` mirror), the BLIP base captioning checkpoint
  (`.pth`, pickle, from Salesforce storage), OpenAI CLIP ViT-L/14.
- **License.** Code: none (all rights reserved); the vendored diffusers (Apache-2.0) and BLIP
  (BSD-3-Clause) code keep their upstream licenses. Weights: CreativeML OpenRAIL-M (custom),
  BSD-3-Clause (BLIP repo), MIT (CLIP code repo).
- **Compute.** BLIP caption, 50 SD 1.5 U-Net steps at 512 x 512 in fp32, then CLIP on the
  trajectory; likely tens of seconds per image on the M5 (estimate). Deep profile.
- **Verdict.** maybe (later). G/D/E = 3/3/4. Best self-reported generalisation in the family,
  including 2024-era generators, but slow, unlicensed code and no independent check.
- **Registry.** papers `dtb-2025`; repos `gh-eleven4ai-dtad`.

### ZED (ECCV 2024)

- **Idea.** A lossless image coder trained on real images predicts every pixel's distribution; ZED
  compares the actual coding cost with the coder's expected cost (entropy) at several resolutions.
  Generated images are less "surprising" than real ones. No training on generated images; the
  paper says accuracy depends critically on choosing a good threshold.
- **Reported results.** Average AUC 90.0 for the |D01| statistic over the paper's generators
  (self). Stated limitation: compressed or resized web images.
- **Unseen generators and degradations.** No independent benchmark found. Third-party re-runs: 0.723
  (FSD paper), 0.69 (CLIDE paper), 0.707 (RAW-RGB paper, non-standard protocol).
- **Code and weights.** The [ZED repo](https://github.com/grip-unina/ZED) at `936107b` (last commit
  2024-09-26) is a placeholder ("Code: Coming Soon"). The coder is SReC:
  [repo](https://github.com/caoscott/SReC) at `d18c442` (last commit 2020-04-08) with
  `openimages.pth` (18.4 MB) and `imagenet64.pth` (22.3 MB), both pickle. ZED's main coder was
  "pre-trained on Open Images"; whether it is the public SReC checkpoint is unverified (ZED's LAION
  and COCO coders were trained by its authors and are not released).
- **License.** ZED repo: GRIP-UNINA custom licence, informational and nonprofit use only. SReC code
  and weights: MIT. Flags (ZED repo): non-commercial, custom.
- **Compute.** A small CNN coder; the theoretical code length needs no arithmetic coder. Fast
  profile (unmeasured).
- **Verdict.** maybe. G/D/E = 2/5/3. The only coding-cost signal available; re-implement from the
  paper on the MIT SReC coder and expect trouble with recompressed images.
- **Registry.** papers `zed-2024`, `srec-2020`; repos `gh-grip-unina-zed`, `gh-caoscott-srec`.

### Manifold Induced Biases (ICLR 2025)

- **Idea.** Estimates the curvature and gradient of Stable Diffusion 1.4's learned probability
  manifold around the image (conditioned on a LLaVA caption, with CLIP) and uses the generator's
  biases toward certain regions as a zero-shot score; a few-shot extension exists.
- **Reported results.** Average AUC 0.835 (self); threshold from 1,000 real images; 2.1 s per sample
  on an A100.
- **Unseen generators and degradations.** No independent benchmark. Third-party re-runs are weaker:
  accuracy 65.0%, AP 73.9% over 21 generators, and 54.8/61.9 on DALL-E 3, Firefly, Midjourney v5,
  SDXL, FLUX and SD3 (DTB paper).
- **Code and weights.**
  [repo](https://github.com/JonathanBrok/Manifold-Induced-Biases-for-Zero-shot-and-Few-shot-Detection-of-Generated-Images)
  at `1e42a51` (last commit 2025-03-01). Weights: SD 1.4, `llava-hf/llava-1.5-7b-hf`,
  `openai/clip-vit-large-patch14`.
- **License.** Code: none (all rights reserved). Weights: CreativeML OpenRAIL-M; LLaVA-1.5 under
  the Llama 2 license (custom).
- **Compute.** A 7B captioner (13-14 GB in bf16) plus SD U-Net passes, loaded one after the other;
  deep profile.
- **Verdict.** skip. G/D/E = 2/3/4. Heavy, unlicensed, and weak in third-party tests.
- **Registry.** papers `manifold-induced-biases-2025`; repos
  `gh-jonathanbrok-manifold-induced-biases-for-zero-shot-and-few-shot-detection-of-generated-images`.

### EIRES (CVPR 2026 Findings)

- **Idea.** Edits the image with a text-guided editor and measures how the autoencoder
  reconstruction error shifts between the original and the edited version; real and generated images
  shift differently. No training.
- **Reported results.** GenImage AUROC 0.941 (self); its tables put RIGID at 0.746 and MIB at 0.795.
- **Unseen generators and degradations.** No independent evaluation found.
- **Code and weights.** [repo](https://github.com/jiangw-0/ERIES) (repository name misspelt) at
  `e91a34c` (last commit 2026-08-23). Needs an image editor at test time (ERNIE-iRAG-Edit or a
  FLUX.1 model in the paper and code) plus the SD 1.5 autoencoder.
- **License.** Code: MIT, but parts are adapted from AEROBLADE's code, which has no license.
  Weights: depend on the editor (not checked per model).
- **Compute.** An editing model (FLUX-class) per image; deep profile at best.
- **Verdict.** skip. G/D/E = 2/3/4. Test-time editing is too heavy and adds a second license chain.
- **Registry.** papers `eires-2026`; repos `gh-jiangw-0-eries`.

### RAW-RGB alignment (CVPR 2026)

- **Idea.** Learns, from real RAW-RGB pairs only (MIT-Adobe FiveK), a shared feature space between
  a camera's RAW data and the RGB image it produced (RGB vision transformer, RAW graph network and
  RAW pixel autoencoder branches). Generated RGB images lack a consistent RAW counterpart. Zero-shot
  with respect to generators; a fine-tuned variant uses extra prior knowledge.
- **Reported results.** Average pairwise AUC 0.925 in its own zero-shot protocol, against MIB
  0.734, ZED 0.707, FSD 0.683, AEROBLADE 0.641 and ZeroFake 0.640 (self).
- **Unseen generators and degradations.** No independent evaluation found.
- **Code and weights.** None found (CVF page, paper and supplementary material checked).
- **License.** n/a.
- **Compute.** Unknown.
- **Verdict.** blocked (no weights; MPAID cannot train it). G/D/E = 2/5/5.
- **Registry.** papers `raw-rgb-alignment-2026`; repos none.

## Not pursued

- MINDER, "Understanding and Improving Training-Free AI-Generated Image Detections with Vision
  Foundation Models" (arXiv 2024), https://arxiv.org/abs/2411.19117: a RIGID-family variant
  sharing an author with RIGID; no code.
- Efficient Zero-Shot AI-Generated Image Detection (arXiv 2026), https://arxiv.org/abs/2603.21619:
  training-free frequency perturbation of representations; no code; self-reported faster than RIGID.
  Re-implementable later if the DINOv2 stability pass proves useful.
- ZeroFake (ACM CCS 2024), https://doi.org/10.1145/3658644.3690297: inversion-and-edit similarity;
  no code found; weak in third-party re-runs (accuracy 62.3% in the DTB paper, 0.640 in RAW-RGB).
- "Beyond Generation" diffusion-based low-level feature extractor (CVPR 2025),
  https://openaccess.thecvf.com/content/CVPR2025/html/Zhong_Beyond_Generation_A_Diffusion-based_Low-level_Feature_Extractor_for_Detecting_AI-generated_CVPR_2025_paper.html:
  one-class detector whose extractor the authors trained on real images and diffusion-denoised
  copies; no code or weights found.
- Recovery-based black-box detection (CVPR 2025),
  https://openaccess.thecvf.com/content/CVPR2025/html/Bai_Wheres_the_Liability_in_the_Generative_Era_Recovery-based_Black-Box_Detection_CVPR_2025_paper.html:
  needs the suspected generator's API or a trained surrogate; conflicts with local-only rules.
- Training-free video detectors (spatial-temporal likelihoods, CVPR 2026; D3, ICCV 2025): video
  only.
- SimLBR (CVPR 2026) and MIRROR (arXiv 2602.02222): detectors trained by their authors on DINOv3
  features; covered on the `vfm` page.

## Open questions

- Calibration scope: do real-only fits count as "calibration" under rule 12 (CLIDE's reference
  set, a refit of FSD's Gaussian mixture on MPAID reals, DEnD's reference batch, conformal
  thresholds)? Proposal: yes, when fitted on `calib` real images only and versioned with the pass.
- Licenses: FSD (CC BY-NC-SA 4.0), CLIDE (CC BY-NC 4.0 plus patent reservation) and the ZED repo
  (GRIP non-commercial) are usable since 2026-12-04, flagged. Methods whose code has no license
  (AEROBLADE, WaRPAD, DTB) may be re-implemented from their papers or run from their upstream code,
  fetched at install time and never copied into the repository.
- Autoencoder bank: which VAEs to include (SD 1.x under OpenRAIL-M; MIT `sd-vae-ft-mse` and
  `sdxl-vae`; Apache-2.0 FLUX.1-schnell, FLUX.2-klein and Qwen-Image; gated SD3.5 community
  license?). Gated click-through terms must be accepted on Hugging Face first. SD 2.x autoencoders
  are no longer downloadable from Stability's Hugging Face repos; mirrors have unverified
  provenance.
- Score direction and hyperparameters (RIGID noise level, WePe noise scale, ConV transforms, DEnD
  reference batch) must be frozen on `calib`/`val`. Phase 3 should log per-generator AUROC and
  TPR at fixed FPR, not only pooled numbers: the audit shows pooled AUROC hiding inversions.
- Benchmark hygiene for these passes: re-encode real and generated images identically (format,
  quality, size), and use size-matched Chameleon and Synthbuster (Deja VAE publishes matching
  lists); scores on the original Chameleon drop when image size is matched.
- Real-only trained heads on frozen features (Deja VAE I/P, which never see a generated image):
  allowed under the last-resort "tiny head" rule, or out of scope?
- Quorum grouping: count all autoencoder-based passes as one architecture, and all DINOv2/DINOv3
  perturbation passes as one group shared with `vfm`.
