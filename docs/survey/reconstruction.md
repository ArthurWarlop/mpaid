# Reconstruction-based detectors (`reconstruction`)

_Surveyed 2026-12-03 and 2026-12-04. Links opened and licenses read on those dates; commits are the
default-branch HEAD when checked. Numbers are self-reported unless marked otherwise: "independent"
means a study with no author overlap with the method, "third-party" means a competing method's paper
re-running it. Times per image are estimates unless a measurement is cited._

**Role in MPAID.** A `reconstruction` pass runs the image through a generator's diffusion model or
autoencoder (inversion, reconstruction, one denoising step, a trajectory) and feeds the error map or
features to a classifier that the method's authors trained. Under MPAID's rules such a pass is
usable only if that classifier's weights are released under a usable license; the training-free
versions of the same idea are on the `zero_shot` page. Multi-step DDIM with 0.5-1B-parameter U-Nets
makes the family slow on a Mac, so any pass would sit in the `deep` profile.

**Bottom line.**

- Nothing in this family is worth a pass for v1. The four detectors with released weights (DIRE,
  DistilDIRE, DNF, FIRE) were trained on ADM-era data (DiffusionForensics, LSUN-Bedroom, ImageNet),
  none has independent evidence of generalisation, and DIRE is near chance in every independent
  table found (Chameleon in the AIDE paper, B-Free's tables, Co-Spy-Bench); DistilDIRE scores AUC
  0.52 on Deepfake-Eval-2024.
- DIRE's headline results rest on a format shortcut: in DiffusionForensics the real images are JPEG
  (quality 95) and the generated ones PNG. With both classes JPEG-compressed DIRE falls to 50%
  accuracy, and format conversion alone separates the classes (AEROBLADE, CVPR 2024, appendix). The
  seed's attribution of this finding to "Fake or JPEG?" is wrong: that paper documents the same JPEG
  and size biases in GenImage and states that it does not evaluate DIRE.
- The 2024-2026 methods with better self-reported generalisation (LaRE^2, FakeInversion, TSG,
  LATTE, DID, DEUA, R^2BD, SARE, GRRE, FIND, GFRE, RED) released no usable weights: blocked.
  LaRE^2's weights were deleted and TSG's Google Drive folder returns 404.
- Two 2026 papers report that reconstruction-based detectors, trained and training-free, are
  vulnerable to adversarial examples (arXiv 2604.12781 and 2608.16646); a caveat for the whole
  family.
- Training-free reconstruction methods (AEROBLADE, HFI/RDD, Denoising Trajectory Biases, EIRES) are
  covered on the `zero_shot` page; an AEROBLADE-style autoencoder distance over a bank of
  permissively licensed VAEs is the family's only practical idea for MPAID.

## Summary

| Candidate | Venue | Code | Weights | License (code / weights) | 24 GB mps | Verdict (G/D/E) |
|---|---|---|---|---|---|---|
| DIRE | ICCV 2023 | ZhendongWang6/DIRE (archived) | ResNet-50 .pth on Baidu, RecDrive, OneDrive + ADM 256x256 .pt (2.2 GB, pickle) | none (all rights reserved) / none stated; ADM from MIT repo | slow (40 ADM steps) | skip, 1/3/4 |
| DistilDIRE | ICML 2024 workshop | miraflow/DistilDIRE | HF yevvonlim/distildire, 2 x 283 MB .pth (pickle) + ADM | none (all rights reserved) / none stated | yes | skip, 1/3/3 |
| DNF | ECAI 2025 | YichiCS/Diffusion-Noise-Feature | HF toru0035/DNF, 4 x 283 MB .pth (pickle); newer ones "soon" | MIT / MIT | slow (20 DDIM steps) | skip, 1/3/3 |
| FIRE | CVPR 2025 | Chuchad/FIRE | Google Drive, 2 .pt (pickle, size unverified) | MIT / none stated | yes, `.cuda()` hard-coded | skip, 1/3/3 |
| LaRE^2 | CVPR 2024 | luo3300612/LaRE | deleted | Apache-2.0 / - | - | blocked, 2/3/5 |
| FakeInversion | CVPR 2024 | zip on project page (unverified) | none | unverified / - | - | blocked, 2/3/5 |
| TSG | ACM MMAsia 2025 | NuayHL/TimeStepGenerating | Drive folder returns 404 | MIT / - | - | blocked, 2/3/5 |
| LATTE | arXiv 2025 | AnaMVasilcoiu/LATTE-Diffusion-Detector | none | none (all rights reserved) / - | - | blocked, 2/3/5 |
| DID (difference-in-difference) | CVPR 2026 | Qixinyi1122-lucky/DID | none | MIT / - | - | blocked, 1/3/5 |
| SeDID | arXiv 2023 | none | none | - / - | - | blocked, 1/3/5 |
| AEROBLADE, HFI/RDD, DTB, EIRES | see `zero_shot` | | | | | |

## Candidates

### DIRE (ICCV 2023)

- **Idea.** DDIM-inverts the image with a pixel-space ADM diffusion model (ImageNet 256x256
  unconditional or LSUN-Bedroom), reconstructs it, and trains a ResNet-50 on the absolute
  reconstruction error (the "DIRE" map), on the premise that diffusion images are reconstructed
  better than real ones.
- **Reported results.** Near-perfect accuracy and AP on its own DiffusionForensics benchmark
  (LSUN-Bedroom, ImageNet and CelebA-HQ generators) (self).
- **Format-bias finding.** AEROBLADE's appendix (independent) shows that DiffusionForensics stores
  real images as JPEG (quality 95) and generated ones as PNG: with both JPEG-compressed DIRE's
  accuracy drops to 0.500-0.502, and format conversion alone yields 0.997-0.999. "Fake or JPEG?"
  (arXiv 2403.17608) shows the analogous JPEG (quality about 96 for ImageNet reals) and image-size
  biases in GenImage, and that removing them helps detectors generalise (size-controlled training:
  cross-generator accuracy of ResNet-50 71.68 to 82.74% and Swin-T 74.09 to 85.83%;
  JPEG-controlled training gains 13.26 points on JPEG-95 test images); it does not evaluate DIRE.
- **Unseen generators and degradations.** Independent: AEROBLADE measures DIRE at AP 0.457-0.513
  and TPR 0.000 at 5% FPR on latent-diffusion images; AIDE's Chameleon table (DIRE retrained)
  gives 58.19/59.71/57.83% accuracy with only 3.25/11.86/2.09% of fakes detected; B-Free's tables
  put it near chance (balanced accuracy about 50%, AUC 35.2 on its unbiased GenImage variant);
  CO-SPY (DIRE retrained on DRCT data) reports Co-Spy-Bench AP 81.8 and accuracy 63.4, in-the-wild
  AP 71.3 and accuracy 59.8. Third-party re-runs: ImageNet AUROC 52.70 (ConV paper), AUC 74.6 (ZED
  paper).
- **Code and weights.** [repo](https://github.com/ZhendongWang6/DIRE) at `1f89fff` (last commit
  2024-09-26; archived), inference code yes; DDIM inversion is launched with `mpiexec`. Detector
  weights: ResNet-50 `.pth` (pickle) on BaiduDrive, RecDrive and OneDrive (sizes unverified).
  Diffusion weights: `256x256_diffusion_uncond.pt` from openai/guided-diffusion (2,211,383,297 B,
  pickle).
- **License.** Code: no top-level license (all rights reserved); the bundled guided-diffusion code
  is MIT. Detector weights: no license stated. ADM weights: published with the MIT guided-diffusion
  repo.
- **Compute.** 20 DDIM inversion plus 20 reconstruction steps of a roughly 550M-parameter U-Net at
  256 px; 2.8 s per image on an RTX A6000 (TSG paper), likely over 10 s on the M5 (estimate). fp16
  and CUDA defaults. Deep profile.
- **Verdict.** skip. G/D/E = 1/3/4. Shortcut-trained, slow, unlicensed.
- **Registry.** papers `dire-2023`, `fake-or-jpeg-2024`; repos `gh-zhendongwang6-dire`,
  `gh-openai-guided-diffusion`.

### DistilDIRE (ICML 2024 workshop)

- **Idea.** Distils DIRE into a ResNet-50 that takes the image plus a single-step ADM noise
  prediction instead of a 20-step inversion and reconstruction.
- **Reported results.** 3.2 times faster than DIRE (self). The released checkpoints are trained on
  CelebA-HQ and ImageNet ADM-era data.
- **Unseen generators and degradations.** Independent, Deepfake-Eval-2024 (TrueMedia):
  off-the-shelf AUC 0.52, accuracy 0.61, recall 0.87; AUC 0.56 after fine-tuning on that data.
- **Code and weights.** [repo](https://github.com/miraflow/DistilDIRE) at `5de48cf` (last commit
  2024-08-02), inference code yes. Weights:
  [HF yevvonlim/distildire](https://huggingface.co/yevvonlim/distildire) (revision `1318c17`):
  `celebahq-distil-dire-34e.pth` and `imagenet-distil-dire-11e.pth`, 282,704,893 B each, pickle;
  also needs the ADM 256x256 checkpoint (2.2 GB, pickle).
- **License.** Code: none (all rights reserved). Weights: no license on the model card.
- **Compute.** One ADM U-Net pass plus a ResNet-50 at 256 px; under 1 s on the M5 (estimate);
  about 3 GB. Standard profile.
- **Verdict.** skip. G/D/E = 1/3/3. No license, ADM-era training data, chance level on
  Deepfake-Eval-2024.
- **Registry.** papers `distildire-2024`; repos `gh-miraflow-distildire`.

### DNF (ECAI 2025)

- **Idea.** Uses the noise estimated along a 20-step DDIM inverse process of a pixel-space
  diffusion model as the input representation of a ResNet-50 classifier.
- **Reported results.** 99.8% accuracy on LSUN-Bedroom-based tests (self); the latest arXiv
  version acknowledges format bias in that data.
- **Unseen generators and degradations.** No independent evaluation found.
- **Code and weights.** [repo](https://github.com/YichiCS/Diffusion-Noise-Feature) (renamed from
  YichiCS/DNF) at `1f36193` (last commit 2026-01-28); the README says new checkpoints "will release
  soon". Old checkpoints: [HF toru0035/DNF](https://huggingface.co/toru0035/DNF) (revision
  `47e8299`, 2024-07-03), four `res256np_ddim20_{celeba,cnnspot,imagenet,lsun}.pth` files of
  282,582,155 B each, pickle. The diffusion model is hosted on heibox (license unverified).
- **License.** Code: MIT. Weights: MIT (model card).
- **Compute.** 20 DDIM steps at 256 px plus a ResNet-50; several seconds per image on the M5
  (estimate). Deep profile.
- **Verdict.** skip. G/D/E = 1/3/3. Licensed and downloadable, but trained on narrow, format-biased
  data with no evidence beyond it.
- **Registry.** papers `dnf-2025`; repos `gh-yichics-diffusion-noise-feature`.

### FIRE (CVPR 2025)

- **Idea.** Reconstructs the image through the SD 1.5 autoencoder, uses a learned frequency mask
  (ESPCN-based) to focus the reconstruction error on mid and high frequencies, and trains a
  ResNet-50 on the result.
- **Reported results.** About 100% AUC and accuracy on DiffusionForensics; on the authors' own
  LAION-real sets AUC/accuracy 72.0/68.1 for DALL-E 3, 78.1/72.9 for Kandinsky 3 and 66.2/64.7 for
  Midjourney (self).
- **Unseen generators and degradations.** No independent evaluation found. The released
  checkpoints are trained on DiffusionForensics ADM data, which carries the JPEG-versus-PNG
  shortcut described under DIRE.
- **Code and weights.** [repo](https://github.com/Chuchad/FIRE) at `ff1a316` (last commit
  2025-05-01), inference code yes, `.cuda()` hard-coded. Weights: Google Drive
  `imagenet_w_adm.pt` and `lsunbedroom_w_adm.pt` (pickle; sizes unverified).
- **License.** Code: MIT. Weights: none stated. SD 1.5 autoencoder: CreativeML OpenRAIL-M.
- **Compute.** One autoencoder encode-decode plus small CNNs at 256 px; well under 1 s (estimate).
  Standard profile.
- **Verdict.** skip. G/D/E = 1/3/3. Cheap to run, but the only released detectors are trained on
  shortcut-prone ADM data and reach 66-78 AUC on recent generators even in the authors' own tests.
- **Registry.** papers `fire-2025`; repos `gh-chuchad-fire`.

### LaRE^2 (CVPR 2024)

- **Idea.** Latent reconstruction error: one noising and denoising step of SD 1.5's U-Net in latent
  space (t = 200, an ensemble of 4, 256 px) plus an error-guided feature refinement module, trained
  on GenImage.
- **Reported results.** +11.9 accuracy and +12.1 AP over the previous best on GenImage, 8 times
  faster than DIRE (self).
- **Unseen generators and degradations.** Third-party re-runs: 77.91% average GenImage accuracy
  (DEnD paper, trained on SD V1.4); 75.6% average on TSG's benchmark.
- **Code and weights.** [repo](https://github.com/luo3300612/LaRE) at `f8b2966` (last commit
  2024-12-03), training and inference code; the checkpoints were removed (issue #2).
- **License.** Code: Apache-2.0.
- **Compute.** Four SD 1.5 U-Net passes plus a classifier; standard profile.
- **Verdict.** blocked (no weights). G/D/E = 2/3/5.
- **Registry.** papers `lare2-2024`; repos `gh-luo3300612-lare`.

### FakeInversion (CVPR 2024)

- **Idea.** Inverts the image with text-conditioned Stable Diffusion and feeds the inverted noise
  maps and reconstruction, with the image, to a classifier trained on Stable Diffusion fakes and
  LAION reals; the evaluation pairs each fake with real images found by reverse image search.
- **Reported results.** Claims generalisation to unseen text-to-image models on that benchmark
  (self).
- **Unseen generators and degradations.** No independent evaluation found.
- **Code and weights.** The [project page](https://fake-inversion.github.io/) links a zip of code,
  URLs and prompts (`fakeinversion_data_jul16.zip`; contents and size unverified). No weights.
- **License.** Unverified.
- **Verdict.** blocked (no weights). G/D/E = 2/3/5.
- **Registry.** papers `fakeinversion-2024`; repos none.

### TSG, Time Step Generating (ACM MMAsia 2025)

- **Idea.** Feeds features from a pretrained ADM U-Net at a small time step (t = 0 to 50) to a
  ResNet-50, with no inversion.
- **Reported results.** Average accuracy 94.9% (t = 0) against LaRE^2 75.6% and DIRE 61.8% on its
  benchmark; 0.26 s per image against 2.8 s for DIRE on an RTX A6000 (self).
- **Unseen generators and degradations.** No independent evaluation found.
- **Code and weights.** [repo](https://github.com/NuayHL/TimeStepGenerating) at `8450521` (last
  commit 2024-11-21); the Google Drive weights folder returns HTTP 404.
- **License.** Code: MIT.
- **Verdict.** blocked (no weights). G/D/E = 2/3/5.
- **Registry.** papers `tsg-2025`; repos `gh-nuayhl-timestepgenerating`.

### LATTE (arXiv 2025)

- **Idea.** Embeds the latent trajectory over several denoising steps (default backbone SD 2.1) and
  trains a classifier on it.
- **Reported results.** On Chameleon it reports 63.8 and 68.3 against AIDE's 62.6 and 65.8 in the
  same table (self).
- **Unseen generators and degradations.** No independent evaluation found.
- **Code and weights.** [repo](https://github.com/AnaMVasilcoiu/LATTE-Diffusion-Detector) at
  `958d5e9` (last commit 2025-10-20), training code, no weights. Its default SD 2.1 weights are no
  longer public on Hugging Face.
- **License.** Code: none (all rights reserved).
- **Verdict.** blocked (no weights). G/D/E = 2/3/5.
- **Registry.** papers `latte-2025`; repos `gh-anamvasilcoiu-latte-diffusion-detector`.

### DID, difference-in-difference (CVPR 2026)

- **Idea.** Reconstructs the image twice with ADM (x' from x, then x'' from x') and uses the
  second-order residual |x - x'| - |x' - x''| to cancel reconstruction noise; ResNet-50 branches on
  the first- and second-order maps are combined by a voting rule.
- **Reported results.** Better accuracy than first-order residuals when training data are limited
  or the training generator does not match the reconstruction model (self).
- **Unseen generators and degradations.** No independent evaluation found.
- **Code and weights.** [repo](https://github.com/Qixinyi1122-lucky/DID) at `317b36f` (last commit
  2026-07-05): reconstruction, training and evaluation code; no detector checkpoints ("Model weights
  are not tracked in this repository").
- **License.** Code: MIT (third-party notices list guided-diffusion, MIT).
- **Compute.** Two full 20-step ADM reconstructions per image, twice DIRE's cost.
- **Verdict.** blocked (no weights; MPAID cannot train it). G/D/E = 1/3/5.
- **Registry.** papers `did-2026`; repos `gh-qixinyi1122-lucky-did`.

### SeDID (arXiv 2023)

- **Idea.** Uses the stepwise error of diffusion inversion and denoising at selected time steps as
  features for a classifier.
- **Reported results.** Not re-checked (nothing to run).
- **Code and weights.** None found. The arXiv comment says AdvML-Frontiers workshop at ICML 2023.
- **Verdict.** blocked (no code or weights). G/D/E = 1/3/5.
- **Registry.** papers `sedid-2023`; repos none.

### Training-free reconstruction methods (see `zero_shot`)

- AEROBLADE (CVPR 2024), HFI and RDD (arXiv 2024; CVPR 2026), Denoising Trajectory Biases
  (NeurIPS 2025) and EIRES (CVPR 2026 Findings) reconstruct or invert the image but train nothing.
  They are evaluated on the `zero_shot` page, which also explains the placement: MPAID's hard
  constraint (no training of detectors) makes "needs released detector weights" versus "needs only
  public generator weights" the distinction that decides feasibility.

## Not pursued

- DEUA (ICCV 2025),
  https://openaccess.thecvf.com/content/ICCV2025/html/Huang_Diffusion_Epistemic_Uncertainty_with_Asymmetric_Learning_for_Diffusion-Generated_Image_Detection_ICCV_2025_paper.html:
  trains a classifier on diffusion epistemic-uncertainty features; no code or weights found.
- R^2BD (arXiv 2026), https://arxiv.org/abs/2601.08867: trained one-step reconstruction model; its
  repo (QingyuLiu/RRBD, no license) holds only sample data of a face dataset; no weights.
- SARE (arXiv 2025), https://arxiv.org/abs/2508.09487: caption-guided reconstruction fused into a
  trained detector; no code.
- GRRE (arXiv 2026), https://arxiv.org/abs/2601.02709: reconstruction error after removing the
  green channel; no code.
- FIND (arXiv 2026; AAAI 2026 per its arXiv comment), https://arxiv.org/abs/2603.14220: binary
  classifier on noise-disturbed images, no reconstruction; no code.
- GFRE (IJCAI 2026), https://ijcai.org/proceedings/2026/131: autoencoder trained in a general
  feature space; no code found.
- RED (arXiv 2026), https://arxiv.org/abs/2609.36822: scale-wise reconstruction dynamics with a
  trained aggregator; code promised on acceptance.
- IFA-Net (CVPR 2026): masked-autoencoder residuals for inpainting localisation; outside the v1
  scope.
- "Fragile Reconstruction" (arXiv 2604.12781) and Demchenko, Ricker and Fischer (arXiv 2608.16646;
  AI4MFDD workshop at ECCV 2026 per its arXiv comment): adversarial-robustness studies, not
  detectors.
- DRCT and MIRROR (`vfm` page); B-Free and Aligned Datasets (`artifact` page): training schemes
  built on autoencoder reconstructions of real images; cross-referenced only.

## Open questions

- Label only: should autoencoder-distance passes live under `reconstruction` rather than
  `zero_shot`? The survey puts them in `zero_shot`; either way they form one architecture group for
  the quorum.
- If a trained reconstruction detector is wanted later, the compliant routes are released weights
  appearing (watch DNF's announced checkpoints, LaRE^2, TSG, DID) or the last-resort tiny head on
  frozen reconstruction features fitted on `train` (`CLAUDE.md` rule 12): a decision for later.
- Data protocol: re-encode real and generated images identically (format, quality, size) before
  any evaluation; DiffusionForensics and GenImage both carry format and size shortcuts.
- Any evaluation of the pickle checkpoints here (DIRE, DistilDIRE, DNF, FIRE, ADM) needs SHA-256
  entries and `weights_only=True` loading first (rule 10).
