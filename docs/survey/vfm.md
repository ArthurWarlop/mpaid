# Vision-foundation-model detectors (`vfm`)

_Surveyed 2026-12-03. Links opened and licenses read on that date; commits are the default-branch
HEAD when checked._

**Role in MPAID.** A `vfm` pass scores an image with a large pretrained vision backbone (CLIP,
DINOv2/DINOv3, SigLIP, EVA, Perception Encoder, RADIO) plus a small released head, adapter or
LoRA. Independent 2026 work finds modern VFM features, DINOv3 first, to be the strongest generic
signal for unseen generators: Simplicity Prevails (arXiv 2602.01738, `simplicity-prevails-2026`)
and the NTIRE 2026 robust AI-generated image detection challenge. These passes have known blind
spots (pure VAE reconstructions, recaptured images, local edits), so the quorum needs artifact,
frequency or reconstruction partners next to them.

**Bottom line.**
- Try first: CuRe (25 MB Apache-2.0 LoRA adapter on frozen Perception Encoder PE-Core L/14; first
  of 20 detectors in SynthScope's third-party in-the-wild table, mean balanced accuracy 90.0, and
  the best result on JPEG-q60 images from 2025 generators), DDA (DINOv2-L + LoRA; Apache-2.0 code
  and weights; best specialized detector in the wild in an independent comparison; second in
  SynthScope's table) and SimLBR (2.6 MB MIT safetensors head on frozen DINOv3 ViT-L/16; CVPR
  2026). The three use three different backbones. DDA is trained on VAE reconstructions, the case
  where frozen-DINOv3 probes fail.
- Caution on frozen probes: SynthScope's own linear head on frozen DINOv3 averages 64.4 balanced
  accuracy at a 0.5 threshold on the same six sets (RealChain AUROC 49.7), far below the 0.940
  that Simplicity Prevails reports for its probe. The training sets and thresholds differ, so
  this is no direct contradiction, but a probe's quality depends on its training data and
  calibration, not on the backbone alone.
- Next: OmniAID (ICML 2026; MIT; modern Mirage training set; start with the CLIP variant, whose
  license is clean) and B-Free (CVPR 2025; strong self-reported in-the-wild results, but a
  non-commercial custom license: local evaluation only). Deep-profile option: FGTS linear probes on
  DINOv3 ViT-7B.
- Skip as votes: the 2023-2025 CLIP-on-ProGAN line (UnivFD, FatFormer, C2P-CLIP, Effort, LTD,
  IAPL, CLIPping the Deception). Independent tests (AIGI-26, Chameleon, SynthScope, the DDA and
  B-Free tables) put their released weights near chance on modern generators. RINE or ClipDet can
  stay as cheap reference baselines. arXiv 2602.07814, an out-of-the-box benchmark of 16
  detectors, is not used as evidence: its tables duplicate columns and its reference list is
  fabricated (see `artifact.md`).
- DINOv3 leads every independent backbone comparison found, but its custom license (gated with
  manual approval, flows down to fine-tunes, trade-control clauses, Meta may change it with
  immediate effect) needs a maintainer decision. Permissive fallbacks: DINOv2, SigLIP 2, Perception
  Encoder and EVA-02 (timm safetensors), OpenCLIP. MetaCLIP 2 is CC-BY-NC-4.0; C-RADIOv4 needs
  `trust_remote_code` and its repo code is non-commercial.
- Preprocessing differs widely (centre crop 224 or 336, squash resize to 224/256/336/448, five
  native 504 px crops, three 528 px crops). That helps the quorum's "different preprocessing" rule,
  but each pass must reproduce its own pipeline exactly, normalization constants included.

## Summary

| Candidate | Venue | Code | Weights | License (code / weights) | 24 GB mps | Verdict (G/D/E) |
|---|---|---|---|---|---|---|
| CuRe | arXiv 2026 | yes | in repo and HF, pickle, 25.7 MB adapter; PE-Core-L14-336 pickle 2.68 GB | Apache-2.0 / Apache-2.0 | yes; PE-Core L/14, ~0.6 GB bf16 | try (4/4/2) |
| DDA | NeurIPS 2025 | yes | HF, pickle, 1.26 GB | Apache-2.0 / Apache-2.0 | yes; DINOv2-L, ~0.6 GB bf16 | try (4/3/2) |
| SimLBR | CVPR 2026 | yes (no license) | HF, safetensors, 2.6 MB heads; DINOv3-L separate, gated | none / MIT heads + DINOv3 License backbone | yes; ViT-L | try (4/4/2) |
| OmniAID | ICML 2026 | yes | HF, pickle, ~3.2 GB each (5 files) | MIT / MIT label; DINO variants embed DINOv3 | yes; ViT-L at 336 or 448 px | try (3/4/3) |
| B-Free | CVPR 2025 | yes | GRIP server zip, pickle, 322 MB | GRIP custom non-commercial / same | yes; ViT-B/14 (~86M, inferred), 5 crops of 504 px | try, local eval only (4/3/2) |
| FGTS (DINOv3-7B probes) | arXiv 2025 | yes | in repo, pickle, ~37 KB; DINOv3-7B gated | MIT / MIT probes + DINOv3 License backbone | deep; ~13.4 GB bf16 | maybe (3/3/3) |
| FiSeR | ICML 2026 | yes | HF, safetensors, 606 MB (encoder only) | MIT / DINOv3 License | yes; ViT-L | maybe (3/4/3) |
| Smaug AI Image Detector | none (HF model) | HF script | HF, safetensors, 878 MB | Apache-2.0 / Apache-2.0 | yes; 439M, 3 crops of 528 px | maybe (3/4/2) |
| RA-Det | ICML 2026 | yes (no license) | HF, pickle, 4.37 GB incl. optimizer | none / "other" (research use) | yes; 2 ViT-L passes + U-Net | maybe (3/4/4) |
| GAPL | CVPR 2026 | yes (no LICENSE file; MIT badge) | HF, pickle, 1.22 GB | none / MIT | yes; CLIP ViT-L/14 at 224 px | maybe (3/2/2) |
| ReMoT ("Reading, Not Adapting") | arXiv 2026 | yes | HF, pickle, 1.2 GB (bundles DINOv3) | Apache-2.0 / DINOv3 License | yes; 2 ViT-L passes at 336 px | maybe (2/3/2) |
| DRCT (CLIP variant) | ICML 2024 | yes (no license) | ModelScope zip | none / none stated | yes; CLIP ViT-L/14 | maybe, local eval (2/2/2) |
| CO-SPY | CVPR 2025 | yes | HF, zips of pickles, 316 MB | MIT / MIT (+ SD VAE OpenRAIL-M) | yes; SigLIP + SD VAE, ~1 GB bf16 | see `artifact.md`: maybe (3/3/3) |
| RINE | ECCV 2024 | yes | in repo, pickle, 1-42 MB | Apache-2.0 / Apache-2.0 | yes; CLIP ViT-L/14 | maybe, baseline (2/2/1) |
| ClipDet (Cozzolino et al.) | CVPRW 2024 | yes | in repo (LFS), pickle, 5 KB | Apache-2.0 / Apache-2.0 | yes; OpenCLIP ViT-L/14 | maybe, baseline (2/2/1) |
| UnivFD | CVPR 2023 | yes | in repo, pickle, 4 KB | MIT / MIT | yes; CLIP ViT-L/14 | skip as vote (1/2/1) |
| FatFormer | CVPR 2024 | yes | Google Drive / OneDrive / Baidu | Apache-2.0 / none stated | yes | skip (1/2/2) |
| C2P-CLIP | AAAI 2025 | yes (no license) | Google Drive; third-party host | none / none | yes; `.cuda()` hard-coded | skip (1/2/2) |
| Effort | ICML 2025 | yes | Google Drive, pickle | CC BY-NC 4.0 (README badge only) / same | yes | skip (1/2/2) |
| LTD | CVPR 2026 | yes (no license) | Baidu / Google Drive | none / none | yes | skip (1/2/2) |
| IAPL | CVPR 2026 | yes (no license) | ModelScope | none / none | slow: per-image test-time tuning | skip (1/2/3) |
| PPM-CLIP | CVPR 2026 | unlinked repo (no license) | ModelScope | none / none | unverified | skip (1/2/3) |
| CLIPping the Deception | ICMR 2024 | yes | tinyurl link | MIT / none stated | yes; Dassl dependency | skip (1/2/3) |
| MIRROR | NeurIPS 2026 | official links 404 | third-party Google Drive | unverified | DINOv3-H+ (~0.86B) | blocked |

Backbones have their own table in the Backbones section.

## Candidates

### CuRe, Continuous Source Responses (arXiv 2026)

- **Idea.** Adapt a frozen Perception Encoder PE-Core L/14 (336 px) with LoRA (rank 64 on the
  query and value projections) by regressing the mixing ratio of pixel-blended real and generated
  images, instead of fitting binary labels. Then select a compact "source-response" subspace from
  real-to-fake, real-to-real and fake-to-fake blending trajectories, and train a single linear
  classifier inside it, so that the classifier cannot reach nuisance directions.
- **Reported results.** Self (paper Table 1, also in the README), balanced accuracy, trained on
  GenImage SD v1.4 only: 89.7 mean over ten benchmarks. The per-benchmark scores are AIGCDetect
  89.3, AIGIBench 92.8, UnivFD 82.0, EvalGEN 98.1, SynthWildX 92.7, WildRF 95.8, BFree-Online
  90.9, RRDataset 81.5, RealChain 79.7 and Chameleon 93.8. In the same table, the CuRe authors
  ran released checkpoints: DDA 84.5, GAPL 82.6, DRCT 69.0, UnivFD 66.1, NPR 56.8. Self: ratio
  supervision beats binary supervision in all 12 settings tested (CLIP, DINOv2, DINOv3 and PE
  Core backbones), with AUC +2.7 to +9.3.
- **Unseen generators and degradations.** Third-party, not peer reviewed: SynthScope (UvA VISLab
  toolkit, `docs/WILD_BENCHMARKS.md` at `ff6747b`) re-ran the published adapter. It reproduced the
  paper on the six in-the-wild sets they share, in balanced accuracy at 0.5 (AUROC in brackets):
  - RealChain 79.7 (85.5)
  - EvalGEN 98.1 (99.7)
  - SynthWildX 92.7 (96.5)
  - WildRF 95.9 (99.1)
  - BFree-Online 91.6 (98.1)
  - RRDataset 82.0 (88.9)

  The mean, 90.0, ranks first of 20 detectors (DDA 86.2, B-Free 85.9, OmniAID v2 75.4, SPAI
  72.8). RealChain holds seven recent generators (FLUX.1, SD 3.5, Qwen-Image, Hunyuan 3,
  NanoBanana, Seedream 4, image-to-image), every image saved as JPEG q60. It is the best evidence
  found for any `vfm` candidate on new generators and on compressed images.

  The CuRe README advertises the SynthScope integration, and whether the two groups are
  independent was not established. The paper is from 2026-09 and has no venue yet.
- **Code and weights.** [repo](https://github.com/manic-cui/CuRe) at `5d87c92` (last commit
  2026-10-20), with an inference script.
  - Adapter: `weights/cure_adapter.pt`, a pickle of 25,728,649 bytes with a published `.sha256`.
    It is in the repo and on [HF mannicui0/CuRe](https://huggingface.co/mannicui0/CuRe) (revision
    `4a60341`, not gated) and holds every trained parameter: LoRA, subspace and head.
  - Backbone: [HF facebook/PE-Core-L14-336](https://huggingface.co/facebook/PE-Core-L14-336)
    (revision `bafb0f7`), `PE-Core-L14-336.pt`, a pickle of 2,684,747,432 bytes. The code
    downloads it on first use.
- **Preprocessing.** Albumentations and OpenCV:
  1. A `.png` input is first re-encoded as JPEG q96. The code decides this from the file suffix.
  2. SmallestMaxSize 390 (bicubic), then CenterCrop 390, then Resize 336 (bicubic).
  3. JPEG compression at q70 of every image.
  4. Normalize with mean and std 0.5.

  The fixed JPEG round trips remove format shortcuts and part of the high-frequency signal. A pass
  must reproduce them, with the same libraries and the same libjpeg. It also needs the container
  format, which it gets by declaring `Input.FILE_BYTES` in addition to pixels.
- **Training data of released weights.** GenImage SD v1.4 subset (ImageNet reals) and blends
  built from it.
- **License.** Code: Apache-2.0 (LICENSE and NOTICE read; the PE code is adapted from Meta's
  Apache-2.0 perception_models). Adapter: Apache-2.0 (HF card). PE-Core weights: Apache-2.0. No
  flags.
- **Compute.** PE-Core L/14 vision tower (~317M) plus the merged LoRA: about 0.6 GB in bf16, one
  pass at 336 px. The reported numbers use CUDA fp16 autocast. `--device cpu` runs fp32, and the
  README says its scores differ in the third decimal. No mps path exists yet: add one and compare
  it against CPU fp32.

  Both checkpoints are pickles, so they need the audited `weights_only=True` loader with the
  SHA-256 recorded first. The timm safetensors port (`vit_pe_core_large_patch14_336.fb`) may
  replace the backbone pickle after a key and output equivalence check. Profile: standard.
- **Verdict.** try. G/D/E = 4/4/2. The strongest reproduced in-the-wild result found, Apache-2.0
  end to end, and a 25 MB adapter. Its backbone (Perception Encoder) and its training task differ
  from DDA (DINOv2), SimLBR (DINOv3) and the CLIP line.
- **Registry.** papers `cure-2026`; repos `gh-manic-cui-cure`.

### DDA, Dual Data Alignment (NeurIPS 2025)

- **Idea.** Training fakes are VAE reconstructions of real COCO images, aligned with their real
  counterparts in pixel and frequency content (including matched JPEG quality), so the detector
  cannot learn format or content shortcuts. Detector: DINOv2 ViT-L/14 with LoRA (rank 8 on qkv,
  proj, fc1, fc2) and a linear head on the CLS token.
- **Reported results.** Self: mean accuracy 90.7% over 11 benchmarks, 82.4% on Chameleon, 81.4% on
  the weakest benchmark. Same table (released checkpoints run by the DDA authors): UnivFD 56.3 mean
  (Chameleon 50.7), FatFormer 59.6 (51.2), C2P-CLIP 62.1 (51.1), DRCT 70.1 (56.6), AIDE 54.1
  (63.1), AlignedForensics 75.0 (71.0).
- **Unseen generators and degradations.** Independent: Simplicity Prevails (arXiv 2602.01738) ranks
  DDA first among specialized detectors in the wild (0.850 mean accuracy over Chameleon, WildRF,
  SocialRF, CommunityAI), below a plain linear probe on frozen DINOv3 (0.940). Third-party, not
  peer reviewed (SynthScope wild table, published weights): the paper's numbers reproduce within
  about 0.4 points on SynthWildX (90.8), WildRF (90.2), BFree-Online (95.0) and EvalGEN. New
  measurements there: RealChain (7 recent generators, JPEG q60) 67.2 balanced accuracy (AUROC
  75.0) and RRDataset 76.0 (81.7). Mean 86.2, second of 20 after CuRe. JPEG robustness is built
  into the training; the README warns that scores depend on the JPEG decoder build and names the
  versions used (Pillow 12.3.0, libjpeg-turbo 3.1.4.1).
- **Code and weights.** [repo](https://github.com/roy-ch/Dual-Data-Alignment) at `08d6b41` (last
  commit 2026-10-19); inference script present. Weights:
  [HF Junwei-Xi/Dual-Data-Alignment](https://huggingface.co/Junwei-Xi/Dual-Data-Alignment)
  (revision `4390d90`), `DDA_ckpt.pth`, pickle, 1,255,621,296 bytes (full backbone, LoRA and head).
- **Preprocessing.** Centre crop 336x336 with no resize; CLIP mean/std (not ImageNet); CLS token
  (`x_norm_clstoken`) to a linear layer. Single crop, single scale.
- **Training data of released weights.** COCO train2017 reals and their SD-family VAE
  reconstructions (DDA training set on HF). Flag COCO images in evaluation sets.
- **License.** Code: Apache-2.0 (LICENSE read). Weights: Apache-2.0 (HF card). DINOv2 backbone:
  Apache-2.0. No flags.
- **Compute.** DINOv2 ViT-L/14 (304M) + LoRA: ~0.6 GB bf16, ~1.3 GB fp32; one pass at 336 px. The
  inference code loads DINOv2 with `torch.hub.load` (banned by MPAID lint: use the timm or
  transformers port and check equivalence) and hard-codes CUDA. The pickle needs the audited
  `weights_only=True` loader. Profile: standard.
- **Verdict.** try. G/D/E = 4/3/2. The only fully permissive candidate with independent support;
  its VAE-reconstruction training covers the main blind spot of frozen-DINOv3 probes.
- **Registry.** papers `dda-2025`; repos `gh-roy-ch-dual-data-alignment`.

### SimLBR (CVPR 2026)

- **Idea.** Frozen DINOv3 ViT-L/16 CLS embedding and a 3-layer MLP head (1024-512-256-1) trained
  with Latent Blending Regularization (embeddings blended with a weight drawn from U(0.5, 0.8)), so
  that the head models the real-image distribution tightly instead of memorizing generator traces
  (the paper's "learning to detect real images").
- **Reported results.** Self (model card, after an ADM erratum): ProGAN-trained head on
  AIGCDetectBenchmark mean acc 88.4 / AP 96.1; SDv1.4-trained head on GenImage 91.1 / 97.1 (the
  paper said 94.54; corrected ADM accuracy 69.4). Chameleon accuracy 84.33 (ProGAN-trained; fakes
  75.80, reals 90.74) and 85.57 (SDv1.4-trained; fakes 92.96, reals 80.06). A DINOv2 backbone does
  much worse in their ablation (mean ~68.5-68.9 vs 88.26).
- **Unseen generators and degradations.** No independent evaluation of SimLBR found. Indirect
  support: in Simplicity Prevails a linear probe on frozen DINOv3 (GenImage SDv1.4 training) gets
  0.964 on GenImage and 0.940 mean in the wild; NTIRE 2026 top teams used DINOv3. Self-reported
  robustness (accuracy): JPEG QF95 86.04, QF75 78.98, QF50 73.48; Gaussian blur sigma 4 86.30.
- **Code and weights.** [repo](https://github.com/mvrl/SimLBR) at `ac90f86` (last commit
  2026-10-28); heads on [HF MVRL/SimLBR](https://huggingface.co/MVRL/SimLBR) (revision `d92b9a5`,
  not gated): `aigc/model.safetensors` and `genimage/model.safetensors`, 2,625,988 bytes each, plus
  `config.json`. The backbone is not included; the code fetches DINOv3 with `torch.hub.load` and a
  weights URL.
- **Preprocessing.** Squash resize to 256x256 (antialias), no crop. Normalization uses the DINOv3
  satellite (SAT-493M) statistics, mean (0.430, 0.411, 0.296) and std (0.213, 0.156, 0.143), with
  the web-image LVD-1689M weights; the heads were trained this way, so copy the constants exactly.
- **Training data of released heads.** `aigc`: ProGAN training set (CNNDetection, LSUN reals).
  `genimage`: GenImage SDv1.4 subset (ImageNet reals).
- **License.** Code: no LICENSE file (all rights reserved); the head is small enough to
  re-implement from the paper. Heads: MIT (HF card). Backbone: DINOv3 License (custom, gated).
  Whether a head trained on DINOv3 outputs is a "derivative work" is an open question.
- **Compute.** DINOv3 ViT-L/16 (303M): ~0.6 GB bf16; one pass at 256 px; head negligible. Use the
  transformers `DINOv3ViTModel` port instead of torch.hub and check it reproduces the CLS output.
  Profile: standard.
- **Verdict.** try. G/D/E = 4/4/2. Cheapest route to a DINOv3 signal, with safetensors heads;
  backbone and preprocessing differ from DDA, AIDE and Community Forensics.
- **Registry.** papers `simlbr-2026`; repos `gh-mvrl-simlbr`.

### OmniAID (ICML 2026)

- **Idea.** Hybrid mixture of experts inside a ViT backbone (CLIP ViT-L/14@336 or DINOv3
  ViT-L/16): routable low-rank SVD-residual experts for content types (human, animal, object,
  scene, anime) plus a fixed artifact expert trained on VAE-reconstructed reals; a router mixes the
  top 2 experts (v2 config: 6 experts of rank 1). Trained on Mirage, the authors' modern dataset.
- **Reported results.** Self: the abstract gives no numbers and the paper tables were not
  transcribed here; the README says the DINOv3 v2 checkpoint generalizes best in the wild in the
  authors' tests. Mirage-Test (held-out modern generators) is public on HF.
- **Unseen generators and degradations.** No independent evaluation found.
- **Code and weights.** [repo](https://github.com/yunncheng/OmniAID) at `5217acb` (last commit
  2026-10-27); training, evaluation and a clean single-image scoring script. Weights on
  [HF Yunncheng/OmniAID](https://huggingface.co/Yunncheng/OmniAID) (revision `279cae7`, not gated):
  five pickle checkpoints of 3.24-3.27 GB; recommended `checkpoint_omniaid_dino_v2.pth`
  (3,238,483,725 bytes) and `checkpoint_omniaid_v2.pth` (3,241,518,989 bytes), plus v1 and a
  GenImage SDv1.4 variant. The training code saves the full model state (backbone included) with
  optimizer and scaler state, consistent with these sizes (files not opened).
- **Preprocessing.** Squash resize to 336x336 with CLIP mean/std (CLIP variants) or to 448x448 with
  ImageNet mean/std (DINOv3 variants); no crop, single scale.
- **Training data of released weights.** Mirage-Train (v1, v2; generator list and public release
  unverified); GenImage SDv1.4 for `checkpoint_omniaid_genimage_sd14.pth`.
- **License.** Code: MIT (LICENSE read). Weights: MIT on the HF card, but the DINO variants contain
  DINOv3 ViT-L/16 weights, so the DINOv3 License should still govern them (flag custom). CLIP
  variants contain OpenAI CLIP weights (MIT). The repo also ships a script that uses the detector
  as a reward model for image-generator training; not needed for detection, do not vendor it.
- **Compute.** ViT-L with per-layer expert branches, one pass; the DINO variant is ~1.5x slower
  than CLIP (README). The scoring script defaults to CUDA (a parameter) and calls
  `torch.load(..., weights_only=False)`; the 3.2 GB pickles need the audited loader and probably a
  one-time conversion. Profile: standard.
- **Verdict.** try (CLIP v2 first). G/D/E = 3/4/3. Modern training data and an explicit artifact
  expert; no independent evidence yet; large pickles and custom model code to port.
- **Registry.** papers `omniaid-2026`; repos `gh-yunncheng-omniaid`.

### B-Free (CVPR 2025)

- **Idea.** Bias-free training data: fakes are produced from real COCO images by Stable Diffusion
  2.1 (self-conditioned reconstruction and inpainting), so real and fake share content and format;
  heavy augmentation (blur, JPEG, scaling, cut-out, noise, colour jitter). Detector: ViT with four
  registers initialized from DINOv2, fully fine-tuned on 504x504 crops without resizing.
- **Reported results.** Self: mean balanced accuracy 96.3 (paper Table 5) and 90.4 (Table 7) on
  sets including Synthbuster, newer generators and WildRF; about 92% on viral images; AUC 98.5 on a
  FakeInversion social-media simulation. Competitors in those tables (authors' runs, bAcc, Table 5 /
  Table 7): UnivFD 62.4/56.9, RINE 65.0/63.0, FatFormer 52.9/58.2, C2P-CLIP 60.0/64.2, CoDE
  67.3/74.2, AIDE 53.2/64.0, NPR 42.7/62.6, LaDeDa 54.6/63.3.
- **Unseen generators and degradations.** Third-party, not peer reviewed (SynthScope wild table,
  published weights), balanced accuracy at 0.5: RealChain (7 recent generators, JPEG q60) 67.6
  (AUROC 70.1), EvalGEN 95.2, SynthWildX 95.6, WildRF 93.2, RRDataset 72.3 (74.3); BFree-Online,
  the authors' own set, 91.5. Mean 85.9, third of 20. Robustness to social-media laundering is
  otherwise self-reported and is the paper's main claim.
- **Code and weights.** [repo](https://github.com/grip-unina/B-Free) at `c6a9f89` (last commit
  2026-01-14); inference scripts `code/main_bfree.py` and `code/main_bfree_single.py` (timm).
  Weights: [BFREE_dino2reg4.zip](https://www.grip.unina.it/download/prog/B-Free/weights/BFREE_dino2reg4.zip)
  on the GRIP server, 321,653,488 bytes, MD5 `f3f53fa647848b16cf81c913f148a198` (holds
  `config.yaml` and the pickle `model_epoch_best.pth`).
- **Preprocessing.** No resize: five 504x504 crops (centre and four corners) at native resolution,
  logits averaged; smaller images are wrap-padded. Normalization set in `config.yaml` (unverified).
- **Training data of released weights.** 51,517 COCO reals and 309,102 SD 2.1 images derived from
  them. Flag COCO and SD 2.1 content in evaluation sets.
- **License.** Code and weights: custom GRIP-UNINA license (LICENSE.txt read): use, reproduction and
  modification only for informational and non-profit purposes; industrial or profit-oriented use
  prohibited. Flags: non-commercial, custom. Local evaluation only, never a default pass.
- **Compute.** timm ViT-B/14 with registers, about 86M parameters (inferred from the zip size and
  SynthScope; the zip's `config.yaml` was not read); five passes at 504 px (~1,300 tokens each),
  heavier than 224 px detectors. Profile: standard.
- **Verdict.** try, local evaluation only. G/D/E = 4/3/2. Third-party in-the-wild results back G;
  native-resolution crops differ from every other pass, but the backbone (DINOv2) and the
  COCO-derived training data overlap DDA, so D is 3. The license blocks shipping.
- **Registry.** papers `b-free-2025`; repos `gh-grip-unina-b-free`.

### FGTS, DINOv3-7B linear probes (arXiv 2025)

- **Idea.** "Rethinking Cross-Generator Image Forgery Detection through DINOv3": frozen DINOv3
  ViT-7B, Fisher-score-guided selection of the most discriminative patch tokens, then a linear
  probe. The repo also has a training-free centroid mode, not surveyed separately.
- **Reported results.** Self (ViT-7B, linear probe, acc/AUC): so-fake-ood 87.53/95.27, GenImage
  92.63/97.88, AIGCDetectionBenchmark 92.45/97.67. Smaller DINOv3 models do much worse (ViT-L/16 on
  so-fake-ood 76.55/84.37).
- **Unseen generators and degradations.** No independent evaluation; indirect support from
  Simplicity Prevails and NTIRE 2026 (the 2nd-place team fine-tuned DINOv3-7B).
- **Code and weights.** [repo](https://github.com/hzlsaber/FGTS) at `b02d79d` (last commit
  2025-12-02); probes in the repo under `checkpoints/{so-fake-ood,GenImage,AIGCDetectionBenchmark}/`
  as `linear_probe.pth` (pickle, ~37 KB each).
- **Preprocessing.** 224 px input by default (resize/crop details not checked).
- **Training data of released probes.** 1,000 reals (ProGAN set, 'car' class) and 1,000 fakes from
  LDM, SDv1.4 or ProGAN respectively.
- **License.** Code and probes: MIT. Backbone: DINOv3 License (custom, gated).
- **Compute.** DINOv3 ViT-7B/16 (6.7B): ~13.4 GB bf16, alone in memory. Profile: deep.
- **Verdict.** maybe. G/D/E = 3/3/3. Tiny probes on the strongest backbone, but fitted on 2k images
  and self-reported only; correlated with other DINOv3 passes.
- **Registry.** papers `fgts-2025`; repos `gh-hzlsaber-fgts`.

### FiSeR (ICML 2026)

- **Idea.** Fine-tunes DINOv3 ViT-L/16 so that embeddings separate fine-grained sources (individual
  generators and real domains); detection by kNN against a bank of training embeddings or by a
  light head on the embeddings.
- **Reported results.** Self: 98.23 AUROC and 93.43 TPR at 5% FPR averaged over WildFake,
  Community Forensics, AIGIBench, Chameleon and GenImage (trained on WildFake).
- **Unseen generators and degradations.** No independent evaluation found.
- **Code and weights.** [repo](https://github.com/heyongxin233/FiSeR) at `ad2637c` (last commit
  2026-07-20); encoder on
  [HF heyongxin233/FiSeR-DINOv3-ViT-L16](https://huggingface.co/heyongxin233/FiSeR-DINOv3-ViT-L16)
  (revision `0c7bac7`, not gated): `model.safetensors`, 606,300,792 bytes, bf16, SHA-256 on the
  card. No head and no embedding bank are released; the official evaluation uses GPU FAISS.
- **Preprocessing.** Resize to 224x224, ImageNet mean/std (HF processor); layer-18 features.
- **Training data of released weights.** WildFake training split (starting from DINOv3 LVD-1689M).
- **License.** Code: MIT (NOTICE says DINOv3, datasets and vendored baselines keep their own terms).
  Weights: DINOv3 License (fine-tuned DINOv3; stated on the card). Flag custom.
- **Compute.** ViT-L/16, ~0.6 GB bf16, transformers `DINOv3ViTModel`. We would have to fit our own
  head (only as the last-resort tiny-head checklist item). Profile: standard.
- **Verdict.** maybe. G/D/E = 3/4/3. Broad self-reported results, but no released head.
- **Registry.** papers `fiser-2026`; repos `gh-heyongxin233-fiser`.

### Smaug AI Image Detector (Hugging Face model, no paper)

- **Idea.** Abacus.AI model: the image encoder of `google/embeddinggemma-2`, trimmed to a
  vision-only model and fully fine-tuned with a linear head; 439M parameters (card).
- **Reported results.** Self (model card, 26,070 test images): AUC 0.973 on OpenFake Reddit, 0.991
  on OpenFake Core, 0.981 on Community Forensics, 0.982 mean; next best on the card is
  OpenFake-SwinV2 at 0.962 mean, and a Community Forensics fine-tune at 0.950.
- **Unseen generators and degradations.** No independent evaluation. Trained with resize,
  recompression and blur augmentation (card). Training data undisclosed: contamination cannot be
  checked.
- **Code and weights.**
  [HF abacusai/Smaug-AI-Image-Detector](https://huggingface.co/abacusai/Smaug-AI-Image-Detector)
  (revision `c7c9595`, not gated): `model.safetensors`, 877,599,816 bytes, bf16, and a custom
  script `smaug_image_detect.py` (sentence-transformers). No GitHub repo.
- **Preprocessing.** Shorter side downscaled to 576 px if larger (Lanczos) or upscaled to 528 px if
  smaller (bicubic); three 528x528 crops (start, centre, end of the long side) or one centre crop;
  mean logit, then sigmoid.
- **License.** Apache-2.0 (card and LICENSE file); base model card says apache-2.0.
- **Compute.** ~0.9 GB bf16 (the script uses fp32 off CUDA, ~1.8 GB); three passes at 528 px; the
  script picks cuda, then mps, then cpu. Profile: standard.
- **Verdict.** maybe. G/D/E = 3/4/2. Permissive, easy, a new backbone family and native-resolution
  crops; but no paper and undisclosed training data make its numbers unauditable. Read the script
  before use.
- **Registry.** none (no paper or code repo; a model entry belongs in Phase 2).

### RA-Det (ICML 2026)

- **Idea.** Robustness asymmetry: real and generated images respond differently to small learned
  perturbations in a frozen DINOv3 ViT-L/16 feature space. A U-Net perturbation generator (epsilon
  16/255) feeds a four-branch classifier (semantic features, clean-vs-perturbed discrepancy,
  low-level residual, L2 distance); two backbone passes per image.
- **Reported results.** Self: PatchCraft benchmark (16 generators, ProGAN training) mean acc 93.47
  / AP 97.00, vs FerretNet 85.66 and UnivFD 78.00 (authors' runs); 92.70 when trained on SDv1.4;
  91.85 with a CLIP backbone. Cost (self): 281 GFLOPs, 378M parameters, 1,962 MB, 25 ms per image on
  the authors' GPU.
- **Unseen generators and degradations.** No independent evaluation found.
- **Code and weights.** [repo](https://github.com/dongdongunique/RA-Det) (branch `master`) at
  `591d4c0` (last commit 2026-03-03); checkpoint on
  [HF dongdongunique/RA-Det-Checkpoints](https://huggingface.co/dongdongunique/RA-Det-Checkpoints)
  (revision `0dc6c27`): `checkpoint_best.pt`, pickle, 4,368,994,211 bytes, holding U-Net and
  classifier state plus optimizer state. DINOv3 is not included (needs `dinov3_vitl16_pretrain.pth`
  and the dinov3 repo).
- **Preprocessing.** Resize 256 and centre crop 224 (paper; the eval loader centre-crops 224),
  ImageNet mean/std.
- **Training data of released weights.** ProGAN training set (CNNDetection, 360k real / 360k fake).
- **License.** Code: no LICENSE file (all rights reserved). Weights: HF license "other", card points
  to the code repository and says research use. Backbone: DINOv3 License. Flags: research-only,
  custom.
- **Compute.** Two ViT-L/16 passes plus a U-Net; the code uses
  `torch.cuda.amp.autocast(dtype=torch.bfloat16)` and `torch.load` without `weights_only`. The
  README insists on batch size 256 for statistics, but the forward code reads as per-sample
  (batch independence at evaluation unverified). Profile: standard.
- **Verdict.** maybe (low priority). G/D/E = 3/4/4. A genuinely different signal, but unlicensed
  code, a 4.4 GB pickle with optimizer state, and CUDA-specific code.
- **Registry.** papers `ra-det-2026`; repos `gh-dongdongunique-ra-det`.

### GAPL, Generator-Aware Prototype Learning (CVPR 2026)

- **Idea.** Adding more generators to the training data first helps, then hurts (the paper's
  "Benefit then Conflict" dilemma). GAPL works in two stages:
  1. Learn a small set of generator-aware forgery prototypes from a prototype set (ProGAN, SD
     v1.4, Midjourney).
  2. Fine-tune OpenAI CLIP ViT-L/14 with LoRA on Community Forensics (about 4.7K generators,
     550k images), classifying in the low-variance prototype space.
- **Reported results.** Self (paper Table 1, accuracy / AP; mean 90.4 / 94.9, +3.5 accuracy over
  the best previous method in their table):
  - ForenSynths 97.2 / 99.5
  - UnivFD 97.2 / 99.8
  - GenImage 96.7 / 99.6
  - Synthbuster 91.1 / 97.2
  - Chameleon 71.0 / 75.6
  - Community Forensics eval 89.4 / 97.8

  Robustness, self (GenImage SD v1.4 checkpoint, Fig. 6): -11.1 points under their strongest
  JPEG setting and -25.1 under their strongest blur.
- **Unseen generators and degradations.** CuRe's paper (a competing method, arXiv 2609.14316,
  Table 1) ran the released checkpoint: 82.6 mean balanced accuracy over ten benchmarks. It is
  strong on older benchmarks (AIGCDetect 96.2, UnivFD 95.2, EvalGEN 97.5) and weaker in the wild
  (RealChain 62.8, BFree-Online 67.3, Chameleon 69.1). GAPL is not in SynthScope's table, and no
  independent peer-reviewed evaluation was found.
- **Code and weights.** [repo](https://github.com/UltraCapture/GAPL) at `ea32aeb` (last commit
  2026-03-24). The single-image script is `inference_image.py`; the README calls it
  `inference.py`.

  Weights: [HF AbyssLumine/GAPL](https://huggingface.co/AbyssLumine/GAPL) (revision `ea0341c`,
  not gated). `checkpoint.pt` is a pickle of 1,223,255,255 bytes. `stage1.pt` (6,157 bytes) holds
  the Stage 1 prototypes.

  The code loads CLIP from a hard-coded local HF cache path (snapshot `32bd642`) with
  `local_files_only=True`. It loads the checkpoint with `strict=False`, which can drop tensors
  silently; SynthScope documents this failure for PGC. Check for missing keys.
- **Preprocessing.** Centre crop 224 without resize (torchvision pads smaller images), ImageNet
  mean and std. That differs from the CLIP statistics, but it is what the official script uses.
- **Training data of released weights.** Stage 1: ForenSynths ProGAN, plus the GenImage SD v1.4
  and Midjourney subsets. Stage 2: the Community Forensics small training set. Flag Community
  Forensics evaluation data, ProGAN and GenImage.
- **License.** Code: no LICENSE file and no license on GitHub; the README shows an MIT badge
  only. Treat the code as unlicensed until the authors add a LICENSE. Weights: MIT (HF card).
  Backbone: OpenAI CLIP, MIT; its model card discourages deployment.
- **Compute.** CLIP ViT-L/14 vision tower (~304M) plus LoRA: about 0.6 GB in bf16, one pass at
  224 px. The device defaults to CUDA, else CPU; mps needs a small change. Use the audited
  `weights_only=True` loader. Profile: standard.
- **Verdict.** maybe. G/D/E = 3/2/2. Its strength is large-scale training, but the CLIP ViT-L/14
  backbone overlaps the CLIP line, and its in-the-wild numbers (third party) trail CuRe, DDA and
  B-Free. The code license is missing.
- **Registry.** papers `gapl-2026`; repos `gh-ultracapture-gapl`.

### ReMoT, "Reading, Not Adapting" (arXiv 2026)

- **Idea.** Keeps DINOv3 ViT-L/16 frozen and "reads" its features with a tiny module (3,074
  trainable parameters) over two views: the RGB image and a wavelet (DWT) view.
- **Reported results.** Self: 91.2% mean accuracy over 8 benchmark groups (GenImage SDv1.4
  training).
- **Unseen generators and degradations.** None independent (posted 2026-11-25).
- **Code and weights.** [repo](https://github.com/yunncheng/ReMoT) at `7e05de1` (last commit
  2026-11-26); [HF Yunncheng/ReMoT](https://huggingface.co/Yunncheng/ReMoT) (revision `e6d6a04`):
  `remot-vitl16.pth`, pickle, 1,215,907,084 bytes, bundling the DINOv3 weights, with
  `DINOV3_LICENSE.md`.
- **Preprocessing.** Resize and centre crop to 336 px, ImageNet mean/std; the second view is a DWT.
- **Training data of released weights.** GenImage SDv1.4 subset.
- **License.** Code: Apache-2.0. Weights: DINOv3 License (card). Flag custom (weights).
- **Compute.** Two ViT-L/16 passes at 336 px; needs pytorch_wavelets, peft and transformers 4.57.3;
  default device cuda. Profile: standard.
- **Verdict.** maybe. G/D/E = 2/3/2. Too new for independent evidence; same backbone as SimLBR.
  Same first author as OmniAID.
- **Registry.** papers `remot-2026`; repos `gh-yunncheng-remot`.

### DRCT (ICML 2024)

- **Idea.** Contrastive training with diffusion reconstructions of real images as hard negatives
  (DRCT-2M dataset). Two detectors: ConvNeXt-Base trained end to end, and a frozen OpenAI CLIP
  ViT-L/14 with a trained head.
- **Reported results.** Self: DRCT-2M and GenImage (the README corrects one BigGAN number).
- **Unseen generators and degradations.** DDA's table (competitor-run): 70.1 mean, 56.6 on
  Chameleon; CuRe's table: 69.0 mean. arXiv 2602.07814 (unreliable, see `artifact.md`) reports
  DRCT CLIP at 0.718-0.721 mean accuracy over 12 datasets and DRCT ConvNeXt at 0.514.
- **Code and weights.** [repo](https://github.com/beibuwandeluori/DRCT) at `01aa7d0` (last commit
  2025-04-05); weights in `pretrained.zip` on
  [ModelScope](https://modelscope.cn/datasets/BokingChen/DRCT-2M/files) (pickle inside; size
  unverified).
- **Preprocessing.** Centre crop 224 (padded if smaller), ImageNet mean/std (albumentations).
- **Training data of released weights.** DRCT-2M (MSCOCO reals, SDv1.4 fakes, SDv1/SDv2
  reconstructions) or GenImage SDv1.4.
- **License.** Code: no LICENSE file (all rights reserved). Weights: no license stated.
- **Compute.** CLIP ViT-L/14 vision tower (~0.6 GB bf16), OpenAI `clip` package. Profile: standard.
- **Verdict.** maybe, local evaluation only. G/D/E = 2/2/2. Decent independent mean, weak in the
  wild, unlicensed.
- **Registry.** papers `drct-2024`; repos `gh-beibuwandeluori-drct`.

### CO-SPY (CVPR 2025)

- A SigLIP or CLIP semantic branch fused with a ResNet on the SD v1.4 VAE residual. Its full entry
  and verdict, maybe (3/3/3) with SynthScope's third-party numbers, are in
  [`artifact.md`](artifact.md), which owns it because its distinctive signal is the VAE residual.
- **Registry.** papers `co-spy-2025`; repos `gh-megum1-co-spy` (entries in the artifact section of
  the registry).

### RINE (ECCV 2024)

- **Idea.** CLS tokens from all intermediate OpenAI CLIP ViT-L/14 blocks, weighted by a trainable
  importance estimator, then a small head; one epoch of training.
- **Reported results.** Self: +10.6% mean accuracy over the previous best across 20 test sets.
- **Unseen generators and degradations.** B-Free tables (authors' runs): 65.0/63.0 bAcc, best of
  the CLIP-on-ProGAN line there but far below B-Free.
- **Code and weights.** [repo](https://github.com/mever-team/rine) at `9b7fd58` (last commit
  2024-11-05); four checkpoints in `ckpt/` (pickle, trainable parts only): 1-class ProGAN
  42,094,118 bytes, 2-class 1,139,686, 4-class 25,298,182, LDM-trained 42,093,973. SIDBench
  (mever-team/sidbench) redistributes these with other detectors' weights.
- **Preprocessing.** Centre crop 224, CLIP mean/std; a ten-crop variant exists.
- **Training data of released weights.** ProGAN 1, 2 or 4 classes (CNNDetection) or the LDM
  training set of Corvi et al.
- **License.** Code and in-repo weights: Apache-2.0. OpenAI CLIP backbone: MIT.
- **Compute.** CLIP ViT-L/14; the demo hard-codes `cuda:0`. Profile: fast/standard.
- **Verdict.** maybe, as a cheap reference baseline. G/D/E = 2/2/1.
- **Registry.** papers `rine-2024`; repos `gh-mever-team-rine`.

### ClipDet, "Raising the Bar of AI-generated Image Detection with CLIP" (CVPR Workshops 2024)

- **Idea.** Linear classifier on next-to-last features of OpenCLIP ViT-L/14 (CommonPool.XL),
  trained on a small real/LDM set. The default script fuses it with the Corvi 2023 ResNet-50
  artifact detector by a soft OR.
- **Reported results.** Self: +6% AUC on out-of-distribution generators and +13% under
  impairments over the state of the art (abstract).
- **Unseen generators and degradations.** No independent numbers for the released weights recorded.
- **Code and weights.** [repo](https://github.com/grip-unina/ClipBased-SyntheticImageDetection) at
  `c76ef7f` (last commit 2024-11-24); weights in the repo via Git LFS:
  `weights/clipdet_latent10k/weights.pth` (5,227 bytes, pickle), `clipdet_latent10k_plus`, and
  Corvi2023. The repo also provides the SynthWildX dataset.
- **Preprocessing.** Resize 224 (bicubic) and centre crop 224, CLIP mean/std.
- **Training data of released weights.** 10,000 real and 10,000 LDM images (what `plus` adds is
  unverified).
- **License.** Code and weights: Apache-2.0 (LICENSE.md). Backbone: LAION OpenCLIP weights, MIT,
  safetensors on HF.
- **Compute.** ViT-L/14 (~0.6 GB bf16). Profile: fast/standard.
- **Verdict.** maybe, as a cheap permissive baseline. G/D/E = 2/2/1.
- **Registry.** papers `clipdet-2024`; repos `gh-grip-unina-clipbased-syntheticimagedetection`.

### UnivFD (CVPR 2023)

- **Idea.** Linear probe (or nearest neighbour) on frozen OpenAI CLIP ViT-L/14 image embeddings,
  trained on ProGAN.
- **Reported results.** Self: +15.07 mAP and +25.90% accuracy over the previous state of the art.
- **Unseen generators and degradations.** Independent, released weights: AIGI-26 (26 modern
  generators) 52.9 acc / 53.7 AP; Chameleon (AIDE paper) 57.22 overall with 3.18% accuracy on
  fakes; Deepfake-Eval-2024 AUC 0.56; SynthScope 51.1 mean balanced accuracy; DDA table 56.3
  mean.
- **Code and weights.** [repo](https://github.com/WisconsinAIVision/UniversalFakeDetect) at
  `030495a` (last commit 2026-08-19); `pretrained_weights/fc_weights.pth` in the repo (4,083 bytes,
  pickle).
- **Preprocessing.** Test: centre crop 224 without resize, CLIP mean/std.
- **Training data of released weights.** ProGAN, 20 classes (CNNDetection).
- **License.** MIT (LICENSE added 2025-01-06).
- **Compute.** CLIP ViT-L/14. Profile: fast.
- **Verdict.** skip as a vote; keep only as a sanity baseline. G/D/E = 1/2/1.
- **Registry.** papers `univfd-2023`; repos `gh-wisconsinaivision-universalfakedetect`.

### FatFormer (CVPR 2024)

- **Idea.** CLIP ViT-L/14 with a forgery-aware adapter (spatial and DWT frequency branches) and
  language-guided alignment with text prompts.
- **Reported results.** Self (README, 4-class ProGAN training): GANs 98.4 acc / 99.7 AP, diffusion
  models 95.0 / 98.8.
- **Unseen generators and degradations.** DDA table 59.6 mean (Chameleon 51.2); B-Free tables
  52.9/58.2 bAcc.
- **Code and weights.** [repo](https://github.com/Michel-liu/FatFormer) at `febc24c` (last commit
  2024-08-15); one checkpoint on Google Drive, OneDrive or Baidu (format and size unverified).
- **Preprocessing.** Squash resize to 256x256, centre crop 224, ImageNet mean/std.
- **License.** Code: Apache-2.0. Weights: no separate license stated.
- **Verdict.** skip. G/D/E = 1/2/2. Near chance on modern sets in independent tables.
- **Registry.** papers `fatformer-2024`; repos `gh-michel-liu-fatformer`.

### C2P-CLIP (AAAI 2025)

- **Idea.** Injects category-common prompts into the CLIP image encoder during LoRA training;
  inference uses the image encoder and a linear head on normalized embeddings.
- **Reported results.** Self: +12.4% accuracy over a CLIP baseline.
- **Unseen generators and degradations.** DDA table 62.1 mean (Chameleon 51.1); B-Free tables
  60.0/64.2 bAcc.
- **Code and weights.** [repo](https://github.com/chuangchuangtan/C2P-CLIP-DeepfakeDetection) at
  `5c1a66c` (last commit 2025-12-26); two checkpoints in a Google Drive folder (UniversalFakeDetect
  ProGAN and GenImage SDv1.4); the default script downloads a zip from a third-party host.
- **Preprocessing.** Resize 224 and crop 224; HF CLIP ViT-L/14 with LoRA merged.
- **License.** No LICENSE file (all rights reserved); weights unlicensed.
- **Verdict.** skip. G/D/E = 1/2/2. Weak independent results, no license, `.cuda()` hard-coded.
- **Registry.** papers `c2p-clip-2025`; repos `gh-chuangchuangtan-c2p-clip-deepfakedetection`.

### Effort (ICML 2025)

- **Idea.** SVD of the CLIP ViT-L/14 attention weights: the principal subspace (rank 1023) stays
  frozen and only the orthogonal residual is trained, with a head.
- **Reported results.** Self: ICML 2025 oral; numbers not transcribed.
- **Unseen generators and degradations.** AIGI-26 (official checkpoint): 47.6 acc / 45.8 AP, below
  chance; retrained on AIGI-26: 70.3.
- **Code and weights.** [repo](https://github.com/YZY-stack/Effort-AIGI-Detection) at `96f5dea`
  (last commit 2025-07-14); four pickle checkpoints on Google Drive, trained on Chameleon,
  FaceForensics++, SDv1.4 and UniversalFakeDetect (ProGAN).
- **Preprocessing.** Squash resize to 224x224 (cv2), CLIP mean/std.
- **Training data of released weights.** As listed; the Chameleon-trained checkpoint must never be
  scored on Chameleon.
- **License.** No LICENSE file; a README badge says CC BY-NC 4.0. Flag non-commercial.
- **Verdict.** skip. G/D/E = 1/2/2.
- **Registry.** papers `effort-2025`; repos `gh-yzy-stack-effort-aigi-detection`.

### LTD (CVPR 2026)

- **Idea.** "Layer Consistency Matters": frozen CLIP ViT; classifies how latent representations
  change between consecutive layers (latent transition discrepancy).
- **Reported results.** Self: +14.35% mean accuracy over its baseline.
- **Unseen generators and degradations.** AIGI-26 (official checkpoints): 50.0 acc / 49.4 AP, at
  chance; retrained on AIGI-26: 87.1.
- **Code and weights.** [repo](https://github.com/yywencs/LTD) at `27a8a7e` (last commit
  2026-05-01); weights on Baidu and Google Drive (UniversalFakeDetect/GenImage and DRCT-2M
  settings).
- **License.** No LICENSE file (all rights reserved).
- **Verdict.** skip. G/D/E = 1/2/2.
- **Registry.** papers `ltd-2026`; repos `gh-yywencs-ltd`.

### IAPL (CVPR 2026)

- **Idea.** CLIP ViT with adapters and image-adaptive prompts tuned on each test image (test-time
  adaptation).
- **Reported results.** Self: UniversalFakeDetect benchmark 95.61 mean acc / 99.32 mAP; GenImage
  96.7 / 99.5; Chameleon 60.70 / 50.43 (ProGAN training) and 75.09 / 64.69 (SDv1.4 training).
- **Unseen generators and degradations.** AIGI-26 (official checkpoint): 38.8 acc / 41.2 AP, below
  chance; retrained on AIGI-26: 82.8.
- **Code and weights.** [repo](https://github.com/liyih/IAPL) at `a173e77` (last commit
  2026-06-22); weights on ModelScope (`yihengli/IAPL_pretrain`).
- **License.** No LICENSE file (all rights reserved).
- **Compute.** Gradient steps on every test image: slow.
- **Verdict.** skip. G/D/E = 1/2/3.
- **Registry.** papers `iapl-2026`; repos `gh-liyih-iapl`.

### PPM-CLIP (CVPR 2026)

- **Idea.** Probabilistic prompt modelling for CLIP-based detection.
- **Reported results.** Not transcribed.
- **Unseen generators and degradations.** AIGI-26 has no official checkpoint result; retrained
  69.9 acc / 76.8 AP.
- **Code and weights.** [bandaidssssss/PPM_CLIP](https://github.com/bandaidssssss/PPM_CLIP) (branch
  `master`) at `aa79ad0` (last commit 2026-09-28) calls itself the official implementation, but the
  CVPR page does not link it and says code will be released; checkpoint on ModelScope
  (`Noone1/PPM_CLIP`, GenImage). No arXiv version found.
- **License.** No LICENSE file (all rights reserved).
- **Verdict.** skip. G/D/E = 1/2/3.
- **Registry.** papers `ppm-clip-2026`; repos `gh-bandaidssssss-ppm-clip`.

### CLIPping the Deception (ICMR 2024)

- **Idea.** Compares linear probing, fine-tuning, prompt tuning (CoOp) and adapters on CLIP
  ViT-L/14 for ProGAN-trained detection.
- **Reported results.** Self: +5.01% mAP and +6.61% accuracy over the previous best.
- **Code and weights.** [repo](https://github.com/sohailahmedkhan/CLIPping-the-Deception) at
  `8fca9af` (last commit 2025-03-25); weights behind a tinyurl link; Dassl dependency;
  single-image inference marked TODO.
- **Training data of released weights.** ProGAN, 100k real + 100k fake (and few-shot variants).
- **License.** Code: MIT. Weights: no license stated.
- **Verdict.** skip. G/D/E = 1/2/3. Same CLIP-on-ProGAN line; awkward inference.
- **Registry.** papers `clipping-the-deception-2024`; repos
  `gh-sohailahmedkhan-clipping-the-deception`.

### MIRROR (NeurIPS 2026)

- **Idea.** Frozen DINOv3 ViT-H+ with LoRA and a learnable memory bank of real-image "ideal
  references"; scores how well an image's features are reconstructed from that real-image manifold
  (from the abstract).
- **Reported results.** Self: +2.1% on 6 standard and +8.1% on 7 in-the-wild benchmarks; 89.6% on
  the authors' Human-AIGI benchmark (27 generators).
- **Code and weights.** Official links (github.com/349793927/MIRROR on arXiv,
  github.com/handsome-rich/MIRROR on the NeurIPS page) both return 404 (2026-12-03). A third-party
  repo (deccassie4-prog/robust-aigc-detector, MIT, `de73e04`) points to Google Drive checkpoints
  that include the DINOv3-H+ backbone; their provenance and license are unverified.
- **License.** Unverified; any weights would carry the DINOv3 License.
- **Compute.** ~0.86B parameters (third-party figure), ~1.7 GB bf16.
- **Verdict.** blocked (no official code or weights). Re-check before Phase 2.
- **Registry.** papers `mirror-2026`; no repo.

## Backbones

| Backbone | Code license | Weights (where, format) | Weights license | Params, bf16 memory | mps notes | Use |
|---|---|---|---|---|---|---|
| DINOv3 | DINOv3 License | HF facebook/dinov3-*, gated (manual), safetensors | DINOv3 License (custom) | L/16 303M 0.6 GB; H+/16 841M 1.7 GB; 7B/16 6.7B 13.4 GB | SDPA, no xformers; transformers port | standard / deep; license decision |
| DINOv2 | Apache-2.0 | HF facebook/dinov2-*, timm; safetensors | Apache-2.0 | L/14 304M 0.6 GB; g/14 1.14B 2.3 GB | xformers optional | standard; permissive fallback |
| SigLIP 2 | Apache-2.0 (big_vision) | HF google/siglip2-*, timm; safetensors | Apache-2.0 | So400m vision 428M 0.9 GB; giant-opt vision 1.16B 2.3 GB | pure PyTorch ports | standard |
| Perception Encoder | Apache-2.0 (PE code) | HF facebook/PE-Core-* (.pt pickle); timm (safetensors) | Apache-2.0 | L14-336 317M 0.6 GB; G14-448 1.88B 3.8 GB | official install needs xformers; use timm | standard |
| EVA-CLIP / EVA-02 | MIT | HF QuanSun/EVA-CLIP (.pt); timm eva02 (safetensors); BAAI 8B/18B (pickle) | MIT; 8B/18B Apache-2.0 | EVA02-L 304M 0.6 GB; 8B ~16 GB; 18B too big | use timm/open_clip, not the xformers/apex code | standard (EVA02-L) |
| OpenAI CLIP | MIT | HF openai/clip-vit-large-patch14 (safetensors) | MIT; card says deployment out of scope | L/14 428M total (vision ~304M) | fine | legacy detectors only |
| OpenCLIP (LAION) | MIT | HF laion/* (safetensors) | MIT | L/14 ~428M total | fine | ClipDet backbone |
| MetaCLIP 2 | CC-BY-NC-4.0 | HF facebook/metaclip-2-* | CC-BY-NC-4.0 | worldwide-giant 3.63B total; huge 1.86B | open_clip-based | local eval only |
| C-RADIOv4 | NVIDIA Source Code License-NC | HF nvidia/C-RADIOv4-H, -SO400M (remote code) | NVIDIA Open Model License | H 652M 1.3 GB; SO400M 431M 0.9 GB | `trust_remote_code`; ops unchecked | maybe later |

### DINOv3 (arXiv 2025)

- **What.** Meta's self-supervised ViT family (LVD-1689M web images; SAT-493M satellite variants);
  ViT-S/B/L/H+ and ConvNeXt models distilled from a 7B teacher.
- **Evidence for detection.** Best frozen backbone in Simplicity Prevails (linear probe trained on
  GenImage SDv1.4: 0.964 on GenImage; 0.914/0.961/0.943/0.948 on Chameleon/WildRF/SocialRF/
  CommunityAI, mean 0.940) and the base of NTIRE 2026 places 1, 2, 4 and 9 (fine-tuned, no weights
  released). Blind spots in the same study: pure VAE reconstructions (0.4-7.9% accuracy on
  DDA-COCO), recaptures (64.7% accuracy on fakes), local edits (~50-60%).
- **Code and weights.** [repo](https://github.com/facebookresearch/dinov3) at `6876159` (last
  commit 2026-07-15). HF `facebook/dinov3-<size>-pretrain-lvd1689m` with size one of vits16,
  vitb16, vitl16, vith16plus, vit7b16; gated with manual approval (also via a Meta request form):
  ViT-S/16 21.6M, B/16 85.7M, L/16 303.1M, H+/16 840.6M, 7B/16 6.716B (6 shards); ConvNeXt-Base
  87.6M.
- **License.** DINOv3 License for code and weights (read in full; last updated 2025-08-19). It
  grants royalty-free use, reproduction, distribution, modification and derivative works, with no
  non-commercial clause. Conditions: the materials and any derivative works may be redistributed
  only under the same license, with a copy; publications must acknowledge DINOv3; trade-control
  compliance and no ITAR, military, nuclear, espionage or weapons uses; no reverse engineering;
  indemnity; termination on patent suits against Meta; Meta may change the terms with immediate
  effect. Flag custom. Fine-tuned derivatives (FiSeR, ReMoT, MIRROR, OmniAID-DINO) inherit it.
- **Compute and mps.** bf16: L 0.6 GB, H+ 1.7 GB, 7B 13.4 GB. Official code uses PyTorch SDPA (no
  xformers); transformers `DINOv3ViTModel` (>= 4.56.1) is pure PyTorch, so mps should work
  (verify). `torch.hub.load` is banned by MPAID lint.
- **Verdict.** try (standard: L or H+; deep: 7B), pending the license decision.
- **Registry.** papers `dinov3-2025`; repos `gh-facebookresearch-dinov3`.

### DINOv2 (TMLR 2024)

- **Code and weights.** [repo](https://github.com/facebookresearch/dinov2) at `7764ea0` (last
  commit 2026-06-03); HF `facebook/dinov2-large` (304M), `facebook/dinov2-giant` (1.136B),
  `facebook/dinov2-with-registers-large`, ungated safetensors; timm ports (e.g. ViT-L/14 with four
  registers).
- **License.** Code and weights Apache-2.0. No flags.
- **Evidence.** Weaker than DINOv3 as a frozen feature for this task (SimLBR ablation), but DDA and
  B-Free reach strong results by adapting it.
- **Compute and mps.** L/14 0.6 GB bf16; xformers optional, not needed.
- **Verdict.** try, through DDA (permissive fallback backbone).
- **Registry.** papers `dinov2-2024`; repos `gh-facebookresearch-dinov2`.

### SigLIP 2 (arXiv 2025)

- **Code and weights.** [big_vision](https://github.com/google-research/big_vision) (JAX) at
  `7f662ce` (last commit 2026-12-03); HF `google/siglip2-so400m-patch16-384` (1.136B total, vision
  428M) and `google/siglip2-giant-opt-patch16-384` (1.872B total, vision 1.164B), ungated
  safetensors, with transformers and timm ports.
- **License.** Code and weights Apache-2.0.
- **Evidence.** Simplicity Prevails probe: 0.945 on GenImage. NTIRE 2026: 5th place used a linear
  head on SigLIP2-Giant (0.8730 robust AUC); 6th combined CLIP L/14 and SigLIP So400m.
- **Verdict.** maybe: no released detector found; a permissive candidate for a last-resort tiny
  head.
- **Registry.** papers `siglip2-2025`; repos `gh-google-research-big-vision`.

### Perception Encoder (arXiv 2025)

- **Code and weights.** [perception_models](https://github.com/facebookresearch/perception_models)
  at `3e352cc` (last commit 2025-12-18); HF `facebook/PE-Core-G14-448` and
  `facebook/PE-Core-L14-336` (`.pt` pickle); timm `vit_pe_core_gigantic_patch14_448.fb` (1.882B)
  and `vit_pe_core_large_patch14_336.fb` (317M), safetensors.
- **License.** PE code Apache-2.0 (`LICENSE.PE`); the PLM part of the repo is under the FAIR
  Research License (not needed). Weights Apache-2.0.
- **Evidence.** Simplicity Prevails probe: 0.938 on GenImage; 0.899 mean in the wild (0.959
  Chameleon, 0.971 CommunityAI, 0.836 WildRF, 0.861 SocialRF).
- **Compute and mps.** The official install pulls xformers CUDA wheels; use the timm ports.
- **Verdict.** maybe: best permissive alternative to DINOv3 if a head ever has to be fitted.
- **Registry.** papers `perception-encoder-2025`; repos `gh-facebookresearch-perception-models`.

### EVA-CLIP / EVA-02 (arXiv 2023)

- **Code and weights.** [baaivision/EVA](https://github.com/baaivision/EVA) (branch `master`) at
  `5623d08` (last commit 2024-08-01); HF `QuanSun/EVA-CLIP` (`.pt` pickles), `BAAI/EVA-CLIP-8B` and
  `BAAI/EVA-CLIP-18B` (pickle); timm `eva02_large_patch14_clip_336.merged2b` (304M, safetensors).
- **License.** Code MIT; QuanSun/EVA-CLIP and the timm port MIT; 8B and 18B Apache-2.0.
- **Evidence.** NTIRE 2026 3rd place (TeleAI) fine-tuned EVA-CLIP with LoRA (0.9251 robust AUC).
- **Compute and mps.** The official code optionally uses xformers, apex and deepspeed: use timm or
  open_clip. 8B is ~16 GB bf16; 18B does not fit.
- **Verdict.** maybe (EVA02-L via timm).
- **Registry.** papers `eva-clip-2023`, `eva-clip-18b-2024`; repos `gh-baaivision-eva`.

### OpenAI CLIP (ICML 2021)

- **Code and weights.** [openai/CLIP](https://github.com/openai/CLIP) at `d05afc4` (last commit
  2026-03-25); HF `openai/clip-vit-large-patch14` (safetensors, 428M total).
- **License.** Code and weights MIT. The model card states that any deployed use, commercial or
  not, is currently out of scope: a usage statement, not a license term, but worth a maintainer
  note.
- **Verdict.** only as the backbone of the legacy detectors above.
- **Registry.** papers `clip-2021`; repos `gh-openai-clip`.

### OpenCLIP (CVPR 2023)

- **Code and weights.** [open_clip](https://github.com/mlfoundations/open_clip) at `43dd80c` (last
  commit 2026-12-01); LAION weights on HF, e.g. `laion/CLIP-ViT-L-14-CommonPool.XL-s13B-b90K`
  (safetensors; the ClipDet backbone).
- **License.** Code MIT (the LICENSE text is MIT; GitHub reports NOASSERTION); LAION weights MIT.
- **Verdict.** use as a loader where needed (ClipDet); no new detector.
- **Registry.** papers `openclip-scaling-2023`; repos `gh-mlfoundations-open-clip`.

### MetaCLIP 2 (arXiv 2025)

- **Code and weights.** [facebookresearch/MetaCLIP](https://github.com/facebookresearch/MetaCLIP)
  at `f47f784` (last commit 2025-11-27); HF `facebook/metaclip-2-worldwide-giant` (3.63B total) and
  a huge-quickgelu model (1.86B). The README says NeurIPS 2025 spotlight (not confirmed on a
  proceedings page).
- **License.** Code and weights CC-BY-NC-4.0. Flag non-commercial.
- **Evidence.** Simplicity Prevails probe: 0.892 on GenImage, 0.842 mean in the wild (below DINOv3
  and PE); NTIRE 2026 4th place (HEDGE, ensembles family) used a MetaCLIP 2 Giant.
- **Verdict.** skip for shipping; local evaluation only.
- **Registry.** papers `metaclip2-2025`; repos `gh-facebookresearch-metaclip`.

### C-RADIOv4 (arXiv 2026)

- **Code and weights.** [NVlabs/RADIO](https://github.com/NVlabs/RADIO) at `4ffaf15` (last commit
  2026-10-06); HF `nvidia/C-RADIOv4-H` (652M) and `nvidia/C-RADIOv4-SO400M` (431M). Loading needs
  `trust_remote_code` (several Python files in the HF repo): read them and pin a revision.
- **License.** Repo code: NVIDIA Source Code License-NC (research or evaluation only; flags
  non-commercial, research-only, custom). C-RADIO weights: NVIDIA Open Model License (commercial
  use allowed; custom). Distilled from teachers including DINOv3-7B, SigLIP2-g and SAM3; whether
  teacher terms flow down is unclear.
- **Evidence.** No detector or detection result found.
- **Verdict.** maybe later, as a backbone only.
- **Registry.** papers `c-radiov4-2026`, `am-radio-2024`; repos `gh-nvlabs-radio`.

## Not pursued

- DINO-Detect (arXiv 2025), https://arxiv.org/abs/2511.12511: blur-robust DINO detector; the repo
  (JiaLiangShen/Dino-Detect-for-blur-robust-AIGC-Detection) has no license and no released weights.
- "Relative Patch Response Learning for Generalizable AI-Generated Image Detection" (arXiv 2026),
  https://arxiv.org/abs/2610.11876: no code found.
- "Generalizable AI-Generated Image Detection with Embedding-Space Explanations" (arXiv 2026; the
  arXiv comment says WACV 2027), https://arxiv.org/abs/2611.04111: no code found.
- Mesmer AI Image Detector (HF mesmertech/mesmer-ai-image-detector): PE-Core-L LoRA with a frozen
  PE-Core-G, multi-crop; CC-BY-NC-SA-4.0, no paper, no independent evaluation.
- Other HF-only detectors (DarrenJiaImbue/dinov3-7b-lora, Bombek1 SigLIP+DINOv2, haywoodsloan
  SwinV2, detectra-openfake): no paper or independent evaluation; not checked.
- NTIRE 2026 top teams (DINOv3 committees, DINOv3-7B experts, EVA-CLIP LoRA): fine-tuned, no
  released weights found.
- ForgeLens (ICCV 2025; Yingjian-Chen/ForgeLens, no license), Forensic-MoE (fangmq77/Forensic-MoE,
  Apache-2.0), NS-Net (IEEE TMM; HorizonTEL/NS-Net, Apache-2.0), HyperDet
  (TrustMedia-zju/HyperDet, no license): found late, not checked in depth (weights and results
  unverified); ForgeLens and Forensic-MoE are among the methods of arXiv 2602.07814.
- TextureCrop (mever-team/texture-crop, no license): not a detector but training-free selection of
  texture-rich crops for high-resolution images (self: +6.1% AUC vs centre crop, +15% vs resize).
  Worth re-implementing from the paper as a Phase 2 preprocessing option; its entry is in
  [`artifact.md`](artifact.md) (papers `texturecrop-2025`).
- Owned by other families (cross-reference only): FeatDistill and HEDGE (ensembles); AIDE,
  Community Forensics, CO-SPY, D3 (CLIP ViT-L/14; BigAandSmallq/D3, mirrored at
  kaiyin1205/D3-Scaling-Deepfake-Detection), PROBE and TextureCrop (artifact); MLLM detectors
  (mllm); RIGID and the other training-free DINOv2 perturbation methods (zero_shot); SPAI and
  FreqNet (frequency).

## Open questions

- DINOv3 License (maintainer decision). MPAID would not redistribute DINOv3 weights, but every user
  would need gated access (manual approval by Meta) and accept custom terms (trade controls, no
  reverse engineering, terms changeable at any time). Default pass, opt-in pass, or local
  evaluation only? Do heads trained on DINOv3 outputs (SimLBR, FGTS, both MIT) count as derivative
  works?
- OmniAID DINO checkpoints: MIT label vs embedded DINOv3 weights. Treat them as DINOv3 License
  unless the authors clarify.
- Non-commercial assets (B-Free, Effort, MetaCLIP 2, RADIO repo code): confirm they may be used for
  local evaluation and reported, never shipped.
- The OpenAI CLIP model card discourages any deployment. It affects only legacy detectors (UnivFD,
  RINE, DRCT, C2P-CLIP, Effort) and OmniAID's CLIP variants. Does it matter for MPAID?
- Pickle checkpoints (CuRe adapter and PE-Core backbone, DDA, GAPL, OmniAID, RA-Det, ReMoT, RINE,
  UnivFD, ClipDet, DRCT): check in Phase 2 that they load with `weights_only=True` (optimizer and
  scaler entries may not); consider one audited conversion of the model tensors to safetensors.
- CuRe's fixed JPEG round trips (q96 for PNG inputs, then q70 for every image) depend on the
  encoder. Pin and record the OpenCV and libjpeg versions, as for DDA's decoder.
- Ports: verify that timm/transformers backbones reproduce the torch.hub models used by DDA
  (DINOv2) and SimLBR (DINOv3), and that mps bf16 scores match CPU fp32 within a tolerance.
- JPEG decoding: DDA reports decoder sensitivity; pin and record Pillow and libjpeg-turbo versions
  in the evaluation environment.
- Correlation: Cozzolino, Poggi and Verdoliva (arXiv 2608.12155, `vfm-why-2026`) attribute VFM
  detection to non-semantic, low-to-mid-frequency distribution differences. Measure
  vfm-vs-frequency and DDA-vs-SimLBR correlation on `val` instead of assuming independence for the
  quorum.
- Contamination ledger: released weights saw COCO (DDA, B-Free, DRCT), CNNDetection ProGAN (UnivFD,
  RINE, SimLBR `aigc`, RA-Det, FGTS, GAPL), GenImage SDv1.4 (CuRe, SimLBR `genimage`, ReMoT,
  OmniAID GenImage variant, GAPL, which also saw GenImage Midjourney), Community Forensics training
  data (GAPL), DRCT-2M (DRCT, CO-SPY), WildFake (FiSeR), Mirage-Train (OmniAID) and Chameleon (one
  Effort checkpoint). Smaug's training data is undisclosed.
- RA-Det: confirm that scores do not depend on batch composition before any use.
