# Learned artifact detectors (`artifact`)

_Surveyed 2026-12-04. Links opened and licenses read on that date; commits are the default-branch
HEAD when checked._

**Role in MPAID.** This family covers learned pixel classifiers trained on generation artifacts
without a large frozen foundation-model backbone (CNNs, small ViTs, tiny noise and texture
networks), plus the multi-generator detectors and toolkits around them. It supplies MPAID's first
pixel passes (Community Forensics and AIDE are the planned baselines), and the quorum rule needs
two pixel passes with different architectures and different preprocessing. These detectors are
known to fail on new generators and on recompressed or resized images. MPAID must therefore
calibrate them on `calib` and let them abstain.

**Bottom line.**

- Community Forensics (ViT-S/16 at 384 px) is the best drop-in. Its code and weights are MIT, the
  weights are safetensors, and it has about 22M parameters. It was trained on about 4,800
  generators, but its independent evidence is thin: one third-party model card (balanced accuracy
  0.79 on OpenFake sources, 0.645 after resizing and JPEG q40). It needs calibration and loses
  most of its recall after heavy recompression.
- arXiv 2602.07814 ("How well are open sourced AI-generated image detection models
  out-of-the-box", 16 detectors on 12 datasets) is unreliable. Its tables duplicate whole columns,
  and its reference list is fabricated: Community Forensics, SAFE, AIDE and DRCT are credited to
  the wrong authors, and the cited arXiv ids point to unrelated papers or do not exist (checked
  2026-12-04). Nothing on this page is ranked on it; its numbers appear below only with this
  warning.
- AIDE, the other planned baseline, is built very differently: SRM/DCT patch branches plus a
  frozen OpenCLIP ConvNeXt-XXL. That suits the quorum rule. But its released checkpoints (trained
  on ProGAN, SD v1.4 or GenImage) score near chance on 2025-2026 generators in AIGI-26. The
  weights are 3.35 GB pickles with no stated license. Keep it, but line up a replacement vote.
- Best candidates for a second or third pixel vote:
  - Aligned Datasets: a Corvi-style ResNet-50 run at full resolution, Apache-2.0 code. It is
    second only to DDA in the DDA authors' 11-benchmark comparison.
  - PatchCraft: a 0.1M-parameter texture-contrast CNN with very different preprocessing. It has no
    reliable independent evidence, and its license is unclear.
  - SAFE is Apache-2.0 and tiny, but it collapses on JPEG-compressed and social-media images.
- Several strong 2025 "artifact" detectors (B-Free, DDA, CO-SPY, D3, the full nonescape model) run
  on DINOv2, CLIP or SigLIP backbones. For the quorum they count as vfm-family votes. DDA and
  B-Free have their full entries and verdicts in [`vfm.md`](vfm.md); CO-SPY, D3 and nonescape
  stay here.
  - SynthScope ran published weights on six recent and in-the-wild sets (third-party, not peer
    reviewed). Of the detectors surveyed here, DDA (mean balanced accuracy 86.2) and B-Free (85.9)
    lead, ahead of CO-SPY (69.4), AIDE (58.4), SAFE (53.7), NPR (53.4) and CNNDetection (50.2).
    Community Forensics was not in that table.
  - DDA is the most attractive: Apache-2.0, and a third party reproduced its results. B-Free is
    non-commercial (GRIP-UNINA license).
- Skip the ProGAN-era CNNs (CNNDetection, Gragnaniello 2021, LGrad, NPR). Independent tests put
  them near chance on modern generators, and their licenses are non-commercial or missing.
- Use toolkits as references, not dependencies.
  - SIDBench and SynthScope (both Apache-2.0) have the cleanest loaders to read.
  - DetectZoo loads pickles with `weights_only=False`.
  - SIDBench's weight mirror redistributes non-commercial upstream weights.

## Summary

| Candidate | Venue | Code | Weights | License (code / weights) | 24 GB mps | Verdict (G/D/E) |
|---|---|---|---|---|---|---|
| Community Forensics ViT-S/384 | CVPR 2025 | yes | HF, safetensors, 87 MB | MIT / MIT | fast, ~22M | try (3/3/1) |
| DDA | NeurIPS 2025 | yes | HF, pickle, 1.26 GB | Apache-2.0 / Apache-2.0 | standard, DINOv2 ViT-L | see `vfm.md`: try (4/3/2) |
| Aligned Datasets + Stay-Positive | ICLR 2025, ICML 2025 | yes | Google Drive, pickle | Apache-2.0 / none stated | fast-standard, ~24M, full res | try (3/3/2) |
| AIDE | ICLR 2025 | yes | Google Drive, pickle, 3 x 3.35 GB | MIT / none stated | standard, ~0.84B | try (2/4/2) |
| PatchCraft | arXiv 2023 | yes | ModelScope, pickle, 0.5 MB | unclear (none on GitHub; Apache-2.0 on ModelScope) / same | fast, ~0.1M | maybe (2/4/2) |
| B-Free | CVPR 2025 | yes | grip.unina.it, zip with pickle, 322 MB | GRIP custom non-commercial / same (presumed) | standard, ViT-B, 5 crops | see `vfm.md`: try, local eval only (4/3/2) |
| CO-SPY | CVPR 2025 | yes | HF, zip with pickle, 316 MB | MIT / MIT (+ SD VAE OpenRAIL-M) | standard | maybe (3/3/3) |
| SAFE | KDD 2025 | yes | in repo, pickle, 5.8 MB | Apache-2.0 / Apache-2.0 | fast, ~1.4M | maybe (2/3/1) |
| nonescape mini (full) | none | yes | CDN, safetensors, 87 MB (2.39 GB) | Apache-2.0 / Apache-2.0 (README) | fast (standard) | maybe (2/3/1) |
| Corvi DMID | ICASSP 2023 | yes | Google Drive, pickle, 283 MB | Apache-2.0 / none stated | standard, full res | maybe (2/2/1) |
| LaDeDa, Tiny-LaDeDa | arXiv 2024 | yes | Google Drive; tiny one in repo | Yissum research-only / same (presumed) | fast | maybe (2/3/2) |
| LOTA | ICCV 2025 | yes | Baidu, Google Drive, pickle | MIT / none stated | fast | maybe (2/4/2) |
| TextureCrop (preprocessing) | WACV 2025 Workshops | yes | none needed | none / n/a | fast | maybe (2/2/2) |
| MAFDNet (AIGI-26) | arXiv 2026 | yes | Quark netdisk only | Apache-2.0 / unverified | fast, ~1M | maybe, blocked (2/4/3) |
| PROBE ResNet-50 | ICML 2026 | yes | ModelScope, pickle, 94 MB | none / none | fast | maybe, blocked (2/3/1) |
| D3 | CVPR 2025 | yes | in repo, pickle, 12.6 MB head | none / none | standard (CLIP ViT-L) | skip (2/1/2) |
| NPR | CVPR 2024 | yes | in repo, pickle, 17 MB | none / none | fast | skip (1/3/1) |
| CNNDetection | CVPR 2020 | yes | Dropbox, pickle, 282 MB | CC BY-NC-SA 4.0 / same | fast | skip (1/2/1) |
| Gragnaniello 2021 | ICME 2021 | yes | grip.unina.it, pickle | GRIP custom non-commercial / same | standard | skip (1/2/1) |
| LGrad | CVPR 2023 | yes | Google Drive | none / none (+ NVIDIA StyleGAN pickle) | TF1 step | skip (1/3/4) |
| SIDBench | MAD '24 | toolkit | HF mirror, 31 pickles | Apache-2.0 / mixed, incl. non-commercial | n/a | reference |
| SynthScope | none | toolkit | none bundled | Apache-2.0 / n/a | n/a | reference |
| DetectZoo | arXiv 2026 | toolkit | fetched from upstream | Apache-2.0 (pyproject only) / upstream | n/a | reference |
| AIGCDetectBenchmark | none checked | toolkit | Baidu, ModelScope | none / mixed | n/a | reference |

## Candidates

### Community Forensics (CVPR 2025)

- **Idea.** Scale generator diversity rather than model size. A ViT-S/16 classifier is fully
  fine-tuned on about 2.7M generated images from about 4,800 generators, paired 1:1 with real
  images. Most generators (4,763) are Hugging Face diffusers checkpoints sampled automatically; 19
  more are hand-picked GAN, diffusion and autoregressive models. The paper finds that adding
  generators helps more than adding images per generator.
- **Reported results.** Self-reported (paper Table 2, ViT-S at 384):
  - Six test sets: ForenSynths ("Wang"), Ojha, Synthbuster, GenImage, and the authors' held-out
    Comprehensive and Public sets. The held-out generators are Midjourney v5.1/v6.1, Firefly 2/3,
    Imagen 3, FLUX.1 schnell/dev, Ideogram v1/v2, DALL-E 2/3 and 10 open models.
  - Mean mAP 0.986 and mean accuracy 0.923. The 224 px model gets 0.966 / 0.889.
  - Retrained baselines (mean mAP): Wang ResNet-50 0.648, Ojha CLIP 0.760, GenImage ResNet-50
    0.934.
  - Robustness to JPEG, blur, resize, rotation, padding and shear is shown only in a figure.
- **Unseen generators and degradations.**
  - arXiv 2602.07814 (unreliable, see the bottom line) puts it first of 16 detectors by median
    accuracy on 12 datasets (median 0.821, mean 0.780). Even taken at face value, its own test set
    is one of the 12, and GenImage and AIGCDetectionBench share generators and reals with its
    training data.
  - Third-party, not peer reviewed: the Thermostatic Hugging Face card. Setup: 3,912 images (1,983
    LAION/Pexels reals, 1,929 fakes from 59 OpenFake sources), bias-only calibration, bf16.
    Balanced accuracy is 0.79 clean, 0.79 "web" (long edge 768, JPEG q60) and 0.645 "hard" (long
    edge 512, JPEG q40); ROC AUC is 0.824. Recall on 90 recent OpenRouter images is 0.86 clean,
    0.41 web and 0.04 hard. The fitted raw-logit boundary was -9.4375, so the default logit-0
    threshold is far off on that data.
  - NTIRE 2026: teams used the dataset for training, but none of their weights are public.
- **Code and weights.**
  - Code: [repo](https://github.com/JeongsooP/Community-Forensics) at `ee5b71d` (last commit
    2025-10-18). Inference code is there: `ViTClassifier` with `PyTorchModelHubMixin`, plus an
    evaluation notebook.
  - [OwensLab/commfor-model-384](https://huggingface.co/OwensLab/commfor-model-384), revision
    `6076002`: `model.safetensors`, 87,262,324 B, SHA-256 `b89f3627...6fb387`.
  - [OwensLab/commfor-model-224](https://huggingface.co/OwensLab/commfor-model-224), revision
    `26afc31`: 86,678,644 B, SHA-256 `a6cc439d...6ac4e0`.
  - A Dropbox tar of pickle checkpoints also exists; it is not needed.
  - Third-party derivative:
    [Thermostatic/community-forensics-frontier-detector-2026-08](https://huggingface.co/Thermostatic/community-forensics-frontier-detector-2026-08),
    MIT, revision `16db135`. Same architecture, fine-tuned on 109,560 images, including 40,101
    "frontier" fakes (GPT Image, FLUX 1/2, Imagen 3/4, Seedream, Qwen and others) and OpenFake.
    Self-reported development balanced accuracy is 0.957 clean, 0.939 web and 0.905 hard. Its
    red-team report is marked `valid: false`.
  - Other re-uploads (buildborderless, onnx-community, ethix) have unclear provenance.
- **Training data (contamination ledger).** The model card does not name the training split. The
  repo's training recipe uses `Systematic+Manual`, and the paper's 2.7M fakes match that.
  - Systematic subset: 1,919,493 images from 4,763 Hugging Face diffusers models. These include
    SD 1.1/1.4/1.5, SD 2/2.1, SDXL base, SDXL-Turbo, SD-Turbo, SSD-1B, Playground v2,
    PixArt-alpha 512, OpenDalle, DreamShaper and thousands of fine-tunes.
  - Manual subset: 774,023 images from 19 models: BigGAN, CIPS, DeepFloyd IF, DiT, GANsformer,
    GigaGAN, GLIDE, ADM, Latent Flow Matching, ProGAN, ProjectedGAN, StyleGAN2, StyleGAN2-ADA,
    StyleGAN3, StyleGAN-XL, StyleSAN, StyleSwin, Taming Transformers and VQ-Diffusion.
  - Reals, 1:1 with fakes: LAION 40.3%, ImageNet 40.3%, CelebA 7.15%, COCO 4.39%, LandscapesHQ
    3.34%, FFHQ 2.34%, IMD2020 1.17%, AFHQv2 0.59%, VISION 0.25%, Forchheim 0.13%, MetFaces
    0.05%.
  - Not seen in training: SD3, FLUX, PixArt 1024, Playground v2.5, Kandinsky and all commercial
    models.
  - Initialization: timm `vit_small_patch16_384.augreg_in21k_ft_in1k`. The paper's wording about
    its pretraining is ambiguous (unverified). This does not matter for inference, because the
    fully fine-tuned weights are released.
- **Preprocessing.**
  - Test transform (`dataloader.get_transform`, val/test mode): resize the shorter side to 440
    with bilinear interpolation (256 for the 224 model), then center crop 384 (224).
  - `ToTensor` to [0, 1], then ImageNet mean/std normalization.
  - The output is one logit; its sigmoid is P(fake).
  - Training applied 0-2 random augmentations from: JPEG, resize, crops, flips, rotation,
    translation, shear, padding and cutout.
- **License.**
  - Code: MIT ("Copyright (c) 2025 Jeongsoo Park"). No flags.
  - Weights: MIT (both Hugging Face cards; not gated). No flags.
  - Full dataset: "cc-by-4.0 license for research purposes only" (self-contradictory), and each
    image also falls under its generator's license, mostly OpenRAIL-M.
  - Community Forensics-Small and -Eval: CC BY-NC-SA 4.0. Flag them if used for MPAID evaluation.
- **Compute.**
  - ViT-S/16 at 384 px (577 tokens), about 22M parameters (about 44 MB in bf16), one forward per
    image. CPU-friendly: fast profile. No custom CUDA.
  - The constructor calls `timm.create_model(..., pretrained=True)`, which downloads ImageNet
    weights. Build it with `pretrained=False`, then load the safetensors.
  - `config.json` sets `"device": "cuda"`; override it with `mpaid.device.get_device()`.
- **Verdict.** try. G/D/E = 3/3/1. Training on about 4,800 generators is the best reason in this
  family to expect generalization, and its licenses, safetensors and size make it the cheapest pass
  to try; but its independent evidence is one third-party model card. Calibrate it on `calib` and
  expect weak recall on heavily recompressed images. The 224 model and the Thermostatic fine-tune
  are alternative weight sets for the same pass. They are highly correlated with it, so they never
  count as a second quorum vote.
- **Registry.** papers `community-forensics-2025`; repos `gh-jeongsoop-community-forensics`.

### AIDE (ICLR 2025)

- **Idea.** A hybrid detector with three parts:
  - A DCT scorer picks the two lowest- and two highest-frequency 32x32 patches. After 30 SRM
    high-pass filters, two ResNet-50s encode them.
  - A frozen OpenCLIP ConvNeXt-XXL embeds the whole image for semantics.
  - An MLP fuses both.

  The paper also releases Chameleon, a hard in-the-wild test set: about 26k images above 720p,
  14,863 real (Unsplash) and 11,170 AI (ArtStation, Civitai, Liblib).
- **Reported results.** Self-reported:
  - AIGCDetectBenchmark (16 test sets, trained on ProGAN): mean accuracy 92.77 and AP 98.18, vs
    89.31 / 95.84 for PatchCraft.
  - GenImage (trained on SD v1.4): mean accuracy 86.88, vs 82.30 for PatchCraft.
  - Chameleon, overall accuracy (fake / real):

    | Training set | Overall | Fake / real |
    |---|---|---|
    | ProGAN | 58.37 | 5.04 / 98.46 |
    | SD v1.4 | 62.60 | 20.33 / 94.38 |
    | All of GenImage | 65.77 | 26.80 / 95.06 |

  - Robustness on AIGCDetectBenchmark: JPEG q95/90/75/50 gives 75.54/74.21/70.64/69.60; Gaussian
    blur sigma 1-4 gives 81.88/80.35/80.05/79.86.
- **Unseen generators and degradations.**
  - Independent, official checkpoints:
    - AIGI-26 (26 generators from 2025-2026): the official checkpoints of all 15 baselines it
      tested, AIDE included, are near chance (accuracy about 50%, AP <= 59.2%).
    - arXiv 2602.07814 (unreliable): AIDE is mid-table. Per-dataset numbers were not
      extracted.
  - Independent, retrained by the benchmark authors. This is evidence about the method only, since
    MPAID cannot retrain:
    - AIGIBench: mean accuracy 74.9 (Setting-I) and 77.6 (Setting-II), and the highest mean AP in
      Setting-II (82.7). But fake accuracy drops to 29.6 under JPEG q50, noise and down-up
      sampling.
    - RRDataset (ICCV 2025): the most stable detector. Fake accuracy is 78.95 on originals, 74.72
      after internet transmission and 76.04 after re-digitization.
    - AIGI-26: 87.1 accuracy, 94.5 AP.
  - Competitor-run (DDA README; it does not say which checkpoints were used): average accuracy 54.1
    over 11 benchmarks; Chameleon 63.1, Synthbuster 53.9, WildRF 58.4, EvalGEN 19.1.
  - Third-party, not peer reviewed (SynthScope `docs/WILD_BENCHMARKS.md`, published weights,
    checkpoint not named). Mean balanced accuracy at 0.5 is 58.4 over six recent and in-the-wild
    sets.
    - RealChain (7 recent generators, JPEG q60): 55.5, AUROC 72.4.
    - EvalGEN: 59.7, AUROC 92.7. A threshold this far off is what calibration fixes.
    - RRDataset: 61.1, AUROC 65.2.
- **Code and weights.**
  - Code: [repo](https://github.com/shilinyan99/AIDE) at `6725b71` (last commit 2025-06-04).
    Inference runs through `scripts/eval.sh --eval True --resume <checkpoint>`, the training
    script's evaluation mode.
  - Weights: a [Google Drive
    folder](https://drive.google.com/drive/folders/1qx76UFvDpgCxaPLBCmsA2WY-SSzeJrd4) with
    `progan_train.pth`, `sd14_train.pth` and `GenImage_train.pth`, 3.35 GB each, pickle. The size
    suggests the frozen ConvNeXt-XXL is included (unverified).
- **Training data (contamination ledger).**
  - `progan_train`: ForenSynths ProGAN, with LSUN reals (20 classes).
  - `sd14_train`: the GenImage SD v1.4 subset, with ImageNet reals.
  - `GenImage_train`: all eight GenImage generators (BigGAN, Midjourney v5, Wukong, SD v1.4,
    SD v1.5, ADM, GLIDE, VQDM), with ImageNet reals.
  - Semantic branch: OpenCLIP `convnext_xxlarge`, `laion2b_s34b_b82k_augreg_soup` (LAION-2B),
    frozen.
  - Training augmentation: JPEG q30-100 and Gaussian blur, each with p = 0.1.
- **Preprocessing.**
  - The full-resolution image goes through `ToTensor`.
  - DCT scoring over 32x32 windows with stride 16 and 6 band filters picks 4 patches. Each patch
    is resized to 256x256 and ImageNet-normalized.
  - For the ConvNeXt branch, the whole image is resized to 256x256 without keeping the aspect
    ratio. CLIP normalization is applied inside the model. The code asserts a 3072x8x8 feature
    map, so the 256 input size is fixed.
  - The output is a two-class softmax.
- **License.**
  - Code: MIT.
  - Weights: no license stated (Google Drive), so all rights reserved by default. Flag it, and ask
    the authors before shipping it as a default.
  - Backbone `laion/CLIP-convnext_xxlarge-laion2B-s34B-b82K-augreg-soup`: MIT.
  - Chameleon dataset: "only used for academic research. Commercial use in any form is
    prohibited"; access by email request to the authors. Flags: non-commercial,
    no-redistribution.
- **Compute.**
  - About 0.84B parameters (from the 3.35 GB fp32 checkpoint), dominated by ConvNeXt-XXL: about
    1.7 GB in bf16. Standard profile; time per image unmeasured.
  - Per image: one ConvNeXt-XXL forward at 256, four ResNet-50 forwards at 256, and the DCT scan.
  - Stack: pins for PyTorch 2.0.1 and CUDA 11.8, plus `open_clip` and `kornia`. No custom CUDA
    kernels found.
  - The checkpoints are pickles and need the audited `weights_only=True` loader. Whether they load
    that way is unverified.
  - The constructor accepts `convnext_path=None`, which avoids an open_clip download.
- **Verdict.** try (planned baseline). G/D/E = 2/4/2. Its architecture and preprocessing differ
  most from Community Forensics, so it is a valid second quorum vote. But the released checkpoints
  generalize poorly to current generators, and the weights are unlicensed.
- **Registry.** papers `aide-2025`; repos `gh-shilinyan99-aide`.

### Aligned Datasets (ICLR 2025) and Stay-Positive (ICML 2025)

- **Idea.**
  - Aligned Datasets trains a Corvi-style ResNet-50 (no first-layer downsampling) on real images
    vs the same images passed through the Stable Diffusion (LDM) autoencoder. Real and fake then
    differ only by the decoder's traces, which removes content and resolution shortcuts and makes
    training cheap.
  - Stay-Positive (same authors, same code) argues that the detector should rely only on features
    that indicate fakes and ignore real-image features. It releases retrained "+" variants.
- **Reported results.** Self-reported numbers were not re-extracted here; see the papers.
- **Unseen generators and degradations.** Competitor-run, so not fully independent (DDA README, 11
  benchmarks):
  - Average accuracy 75.0, the best after DDA's own 90.7.
  - Chameleon 71.0, WildRF 80.1, Synthwildx 78.8, DRCT-2M 95.5, EvalGEN 68.0.
  - Minimum 53.9, on the ForenSynths GANs. That is expected, since training uses only LDM
    reconstructions.
  - No other independent evaluation found.
- **Code and weights.**
  - Code: [repo](https://github.com/AniSundar18/AlignedForensics) at `e4cc011` (last commit
    2025-08-15), with test code.
  - Weights on Google Drive, linked from the README: Ours, Ours-Sync, Ours (shaders), Ours-Sync
    (shaders), "Corvi +" and "Rajan/Ours +". All are ResNet-50 pickles; sizes unverified.
  - The [Stay-Positive repo](https://github.com/AniSundar18/Stay-Positive) at `e52a579` is only a
    project-page template.
- **License.**
  - Code: Apache-2.0, from the `LICENSE.md` files in `test_code/` and `training_code/`. There is
    none at the root.
  - Weights: no license stated. Flag.
- **Compute.**
  - ResNet-50 (about 24M parameters) run at native resolution with no resizing.
  - The stride-1 stem makes activations about 4x larger than a standard ResNet-50, so memory and
    time grow with image size. Bound large images with crops or TextureCrop.
  - Fast to standard profile. CUDA-only parts not checked.
- **Verdict.** try. G/D/E = 3/3/2. It has the best third-party numbers among the CNN artifact
  detectors in the DDA comparison, and its full-resolution CNN preprocessing differs from both
  baselines. The license of its weights needs to be confirmed with the authors.
- **Registry.** papers `aligned-datasets-2025`, `stay-positive-2025`; repos
  `gh-anisundar18-alignedforensics`.

### PatchCraft (arXiv 2023)

- **Idea.** The paper was first titled "Rich and Poor Texture Contrast".
  - Cut the image into small patches, rank them by texture richness, and rebuild one image from
    rich-texture patches and one from poor-texture patches. This removes global semantics.
  - After 30 SRM high-pass filters, a small CNN learns the contrast in inter-pixel correlation
    between the two images.
- **Reported results.** As reported in the AIDE paper: on AIGCDetectBenchmark (ProGAN training),
  mean accuracy 89.31 and AP 95.84; on GenImage (SD v1.4 training), 82.30.
- **Unseen generators and degradations.**
  - arXiv 2602.07814 (unreliable, see the bottom line) ranks the official ProGAN-trained weights
    third by median accuracy (median 0.742, mean 0.675). No reliable independent test found.
  - Competitor-run (AIDE paper, AIGCDetectBenchmark): JPEG q95/90/75/50 gives
    72.48/71.41/69.43/67.78; blur sigma 1-4 gives 75.99/74.90/73.53/72.28.
- **Code and weights.**
  - The official code and weights are in the ModelScope dataset
    [aemilia/AIGCDetectionBenchmark](https://modelscope.cn/datasets/aemilia/AIGCDetectionBenchmark/files),
    under `PatchCraft/`. `weights/RPTC.pth` is 512,674 B, a pickle, trained on ProGAN according to
    the SIDBench table.
  - GitHub companion: [Ekko-zn/AIGCDetectBenchmark](https://github.com/Ekko-zn/AIGCDetectBenchmark)
    at `795ba62` (last commit 2026-03-09).
  - Inference: `eval_all.py`, which calls `model.cuda()` and loads `state_dict['netC']`.
- **License.**
  - GitHub repo: no license file, so all rights reserved.
  - The ModelScope dataset metadata says "Apache License 2.0". Whether that is the authors' grant
    for the PatchCraft code and weights is unverified.
  - Flag: unclear.
- **Compute.**
  - About 0.1M parameters. CPU-friendly (fast).
  - At loadSize 256, it ranks 192 random 32x32 patches by neighbour differences into rich and poor
    mosaics, with no normalization.
  - Random patch sampling makes scores non-deterministic, so seed it or average several draws.
  - `.cuda()` is hard-coded.
- **Verdict.** maybe. G/D/E = 2/4/2. Its preprocessing is very different, which would make it a
  good quorum partner, but it is a tiny ProGAN-trained model with no reliable independent test,
  and the license needs clarification.
- **Registry.** papers `patchcraft-2023`; repos `gh-ekko-zn-aigcdetectbenchmark`.

### SAFE (KDD 2025)

- **Idea.** A training recipe that preserves artifacts: crop instead of resize, invariant
  augmentations, and patch-wise random masking. The classifier is a truncated ResNet-50 (stem and
  layers 1-2) applied to the diagonal high-frequency DWT sub-band (bior1.3, HH).
- **Reported results.** Self-reported: the README gives 98.92% accuracy on GPT-ImgEval (GPT-4o
  images). Paper tables were not re-extracted.
- **Unseen generators and degradations.**
  - Independent, official weights:
    - arXiv 2602.07814 (unreliable): second-best median accuracy (0.812), but mean 0.688 and
      range 0.03-1.00.
    - AIGI-26: near chance.
  - Independent, retrained:
    - RRDataset: fake accuracy 98.29 on originals, 0.88 after internet transmission, 2.29 after
      re-digitization.
    - AIGIBench: the highest mean accuracy (79.2 / 79.9), but fake accuracy 20.1 under
      perturbations.
  - Competitor-run (DDA README): average 47.6, EvalGEN 1.1.
  - Third-party (SynthScope wild table, published weights): mean balanced accuracy 53.7; RealChain
    49.8, AUROC 53.7.
- **Code and weights.**
  - Code: [repo](https://github.com/Ouxiang-Li/SAFE) at `4e99872` (last commit 2026-06-30).
    Inference: `scripts/eval.sh` with `--input_size 256 --transform_mode crop`.
  - Weights in the repo: `checkpoint/checkpoint-best.pth`, 5,840,638 B, pickle, trained on 4-class
    ProGAN (ForenSynths).
- **License.** Code and weights: Apache-2.0 (repo license). The license of the `pytorch_wavelets`
  dependency was not checked.
- **Compute.** About 1.4M parameters (estimated from the layers used). Center crop 256, no resize.
  CPU-friendly (fast).
- **Verdict.** maybe. G/D/E = 2/3/1. It is license-clean, tiny and excellent on pristine images,
  but it collapses after JPEG or social-media processing, so it is only useful with a JPEG-aware
  abstain rule. It may also appear in the frequency survey, because its input is a DWT band.
- **Registry.** papers `safe-2025`; repos `gh-ouxiang-li-safe`.

### DDA (NeurIPS 2025) and B-Free (CVPR 2025): see `vfm.md`

- Both fine-tune a DINOv2 backbone on fakes derived from real COCO images (VAE reconstructions
  for DDA, SD 2.1 inpainting for B-Free), so for the quorum they count as `vfm` votes. Their full
  entries, with SynthScope's third-party numbers and the verdicts, are in [`vfm.md`](vfm.md): DDA
  try (4/3/2); B-Free try, local evaluation only (4/3/2), because of its non-commercial GRIP-UNINA
  license.
- What matters for this family: in SynthScope's wild table they lead every non-VFM detector here
  (DDA 86.2, B-Free 85.9 mean balanced accuracy, against CO-SPY 69.4, AIDE 58.4, SAFE 53.7). On
  JPEG-q60 RealChain they fall to 67.2 and 67.6, below CO-SPY (71.0).
- **Registry.** papers `dda-2025`, `b-free-2025`; repos `gh-roy-ch-dual-data-alignment`,
  `gh-grip-unina-b-free` (entries in the `vfm` section of the registry).

### nonescape (Aedilic, no paper)

- **Idea.** An open-weight detector from industry.
  - The full model combines frozen DINOv2-L features with an EfficientNetV2-L query network and
    attention, ending in a 2-class softmax.
  - "mini" is a distilled EfficientNetV2-S.
- **Reported results.** There is no paper. A third-party Hugging Face mirror card claims the best
  overall result on the Adversarial AI-Art dataset (arXiv 2404.14581). The numbers were not
  verified.
- **Unseen generators and degradations.** No independent evaluation found. The mirror card says
  the training data was "1M+ images scraped from across the internet". With an unknown
  composition, no contamination ledger is possible.
- **Code and weights.**
  - Code: [repo](https://github.com/e3ntity/nonescape), renamed from aediliclabs/nonescape, at
    `52619d5` (last commit 2025-08-20). Python and JavaScript inference.
  - Weights are on a DigitalOcean CDN with unversioned URLs:
    - `nonescape-v0.safetensors`: 2,385,505,448 B.
    - `nonescape-mini-v0.safetensors`: 86,666,672 B.
    - The ONNX link returns 403.
  - The third-party mirror
    [alderstonelabs/nonescape-v0](https://huggingface.co/alderstonelabs/nonescape-v0) lists SHA-256
    values: v0 `4e40808d...`, mini `7a0d0740...`. Check them against the CDN files.
- **License.** Code: Apache-2.0. The README lists the weights and states "Apache 2.0" for the
  project. There is no separate license for the weights.
- **Compute.**
  - Preprocessing: resize 256, center crop 224, JPEG re-encode at quality 100, ImageNet
    normalization.
  - Mini: about 22M parameters (from the file size); fast.
  - Full: about 0.6B parameters; standard. It fetches the DINOv2-L config from Hugging Face at load
    time.
- **Verdict.** maybe. G/D/E = 2/3/1, for mini. It has a clean license and safetensors, but unknown
  training data, no independent results, and unversioned URLs that must be pinned by SHA-256. The
  full model overlaps with vfm.
- **Registry.** repos `gh-e3ntity-nonescape` (no paper).

### Corvi et al., DMID (ICASSP 2023)

- **Idea.** Gragnaniello's ResNet-50 without first-layer downsampling, trained on latent-diffusion
  images and run at full resolution. Training uses 200K LDM fakes vs 200K COCO/LSUN reals, with
  blur, JPEG and resize augmentation. A ProGAN-trained variant also exists.
- **Reported results.**
  - Self-reported in the paper; not re-extracted.
  - Competitor-run: the B-Free paper reports 75.6 balanced accuracy for DMID on its benchmark.
- **Unseen generators and degradations.** SIDBench includes it (numbers not extracted). No large
  independent out-of-the-box result found.
- **Code and weights.**
  - Code: [repo](https://github.com/grip-unina/DMimageDetection) at `745ad9e` (last commit
    2024-05-30). `test_code` has the models `Grag2021_progan` and `Grag2021_latent`; a logit above
    0 means fake.
  - Weights: a Google Drive zip linked in `test_code/README.md`. SIDBench's mirror lists them as
    `corvi22_latent_model.pth` and `corvi22_progan_model.pth`, 282.5 MB each, pickle.
- **License.**
  - Code: Apache-2.0 ("Copyright 2024 GRIP-UNINA"), at the root and in `test_code/LICENSE.md`.
  - Weights: no separate license stated.
- **Compute.** ResNet-50 at full resolution with a stride-1 stem, so activations are about 4x those
  of a standard ResNet-50. Standard profile for large images.
- **Verdict.** maybe. G/D/E = 2/2/1. Aligned Datasets supersedes it (same architecture, better
  data); keep it as a reference baseline. The forensic survey may also cover it.
- **Registry.** papers `corvi-2023`; repos `gh-grip-unina-dmimagedetection`.

### CO-SPY (CVPR 2025)

- **Idea.** Combine two branches and fuse them adaptively:
  - A semantic branch: a frozen CLIP or SigLIP embedding.
  - An artifact branch: a ResNet on the residual `x - VAE(x)`, the image minus its Stable
    Diffusion v1.4 VAE reconstruction.

  The paper also releases Co-Spy-Bench: 22 generators and five real sources.
- **Reported results.** Self-reported:
  - Co-Spy-Bench, average AP by real source: CC3M 89.39, TextCaps 96.52, SBU 98.50, MSCOCO 99.40,
    Flickr 99.46.
  - The ProGAN-trained model on AIGCDetectBenchmark: AP 95.21, accuracy 90.58.
- **Unseen generators and degradations.** Third-party, not peer reviewed:
  - SynthScope re-implemented the model and reproduced 96.6 mAP on Co-Spy-Bench (paper: 96.0), per
    the CO-SPY README.
  - SynthScope's wild table (published weights, balanced accuracy at 0.5): RealChain 71.0 (AUROC
    76.5; second only to CuRe in balanced accuracy on that set), EvalGEN 96.7, SynthWildX 64.3,
    WildRF 61.6, BFree-Online 56.3, RRDataset 66.8. Mean 69.4.
  - No peer-reviewed independent evaluation found.
- **Code and weights.**
  - Code: [repo](https://github.com/Megum1/CO-SPY) at `4be0ba5` (last commit 2026-10-25), with
    `evaluate.py`.
  - Weights:
    [ruojiruoli/Co-Spy-Pretrained-Weights](https://huggingface.co/ruojiruoli/Co-Spy-Pretrained-Weights),
    revision `890ab2e`. `sd-v1_4.zip` (316,332,881 B) and `progan.zip` (5,397,681 B), zips of
    `torch.save` pickles.
  - Training data: DRCT-2M SD v1.4 fakes with MSCOCO reals (sd-v1_4), or CNNDetection ProGAN
    (progan).
- **License.**
  - Code: MIT.
  - Weights: MIT (Hugging Face card).
  - Runtime dependencies: the SD v1.4 VAE is under CreativeML OpenRAIL-M, which has use-based
    restrictions (flag custom). SigLIP SO400M is Apache-2.0 and CLIP ViT-L/14 is MIT.
- **Compute.**
  - The sd-v1_4 detector combines SigLIP SO400M at 384 (about 0.4B parameters), the SD VAE (about
    84M) and a ResNet-50. That is roughly 1 GB in bf16. Standard profile; the VAE dominates the
    cost.
  - The code builds the whole `StableDiffusionPipeline` just to get the VAE, which downloads the
    UNet and text encoder too. Re-wire it to `AutoencoderKL`.
- **Verdict.** maybe. G/D/E = 3/3/3. It came second to CuRe on JPEG-q60 RealChain in SynthScope's
  table, and the licenses are permissive. But it is weaker on
  social-media sets, and the dependencies are heavy. It overlaps with vfm (semantic branch) and
  reconstruction (VAE residual).
- **Registry.** papers `co-spy-2025`; repos `gh-megum1-co-spy`.

### LaDeDa and Tiny-LaDeDa, with WildRF (arXiv 2024)

- **Idea.** A patch-level detector. A network with a small receptive field scores each 9x9 patch,
  and the image score pools those scores. Tiny-LaDeDa is a 4-conv-layer distilled version meant
  for real-time use. The paper also releases WildRF, real and fake images collected from Reddit,
  Facebook and Twitter.
- **Reported results.** Self-reported: 93.7% mAP on WildRF, trained on WildRF.
- **Unseen generators and degradations.**
  - Independent, retrained: AIGIBench mean accuracy 68.8 / 73.4, with fake accuracy 26.0 under
    perturbations; AIGI-26, 83.1 accuracy and 90.1 AP.
  - Independent, official checkpoint: AIGI-26, near chance.
- **Code and weights.**
  - Code: [repo](https://github.com/barcavia/RealTime-DeepfakeDetection-in-the-RealWorld) at
    `e734562` (last commit 2024-11-30). Inference: `test.py`.
  - LaDeDa weights: a Google Drive folder.
  - Tiny-LaDeDa weights are in the repo: `weights/Tiny_LaDeDa/ForenSynth_Tiny_LaDeDa.pth` (12,405
    B) and `WildRF_Tiny_LaDeDa.pth` (11,654 B), pickle.
  - Each model has a WildRF-trained and a ForenSynths-trained checkpoint.
- **License.** Code: the Yissum "SOFTWARE RESEARCH LICENSE". Research use only; it "expressly
  excludes use or distribution for direct or indirect commercial (including strategic) gain". The
  weights are presumably under the same terms; it is not stated separately. Flags: custom,
  research-only, non-commercial.
- **Compute.** Tiny-LaDeDa has a few thousand parameters. LaDeDa's size is unverified. Fast.
- **Verdict.** maybe, for local evaluation only. G/D/E = 2/3/2. Training on real social-media data
  is rare, but the license is research-only and the released weights do poorly in independent
  tests.
- **Registry.** papers `ladeda-2024`; repos
  `gh-barcavia-realtime-deepfakedetection-in-the-realworld`.

### LOTA (ICCV 2025)

- **Idea.** Bit-plane guided detection: isolate the noise in the low-order bit planes, pick the
  32x32 patches with the largest gradients, and classify them with a small CNN.
- **Reported results.** Self-reported: 98.9% average accuracy on GenImage, trained on SD v1.4.
- **Unseen generators and degradations.** No reliable independent result found. arXiv 2602.07814
  (unreliable) lists it, with a DenseNet-121 backbone, while the code uses a ResNet.
- **Code and weights.**
  - Code: [repo](https://github.com/hongsong-wang/LOTA) at `7e2a508` (last commit 2026-08-28),
    with test code. `.cuda()` is hard-coded.
  - Weights: Baidu and Google Drive, GenImage SD v1.4- and SD v1.5-trained, pickle; sizes
    unverified.
- **License.** Code: MIT. Weights: no license stated.
- **Compute.** A small CNN on patches; fast.
- **Verdict.** maybe. G/D/E = 2/4/2. The bit-plane signal is distinct, but training is GenImage
  only and there is no clear independent number.
- **Registry.** papers `lota-2025`; repos `gh-hongsong-wang-lota`.

### TextureCrop (WACV 2025 Workshops)

- **Idea.** Training-free, test-time preprocessing for high-resolution images. Instead of
  center-cropping or resizing, score crops by texture (edge and high-frequency content), keep the
  most textured ones, and average a detector's scores over them.
- **Reported results.** Self-reported, averaged over several detectors on ForenSynths, Synthbuster
  and TWIGMA: +6.1% AUC over center crop and +15% over resize.
- **Unseen generators and degradations.** No independent evaluation. AIGIBench independently finds
  that test-time cropping beats resizing, mostly through real-image accuracy.
- **Code and weights.** [repo](https://github.com/mever-team/texture-crop) at `9c6bc67` (last
  commit 2025-09-23). No weights needed.
- **License.** Code: no license file, so all rights reserved. Re-implement it from the paper rather
  than copy it.
- **Compute.** Negligible by itself; it multiplies the wrapped detector's cost by the number of
  crops.
- **Verdict.** maybe, as a preprocessing option for full-resolution CNN passes (Aligned Datasets,
  SAFE). G/D/E = 2/2/2.
- **Registry.** papers `texturecrop-2025`; repos `gh-mever-team-texture-crop`.

### MAFDNet and the AIGI-26 benchmark (arXiv 2026)

- **Idea.**
  - AIGI-26 is a benchmark of 26 recent generators: 16 open and 10 closed, for example
    GPT-Image-1.5, GLM-Image, ERNIE-Image, SANA-1.5, OmniGen2 and HunyuanImage-3.0.
  - MAFDNet is the authors' 1.04M-parameter detector, trained on it.
- **Reported results.** Self-reported: MAFDNet gets 88.5 accuracy and 94.9 AP on AIGI-26, whose
  generators it was trained on. The paper reports that it is fragile to blur.
- **Unseen generators and degradations.**
  - Key benchmark finding: the official checkpoints of 15 baselines are near chance on AIGI-26,
    with accuracy about 50% and AP <= 59.2%.
  - The 15 are ResNet-50, CNNDetection, GramNet, LGrad, UnivFD, NPR, LaDeDa, FreqNet, AIDE, SAFE,
    Effort, BSF, DFFreq, LTD and IAPL.
  - Community Forensics was not tested.
- **Code and weights.**
  - Code: [repo](https://github.com/Dingding250/AIGI-26) at `b89af7c` (last commit 2026-12-02).
  - Weights: only through a Quark netdisk link; format and license unverified.
  - Dataset: Kingsun250/AIGI-26 on Hugging Face. Gated, research only, with files announced for
    after 2026-12-10.
- **License.**
  - Code: Apache-2.0.
  - Weights: unverified.
  - Dataset: research only (flag).
- **Compute.** About 1M parameters; fast.
- **Verdict.** maybe, but blocked until the weights are on a stable host with a license. G/D/E =
  2/4/3. The benchmark is more useful to MPAID than the model, as a val source if its terms allow.
- **Registry.** papers `aigi-26-2026`; repos `gh-dingding250-aigi-26`.

### PROBE (ICML 2026)

- **Idea.** The paper probes the generative space for regions where detectors fail and trains
  detectors on those samples; method details not verified. It releases a ResNet-50 and a DINOv2
  detector.
- **Reported results.** Self-reported: average balanced accuracy 78.1 for the ResNet-50
  checkpoint. The test sets were not re-checked.
- **Unseen generators and degradations.** No independent evaluation found.
- **Code and weights.**
  - Code: [repo](https://github.com/Amamiya-C/PROBE-AIGI-Detection) at `b145f71` (last commit
    2026-06-15).
  - Weights on ModelScope (`shuinishaojiu/PROBE-AIGI-Detection`):
    - `ResNet50_best_model_step_19343.pth`: 94,362,899 B, pickle, SHA-256 `71ef257e...`.
    - A 1.22 GB DINOv2 checkpoint (vfm).
- **License.**
  - Code: no license file, so all rights reserved.
  - Weights: no license stated.
  - Flag: blocked for shipping.
- **Compute.** ResNet-50; fast.
- **Verdict.** maybe, but blocked by the missing license. G/D/E = 2/3/1.
- **Registry.** papers `probe-2026`; repos `gh-amamiya-c-probe-aigi-detection`.

### CNNDetection (CVPR 2020)

- **Idea.** A ResNet-50 trained on ProGAN images (20 LSUN classes) with blur and JPEG augmentation.
- **Reported results.** Self-reported: high AP across 11 CNN generators (ForenSynths).
- **Unseen generators and degradations.** Independent:
  - arXiv 2602.07814 (unreliable): the worst of 16 detectors (mean 0.375).
  - AIGIBench, retrained: 53.6 / 54.9.
  - AIGI-26, official weights: near chance.
  - SynthScope wild table (third-party, published weights): mean balanced accuracy 50.2, last of 20.
- **Code and weights.**
  - Code: [repo](https://github.com/PeterWang512/CNNDetection) at `ea0b562` (last commit
    2024-07-26).
  - Weights on Dropbox: `blur_jpg_prob0.5.pth` (282,442,597 B) and `blur_jpg_prob0.1.pth`,
    pickle.
- **License.** Code: CC BY-NC-SA 4.0 (`LICENSE.txt`). Weights are presumably the same. Flags:
  non-commercial, copyleft (share-alike).
- **Compute.** ResNet-50 at 224; fast.
- **Verdict.** skip. G/D/E = 1/2/1. Historical baseline only.
- **Registry.** papers `cnndetection-2020`; repos `gh-peterwang512-cnndetection`.

### Gragnaniello et al. 2021 (ICME 2021)

- **Idea.** A ResNet-50 without first-layer downsampling, trained on ProGAN or StyleGAN2 images.
  Corvi 2023 and Aligned Datasets build on it.
- **Reported results.** GAN-focused; not re-extracted.
- **Unseen generators and degradations.** DeepFake-o-meter v2 hosts it as "Nodown". No recent
  independent numbers extracted.
- **Code and weights.**
  - Code: [repo](https://github.com/grip-unina/GANimageDetection) at `543943c` (last commit
    2023-08-02).
  - Weights on grip.unina.it: `gandetection_resnet50nodown_progan.pth` and
    `gandetection_resnet50nodown_stylegan2.pth`, about 282 MB each, pickle.
- **License.** Custom GRIP-UNINA license, "only for informational and nonprofit purposes". Flags:
  custom, non-commercial.
- **Compute.** Full-resolution ResNet-50; standard profile for large images.
- **Verdict.** skip. G/D/E = 1/2/1. Trained on GANs only, non-commercial, and superseded by Corvi
  and Aligned Datasets.
- **Registry.** papers `gragnaniello-2021`; repos `gh-grip-unina-ganimagedetection`.

### LGrad (CVPR 2023)

- **Idea.** Turn the image into gradient maps from a pretrained StyleGAN discriminator (LSUN
  bedroom), then classify the gradients with a ResNet-50.
- **Reported results.** Self-reported GAN-generalization gains; not re-extracted.
- **Unseen generators and degradations.** Independent:
  - RRDataset, retrained: the lowest overall score (57.78). Fake accuracy is 51.0 on originals,
    18.86 after transmission and 14.71 after re-digitization.
  - AIGIBench, retrained: 53.4 / 62.9.
  - AIGI-26: 55.0 / 56.1 retrained; near chance with official weights.
- **Code and weights.**
  - Code: [repo](https://github.com/chuangchuangtan/LGrad) at `7cb5973` (last commit 2023-08-17).
    The gradient step uses a TF1 docker image; a PyTorch version also exists.
  - Weights: Google Drive.
- **License.**
  - Code: no license file, so all rights reserved.
  - It also needs NVIDIA's StyleGAN discriminator `.pkl`. That file is under a non-commercial
    NVIDIA license (exact text unverified), and it is a pickle that carries code.
- **Compute.** Two networks plus a TF1 or gradient step; slow to set up.
- **Verdict.** skip. G/D/E = 1/3/4.
- **Registry.** papers `lgrad-2023`; repos `gh-chuangchuangtan-lgrad`.

### NPR (CVPR 2024)

- **Idea.** Neighbouring Pixel Relationships. The residual between an image and a nearest-neighbour
  down- and up-sampled copy exposes up-sampling traces; a truncated ResNet classifies it.
- **Reported results.** Self-reported gains on ForenSynths and diffusion sets; not re-extracted.
- **Unseen generators and degradations.**
  - Independent, official weights:
    - Deepfake-Eval-2024: AUC 0.53, accuracy 0.47, F1 0.41.
    - AIGI-26: near chance.
  - Independent, retrained:
    - AIGIBench: 68.2 / 67.9, with fake accuracy 20.7 under perturbations.
    - RRDataset: fake accuracy 49.21 / 28.08 / 38.65 (original / transmission /
      re-digitization).
  - Competitor-run (DDA table): average 46.1, EvalGEN 2.9.
  - Third-party (SynthScope wild table, published weights): mean balanced accuracy 53.4.
- **Code and weights.**
  - Code: [repo](https://github.com/chuangchuangtan/NPR-DeepfakeDetection) at `781ced3` (last
    commit 2025-05-01).
  - Weights in the repo: `NPR.pth` (17,393,733 B) and `model_epoch_last_3090.pth` (5,842,385 B),
    pickle, trained on 4-class ProGAN.
  - `.cuda()` is hard-coded.
- **License.** No license file, so all rights reserved.
- **Compute.** Small ResNet; fast.
- **Verdict.** skip. G/D/E = 1/3/1. Weak on in-the-wild data and has no license.
- **Registry.** papers `npr-2024`; repos `gh-chuangchuangtan-npr-deepfakedetection`.

### D3 (CVPR 2025)

- **Idea.** Learn from the discrepancy between an image and a distorted copy of it, using frozen
  CLIP ViT-L/14 features and an attention head. Trained on several generators.
- **Reported results.** Self-reported: 86.7% out-of-distribution accuracy.
- **Unseen generators and degradations.** No independent evaluation found.
- **Code and weights.**
  - Code: [repo](https://github.com/BigAandSmallq/D3) at `14f21ad` (last commit 2025-06-04).
  - Weights: `ckpt/classifier.pth` in the repo, 12,606,728 B, pickle. Trained on UFD ProGAN and
    GenImage.
- **License.** No license file, so all rights reserved. No license stated for the weights.
- **Compute.** CLIP ViT-L/14 plus a small head; standard profile.
- **Verdict.** skip here. G/D/E = 2/1/2. It belongs to the vfm family, and it has no license.
- **Registry.** papers `d3-2025`; repos `gh-bigaandsmallq-d3`. Overlap: vfm.

### SIDBench (MAD '24, ACM ICMR 2024 workshop)

- **Idea.** A Python framework that puts about 12 synthetic-image detectors behind one loader, with
  evaluation scripts, JPEG and blur sweeps, and a CPU mode.
- **Reported results.** None of its own (a framework).
- **Unseen generators and degradations.** Not applicable.
- **Code and weights.**
  - Code: [repo](https://github.com/mever-team/sidbench) at `30a6c2b` (last commit 2026-12-03;
    active).
  - Models: CNNDetect, DIMD (Corvi), FreqDetect, Fusing, GramNet, LGrad, DIRE, UnivFD, NPR,
    PatchCraft, DeFake and RINE.
  - Weight mirror: [dkarageo/sidbench](https://huggingface.co/dkarageo/sidbench), revision
    `11e0612`, license "other" (mixed upstream licenses): 31 pickles, 8.74 GB.
- **License.**
  - Code: Apache-2.0.
  - The mirror redistributes upstream weights, including non-commercial ones. Fetch weights from
    upstream instead.
- **Compute.** Not applicable.
- **Verdict.** reference. Read its loaders and its degradation protocol; do not depend on the
  mirror.
- **Registry.** papers `sidbench-2024`; repos `gh-mever-team-sidbench`.

### SynthScope (UvA VISLab, no paper)

- **Idea.** A toolkit and local web app that wraps 32 published detectors (image and video) plus
  3 DINO baselines, with a `LICENSES.md` table of their upstream licenses. Its leaderboard
  compares paper numbers, its own retrained checkpoints and the official weights.
- **Reported results.** `docs/WILD_BENCHMARKS.md` scores 20 image detectors with their published
  weights on six recent and in-the-wild sets: RealChain, EvalGEN, SynthWildX, WildRF, BFree-Online
  and RRDataset. It reports balanced accuracy at 0.5 and AUROC. This survey uses those numbers as
  third-party evidence; they are not peer reviewed. RealChain is 7 recent generators (FLUX.1,
  SD 3.5, Qwen-Image, Hunyuan 3, Nano Banana, Seedream 4, image-to-image) vs 7,000 reals, all JPEG
  q60.
- **Unseen generators and degradations.** See the table above. Community Forensics, Aligned
  Datasets, PatchCraft and LaDeDa are not in it.
- **Code and weights.** [repo](https://github.com/SMSD75/SynthScope) at `ff6747b` (last commit
  2026-11-29). No weights bundled.
- **License.** Code: Apache-2.0. Its "Test a generator" feature calls vendor image-generation
  APIs; MPAID must not use it (rule 7).
- **Compute.** Not applicable.
- **Verdict.** reference.
- **Registry.** repos `gh-smsd75-synthscope`.

### DetectZoo (arXiv 2026)

- **Idea.** A toolkit for detecting AI-generated text, audio and images. It wraps 16 image
  detectors: cnnspot, lgrad, npr, freqnet, ladeda, safe, univfd, fatformer, c2p_clip, d3, cospy,
  aide, drct, patchcraft, aeroblade and manifold_bias.
- **Reported results.** Not re-extracted.
- **Unseen generators and degradations.** Not applicable.
- **Code and weights.** [repo](https://github.com/sadjadeb/DetectZoo) at `bcc1be0` (last commit
  2026-11-26). It downloads upstream weights at run time and loads them with
  `torch.load(weights_only=False)`. That is unsafe and conflicts with MPAID rule 10.
- **License.** No LICENSE file; `pyproject.toml` declares Apache-2.0.
- **Compute.** Not applicable.
- **Verdict.** reference only.
- **Registry.** papers `detectzoo-2026`; repos `gh-sadjadeb-detectzoo`.

### AIGCDetectBenchmark (benchmark repo; paper not checked)

- **Idea.** Unified training and evaluation code for CNNSpot, FreDect, Fusing, Gram-Net, LGrad,
  LNP, DIRE, UnivFD and PatchCraft, plus the 16-set test data (`test_set.zip`, 36.4 GB on
  ModelScope).
- **Reported results.** Not re-extracted.
- **Unseen generators and degradations.** Not applicable.
- **Code and weights.** [repo](https://github.com/Ekko-zn/AIGCDetectBenchmark) at `795ba62` (last
  commit 2026-03-09). Checkpoints are on Baidu and ModelScope.
- **License.** No license file, so all rights reserved. The ModelScope metadata says Apache-2.0.
- **Compute.** Not applicable.
- **Verdict.** reference. It is a benchmark data source and the home of PatchCraft.
- **Registry.** repos `gh-ekko-zn-aigcdetectbenchmark`.

## Not pursued

- SuSy (HPAI-BSC), https://huggingface.co/HPAI-BSC/SuSy. The weights are Apache-2.0, a TorchScript
  `SuSy.pt` (50.8 MB, about 12.7M parameters). But self-reported recall on in-the-wild authentic
  images is only 33.06%, so most real photos get flagged. The GitHub code has no license.
- DeepFake-o-meter v2.0 (IEEE MIPR 2024), https://arxiv.org/abs/2404.13146. A web platform that
  needs a login; its image detectors are Nodown, GLFF, HIFI, DMImageDetection, CLIP-ViT and NPR.
  There is no public v2 code. The old v1 repo (yuezunli/deepfake-o-meter, `8498bc3`, 2020, no
  license) is a face-video toolbox. The paper is registered as `deepfake-o-meter-v2-2024`; no repo
  is registered.
- TrueMedia.org ml-models, https://github.com/truemediaorg/ml-models (MIT, `9279e9f`,
  2025-02-15).
  - Image models: DistilDIRE and UniversalFakeDetectV2, plus a reverse-search tool that calls
    Google Vision, Perplexity and GPT-4.
  - The weights were never released; they are "on request" for verified users.
  - Registered as a reference only: `gh-truemediaorg-ml-models`.
- DeepfakeBench, https://github.com/SCLBD/DeepfakeBench: faces only, CC BY-NC 4.0.
- NTIRE 2026 Robust AI-Generated Image Detection in the Wild (CVPRW 2026,
  https://arxiv.org/abs/2604.11487). The top teams use DINOv3, EVA-CLIP and SigLIP2 backbones
  (vfm). The only artifact-style entry (Reagvis, seventh place, SRM plus Bayar CNN) has no public
  weights.
- CuRe (arXiv 2609.14316, https://github.com/manic-cui/CuRe): first in SynthScope's wild table
  (mean balanced accuracy 90.0; RealChain 79.7). It is a frozen PE-Core L/14 with a LoRA adapter,
  so it belongs to the vfm survey. Not checked or registered here; the vfm survey should confirm
  it covers CuRe.
- Re-uploads of the Community Forensics weights (buildborderless, onnx-community, ethix): unclear
  provenance. Use the OwensLab originals.
- The standalone Stay-Positive repo (AniSundar18/Stay-Positive) is only a project-page template;
  the code lives in AlignedForensics.

## Open questions

- **Weights with no stated license** (AIDE, Aligned Datasets, Corvi DMID, LOTA). Is a pass that
  downloads such weights at install time acceptable as a default? Or should the maintainer ask the
  authors first? This affects one of the two planned baselines.
- **Non-commercial or research-only passes** (B-Free, LaDeDa, CNNDetection, Gragnaniello 2021).
  Allow them as opt-in local-evaluation passes, or exclude them entirely?
- **Contamination ledger for the baselines.**
  - Community Forensics saw LAION, ImageNet, COCO, FFHQ and CelebA reals, and thousands of
    SD-family checkpoints.
  - AIDE saw either GenImage with ImageNet, or ForenSynths with LSUN.
  - `val` and `test_sealed` sources drawn from these must be excluded or flagged.
  - The Thermostatic fine-tune also saw OpenFake and Synthbuster. Adopt it as an alternative
    weight set or not?
- **Community Forensics data terms.** Its Eval set is CC BY-NC-SA 4.0, and the full dataset says
  "for research purposes only". Can MPAID use it as a local `val` source, with no redistribution?
- **Phase 2/3 checks.**
  - Does each pickle (AIDE 3.35 GB, DDA, the CO-SPY zips, SAFE, Corvi, Aligned, PatchCraft) load
    with `torch.load(weights_only=True)`?
  - Measure the mps time per image.
  - Measure the score correlation on `val` between Community Forensics, AIDE, Aligned Datasets and
    PatchCraft, to confirm the quorum votes are diverse.
- **JPEG and resize handling.** SAFE, NPR and other high-frequency detectors collapse after
  recompression. Fusion should see JPEG-quality and resize indicators, and these passes need
  abstain rules.
