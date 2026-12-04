# Ensembles, fusion and evaluation lessons

_Surveyed 2026-12-03 and 2026-12-04. Links opened and licenses read on those dates; commits are the
default-branch HEAD when checked. Every number names its paper and table (T = table). "Self" marks a
number reported by the method's own authors; every other number was produced by someone else, and
the protocol (released weights or retrained) is stated._

**Role in MPAID.** How to combine passes (stacker, calibration, abstention, quorum), and what the
independent benchmarks say about the released detectors MPAID could wrap. Feeds PLAN 3.2 (fusion),
PLAN 4.3-4.5 (splits and tracks) and the ranking of detector candidates on the family pages.

**Bottom line.**

- Released detectors break in the wild and on 2025-26 generators. On AIGI-26 (26 generators from
  2025-26) the released weights of 15 detectors score 38.8-55.4% accuracy (AIGI-26 T1); on
  social-media and in-the-wild sets most score 42-57% (So-Fake T9). The best independent results
  belong to DDA (85.0 mean accuracy over 6 benchmarks, fuzzy-tree paper T-II), B-Free (78.9 mean
  accuracy over 12 in-the-wild sets, So-Fake T9) and DRCT (70-72 in four sources). A third-party
  table that is not peer reviewed (SynthScope, see `vfm.md`) puts CuRe first of 20 detectors (90.0
  mean balanced accuracy over six in-the-wild sets), ahead of DDA (86.2) and B-Free (85.9). On
  recent generators all of them drop: on RealChain (seven 2025 generators, all JPEG q60) CuRe
  scores 79.7, B-Free 67.6 and DDA 67.2 (SynthScope), and released DRCT reaches AUC 0.616 on
  OpenFake (OpenFake T3). CuRe, DDA and B-Free have no independent result on Nano Banana Pro or
  GPT-Image-1.5/2.
- AIDE, a planned first baseline, is at or near chance in five of six independent evaluations
  (So-Fake T9 54.8, B-Free T5 53.2, DDA T2 54.1, AIGI-26 T1 49.7, QUORUM T4 AUC 0.42-0.63), and it
  returned all-NaN logits on Apple MPS in one study (QUORUM, PyTorch 2.7.1). Keep it as a reference
  baseline only. Community Forensics, the other planned baseline, has thin independent evidence
  (one third-party model card, see `artifact.md`). It tops only arXiv 2602.07814, a benchmark whose
  tables duplicate columns and whose reference list is fabricated; this survey ranks nothing on it.
- The fuser type moves results by about one point; inputs, calibration and failure handling move
  them more. Logistic regression matched XGBoost in-domain (AUC 0.9989 vs 0.9985, QUORUM T11) and
  came within 1.3 points of a fuzzy decision tree (88.79 vs 90.04 mean accuracy, fuzzy-tree T-II);
  voting and max rules never won (QUORUM T11, fuzzy-tree T-II, HEDGE T5). Keep the planned
  logistic-regression stacker on per-pass logits.
- A stacker must be fitted on in-domain calibration data and must beat its best member plus a
  calibrator. A stacker fitted on another corpus did not beat its best member (AUC 0.9896 vs 0.9961,
  QUORUM T2); OR-fusion of a CLIP and a low-level detector lost most of its gain under compression
  (Raising the Bar T7).
- Members from another family add the most; same-backbone variants add little. MetaCLIP2 next to
  DINOv3 gave HEDGE its largest branch gain (HEDGE T5); MLLMs plus artifact detectors reached 90.14
  vs 87.32 (artifact only) and 77.83 (MLLM only) overall accuracy (fuzzy-tree T-III); four
  CLIP/SigLIP experts beat the best single expert by 0.008 AUC (FeatDistill T2).
- Failure handling must sit outside the learned fuser. QUORUM's XGBoost turned a lone surviving
  "real" score into P(AI) = 0.9985 and an all-NaN input into 0.9995 (QUORUM T6, T8); members with
  shared preprocessing abstained together. This supports the planned quorum rule and "all missing
  -> inconclusive", and gives concrete unit tests.
- Fixed 0.5 thresholds do not transfer: RINE has AUC 95.0 but balanced accuracy 69.1 on unbiased
  GenImage (B-Free T9); FatFormer, SAFE and C2P-CLIP score 0.2-4.5% accuracy on the DALL-E 3 and
  Lexica columns (So-Fake T9). Per-pass recalibration on `calib`, possibly conditioned on image
  quality (QuAD, self: about 8% higher balanced accuracy than plain averaging), and reporting AUC
  and TPR@1%FPR rather than accuracy are required.
- The NTIRE 2026 winners (robust AUC 0.972) were fine-tuned DINOv3 ensembles (up to two 7B models)
  trained with heavy degradation augmentation; none of the top five released weights. MPAID's
  nearest substitutes are released detectors on large ViTs (CuRe, DDA and SimLBR on `vfm.md`). Only
  CuRe and DDA have third-party numbers, and SynthScope's own frozen-DINOv3 linear probe averages
  64.4, so the backbone alone is no guarantee: measure them on `val` early.

## Fusion and ensembles

### NTIRE 2026 Challenge on Robust AI-Generated Image Detection in the Wild (CVPRW 2026)

- **Idea and setup.** Challenge report, Gushchin et al., arXiv 2604.11487 (CVPR 2026 Workshops,
  pp. 1895-1913 per the BibTeX on the dataset cards). 108,750 real images (CC12M, CommonPool,
  RedCaps) and 185,750 generated images from 42 generators released 2022-2026. In validation and
  test, half of the images get 1-5 consecutive random distortions drawn from 36 types (JPEG,
  JPEG 2000, neural codecs JPEG AI and Cheng2020, several blurs and noises, pixelation, random crop,
  downscale, CLAHE, perspective, watermark insertion; T6-T7). Test generators include Nano Banana
  Pro, Nano Banana 2, GPT Image 1.5, Imagen 4 Ultra, Seedream 5 Lite, FLUX.2 Max, Grok Imagine,
  Z-Image Turbo and Kandinsky 5 (T7). Score: ROC AUC on the distorted images ("robust") and on the
  clean ones; ranking by mean robust AUC over the public and private test sets (2.5k images each).
  511 registered participants, 20 valid final teams.
- **Results (T3: robust AUC, mean of the two test sets; clean AUC in brackets).** 1 MICV 0.9723
  (0.9974); 2 Ant International 0.9721 (0.9972); 3 TeleAI-TeleGuard 0.9251 (0.9786); 4 INTSIG
  (= HEDGE) 0.9130 (printed 0.9897, but its two splits average 0.9853); 5 vincentlc 0.8730 (0.9527);
  6 UESTC (= FeatDistill) 0.8679 (0.9729); 7 Reagvis Labs 0.8603 (0.9452); 8 PSU 0.8408 (0.9227);
  9 Shallow Real 0.8336 (0.9953).
- **Top solutions.**
  - MICV: two committees of fine-tuned DINOv3 backbones (four and two), MLP heads, probabilities
    averaged; 512 px; difficulty-aware degradation augmentation.
  - Ant International: two fully fine-tuned DINOv3-7B experts (14B parameters; 78.25 GB VRAM and
    2.21 images/s on an A100); about 1M training images incl. self-generated Qwen-Image, Z-Image
    and LongCat images; TTA per expert, then a weighted average. DINOv3-7B was chosen over EVA02-L,
    EVA-giant and SigLIP2-giant; the team reports that "larger models and higher input resolutions
    consistently improved performance".
  - TeleAI-TeleGuard (3rd): one EVA-CLIP with LoRA, trained on clean/distorted pairs with a
    consistency loss; extra data from So-Fake and Chameleon.
  - vincentlc (5th): one SigLIP2-giant with a linear head; every training image distorted.
  - Reagvis Labs (RAPID, 7th): six-model cascade (CLIP-L with LoRA, SigLIP2, an SRM/Bayar forensic
    CNN, two EVA-02), staged logit fusion, 8-view TTA (flips, multi-scale and corner crops, blur,
    JPEG).
  - PSU (PRISM, 8th): seven encoders from three paradigms (CLIP, SigLIP and EVA02; DINOv2; ConvNeXt
    and EfficientNet), LayerNorm-only tuning, weights proportional to each model's robust AUC, flip
    TTA.
- **What worked.** Clean AUC is about 0.99 for most of the top nine; robustness separates them.
  Large ViT backbones (DINOv3 for ranks 1, 2, 4 and 9) with heavy degradation augmentation won.
  Ensembles were common, but apparently single models (no ensemble described) placed 3rd and 5th,
  ahead of the six- and seven-member ensembles of weaker encoders (7th and 8th). Fusion was plain
  or hand-weighted averaging, sometimes with hand-set gates; no team reports an isolated TTA gain.
- **Lesson for MPAID.** Member strength first, diversity second. Without fine-tuning, MPAID should
  look for released detectors built on large ViTs (DINOv3) and trained with degradations, and fuse
  a few heterogeneous ones.
- **Code, data and license.** No code or weights found for ranks 1-5 and 7-9 (GitHub search,
  2026-12-04); UESTC released FeatDistill (below). Data on Hugging Face:
  `deepfakesMSU/NTIRE-RobustAIGenDetection-train` (sha `b85af61`), `-val` (validation and
  validation-hard labels) and `-test-public` (labels released); the private test set stays hidden.
  The cards carry no license; the Codabench rules (competition 12761) say research and educational
  use only, no redistribution. The training-set size is given as about 177k (report text), 227k
  (cards) and 277k (T6).
- **Registry.** papers `ntire-robust-aigi-2026`.

### HEDGE (arXiv 2604.03555; INTSIG team, 4th in NTIRE 2026)

- **Idea.** Wu, Lu, Yao, Xu, Guo. Three kinds of diversity: training regime (three DINOv3-Huge
  stages at 256 px with growing data and stronger distortions), resolution (a DINOv3-Huge branch at
  448 px) and backbone (MetaCLIP2-Giant at 378 px, LayerNorm and last two blocks tuned). Weighted
  logit averaging (route A 0.49, B 0.21, C 0.30) plus "dual gating": drop the 448 px branch when at
  least three of the other four members disagree with it, and shift the fused logit by 2.5 when the
  448 px and MetaCLIP2 branches agree confidently against it (T1). Flip TTA on two of five members.
- **Results.** NTIRE robust AUC 0.9130 (NTIRE T3). Ablation on the challenge public test (T5,
  robust AUC/F1): route A ensemble 89.95/80.03; +B 90.41/79.95; +C 90.55/80.61; A+B+C 90.87/80.52;
  with both gates 90.91/80.89. Fusion rules (T5): majority voting F1 79.83; probability averaging
  89.83/79.83; equal-weight logits 90.49/78.83. Self-reported public benchmarks: mean balanced
  accuracy 98.3 on 5 standard sets (T2), 96.8 in the wild (T3), 93.2 on RealChain (T4). Two members
  were trained on Chameleon, GenImage and AIGIBench and one on RRDataset (the paper marks these),
  and all baseline rows are copied from MIRROR (T2-T3) and REM (T4), not re-run.
- **Lesson for MPAID.** The other backbone family (MetaCLIP2) gave the largest gain; extra DINOv3
  stages and the high-resolution branch gave tenths of a point; the gates (+0.04 AUC) are at noise
  level and were tuned on the leaderboard. Tuned logit weights edged out voting and probability
  averaging (robust F1 80.52 vs 79.83 and 79.83) while equal-weight logits had the lowest F1
  (78.83): all within about one point. An "outlier member" flag is a useful evidence-report item,
  not a source of accuracy.
- **Code and license.** None released (arXiv page; GitHub search 2026-12-04). Trained on 8 x H800.
- **Registry.** papers `hedge-2026`.

### FeatDistill (arXiv 2603.21939; UESTC team, 6th in NTIRE 2026)

- **Idea.** Tu, Li, Li, Fei, Zhang, Wu. Four experts, 2 x CLIP ViT-L/14 (224 px) and 2 x SigLIP
  So400M (384 px), each with a small MLP head; trained with BCE, then self-distilled on the dense
  features of a frozen earlier checkpoint; final score = plain mean of the four probabilities.
  Training data: NTIRE train plus about 205k external images (DiTFake, DiffFace, De-Factify,
  Deepfake-60K) and 35 extra degradation types.
- **Results (self, T2, NTIRE online splits, robust AUC).** Backbone sweep on validation: Swin-T
  0.785, CLIP-RN50x64 0.828, MoCoV3 0.851, ConvNeXt 0.855, BEiT 0.857, DINOv2 0.868, CLIP-L/14
  0.8926 (0.934 with distillation). Hard test: SigLIP 0.848, CLIP 0.845, four-expert ensemble 0.856.
  Final NTIRE robust AUC 0.8679 (NTIRE T3).
- **Lesson for MPAID.** Four experts from two related contrastive families added 0.008 AUC over the
  best single expert: correlated members add little.
- **Code and weights.** [tzlkkk/FeatDistill](https://github.com/tzlkkk/FeatDistill) at `6feb63e`
  (last commit 2026-08-27), Apache-2.0 (LICENSE read). Inference code is there: it loads checkpoints
  with `torch.load(..., weights_only=True)`, resizes and center-crops, and its `auto` device picks
  CUDA else CPU (mps would have to be passed explicitly; untested). Weights: four `.pth` (pickle)
  state dicts on Baidu Netdisk, size not listed, no weights license; the README itself says the
  upstream and checkpoint terms still need review. The experts were trained on NTIRE data (research
  and educational use only). About 10 GB peak GPU memory for the ensemble (paper). For the detector
  pages: a "maybe" with unknown weights license.
- **Registry.** papers `featdistill-2026`; repos `gh-tzlkkk-featdistill`.

### QUORUM: "Fusion Under Component Failure" (arXiv 2609.31749, 2026)

- **Idea.** Singh, Verma, Singh, Bhav, Kumar; a negative-results paper. "Quorum" is an XGBoost
  stacker (100 trees, depth 3) over five scores from three open detectors:
  umm-maybe/AI-image-detector (Swin, CC-BY-4.0), Nonescape v0 (frozen DINOv2 + EfficientNetV2 head,
  Apache-2.0, safetensors) and three AIDE checkpoints (SD1.4, ProGAN, GenImage). Abstentions enter
  as NaN (XGBoost default directions). The shipped stacker was fitted on a 67k-image corpus that no
  longer exists.
- **Setup.** Corpus A: 1,000 FFHQ + 1,000 StyleGAN faces (1024 px JPEG). Corpus B: 80 screenshots
  (50 real, 30 AI). Zero-shot (shipped stacker) and in-domain (5-fold CV, out-of-fold) regimes are
  never ranked against each other; percentile bootstrap CIs; McNemar tests.
- **Results.**
  - Zero-shot, the stacker does not beat its best member: AUC 0.9896 vs AIDE-ProGAN 0.9961, McNemar
    p = 1.0 (T2). In-domain, refit fusion beats AIDE-ProGAN + Platt by +0.0025 AUC
    [+0.0014, +0.0038].
  - In-domain fusers (T11): logistic regression AUC 0.9989, XGBoost 0.9985, mean 0.9913, majority
    vote 0.9685 (accuracy 0.855); max fusion accuracy 0.7185.
  - Induced failures (T6): a 1x1 px image -> 4 of 5 scores abstain, the survivor says 0.019, the
    stacker outputs P(AI) = 0.9985; a 4096x3 image -> 3 abstain, the survivors say 0.22-0.28, the
    output is 0.9991. Substitution (T8): all-NaN -> 0.9995, all-zero -> 0.0006, column means
    -> 0.599.
  - Correlated abstention: the three AIDE checkpoints share one DCT preprocessing path and fail
    together. A decode error returned 0.0, which reads as "confidently real".
  - On Apple MPS with PyTorch 2.7.1, AIDE returned all-NaN logits for every image, so verdicts came
    silently from two of five scores (Sec. 4).
  - Calibration (T3): ECE of raw AIDE-ProGAN 0.1272, shipped stacker 0.0416, in-domain Platt,
    isotonic or refit 0.0083-0.0319. At 1% prevalence, precision is 0.5652 for AIDE-ProGAN and
    0.1281 for the stacker (T14).
  - Confound (T5): real and fake JPEGs in Corpus A each use one quantisation table (median sums
    1483 vs 375), so the header alone separates them. Corpus B: every model's AUC CI contains 0.5
    (Quorum 0.4107 [0.2730, 0.5474], T4).
  - Leave-one-out (T12): only AIDE-ProGAN is load-bearing (dAUC -0.0106); the Swin member should go.
- **Fixes and their evidence.** A quorum rule (abstain unless two distinct architectures report)
  and a survivor-mean fallback fix the two induced cases without retraining (tested only there).
  Training on injected missingness makes imputation policies converge (within about 0.002 AUC,
  T9-T10) but only covers failure modes already seen, so the authors withdraw it as the main fix.
- **Lesson for MPAID.** Direct support for PLAN 3.2 (quorum rule, missing values first-class,
  all-missing -> inconclusive), plus ready-made test cases. Compare every ensemble with its best
  member plus a calibrator; never ship a stacker fitted on another corpus; never use 0.0 as a
  failure value; keep fault handling outside the learned model; check that every pass returns finite
  numbers on mps.
- **Caveats.** Small, narrow corpora (faces; 80 screenshots); several claims withdrawn by the
  authors; no venue. The paper says code and artifacts are released, but no URL was found (arXiv
  page, author page, GitHub search).
- **Registry.** papers `quorum-2026`.

### Large models and a fuzzy decision tree (arXiv 2603.28508, 2026)

- **Idea.** Wu, Ding, Niu, Wang, Yang, Zhang, Wang (SJTU). Fuse off-the-shelf detectors (official
  weights, no fine-tuning) with zero-shot MLLMs through a decision tree whose nodes pick up to three
  members, an operator (mean, min, max, median) and a threshold. Members: NPR, DRCT, AIDE,
  Qwen2-VL-7B, Qwen3-VL-8B, Qwen3-VL-32B (prompt picked among 168). Fitted on AIGIBench-Dev, 2,500
  images (50 real + 50 fake from each of 25 subsets); depth 4.
- **Results (accuracy over AIGIBench, GenImage, AIGCDet, WildRF, FakeBench, Chameleon; T-II).**
  Mean: fuzzy tree 90.04, random forest 88.92, linear SVM 88.90, logistic regression 88.79,
  LightGBM 88.60, voting 87.64. Best single detectors: DDA 85.00 and D3 81.19 (neither is a member);
  best MLLM Qwen3-VL-8B 81.00. Ablation (T-III, overall/mean): artifact detectors only 87.32/81.11,
  MLLMs only 77.83/82.08, both 90.14/90.04.
- **Lesson for MPAID.** (1) The fuser family moves the result by about one point. (2) Zero-shot
  MLLMs are weak on artifact-heavy sets (Qwen3-VL-8B 75.53 on GenImage) but strong in the wild
  (95.81 on WildRF) and robust: the most useful uncorrelated family. (3) Fusing weaker members beat
  the best single detector on average (+5 points over DDA) but not everywhere (Chameleon: 82.12 vs
  DDA 84.82). (4) 2,500 fitting images were enough, which fits a calib-only stacker.
- **Caveats.** Prompt choice, fitting and the "robustness" test (blur, JPEG, resize) all used
  AIGIBench-Dev; accuracy only; no venue; no code.
- **Registry.** papers `fuzzy-dt-2026`.

### QuAD: quality-aware calibration over near-duplicates (CVPRW 2026, APAI workshop)

- **Idea.** Guillaro, De Rosa, Cozzolino, Verdoliva (GRIP), arXiv 2604.15027. For a viral image,
  retrieve its web near-duplicates, score each copy with a detector, estimate each copy's quality
  with an off-the-shelf no-reference IQA model, model real and fake logits as Gaussians whose mean
  and variance depend on quality, and sum the calibrated logits, so low-quality copies count less.
  Two datasets: AncesTree (136,400 near-duplicates from degradation trees of crop, resize and
  compression) and ReWIND (9,646 copies of 162 viral images, 87 real and 75 fake).
- **Results.** Across several detectors, about 8% higher balanced accuracy than simple averaging
  (abstract; self).
- **Lesson for MPAID.** Quality-conditioned calibration fits the stacker without new detectors: feed
  it an estimated JPEG quality, resolution or IQA score, or calibrate per quality bin, so a degraded
  input drifts towards "inconclusive" instead of a wrong verdict. Near-duplicate retrieval needs the
  network: only as an optional online pass.
- **Code and license.** [grip-unina/QuAD](https://github.com/grip-unina/QuAD) at `c9d1a56` (last
  commit 2026-04-17): calibration code and score CSVs. GRIP-UNINA licence (LICENSE.txt read):
  non-profit use only, industrial use prohibited. Flags: non-commercial, custom.
- **Registry.** papers `quad-2026`; repos `gh-grip-unina-quad`.

### Raising the Bar (Cozzolino et al., CVPRW 2024): late fusion with a low-level detector

- **Idea.** A few-shot CLIP ViT-L/14 detector fused with Corvi et al. 2023 (DMID): "the image is
  declared real only if both detectors agree", i.e. fake if either one fires.
- **Results (AUC/accuracy, mean over GAN, diffusion and commercial tools; T7).** Clean: Corvi
  82.1/63.3, CLIP-10k+ 89.4/73.1, fusion+ 93.0/80.5 (+3.6 AUC). Compressed and resized: Corvi
  67.8/55.8, CLIP-10k+ 84.1/71.4, fusion+ 85.3/72.7 (+1.2), plain fusion 78.7/63.6 (below its best
  member). Images from X (T10, later released as SynthWildX): Corvi 88.9/76.6, fusion 88.4/78.9.
- **Lesson for MPAID.** Semantic plus low-level fusion helps on clean images; most of the gain goes
  under compression and against a strong member. An OR rule buys recall with false positives, the
  opposite of MPAID's real-photo-first policy.
- **Code and license.** grip-unina/ClipBased-SyntheticImageDetection at `c76ef7f` (2024-11-24),
  Apache-2.0. Same lab as DMID and B-Free.
- **Registry.** papers `clipdet-2024`; repos `gh-grip-unina-clipbased-syntheticimagedetection`.

### Organic or Diffused (CCS 2024): detectors and humans

- **Setup.** Ha et al., ACM CCS 2024 (DOI 10.1145/3658644.3670306; arXiv 2402.03214). 280 human
  artworks in 7 styles vs 350 AI images (Civitai SDXL fine-tunes, DALL-E 3, Firefly, Midjourney v6,
  SDXL); detectors Hive, Optic and Illuminarty (commercial), DIRE and DE-FAKE (research); three
  human groups.
- **Results.** Accuracy/FPR/FNR (T1): Hive 98.03/0.00/3.17, Optic 90.67/24.47/1.15, Illuminarty
  72.65/67.40/4.69, DIRE 55.40/99.29/0.86, DE-FAKE 50.32/41.79/56.00; a max-confidence ensemble of
  the three commercial tools 98.75/0.48/1.71. Humans (T5): non-artists 59.23, professional artists
  75.32, experts 83.00. Hive plus one expert (higher confidence wins): 92.19 on clean images, below
  Hive alone; 92.54 vs Hive 87.12 on Glazed images (T10-T11). JPEG at quality 15 hurt Hive little
  (91.88); Glaze hurt most (67.56 at high intensity; T3).
- **Lesson for MPAID.** Combining helps when the strongest member is attacked or out of its domain;
  on clean data a max-confidence rule dilutes the strong member. Research detectors were near chance
  on art: human art belongs in the hard negatives (PLAN 4.6).
- **Registry.** papers `organic-or-diffused-2024`.

### Smaller data points

- WildRF paper (arXiv 2406.09398): fusing LaDeDa with CLIP scores adds at least 3 mAP (Fig. 5a,
  text only).
- ITW-SM (MAD '26; retrained detectors): resizing at test time erases traces; texture crops instead
  of center crops moved ITW-SM AUC from 83.74 to 92.26 (DMID) and 95.04 to 98.23 (RINE), but from
  80.00 to 76.03 for NPR (ITW-SM T5).
- AIGIBench (retrained detectors; accuracy/AP; T6): test-time resize vs crop, SAFE 64.9/68.6 vs
  79.9/82.6, NPR 67.9/73.9 vs 68.2/81.9, UnivFD 72.5/75.6 vs 66.5/68.4. Each detector wants its own
  preprocessing; multi-crop is not a free win.

## Negative results and pitfalls

1. **An ensemble is not automatically better than its best member.** QUORUM T2 (0.9896 vs 0.9961
   AUC); Raising the Bar T7 (plain fusion 78.7 vs 84.1 AUC under compression) and T10 (88.4 vs 88.9
   AUC on X); fuzzy-tree T-II (82.12 vs DDA 84.82 on Chameleon); Organic or Diffused T10 (Hive plus
   expert 92.19 vs Hive 98.03).
2. **Learned fusers mishandle missing members.** A lone "real" survivor became P(AI) = 0.9985 and an
   all-NaN row became 0.9995 (QUORUM T6, T8).
3. **Correlated members fail and agree together.** Shared preprocessing made three AIDE checkpoints
   abstain together (QUORUM); four CLIP/SigLIP experts added 0.008 AUC (FeatDistill T2); extra
   DINOv3 stages added tenths of a point (HEDGE T5).
4. **Silent numeric failures.** All-NaN AIDE logits on MPS (QUORUM, PyTorch 2.7.1); 0.0 used as an
   error value.
5. **Format and JPEG shortcuts.** JPEG tables alone separate a corpus (QUORUM T5). GenImage reals
   are JPEG and fakes PNG; a ResNet-50 trained on it calls Midjourney fakes "natural" more often as
   JPEG gets stronger (80.45% uncompressed, 94.84% at quality 95, 100% at 60; Fake or JPEG T2). NPR
   scores 93.71 on GenImage with PNG fakes (fuzzy-tree T-II) but 51.5 once the fakes are
   JPEG-encoded (DDA T2). Retrained NPR's TPR on FLUX falls from 0.86 to 0.03 after Facebook sharing
   (TrueFake T3-T4).
6. **Fixed thresholds.** FatFormer, SAFE and C2P-CLIP score 0.2-4.5% accuracy on the DALL-E 3 and
   Lexica columns (So-Fake T9); RINE has AUC 95.0 but balanced accuracy 69.1 (B-Free T9); UnivFD
   flags 99% of Deepfake-Eval-2024 reals as fake (Deepfake-Eval-2024 T S7); the best threshold
   differs per generator (SIDBench).
7. **Tiny or narrow test sets mislead.** On 80 screenshots every AUC CI contains 0.5 (QUORUM T4);
   the authors withdrew two claims, one of them from mixing zero-shot and in-domain regimes.
8. **Benchmarks disagree and some are unreliable.** The same released weights rank very differently
   across sources: AlignedForensics 75.0 in DDA T2 but 45.3 in So-Fake T9; DRCT on WildRF 50.6 in
   DDA T2 but 66.8-90.3 per platform in So-Fake T9 (Tables A-B). arXiv 2602.07814 repeats a row,
   copies whole columns and cites a fabricated reference list, so none of its numbers is used here.
   Read every table critically.
9. **Contaminated "in the wild".** HEDGE reports 99.9 on Chameleon and AIGIBench after training on
   them (HEDGE T3, marked); NTIRE teams trained on So-Fake, Chameleon and Community Forensics.
10. **More data or bigger pre-training is not monotone.** CLIP-H/14 and OpenCLIP L/14 (2B samples)
    were worse than CLIP-L/14 for RINE, and NPR fell to 43.59 AUC with more diverse data (ITW-SM T2,
    T4).
11. **Self-reported vs independent.** DDA: 90.7 self (DDA T2) vs 85.00 (fuzzy-tree T-II); B-Free:
    96.3 self (B-Free T5) vs 78.9 (So-Fake T9). Expect 5-20 points below a paper's own claim.
12. **Old training sets do not reach 2025-26 generators.** 15 released detectors at 38.8-55.4%
    accuracy on AIGI-26 (T1); even the best third-party results fall to 67-80 balanced accuracy on
    RealChain's 2025 generators (SynthScope: CuRe 79.7, B-Free 67.6, DDA 67.2).

## Benchmarks

License shorthand: NC = non-commercial. Sizes and generator lists are from the papers or cards.

### AIGI-26 (arXiv 2611.30236, 2026)

- **What.** 26 generators released in 2025-26: 126,600 fakes and 126,600 topic-matched
  LAION-Aesthetics reals; 5%/95% train/test split (12,660 / 240,540); JPEG re-encoded, metadata
  removed. Also proposes MAFDNet (1.04M parameters; fixed forensic filters plus a spectral branch).
- **Generators (T S1).** GPT-Image-1.5 and -2, Nano Banana Pro and 2, Gemini 2.0 Flash, Imagen 4
  Ultra, Midjourney V7, Seedream 4.0 and 4.5, Qwen-Image-3.0, HunyuanImage-3.0, FLUX.2-klein,
  Z-Image-Turbo, SD 3.5-L, HiDream-O1, GLM-Image, ERNIE-Image and more.
- **Degradations.** JPEG 90/70/50, blur, noise, downscale (App. C.4, figure only).
- **License.** Code Apache-2.0 (Dingding250/AIGI-26 at `b89af7c`, 2026-12-02). Data on HF
  `Kingsun250/AIGI-26`: manual gating, no license metadata, still uploading (over 200 GB). MAFDNet
  weights behind a password-protected Quark link.
- **Key result.** Released weights of 15 detectors: 38.8-55.4% accuracy and 41.2-59.2 AP (T1), i.e.
  chance. Retrained on the 12,660 AIGI-26 training images: AIDE and LTD 87.1% accuracy, MAFDNet
  88.5/94.9 (self). MAFDNet cross-dataset (DailyBench, Treasure-37): 68-70% accuracy (T2).
- **Registry.** papers `aigi-26-2026`; repos `gh-dingding250-aigi-26`.

### Out-of-the-box benchmark of 16 open detectors (arXiv 2602.07814, 2026)

- **What.** Ren et al. (Scam.AI), "How well are open sourced AI-generated image detection models
  out-of-the-box"; v2 2026-10-24, no venue. Released weights (21 rows) on 12 datasets (about 2.6M
  images, 291 generators): GenImage, AIGCDetectionBench, WildFake, OpenFake, Diffusion1kstep,
  Synthbuster, Chameleon, AI-GenBench, a GPT-4o set (Echo-4o), Nano-consistent-150k (Nano Banana),
  MNW (46 generators incl. Midjourney v7, Flux Dev, Firefly v4, Imagen 4) and the Community
  Forensics test set. Accuracy at 0.5 (AUC also reported; Pearson r = 0.82 between the two).
- **Reported (not used as evidence).** T3 mean accuracy: Community Forensics 0.780, DRCT CLIP
  0.718-0.721, SAFE 0.688, PatchCraft 0.675, DRCT ConvNeXt 0.514, FreDect 0.488, UnivFD 0.407,
  CNNSpot 0.375. Mean over detectors per generator: Firefly v4 18%, Imagen 4 19%, Flux Dev 21%,
  Midjourney v7 24%. Best on Nano Banana: 0.812 (Community Forensics, T4).
- **Caveats: unreliable.** Internally inconsistent: 75.0% (abstract) vs 0.780 (T3); "16 methods,
  23 variants" vs 21 rows; a duplicated PatchCraft row; identical AI-GenBench and Nano-banana
  columns, and identical Diffusion1kstep and Chameleon columns, for many rows (T4); Community
  Forensics scores 0.596 on its own test set. Its reference list is fabricated: Community
  Forensics, SAFE, AIDE and DRCT are credited to the wrong authors, and the cited arXiv ids point
  to unrelated papers or do not exist (checked 2026-12-04; details in `artifact.md`). No verdict in
  this survey rests on it. Code and weights pointer: scam.ai/research (not opened). The arXiv paper
  is CC BY-NC-SA 4.0.
- **Registry.** papers `oob-aigi-benchmark-2026`.

### AIGIBench (NeurIPS 2025, Datasets and Benchmarks)

- **What.** Li et al., "Is Artificial Intelligence Generated Image Detection a Solved Problem?"
  (arXiv 2505.12335). Tasks: multi-source generalization, robustness, training augmentation and
  test-time preprocessing. 25 test subsets paired 1:1 with reals (FFHQ, CelebA-HQ, Open Images;
  X, Facebook, Reddit; ArtStation, Civitai, Liblib); about 100k fake + 100k real.
- **Generators.** GANs; SDXL, SD3, DALL-E 3, Midjourney v6, FLUX.1-dev, Imagen 3, GLIDE; face swap;
  personalized generation; in-the-wild SocialRF and CommunityAI. No GPT-Image, Nano Banana,
  Seedream, Qwen-Image, Hunyuan or Midjourney v7.
- **Degradations.** JPEG QF 50, Gaussian noise, 2x down-up sampling.
- **Protocol.** All detectors retrained on Setting-II (SD1.4 + ProGAN, 144k images); the README
  leaderboard adds DDA with official weights.
- **License.** HF dataset CC BY-NC-SA 4.0, not gated; the repo LICENSE is the same plus
  no-commercial-use terms (HorizonTEL/AIGIBench at `70d5b75`, 2026-10-28). Retrained checkpoints on
  HF (`.pth`, NC).
- **Key result.** Best mean accuracy about 80 (SAFE 79.9, AIDE 77.6; T3). Accuracy on in-the-wild
  fakes is at most 55.5 (UnivFD on SocialRF) and as low as 5.3 (CNNDetection on CommunityAI) (T3).
  Under JPEG 50, accuracy on fakes is 0-1.5 for NPR, SAFE, AIDE and FreqNet, 33.0 for UnivFD (T4).
  README: DDA (official weights) 81.6 accuracy / 90.2 AP; best retrained DGS-Net 82.3/87.8. Paper
  and README differ in places.
- **Registry.** papers `aigibench-2025`; repos `gh-horizontel-aigibench`.

### Deepfake-Eval-2024 (arXiv 2503.02857; TrueMedia.org)

- **What.** Deepfakes circulated in 2024 (video, audio and 1,975 images: 1,208 fake, 767 real).
  Images contain photorealistic faces; face swaps and edits are mixed with full synthesis;
  generators not itemized. Labels from fact-checks or three or more visible AI traits.
- **License.** HF dataset CC-BY-SA-4.0 with manual gating (institutional email, prior deepfake
  work); its terms allow evaluation only and forbid training. The GitHub repo has no license.
- **Key result (T3).** Off-the-shelf detectors with their original code: AUC UnivFD 0.56, DistilDIRE
  0.52, NPR 0.53, vs 0.94-0.99 on their original test sets; UnivFD's FPR is 0.99 (T S7). Best of
  eight anonymized commercial detectors: AUC 0.90. No venue found.
- **Registry.** papers `deepfake-eval-2024-2025`; repos `gh-nuriachandra-deepfake-eval-2024`.

### Chameleon (from AIDE, ICLR 2025)

- **What.** Test-only set from Yan et al., "A Sanity Check for AI-generated Image Detection" (arXiv
  2406.19435): 26,033 images (11,170 fake, 14,863 real; AIDE T1). Fakes from ArtStation, Civitai
  and Liblib (Midjourney, DALL-E 3, SD with LoRA) that two annotators judged real; reals from
  Unsplash; 720p to 4K. No degradations.
- **License.** "Academic research only, commercial use prohibited"; access by email to the authors.
  Code in shilinyan99/AIDE (MIT, `6725b71`).
- **Key result (AIDE T5; baselines trained on the stated set, self).** Trained on ProGAN: all
  detectors 53.8-58.4% accuracy, catching 0.1-5% of fakes where reported. Trained on GenImage: AIDE
  65.77, CNNSpot 60.89, UnivFD 60.42 (85.5% of fakes but 41.6% of reals), NPR 57.81. Independent
  results with released weights are in the cross-benchmark table (best: DDA 84.82, B-Free 75.1).
- **Registry.** papers `aide-2025`; repos `gh-shilinyan99-aide`.

### Community Forensics evaluation set (CVPR 2025)

- **What.** Park and Owens (arXiv 2411.04125). Training data from 4,782 generators; the evaluation
  set holds out 21 generators, 11 of them commercial: DALL-E 2/3, Ideogram v1/v2, Midjourney v5/v6,
  Firefly 2/3, FLUX.1-dev/schnell, Imagen 3. No GPT-Image or Nano Banana. 51,836 images.
- **License.** HF `OwensLab/CommunityForensics-Eval`, CC BY-NC-SA 4.0 (non-commercial research).
  Code MIT (JeongsooP/Community-Forensics at `ee5b71d`).
- **Key result (T2, mAP/accuracy).** Released CNNDetection 0.537/0.513 and UnivFD 0.592/0.540; the
  authors' ViT-S/384 0.987/0.892 (self). Generator diversity helped more than image count.
  Robustness shown only in a figure.
- **Registry.** papers `community-forensics-2025`; repos `gh-jeongsoop-community-forensics`.

### OpenFake (arXiv 2509.09495, 2025)

- **What.** Politically salient content: about 3M real and 963k fake images (T5), a
  held-out-generator test split and a Reddit in-the-wild configuration; supplements appended
  through 2026-11.
- **Generators.** gpt-image-1, 1.5 and 2.0, nano-banana and nano-banana-pro, Imagen 3/4,
  Midjourney 6/7, FLUX.1, 1.1-pro and FLUX.2, Qwen-Image, Seedream, Z-Image-Turbo, HiDream, Civitai
  fine-tunes.
- **License.** HF `ComplexDataLab/OpenFake`, CC-BY-NC-4.0, not gated (proprietary-generator subsets
  NC because of provider terms); code vicliv/OpenFake CC BY-NC 4.0 (`af44d6d`).
- **Key result (T3, arXiv v2).** Released DRCT ConvNeXt AUC 0.616; CLIP linear probe 0.600;
  InternVL-3 zero-shot 0.629. A SwinV2 trained on OpenFake: AUC 0.978 on a 1,220-image social-media
  set (T4, self).
- **Caveats.** The card's v2.0 (2026-05) is newer than arXiv v2; social-media reals (personal-data
  caution, CLAUDE.md rule 9); no venue.
- **Registry.** papers `openfake-2025`; repos `gh-vicliv-openfake`.

### So-Fake-Set and So-Fake-OOD (arXiv 2505.18660, v5 2026-07)

- **What.** So-Fake-Set: about 2M real, fully synthetic and tampered images (CC BY 4.0). So-Fake-OOD
  v3: 100,603 images (CC-BY-NC-4.0), reals from Reddit, X, Instagram, Tumblr and Bluesky (X and
  Instagram as links only). Neither is gated.
- **Generators (OOD).** FLUX.1-pro, FLUX.2, GPT-4o, GPT-image-1.5/2, Imagen 3/4, Seedream 3.0/4.5,
  nano-banana and nano-banana-2, Ideogram 2/3, Recraft v3, HiDream.
- **License.** As above; the code repo hzlsaber/So-Fake has no LICENSE.
- **Key result.** T9 is the broadest independent test of released checkpoints: 12 in-the-wild
  columns (Chameleon, WildRF, AIGIBench SocialRF and CommunityAI, Co-Spy in-the-wild, RRDataset,
  BFree-Online and two more). Mean accuracy: B-Free 78.9, DRCT 71.8, UnivFD 56.8, AIDE 54.8, NPR
  51.2, others 42.2-45.3. Detectors fine-tuned on So-Fake-Set lose about 30 points on So-Fake-OOD
  (T6: Effort 95.5 -> 65.5). Title and authors vary across versions; no venue.
- **Registry.** papers `so-fake-2025`; repos `gh-hzlsaber-so-fake`.

### Co-Spy-Bench (from CO-SPY, CVPR 2025)

- **What.** 22 open generators (SD 1.x-3, SDXL, PixArt, Playground, LCM, FLUX.1-dev/schnell) with
  captions from 5 real datasets, JPEG 75-95 with probability 0.5, plus a 50k in-the-wild set
  (Civitai, DALL-E 3, instavibe, Lexica, Midjourney v6; some as URLs only).
- **License.** HF `ruojiruoli/Co-Spy-Bench` (synthetic images only), MIT card, not gated; code
  Megum1/Co-Spy, MIT (`4be0ba5`).
- **Key result (self; baselines retrained on DRCT-2M SD1.4).** In-the-wild AP: CO-SPY 84.65,
  UnivFD 72.37, DIRE 71.30, DRCT 65.32, CNNDetection 61.02, NPR 47.24, FreqNet 46.31 (T3).
- **Registry.** papers `co-spy-2025`; repos `gh-megum1-co-spy`.

### RRDataset (ICCV 2025)

- **What.** "Bridging the Gap Between Ideal and Real-world Evaluation" (arXiv 2509.09172): 10k real
  and 10k AI originals (SD3.5-L, FLUX.1, DALL-E 3, SD1.x, Midjourney and others), each also passed
  2-6 times through social apps (Telegram, WeChat, Facebook, QQ, WhatsApp, X, Instagram, Tinder) and
  re-digitized (print-scan, photos of prints, screens and projections). Reals include news-agency
  photos.
- **License.** Code MIT (ChunXiaostudy/RRDataset at `a6d1f33`); Zenodo record 14963880 says
  CC-BY-4.0 (test archive 20.1 GB); redistribution rights for the news photos are doubtful.
- **Key result (T2; 17 detectors retrained on GenImage-SD1.4 then an RRDataset subset; C2P-CLIP
  official).** Best DRCT-ConvB 89.59 overall; re-digitization breaks most detectors (fake accuracy
  DIRE 1.42, SAFE 2.29), AIDE the most robust (76.04). Zero-shot VLMs: GPT-4o 84.09.
- **Registry.** papers `rrdataset-2025`; repos `gh-chunxiaostudy-rrdataset`.

### WildRF (from "Real-Time Deepfake Detection in the Real-World", arXiv 2406.09398)

- **What.** Social-media images, real/fake: Reddit 2150/2150, X 340/340, Facebook 160/160. Fakes
  found by hashtags; generators unknown (mostly 2022-24). Train on Reddit, test on all three.
- **License.** Google Drive, no dataset license; code under a Yissum research-only licence; scraped
  social-media reals (personal-data caution).
- **Key result (retrained).** ProGAN-trained baselines near chance (T3: CNNDetection 50.5/47.8
  accuracy/AP, NPR 64.8/69.4); trained on WildRF Reddit, NPR 81.9/91.6 and LaDeDa 85.7/93.7 (T5).
- **Registry.** papers `ladeda-2024`; repos
  `gh-barcavia-realtime-deepfakedetection-in-the-realworld`.

### SynthWildX (from Raising the Bar, CVPRW 2024)

- 500 real and 1,500 fake images from X (DALL-E 3, Midjourney, Firefly), shipped as a URL list plus
  a download script (link rot likely). Released detectors (T10, AUC/accuracy): Wang (CNNDetection)
  41.5/50.0, Ojha (UnivFD) 46.5/52.5, Corvi (DMID, same lab) 88.9/76.6.
- **Registry.** papers `clipdet-2024`; repos `gh-grip-unina-clipbased-syntheticimagedetection`.

### ITW-SM (MAD '26; arXiv 2507.10236)

- 10,000 real and AI images from Facebook, Instagram, LinkedIn and X; labels from verified accounts
  and AI-content communities, manually reviewed; generators not named. HF `dkarageo/itw-sm`, manual
  gating, license "other"; code mever-team/itw-sm Apache-2.0 (`653bebf`). Retrained detectors only:
  DINOv2-L/14 plus more data plus texture crops reached AUC 98.23 (RINE), 98.10 (SPAI), 92.26 (DMID)
  and 76.03 (NPR) (T6); zero-shot Gemma 3 27B 84.04 (T4).
- **Registry.** papers `itw-sm-2026`; repos `gh-mever-team-itw-sm`.

### TrueFake (IJCNN 2025; arXiv 2504.20658)

- 600k images (FFHQ and FORLAB reals; SD1.5/2.1/3/XL, FLUX.1, StyleGAN 1-3), with a 60k subset
  shared through Facebook, X and Telegram. Detectors retrained (StyleGAN2 + SDXL); TPR/TNR only.
  Facebook is the most damaging; retrained NPR on FLUX goes from TPR 0.86 to 0.03 (T3-T4). Data on
  Google Drive; the FFHQ part is CC BY-NC-SA 4.0; code CC-BY-4.0 (`806f848`).
- **Registry.** papers `truefake-2025`; repos `gh-mmlab-unitn-truefake-ijcnn25`.

### Synthbuster (IEEE OJSP 2024)

- Bammey: 9 generators x 1,000 images (DALL-E 2/3, Firefly, Midjourney v5, SD 1.3/1.4/2/XL, GLIDE)
  with prompts from RAISE-1k, whose photos are the real set (separate download). Zenodo 10066460,
  CC-BY-NC-SA-4.0, 12.4 GB; the code repo has no license. ProGAN-trained released detectors are near
  chance on it (SIDBench T5-T6); Community Forensics ViT-S 0.974 mAP (self, CF T2).
- **Registry.** papers `synthbuster-2024`; repos `gh-qbammey-synthbuster`.

### SIDBench (MAD '24, ICMR 2024 workshop; arXiv 2404.18552)

- A framework wrapping 12 detectors (CNNDetect, DIMD, DIRE, FreqDetect, Fusing, GramNet, LGrad,
  UnivFD, NPR, RINE, PatchCraft, DeFake); weights on HF `dkarageo/sidbench` (`.pth`, 8.74 GB, mixed
  upstream licenses); code Apache-2.0 (`30a6c2b`, 2026-12-03). On Synthbuster, ProGAN-trained
  checkpoints score 44-60% accuracy and 37-67 AP (T5-T6; RINE 60.26 accuracy, UnivFD 66.75 AP).
  Shows accuracy at 0.5 understates AP and that the best threshold differs per generator. Useful as
  a reference for MPAID pass wrappers.
- **Registry.** papers `sidbench-2024`; repos `gh-mever-team-sidbench`.

### AI-GenBench (IJCNN 2025, Verimedia workshop; arXiv 2504.20865)

- Temporal protocol: 36 generators from 2017 to FLUX.1 (2024-08) in 9 chronological windows; train
  on the past, test on the next window. Fine-tuned DINOv2 ViT-L/14 AUROC 94.24, CLIP ViT-L/14 92.04
  (T III). No released detectors evaluated; dataset rebuilt from 12 sources with their own licenses;
  code BSD-3-Clause. The time-ordered holdout is the useful idea for MPAID's `fresh` split.
- **Registry.** papers `ai-genbench-2025`; repos `gh-mi-biolab-ai-genbench`.

### GenImage (NeurIPS 2023, Datasets and Benchmarks)

- 1.33M ImageNet reals and 1.35M fakes from 8 older generators (Midjourney v5 era, SD1.4/1.5, ADM,
  GLIDE, Wukong, VQDM, BigGAN); JPEG q65/q30, blur and low-resolution variants. CC BY-NC-SA 4.0 plus
  non-commercial terms and ImageNet terms. Strong JPEG-vs-PNG and size shortcuts (Fake or JPEG).
  Obsolete generators: useful only as a "seen" sanity slice.
- **Registry.** papers `genimage-2023`; repos `gh-genimage-dataset-genimage`.

### WildFake (AAAI 2025)

- Hierarchical dataset (arXiv 2402.11843, under a different title): about 3.7M images (the text and
  T1 disagree), GAN, diffusion and other generators up to Midjourney v5, fakes from online
  communities; degradations include downsampling to 64 px, JPEG and watermarks. All detectors
  retrained. ModelScope metadata says Apache-2.0, but the card is a template, the repo has no
  license and the images are crawled: license unverified.
- **Registry.** papers `wildfake-2025`; repos `gh-hy-zpg-aigc-image-detection-dataset`.

### DF40 (NeurIPS 2024, Datasets and Benchmarks)

- 40 face forgery methods on face crops (swap, reenactment, entire-face synthesis, editing): face
  only, out of v1 scope. Access through a Google Form; README badge CC BY-NC 4.0, no LICENSE file.
- **Registry.** papers `df40-2024`; repos `gh-yzy-stack-df40`.

### Fake or JPEG? (ECCV 2024 Workshops)

- Grommelt et al. (arXiv 2403.17608; LNCS 2025). GenImage reals are ImageNet JPEGs (mostly quality
  96) and fakes are PNGs at fixed sizes, so detectors learn compression and size. Matching JPEG
  quality and size adds more than 11 points of cross-generator accuracy (T4) and raises accuracy at
  JPEG 95 from 53.91 to 67.17 (T3). Code gendetection/UnbiasedGenImage, no license. Directly
  supports PLAN 4.4.
- **Registry.** papers `fake-or-jpeg-2024`; repos `gh-gendetection-unbiasedgenimage`.

### Other sets seen

- EvalGEN (in the DDA paper): fakes only, from FLUX, GoT, Infinity, NOVA and OmniGen; HF
  `Junwei-Xi/EvalGEN`, Apache-2.0, not gated. Its "balanced accuracy" is in effect TPR at 0.5.
- BFree-Online (in the B-Free paper): 303 real and 641 fake social-network images.
- Treasure (Fleet, ICML 2026, arXiv 2606.31082): 64 generators including 20 commercial, about 360k
  images; HF `ThreeLiu/Treasure`, cc-by-nc-4.0, manual gating; only 37 generators are public. Not
  surveyed in depth: a Phase 2 candidate.
- NTIRE 2026 dataset: see the fusion section.

## Cross-benchmark evidence for open detectors

Only evaluations of released weights run by someone other than the method's authors, unless marked
"self". Source tags (T = table):

- **SF9**: So-Fake (arXiv 2505.18660v5) T9, accuracy (threshold not stated), released checkpoints
  run by the So-Fake authors; mean of 12 in-the-wild columns (one of them is B-Free's own
  BFree-Online, where B-Free scores 90.3).
- **BF5 / BF9**: B-Free (CVPR 2025) T5, balanced accuracy at 0.5, mean over its generators and
  WildRF / T9, unbiased GenImage AUC (balanced accuracy); methods with public code or models, run by
  the B-Free authors (GRIP, also the DMID lab).
- **DDA2**: DDA (NeurIPS 2025) T2, balanced accuracy at 0.5, official checkpoints, run by the DDA
  authors; JPEG q96 applied to the fakes of GenImage-style sets.
- **FDT2**: fuzzy-tree paper (arXiv 2603.28508) T-II, accuracy, official weights; mean over
  AIGIBench, GenImage, AIGCDet, WildRF, FakeBench, Chameleon / "robustness" (blur, JPEG, resize on
  AIGIBench-Dev).
- **SP1**: SPAI (CVPR 2025) T1, AUC mean over 13 generators incl. FLUX, Midjourney v6.1, DALL-E 3,
  Firefly; best of 25 checkpoints per method (flatters the baselines).
- **OOB3 / OOB4**: arXiv 2602.07814 T3 (mean accuracy at 0.5 over 12 datasets) / T4 (per dataset).
  Unreliable (duplicated columns, fabricated reference list): shown for completeness, never used to
  rank; OOB4 cells that merely repeat a neighbouring column are left out.
- **SS**: SynthScope wild table (UvA VISLab toolkit, `docs/WILD_BENCHMARKS.md` at `ff6747b`),
  balanced accuracy at 0.5, mean over six recent and in-the-wild sets (RealChain, EvalGEN,
  SynthWildX, WildRF, BFree-Online, RRDataset), published weights. Third-party, not peer reviewed;
  per-detector details on the family pages.
- **A26**: AIGI-26 T1, accuracy/AP of released weights on 240,540 images from 26 generators of
  2025-26.
- **Other**: DE24 = Deepfake-Eval-2024 T3 (AUC); CF2 = Community Forensics T2 (mAP on 21 held-out
  generators); SID = SIDBench T5/T6 (Synthbuster accuracy/AP, checkpoints as packaged by SIDBench,
  mostly ProGAN-trained); RtB10 =
  Raising the Bar T10 (AUC on images from X); OF3 = OpenFake T3 (AUC); RR2 = RRDataset T2
  (accuracy); AGB = AIGIBench README leaderboard (accuracy/AP over 25 subsets); MIR = MIRROR's
  numbers as cited by HEDGE T2/T3 (mean balanced accuracy, standard / in-the-wild; MIRROR's paper
  not opened).

### Table A: aggregate scores by evaluation source

| Detector | SF9 acc | BF5 bAcc | DDA2 bAcc | FDT2 acc mean / robust | SP1 AUC | OOB3 acc | A26 acc / AP | Other independent cells |
|---|---|---|---|---|---|---|---|---|
| CuRe | - | - | - | - | - | - | - | SS **90.0** (independence from the CuRe authors not established) |
| DDA | - | - | self 90.7 | **85.00** / 80.57 | - | - | - | SS 86.2; AGB 81.6 / 90.2 (official weights); MIR 92.1 / 84.4 |
| B-Free | **78.9** | self 96.3 | - | - | - | - | - | SS 85.9; MIR 92.8 / 87.4 |
| DRCT | 71.8 | - | 70.1 | 71.69 / 65.89 | - | 0.718-0.721 (CLIP); 0.514 (ConvNeXt) | - | OF3 0.616 (ConvNeXt); MIR 81.2 / 76.6 |
| Community Forensics | - | - | - | - | - | 0.780 | - | CF2 self 0.987 |
| D3 | - | - | - | 81.19 / **80.76** | - | - | - | - |
| RINE | - | 65.0 | - | - | **85.5** | - | - | BF9 95.0 (69.1); SID 60.26 acc |
| DMID (Corvi 2023) | - | 75.6 (same lab) | - | - | 83.5 | - | - | SID 50.22 / 50.63; BF9 93.2 (79.0) and RtB10 88.9 (same lab) |
| AlignedForensics | 45.3 | - | 75.0 | - | - | - | - | - |
| Effort | - | - | - | 74.42 / 73.51 | - | - | 47.6 / 45.8 | - |
| PatchCraft | - | - | - | 63.48 / 66.68 | 80.4 | 0.675 | - | SID 56.97 / 58.54 |
| AIDE | 54.8 | 53.2 | 54.1 | 73.18 / 70.41 | - | - | 49.7 / 51.0 | SS 58.4; MIR 73.3 / 59.8; QUORUM T4 AUC 0.42-0.63 (80 screenshots) |
| UnivFD | 56.8 | 62.4 | 56.3 | 65.52 / 57.90 | 67.3 | 0.407 | 52.9 / 53.7 | SS 51.1; DE24 0.56; CF2 0.592; SID 55.36 / 66.75; RtB10 46.5; MIR 65.6 / 52.4 |
| C2P-CLIP | 42.9 | 60.0 | 62.1 | - | - | - | - | RR2 58.58 (official weights); MIR 66.3 / 51.4 |
| NPR | 51.2 | 42.7 | 46.1 | 75.43 / 71.35 | 45.4 | - | 51.8 / 56.5 | SS 53.4; DE24 0.53; SID 45.87 / 36.83; MIR 65.6 / 54.2 |
| SAFE | 42.2 | - | 47.6 | - | - | 0.688 | 50.0 / 51.6 | SS 53.7; MIR 49.6 / 46.8 |
| FatFormer | 42.5 | 52.9 | 59.6 | - | - | - | - | - |
| LGrad | - | 54.4 | - | - | 65.9 | - | 49.9 / 48.4 | SID 44.35 / 47.36 |
| DIRE | - | 53.7 | - | - | 50.8 | - | - | - |
| CNNDetection | - | 50.0 | - | - | 55.5 | 0.375 | 52.8 / 59.2 | SS 50.2; CF2 0.537; SID 50.61 / 49.2; RtB10 41.5 |
| FreqNet | - | - | - | 65.64 / 66.75 | - | - | 55.4 / 57.1 | - |
| Zero-shot MLLMs | - | - | - | Qwen3-VL-8B 81.00 / 76.04; Qwen3-VL-32B 80.74 / 79.96 | - | - | - | RR2 GPT-4o 84.09; ITW-SM T4 Gemma 3 27B AUC 84.04; OF3 InternVL-3 0.629 |

Single-source or self-only detectors (not ranked): SPAI (SS 72.8; self AUC 91.0, SP1; its OOB4
cells repeat neighbouring columns); OmniAID v2 (SS 75.4); CO-SPY (SS 69.4; see `artifact.md`);
SynthScope's own frozen-DINOv3 linear probe (SS 64.4); DeFake 72.3, AntifakePrompt 71.3, CoDE 67.3,
LaDeDa 54.6 (BF5 only); DiffAIGD 77.99 / 83.03 (FDT2 only); MIRROR (self only, via HEDGE T2-T3);
Nonescape v0 (QUORUM T2 AUC 0.9567 on StyleGAN faces, T4 0.4620 on 80 screenshots); FeatDistill and
the NTIRE models (no test outside the challenge).

### Table B: per benchmark (released weights)

| Detector | Chameleon (acc unless noted) | WildRF: FB / Reddit / X, or mean | 2025-26 generators |
|---|---|---|---|
| CuRe | - | 95.9 bAcc [SS] | RealChain 79.7 bAcc, AUROC 85.5 [SS] |
| DDA | 84.82 [FDT2] | 84.74 [FDT2]; 90.2 bAcc [SS] | RealChain 67.2 bAcc, AUROC 75.0 [SS] |
| B-Free | 75.1 [SF9] | 94.7 / 85.5 / 97.1 [SF9]; 93.2 bAcc [SS] | RealChain 67.6 bAcc, AUROC 70.1 [SS] |
| DRCT | 56.6 [SF9]; 56.6 [DDA2]; 53.86 [FDT2]; 0.677-0.696 (CLIP) [OOB4] | 90.3 / 66.8 / 79.6 [SF9]; 50.6 [DDA2]; 53.46 [FDT2] | OpenFake AUC 0.616 (ConvNeXt) [OF3] |
| Community Forensics | 0.896 [OOB4] | - | Nano Banana 0.812, GPT-4o 1.000 [OOB4] |
| D3 | 65.93 [FDT2] | 63.27 [FDT2] | - |
| RINE | - | 52.8 / 67.7 / 56.0 [BF5] | - |
| DMID | - | 87.8 / 74.3 / 79.1 [BF5, same lab] | - |
| AlignedForensics | 65.3 [SF9]; 71.0 [DDA2] | 48.4 / 54.0 / 40.6 [SF9]; 80.1 [DDA2] | - |
| Effort | 52.42 [FDT2] | 67.24 [FDT2] | 47.6 / 45.8 acc/AP [A26] |
| PatchCraft | 58.08 [FDT2] | 65.16 [FDT2] | Nano Banana 0.497 [OOB4] |
| AIDE | 58.4 [SF9]; 63.1 [DDA2]; 62.61 [FDT2]; 0.632 (GenImage ckpt) [OOB4] | 61.6 / 66.3 / 52.5 [SF9]; 56.9 / 72.1 / 57.3 [BF5]; 58.4 [DDA2]; 67.28 [FDT2] | 49.7 / 51.0 [A26] |
| UnivFD | 57.2 [SF9]; 50.7 [DDA2]; 57.40 [FDT2] | 52.7 / 55.1 / 66.5 [SF9]; 48.8 / 59.5 / 56.0 [BF5]; 55.3 [DDA2]; 57.61 [FDT2] | 52.9 / 53.7 [A26] |
| C2P-CLIP | 57.6 [SF9]; 51.1 [DDA2] | 51.9 / 67.6 / 40.4 [SF9]; 59.6 [DDA2] | - |
| NPR | 55.2 [SF9]; 59.9 [DDA2]; 59.25 [FDT2] | 53.8 / 53.7 / 57.7 [SF9]; 50.0 / 78.3 / 51.8 [BF5]; 63.5 [DDA2]; 67.52 [FDT2] | 51.8 / 56.5 [A26] |
| SAFE | 56.8 [SF9]; 59.2 [DDA2]; 0.812 [OOB4] | 49.7 / 49.2 / 34.7 [SF9]; 57.2 [DDA2] | 50.0 / 51.6 [A26]; Nano Banana 0.538 [OOB4] |
| FatFormer | 57.8 [SF9]; 51.2 [DDA2] | 52.5 / 65.4 / 39.7 [SF9]; 58.9 [DDA2] | - |
| FreqNet | 58.78 [FDT2] | 59.09 [FDT2] | 55.4 / 57.1 [A26] |
| Qwen3-VL-8B (zero-shot) | 81.44 [FDT2] | 95.81 [FDT2] | - |

### Retrained protocols (context only: MPAID does not retrain)

- AIGIBench T3/T4 (Setting-II): mean accuracy/AP SAFE 79.9/82.6, AIDE 77.6/82.7, UnivFD 72.5/75.6,
  NPR 67.9/73.9, FreqNet 66.2/70.1, LGrad 62.9/66.6, CNNDetection 54.9/67.0. README (retrained):
  DGS-Net 82.3/87.8, FerretNet 79.4/85.8, LOTA 77.4/83.1, Effort 77.1/87.2, C2P-CLIP 71.8/82.2.
- Co-Spy-Bench T3 (self; DRCT-2M SD1.4): in-the-wild AP as listed in the benchmark section.
- RRDataset T2: best DRCT-ConvB 89.59; AIDE the most robust to re-digitization (76.04 on fakes);
  transmitted fakes NPR 28.08, FreqNet 4.47, SAFE 0.88.
- So-Fake T6 (fine-tuned on So-Fake-Set, tested on 2025-26 generators): Effort 65.5, FatFormer
  59.8, DDA 59.2, CNNSpot 54.2, UnivFD 48.6, C2P-CLIP 45.8; T10: Effort 65.5 -> 51.9 after
  cross-platform sharing chains.
- WildRF (LaDeDa T5, trained on WildRF Reddit): LaDeDa 85.7/93.7, NPR 81.9/91.6 accuracy/AP.
- ITW-SM T6 (DINOv2, LDM+TWIGMA, texture crop): RINE 98.23, SPAI 98.10, DMID 92.26, NPR 76.03 AUC.
- AIGI-26 T1 (retrained on 12,660 AIGI-26 images): AIDE 87.1/94.5, LTD 87.1/93.8, CNND 84.8/92.2,
  LaDeDa 83.1/90.1, IAPL 82.8/87.7, UnivFD 78.5/85.7, NPR 70.5/78.6, Effort 70.3/74.3.

### Reading the evidence

- **Strongest independent signal:** DDA (highest and most even accuracy across six benchmarks, FDT2;
  81.6/90.2 on AIGIBench with official weights, AGB; 86.2 in SS) and B-Free (best of nine released
  checkpoints on twelve in-the-wild columns, SF9; 85.9 in SS). Both fall to about 67 balanced
  accuracy on RealChain's 2025 generators (SS). CuRe leads SS (90.0; RealChain 79.7), but that is
  a single third-party source whose independence from the CuRe authors is not established.
- **Consistent but middling:** DRCT (about 70-72 in four sources; weak on Chameleon and OpenFake).
- **Good ranking, bad threshold:** RINE and DMID (AUC 83-95 in SP1 and BF9, balanced accuracy at 0.5
  far lower). A stacker that recalibrates them can use them.
- **Thin evidence:** Community Forensics (a third-party model card, see `artifact.md`, and the
  unreliable OOB), D3 (FDT2 only), Effort (good in FDT2, chance on AIGI-26), AlignedForensics (75.0
  in DDA2, 45.3 in SF9).
- **Near chance in the wild in most sources:** AIDE, UnivFD, NPR, C2P-CLIP, SAFE, FatFormer, LGrad,
  DIRE, CNNDetection, FreqNet.
- **Different family worth a pass:** zero-shot MLLMs (Qwen3-VL-8B 81.00 mean and 95.81 on WildRF,
  FDT2; GPT-4o 84.09 on RRDataset).
- Every cell above uses different data, metrics and thresholds; compare within a column, not across.

## Implications for MPAID

### Fusion design

- **Stacker.** Keep logistic regression on clipped per-pass logits plus one missingness indicator
  per correlated group, fitted on `calib` only. In every fusion PR, report two controls: the mean of
  calibrated logits, and the best single pass with its own Platt calibration (QUORUM). Try gradient
  boosting or trees only through the gate; expect about one point (QUORUM T11, FDT2, HEDGE T5).
- **Failure handling outside the model.** Abstain with a typed reason (the pass contract already
  allows it), never 0.0; turn NaN or inf outputs into abstentions with reason "non-finite output";
  apply the quorum rule before the stacker; all-missing -> inconclusive; a single survivor is shown
  as evidence but cannot decide "AI" alone. Unit tests from QUORUM T6 and T8: 1x1 px, 4096x3,
  zero-byte, corrupt CRC, text saved as `.jpg`, plus all-NaN, all-zero and mean-filled score rows.
- **Correlation.** Group passes by backbone and preprocessing; measure score correlation on `calib`;
  one quorum vote per group; drop members with no leave-one-out contribution on `val` (QUORUM T12).
- **Calibration.** Per-pass temperature/Platt or isotonic on `calib`; consider quality covariates
  (estimated JPEG quality, resolution, an IQA score) as QuAD suggests; tri-state thresholds from the
  target FPR on real images; report precision at an assumed prevalence (QUORUM T14).
- **Preprocessing, TTA and crops.** Each pass reproduces its detector's own preprocessing
  (AIGIBench T6, ITW-SM T5); avoid resizing for low-level passes. Flip TTA is cheap and common in
  NTIRE, but no isolated gain is published; texture or multi-crop for CLIP/DINO passes is a gated
  experiment, not a default.
- **mps.** Add a CPU-vs-mps parity test (a few images, tolerance on logits) for every pass, after
  the all-NaN AIDE case on MPS (QUORUM, PyTorch 2.7.1; MPAID uses 2.15, but the test is cheap).

### Splits and tracks

- `val` and `test_sealed` need 2025-26 generators, where released detectors fail: AIGI-26, OpenFake
  v2, So-Fake-OOD, NTIRE 2026 public splits, Treasure. Their licenses (NC, gated, research-only)
  are Phase 2 decisions.
- The robust track should mimic NTIRE (1-5 chained operations from about 36 types, including neural
  codecs, JPEG 2000, pixelation, CLAHE, perspective and watermark insertion) plus real platform
  chains (RRDataset, TrueFake; Facebook is the most damaging), screenshots (QUORUM Corpus B) and
  near-duplicate trees (AncesTree).
- Report AUC and TPR@1%FPR with bootstrap CIs; show accuracy at 0.5 only next to them. Set minimum
  slice sizes: an 80-image slice cannot separate any model from chance.
- The clean-normalized track and the leakage test (PLAN 4.4) are backed by Fake or JPEG, QUORUM T5
  and the NPR GenImage swing (93.71 vs 51.5); DDA's JPEG q96 re-encoding of fakes is a concrete
  recipe to test.
- Contamination ledger: HEDGE, TeleAI and Shallow Real trained on Chameleon, GenImage, AIGIBench,
  So-Fake or Community Forensics; Community Forensics is trained on its own data. Keep zero-shot and
  in-domain numbers in separate tables (QUORUM).

### Which detectors to prioritize

The ranked list is in [`top15.md`](top15.md), and each family page owns its detectors' verdicts.
What this page's evidence adds:

1. CuRe, DDA and B-Free (`vfm.md`) have the best third-party in-the-wild numbers (SS, FDT2, SF9),
   and all three drop on RealChain's 2025 generators. B-Free's code and weights are under the GRIP
   non-profit licence: flagged non-commercial and fetched at install time.
2. Community Forensics (`artifact.md`): already planned, MIT, safetensors; thinly evidenced.
3. RINE and DMID rank well but threshold badly on older sets (BF9, SP1). DMID reaches only AUC
   0.487 on OpenFake (`frequency.md`: skip), so recalibration does not rescue it on 2025-26
   generators; RINE stays a cheap reference baseline (`vfm.md`).
4. A zero-shot MLLM pass for the `deep` profile: the most uncorrelated family with independent
   support (FDT2). Qwen3-VL-8B needs roughly 16-17 GB in bf16, too much for one backbone on 24 GB,
   so it runs 8-bit on MLX (`mllm.md`).
5. DINOv3-based released detectors (SimLBR, FiSeR, RA-Det; `vfm.md`): the NTIRE recipe, but no
   independent numbers yet, and a frozen-DINOv3 probe averaged only 64.4 in SS: measure on `val`.
6. DRCT: middling but consistent (`vfm.md`: maybe; no LICENSE file, so flagged and fetched).
7. AIDE: keep as a cheap reference baseline; do not expect it to pass the gate as a fusion member.

## Open questions

- Can MPAID fit its stacker on data whose terms say "evaluation only" (Deepfake-Eval-2024) or
  "research and educational use only, no redistribution" (NTIRE 2026)? Fitting a calibrator may
  count as training: my decision, before Phase 3.
- Downloads above 20 GB need approval: AIGI-26 (over 200 GB, gated, no license yet), RRDataset test
  (20.1 GB), OpenFake, So-Fake-OOD, NTIRE splits.
- Nearly every benchmark is NC or research-only: usable for evaluation, but none can go into the
  bundled smoke subset, which is redistributed.
- External evidence is mostly accuracy or balanced accuracy at 0.5, so MPAID's TPR@1%FPR will not be
  comparable with published numbers. Accept and say so in the README?
- Quality-aware calibration needs an IQA model (license to check) or a JPEG-quality estimator
  (classic forensics); and a near-duplicate pass would need the network (online plugin, off by
  default). In scope?
- The weights licenses of DDA, B-Free, DRCT, RINE and Community Forensics are on the family pages.
  Not verified: MIRROR's own tables (HEDGE copied them) and whether any NTIRE top-five team will
  release weights.
