# Spectral and upsampling detectors (`frequency`)

_Surveyed 2026-12-04. Links opened and licenses read on that date; commits are the default-branch
HEAD when checked._

**Role in MPAID.** Spectral detectors look at what resizing throws away: periodic upsampling peaks,
high-frequency energy and DCT/wavelet statistics, often at native resolution. That makes them the
natural "different preprocessing" partner for the resize-and-embed VFM detectors under the quorum
rule. The same cues are the first casualties of JPEG, resizing and social-media chains, so on the
robust track these passes must be down-weighted or abstain. They also tend to flag real photos that
went through a neural codec or a VAE.

**Bottom line.**

- Try SPAI (CVPR 2025): any-resolution spectral learning on a frozen MFM ViT-B/16, under 1 GB of
  GPU memory at 10 MP (self-reported, CUDA). Its README releases code and weights under Apache-2.0,
  but the frozen backbone is the MFM checkpoint and parts of the code derive from MFM, whose repo is
  under the non-commercial S-Lab License 1.0. Treat it as non-commercial (inherited) and use it for
  local evaluation only until that is settled. Independent evidence is mixed: 0.70 accuracy on
  Chameleon in a low-reliability 2026 benchmark, a drop under JPEG on text-rich images, and 61% of
  VAE-round-tripped real photos flagged as fake.
- Skip the small ProGAN-trained spectral CNNs (FreqNet, Frequency Masking, SAFE, DFFreq and
  relatives). Independent runs of their checkpoints sit near chance on modern generators: accuracy
  on fakes of 0.2-32.6% in AIGI-26 (all images JPEG Q100), 47.6% mean balanced accuracy for SAFE in
  the DDA paper, and recall of at most 1.5% for Frequency Masking in VCT2. JPEG at quality 50 cuts
  FreqNet's accuracy on fakes to 1.4% (AIGIBench, retrained). Most also lack a license, and their
  training set (CNNDetection ProGAN) comes from a CC BY-NC-SA repo.
- The classics (Durall, Frank, Dzanic, Corvi et al. 2023, Synthbuster) are useful as explanations
  (spectrum plots in the evidence report) and as negative controls, not as passes. Corvi's detector
  scored TPR 0.003 (AUC 0.487) on OpenFake.
- Training-free spectral perturbation (WaRPAD, NeurIPS 2025: Haar high-frequency perturbation and
  DINOv2 similarity) is promising but unlicensed and slow. A clean-room reimplementation is small;
  coordinate with the `zero_shot` survey.
- Add JPEG-AI-compressed and VAE-round-tripped real photos to the hard negatives: detectors tend to
  call both synthetic. In NTIRE 2026 none of the top-9 teams relied mainly on spectral cues.

## Summary

| Candidate | Venue | Code | Weights | License (code / weights) | 24 GB mps | Verdict (G/D/E) |
|---|---|---|---|---|---|---|
| SPAI | CVPR 2025 | mever-team/spai | Google Drive, `spai.pth` (pickle) | Apache-2.0 / Apache-2.0 stated; MFM backbone S-Lab (non-commercial) | ViT-B/16, any resolution, standard | try, eval only (2/4/2) |
| WaRPAD (training-free) | NeurIPS 2025 | sungikchoi/WaRPAD | none (DINOv2 ViT-L/14) | none (all rights reserved) / DINOv2 Apache-2.0 | ViT-L, 16 crops x 2 passes, standard | see `zero_shot.md`: maybe (2/3/2) |
| SAFE | KDD 2025 | Ouxiang-Li/SAFE | in repo, 5.8 MB `.pth` | Apache-2.0 / Apache-2.0; NC training data | 1.44M params, CPU | skip (1/2/1) |
| FreqNet | AAAI 2024 | chuangchuangtan/FreqNet-DeepfakeDetection | in repo, 7.5 MB `.pth` | none / none | 1.85M params | skip, blocked (1/2/2) |
| Frequency Masking | ICASSP 2024, TOMM 2026 | chandlerbing65nm/FakeImageDetection | Google Drive, `.pth` | Apache-2.0 / not stated | ResNet-50 | skip (1/2/2) |
| DFFreq | TIFS 2026 | HorizonTEL/DFFreq-main | in repo, 5.9 MB `.pth` | none / none | 1.44M params | skip, blocked (1/2/2) |
| Corvi et al. (DMID) | ICASSP 2023 | grip-unina/DMimageDetection | Google Drive `weights.zip` | Apache-2.0 / not stated | ResNet-50 stride 1, full res | skip (1/2/2) |
| Synthbuster detector | IEEE OJSP 2024 | qbammey/synthbuster | in repo, `.joblib` (pickle) | none / none | CPU (numba) | skip, blocked (1/3/3) |
| Durall et al. (UpConv) | CVPR 2020 | cc-hpc-itwm/UpConv | none | GPL-3.0 / n.a. | CPU | skip (1/3/4) |
| Frank et al. (DCT) | ICML 2020 | RUB-SysSec/GANDCTAnalysis | Google Drive (TensorFlow) | MIT / not stated | CPU | skip (1/2/3) |
| Dzanic et al. | NeurIPS 2020 | tarikdzanic/FourierSpectrumDiscrepancies | none (MATLAB code) | none / n.a. | CPU | skip (1/3/4) |

## Candidates

### SPAI: Any-Resolution AI-Generated Image Detection by Spectral Learning (CVPR 2025)

- **Idea.** A ViT-B/16 pretrained with masked frequency modelling (MFM, Xie et al.) on ImageNet
  serves, frozen, as a model of the spectrum of real images. Each 224x224 patch is split by FFT
  into low- and high-frequency images (masking radius 16), and a "spectral reconstruction
  similarity" between the three ViT embeddings measures how far the patch is from that model. A
  learned spectral context attention pools all patches, so images are processed at native
  resolution without resizing. The detection head is trained on real and LDM-generated images.
- **Reported results.** Self-reported (Tables 1-2): mean AUC 91.0 over 13 generators (Glide, SD1.3,
  SD1.4, Flux, DALLE2, SD2, SDXL, SD3, GigaGAN, MJv5, MJv6.1, DALLE3, Firefly) against 5 real
  sources (RAISE, FODB, ImageNet, COCO, Open Images), 5.5 AUC points above the next best public
  detector. Robustness to JPEG/WebP, blur, noise and resizing is shown only as a figure. The paper
  names derivative copies (screenshots, re-photographs) as failure cases.
- **Unseen generators and degradations.** Independent:
  - Ren et al. 2026 (arXiv 2602.07814, Appendix Table 4; accuracy at threshold 0.5, inputs resized):
    GenImage 0.903, OpenFake 0.832, Synthbuster 0.739, Chameleon 0.703, AI-GenBench 0.606,
    Community Forensics test 0.104. Unreliable: its tables duplicate columns and its reference
    list is fabricated (cited arXiv ids point to unrelated papers or do not exist; see
    `artifact.md`).
  - TextFake (arXiv 2606.01050; text-rich images, all re-encoded as JPEG Q99; checkpoint not
    stated): accuracy 66.3, AP 70.3, accuracy on fakes 45.4; accuracy 52.8 under its level-3 JPEG.
  - Inpainting Exchange (arXiv 2602.00192; inpainting, not full synthesis): accuracy/AUC
    0.661/0.743, 0.699/0.797 after JPEG 80. It flags 61% of real photos that only went through a
    VAE.
  - Not independent (SPAI's institute, CERTH, co-authored): Synthetic Media Shift (arXiv
    2604.15372), X Community Notes images: accuracy 58.3, TPR 41.5, FPR 24.7.
  - Not run in AIGIBench, AIGI-26, Deepfake-Eval-2024, NTIRE 2026 or Co-Spy-Bench.
- **Code and weights.** [mever-team/spai](https://github.com/mever-team/spai) at `8ff7b3b` (last
  commit 2025-08-01): inference (`python -m spai infer`), training, testing and ONNX export (patch
  encoder plus patch aggregator). Weights: one file, `spai.pth`, on
  [Google Drive](https://drive.google.com/file/d/1vvXmZqs6TVJdj8iF1oJ4L_fcgdQrp_YI/view), a pickle
  checkpoint (`{'model': ...}`); size not shown.
- **License.** Code: Apache-2.0 (LICENSE read; SPDX headers). The README says "The source code and
  model weights of this project are released under the Apache 2 License". However, training starts
  from MFM's `mfm_pretrain_vit_base.pth`, which stays frozen inside the detector, and the README
  says pieces of MFM code were used as a basis. The MFM repo
  ([Jiahao000/MFM](https://github.com/Jiahao000/MFM)) is under S-Lab License 1.0, which permits
  redistribution and use "for non-commercial purpose" only. Flags: non-commercial (inherited) until
  the authors or the maintainer settle it. Training data: the Corvi et al. latent-diffusion set (LDM
  fakes plus COCO and LSUN reals); MFM was pretrained on ImageNet-1k (1.2M images). Record COCO,
  LSUN and ImageNet in the contamination ledger.
- **Compute.** Frozen ViT-B/16 (about 86M parameters) plus small heads; three ViT passes per 224x224
  patch, so about 60 passes at 1 MP and about 500 at 4K, run in batches of up to 400 patches
  (`FEATURE_EXTRACTION_BATCH: 400`). Self-reported GPU memory (Table 7, NVIDIA L40S): 0.68 GB at 1
  MP, 0.97 GB at 10 MP, so 4K fits easily in 24 GB; time on mps unmeasured. Uses
  `torch.fft.fft2/ifft2` on each patch; recent PyTorch implements these on mps, but compare the
  numerics against CPU before trusting scores. CUDA-only parts: `model.cuda()` in `infer`/`test`;
  NVIDIA Apex for training only. The loader calls `torch.load(weights_only=False)`: MPAID must load
  with `weights_only=True`, which may fail if the pickle holds non-tensor objects. Profile:
  standard.
- **Verdict.** try, for local evaluation. It is the only frequency detector here with released
  weights, native-resolution input and a backbone unlike CLIP/DINO, so it can supply the "different
  preprocessing" vote the quorum needs. Expect weak robust-track numbers; let it abstain on heavy
  recompression or tiny images. Not shippable as a default until the MFM license question is
  settled. G/D/E = 2/4/2.
- **Registry.** papers `spai-2025`, `mfm-2023`; repos `gh-mever-team-spai`, `gh-jiahao000-mfm`.

### WaRPAD (NeurIPS 2025): see `zero_shot.md`

- Training-free: the mean cosine similarity between DINOv2 ViT-L/14 features of 16 patches before
  and after a perturbation along their Haar-wavelet high-frequency component. It is listed here
  because its signal is spectral. Its full entry and verdict, maybe (2/3/2), are in
  [`zero_shot.md`](zero_shot.md), including the third-party AUROC on OpenFake (0.658) and
  Semi-Truths (0.779) from arXiv 2603.21619.
- **Registry.** papers `warpad-2025`; repos `gh-sungikchoi-warpad` (entries in the zero_shot
  section of the registry).

### SAFE: Improving Synthetic Image Detection Towards Generalization (KDD 2025)

- **Idea.** A ResNet-50 truncated after its second stage (1.44M parameters) classifies the
  diagonal (HH) sub-band of a level-1 `bior1.3` wavelet transform of a crop (crops replace resizing
  at training and test time), trained on the CNNDetection ProGAN 4-class set with ColorJitter,
  RandomRotation and RandomMask augmentations.
- **Reported results.** Self-reported 96.7 accuracy / 99.3 AP averaged over 33 test subsets from 26
  generators (Table 5); the README adds 98.92% accuracy on GPT-ImgEval (GPT-4o images).
- **Unseen generators and degradations.** Independent:
  - AIGI-26 (arXiv 2611.30236; "official checkpoints"; all images re-encoded as JPEG Q100):
    accuracy 50.0, AP 51.6, accuracy on fakes 0.2.
  - DDA paper (arXiv 2505.14359, Table 2; official checkpoints; fakes JPEG Q96 in three sets): mean
    balanced accuracy 47.6 over 11 benchmarks. It also reports that SAFE flags 93% of
    VAE-reconstructed real images as fake.
  - AIGIBench (NeurIPS 2025 D&B; retrained by the benchmark authors): mean accuracy 79.2 and 79.9
    in its two training settings, but in one setting accuracy on fakes was 1.7% for DALL-E 3, 17.9%
    for SocialRF and 9.1% for CommunityAI.
  - RRDataset (retrained): accuracy on fakes 98.29 on originals, 0.88 after internet transmission
    and 2.29 after re-digitization.
  - Third-party, not peer reviewed (SynthScope wild table, published weights): mean balanced
    accuracy 53.7 over six recent and in-the-wild sets; RealChain 49.8 (AUROC 53.7).
- **Code and weights.** [Ouxiang-Li/SAFE](https://github.com/Ouxiang-Li/SAFE) at `4e99872` (last
  commit 2026-06-30); `checkpoint/checkpoint-best.pth` in the repo (5,840,638 bytes, pickle).
  Inference: `scripts/eval.sh` with `--input_size 256 --transform_mode crop` (centre crop 256, no
  resize).
- **License.** Apache-2.0 for the code and the bundled checkpoint; the training data come from a
  CC BY-NC-SA 4.0 repo (CNNDetection): flag non-commercial data.
- **Compute.** Tiny; CPU is enough. Device-agnostic model code; needs `pytorch_wavelets`. Profile:
  fast.
- **Verdict.** skip as a pass; keep it as a negative control showing what JPEG and new generators do
  to high-frequency cues. G/D/E = 1/2/1. License-clean, tiny and excellent on pristine images, but
  it collapses after JPEG or social-media processing. This page owns SAFE; `artifact.md` links
  here.
- **Registry.** papers `safe-2025`; repos `gh-ouxiang-li-safe`.

### FreqNet (AAAI 2024)

- **Idea.** A small CNN forced to attend to high-frequency representations, with convolutions on
  the amplitude and phase spectra between FFT and inverse FFT.
- **Reported results.** Self-reported over 17 GANs: state of the art by 9.8% with fewer parameters
  (abstract).
- **Unseen generators and degradations.** Independent:
  - AIGI-26 ("official pretrained model", JPEG Q100, 224x224): accuracy 55.4, AP 57.1, accuracy on
    fakes 32.6.
  - AIGIBench (retrained, setting II): accuracy 66.2, AP 70.1; at JPEG quality 50, accuracy on
    fakes 1.4.
  - RRDataset (ICCV 2025; trained on GenImage SD1.4, then fine-tuned on part of RRDataset by the
    benchmark authors): accuracy on fakes 76.1 on originals, 4.5 after social-platform transmission.
  - Co-Spy-Bench (CVPR 2025; retrained on DRCT-2M): AP 70.6, TPR 8.2% at 1% FPR.
- **Code and weights.**
  [chuangchuangtan/FreqNet-DeepfakeDetection](https://github.com/chuangchuangtan/FreqNet-DeepfakeDetection)
  at `2c6bd02` (last commit 2024-03-15); `4-classes-freqnet-v2.pth` in the repo (7.5 MB, pickle),
  trained on ProGAN 4-class (car, cat, chair, horse).
- **License.** No LICENSE file: all rights reserved, code and weights.
- **Compute.** 1.85M parameters; complex FFTs; `.cuda()` hard-coded in `__init__`. Profile: fast.
- **Verdict.** skip, and blocked by the missing license. G/D/E = 1/2/2.
- **Registry.** papers `freqnet-2024`; repos `gh-chuangchuangtan-freqnet-deepfakedetection`.

### Frequency Masking for Universal Deepfake Detection (ICASSP 2024; extended in ACM TOMM 2026)

- **Idea.** Train a detector (ResNet-50 and other backbones) with random masking of Fourier, DCT or
  wavelet bands as augmentation, inspired by masked image modelling.
- **Reported results.** Self-reported "substantial performance gains over existing methods"
  (abstract); the TOMM 2026 extension ("Towards Sustainable Universal Deepfake Detection with
  Frequency-Domain Masking") adds more backbones and masks. Numbers not re-checked.
- **Unseen generators and degradations.** Independent: VCT2 (arXiv 2411.16754, default public
  checkpoint) measured accuracy 48-50% and recall on fakes of at most 1.5% on SD2.1, SDXL, SD3,
  SD3.5, DALL-E 3 and Midjourney 6.
- **Code and weights.**
  [chandlerbing65nm/FakeImageDetection](https://github.com/chandlerbing65nm/FakeImageDetection)
  (branch `master`) at `55b7142` (last commit 2026-02-03); "sample weights" on [Google
  Drive](https://drive.google.com/drive/folders/1ePTY4x2qvD7AVlNJXFLozFbUF6Y0_hET) (`mask_0/`,
  `mask_15/`, `.pth`).
- **License.** Code Apache-2.0 (LICENSE read); no license stated for the weights; ProGAN training
  data from the CNNDetection repo (CC BY-NC-SA 4.0).
- **Compute.** ResNet-50 at 224. Profile: fast.
- **Verdict.** skip: near-zero recall on modern generators. G/D/E = 1/2/2.
- **Registry.** papers `freqmask-2024`; repos `gh-chandlerbing65nm-fakeimagedetection`.

### DFFreq (IEEE TIFS 2026)

- **Idea.** Two frequency branches, the four DWT sub-bands and the FFT phase, feed a reconstructed
  sliding-window attention; trained on ProGAN 4-class.
- **Reported results.** Self-reported accuracy/AP: GenImage 90.6/93.6, AIGIBench 77.9/82.0. The
  authors (NUIST) also wrote AIGIBench.
- **Unseen generators and degradations.** Independent: AIGI-26 ("official checkpoints", JPEG Q100)
  accuracy 50.1, AP 50.7, accuracy on fakes 0.5.
- **Code and weights.** [HorizonTEL/DFFreq-main](https://github.com/HorizonTEL/DFFreq-main) at
  `058f1ca` (last commit 2026-07-31); `checkpoints/model_epoch_last.pth` (5.9 MB, pickle).
- **License.** No LICENSE file: all rights reserved.
- **Compute.** About 1.44M parameters; `.cuda()` hard-coded. Profile: fast.
- **Verdict.** skip, blocked. G/D/E = 1/2/2.
- **Registry.** papers `dffreq-2026`; repos `gh-horizontel-dffreq-main`.

### Corvi et al., On the Detection of Synthetic Images Generated by Diffusion Models (ICASSP 2023)

- **Idea.** A ResNet-50 without first-layer downsampling, run on the full image, trained either on
  ProGAN or on latent-diffusion images. The companion CVPR 2023 Workshops paper ("Intriguing
  properties of synthetic images") documents spectral peaks and mid-to-high-frequency power
  differences for GANs and diffusion models alike.
- **Reported results.** Self-reported on the authors' test set, including compressed and resized
  versions that mimic social networks (numbers not re-checked).
- **Unseen generators and degradations.** Independent:
  - SIDBench (LDM checkpoint, Synthbuster): accuracy/AP 77.9/80.3 on average; 96.6 accuracy or more
    on SD 1.x, SDXL and Midjourney 5, but about 49 on DALL-E 2 and 3.
  - OpenFake (released checkpoint, variant not stated): TPR 0.003, AUC 0.487.
  - VCT2 (default checkpoint): about 50% accuracy and zero recall on DALL-E 3.
  - Beyond Spectral Peaks (uncompressed WILD images): TPR 0.846 on average, 0.269 on SDXL.
  - Inpainting Exchange: flags 91% of VAE-only real photos as fake.
  - Competitor-run: the B-Free paper reports 75.6 balanced accuracy for it on B-Free's benchmark.
- **Code and weights.**
  [grip-unina/DMimageDetection](https://github.com/grip-unina/DMimageDetection) at `745ad9e` (last
  commit 2024-05-30), test and training code; `weights.zip` on [Google
  Drive](https://drive.google.com/file/d/1sAoAuOGCWS4dAMBhDkRHgBf4SgBgvkVf/view) (`Grag2021_progan`
  and `Grag2021_latent` `model_epoch_best.pth`, pickle; SIDBench's mirror lists them at 282.5 MB
  each). A logit above 0 means fake.
- **License.** Apache-2.0 (LICENSE.md and README, GRIP-UNINA copyright); no separate statement for
  the weights. Training data: CNNDetection ProGAN set, or LDM fakes plus COCO and LSUN.
- **Compute.** Stride-1 ResNet-50 on the full image: memory grows with pixel count, so large photos
  need tiling (estimate, not measured). `device = 'cuda:0'` in `main.py`. Profile: standard.
- **Verdict.** skip as a pass; the same lab's newer B-Free (CVPR 2025) is covered in `vfm.md`, and
  Aligned Datasets (`artifact.md`) uses the same architecture with better data. Its
  latent-diffusion training set is the one SPAI used. G/D/E = 1/2/2. This page owns the entry;
  `artifact.md` links here.
- **Registry.** papers `corvi-2023`, `corvi-intriguing-2023`; repos
  `gh-grip-unina-dmimagedetection`.

### Synthbuster detector (IEEE Open Journal of Signal Processing, vol. 5, 2024)

- **Idea.** A cross-difference high-pass filter, the FFT magnitude sampled at the harmonics of
  periods up to 16, and a scikit-learn gradient-boosting classifier; one model trained without and
  one with JPEG (quality 60-100) augmentation. The paper also released the Synthbuster dataset
  (RAISE-1k reals plus 9 generators).
- **Reported results.** Self-reported on Synthbuster (not re-checked).
- **Unseen generators and degradations.** Beyond Spectral Peaks (arXiv 2510.05633) excluded it for
  "excessively high false alarms on original content"; Inpainting Exchange: accuracy 0.615, AUC
  0.681 on inpainted images. The repo does not state the training data of the released models; if
  it is Synthbuster, its numbers on Synthbuster are contaminated.
- **Code and weights.** [qbammey/synthbuster](https://github.com/qbammey/synthbuster) at `b87388d`
  (last commit 2025-09-14); `models/model_jpeg.joblib` and `model_uncompressed.joblib` (1.3 and
  1.4 MB).
- **License.** No LICENSE file: all rights reserved. The `.joblib` files are pickles.
- **Compute.** CPU with numba; fast.
- **Verdict.** skip, blocked by license and format. The idea (a simple model on spectral peaks) is a
  good interpretable negative control if reimplemented. G/D/E = 1/3/3.
- **Registry.** papers `synthbuster-2024`; repos `gh-qbammey-synthbuster`.

### GAN-era spectral classics: Durall (CVPR 2020), Frank (ICML 2020), Dzanic (NeurIPS 2020)

- **Idea.** Durall: the azimuthal average of the power spectrum (1D) plus a simple classifier
  exposes up-convolution artifacts. Frank: GAN images show clear artifacts in the DCT domain, where
  even simple classifiers separate them. Dzanic: GAN images decay differently at high frequencies.
- **Reported results.** High accuracy on the GAN datasets of 2019-2020 (self-reported).
  Chandrasegaran et al. (CVPR 2021) showed that the high-frequency decay discrepancy is not an
  intrinsic property of CNN-generated images.
- **Unseen generators and degradations.** Frank's detector, independent: SIDBench accuracy/AP
  71.5/79.6 over 20 GAN and diffusion sets but 46.0/49.5 on Synthbuster; Chameleon accuracy
  55.6-57.2 (AIDE paper, retrained on three training sets). Durall's, in an empirical study (arXiv
  2511.02791, checkpoint not stated): accuracy/AP 63.8/76.4 on ForenSynths and 52.2/56.1 on
  Diffusion1kStep. Dzanic's: no independent evaluation found.
- **Code and weights.** [cc-hpc-itwm/UpConv](https://github.com/cc-hpc-itwm/UpConv) at `999b856`
  (last commit 2020-03-26), no weights;
  [RUB-SysSec/GANDCTAnalysis](https://github.com/RUB-SysSec/GANDCTAnalysis) at `988c4c3` (last
  commit 2021-06-14), TensorFlow models on Google Drive per dataset;
  [tarikdzanic/FourierSpectrumDiscrepancies](https://github.com/tarikdzanic/FourierSpectrumDiscrepancies)
  at `7bfdda1` (last commit 2020-10-21), MATLAB.
- **License.** UpConv GPL-3.0 (copyleft); GANDCTAnalysis MIT; Dzanic: no LICENSE file.
- **Compute.** CPU. Profile: fast.
- **Verdict.** skip as passes. Reuse the azimuthal spectrum and DCT plots as evidence-report
  visualizations (own code). G/D/E = 1/3/4.
- **Registry.** papers `durall-upconv-2020`, `frank-dct-2020`, `dzanic-fourier-2020`,
  `chandrasegaran-fourier-2021`; repos `gh-cc-hpc-itwm-upconv`, `gh-rub-syssec-gandctanalysis`,
  `gh-tarikdzanic-fourierspectrumdiscrepancies`,
  `gh-sutd-visual-computing-group-fourier-discrepancies-cnn-detection`.

## Not pursued

- BiHPF (WACV 2022), https://arxiv.org/abs/2109.00911: no official code found.
- FreqCross (ICCV 2025 Workshops), https://arxiv.org/abs/2507.02995: the paper says trained models
  are released, but it gives no link and none was found; evaluated on SD3.5 vs COCO only.
- MFDL (ECAI 2025), https://github.com/WISLab-GDUT/MFDL-ECAI-2025: no LICENSE; `.cuda()` throughout.
- DADL (AAAI 2026), https://github.com/songchunli1999/DADL: no LICENSE (files derived from
  Apache-2.0 SAFE without its license); weights on Baidu only.
- FerretNet (NeurIPS 2025), https://github.com/xigua7105/FerretNet: residual from local pixel
  dependencies (NPR-like, pixel domain); belongs to the `artifact` survey.
- CPTFormer, "Detecting Compressed AI-Generated Images via Phase Spectrum Robustness" (CVPR 2026),
  https://cvpr.thecvf.com/virtual/2026/poster/36640: FFT-phase features for compressed images; no
  code found.
- Sonoda and Srinivasan, "Efficient Zero-Shot AI-Generated Image Detection" (arXiv 2603.21619):
  training-free high-frequency perturbation of foundation-model features; no code found;
  `zero_shot` survey.
- Ricker et al., "Towards the Detection of Diffusion Model Deepfakes" (VISAPP 2024),
  https://github.com/jonasricker/diffusion-model-deepfake-detection (MIT): spectral analysis of
  diffusion images; analysis only.
- Beyond Spectral Peaks (arXiv 2510.05633): analysis showing that, of the learned detectors tested,
  only Corvi's depends strongly on spectral peaks, plus an interpretable linear peak detector. Its
  repository also contains a spectral-peak removal tool, so it must never be vendored. Registry:
  papers `beyond-spectral-peaks-2025`.
- Is JPEG AI going to change image forensics? (ICCV 2025 Workshops): deepfake detectors tend to
  classify JPEG-AI-compressed real images as synthetic; a hard-negative source, not a detector.
- Owned by other surveys (by name only): NPR and AIDE (`artifact`), FatFormer (`vfm`), FIRE and HFI
  (`reconstruction`/`zero_shot`), reverse-SynthID (`watermark`), B-Free and DDA (training-data
  alignment).

## Open questions

- **SPAI license chain.** SPAI states Apache-2.0 for code and weights, but its frozen backbone and
  part of its code come from MFM (S-Lab License 1.0, non-commercial). Ask the SPAI authors, or keep
  SPAI as an evaluation-only pass that is never shipped as a default?
- **Clean-track encoding (harness, rule 2).** If the clean track is JPEG, every high-frequency
  detector here collapses; if it is lossless PNG, camera JPEG history leaks (see the `forensic`
  page). Fix the normalization before the Phase 3 baselines.
- **Weights trained on CNNDetection data.** Its repo is CC BY-NC-SA 4.0. May MPAID evaluate (or
  ship) checkpoints trained on it? This affects SAFE, FreqNet, Frequency Masking, DFFreq and Corvi's
  ProGAN model, not SPAI.
- **SPAI checkpoint loading.** Rule 10 requires `torch.load(weights_only=True)` after a SHA-256 is
  recorded. If `spai.pth` holds non-tensor objects and fails, may it be converted once to
  safetensors in an isolated process? Decide before Phase 3.
- **Analytic spectral features.** Is a linear model on spectral-peak features, fitted on `train`,
  allowed under rule 12 as a "tiny head on frozen features"? It would give an interpretable negative
  control.
- **Native-resolution policy.** SPAI and Corvi-style detectors want full-resolution input; MPAID
  needs a tiling and pixel-budget rule (with a pass version bump when it changes) before the score
  cache fills.
