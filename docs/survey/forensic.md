# Classic and camera-pipeline forensics (`forensic`)

_Surveyed 2026-12-04. Links opened and licenses read on that date; commits are the default-branch
HEAD when checked._

**Role in MPAID.** Classic forensics give cheap, interpretable but weak cues: JPEG file structure,
compression history, noise statistics and camera traces. In MPAID they should enter the fusion as
low-weight features and fill the evidence report, never decide a verdict alone. They have a second
role that matters as much: the same cues are the shortcuts (camera JPEGs versus PNG fakes) that the
leakage test of `docs/PLAN.md` section 4.4 must rule out, so they double as benchmark auditors.

**Bottom line.**

- File-level JPEG cues (quantization tables, header structure, EXIF thumbnail, JPEG dimples) exist
  only on the `with-metadata` track. Build them as one small own-code pass on Pillow/jpegio that
  abstains elsewhere. They can support "last written by a camera" (real-side) evidence, never "AI".
- On the pixels-only tracks the file is gone but the compression history survives in the decoded
  pixels (8x8 grid, double quantization). Re-encoding turns camera JPEGs into double-compressed
  images and PNG-born fakes into single-compressed ones. Use these cues inside the leakage test,
  not as a detection pass.
- No released forensic model is a credible detector of fully generated images. TruFor's authors
  write that "it cannot detect fully generated images"; Noiseprint, TruFor and CAT-Net are
  non-commercial and target local edits (MPAID's secondary scope).
- The only released learned camera-trace detector built for this task is SDAIE (TPAMI 2026,
  EXIF-supervised residual features). Its repo has no license and no independent evaluation exists:
  ask the authors before anything else.
- PRNU needs reference fingerprints; CFA, chromatic-aberration and ELA cues do not survive resizing
  and recompression; for the 2026 CFA-guided detector (DCCT) and Light2Lie (reflectance) I found
  no code.
- Toolkits: pyIFD (Apache-2.0, though four of its ports derive from GPL-3.0 code) and photoholmes
  (Apache-2.0 base, but several bundled methods are non-commercial, GPL or AGPL) are usable
  references; Sherloq and JPEGsnoop are GPL, inspiration only.

## Summary

| Candidate | Venue | Code | Weights | License (code / weights) | 24 GB mps | Verdict (G/D/E) |
|---|---|---|---|---|---|---|
| JPEG file structure (quant. tables, header, dimples) | TIFS 2011, WIFS 2017 (+ refs) | own, on Pillow/jpegio | none | own Apache-2.0; jpegio Apache-2.0 / n.a. | CPU, ms | try, with-metadata only (1/5/2) |
| Compression history from pixels (grid, double JPEG) | IPOL 2021, TIFS 2012 | pyIFD; ZERO | none | pyIFD Apache-2.0 (4 ports from GPL code); ZERO AGPL-3.0 / n.a. | CPU | try as leakage auditor, not a pass (1/5/2) |
| SDAIE (camera-metadata self-supervision) | TPAMI 2026 | Ekko-zn/SDAIE | Google Drive, .pth | none (all rights reserved) / none stated | tiny CNN, CPU | maybe, no license (2/4/3) |
| EXIF as Language | CVPR 2023 | hellomuffin/exif-as-language | Google Drive, .pth | MIT / none stated (YFCC100M) | RN50 + DistilBERT, mps | maybe (1/4/3) |
| Noise residual and noise-level statistics | TIFS 2012, J. Imaging 2021 | own; Noisesniffer | none | own; Noisesniffer GPL-3.0 | CPU | maybe (1/3/2) |
| Noiseprint, Noiseprint++, TruFor | TIFS 2020, CVPR 2023 | grip-unina | repo; grip.unina.it zip | GRIP non-profit (NC, custom) both | SegFormer-B2 | skip for v1 (1/3/3) |
| Projective geometry ("Shadows don't lie") | CVPR 2024 | hanlinm2/projective-geometry | Google Drive, .pt/.pth | MIT / none stated | 3 extra models, deep | maybe later (2/5/4) |
| PRNU (prnu-python) | TIFS 2006, 2008 | polimi-ispl/prnu-python | n.a. | MIT | CPU | skip: needs reference cameras |
| CFA, chromatic aberration, ELA, JPEG ghosts | TSP 2005, MM&Sec 2006, TIFS 2009 | pyIFD, Sherloq | n.a. | mixed | CPU | skip (explanations only) |
| photoholmes (toolkit) | MTAP 2025 | photoholmes/photoholmes | per method | Apache-2.0 base; per-method NC/GPL/AGPL | warns about mps | reference only |
| Sherloq (toolkit) | - | GuidoBartoli/sherloq | - | GPL-3.0 | GUI | inspiration only |

## Candidates

### JPEG file structure: quantization tables, header signature, dimples (own pass)

- **Idea.** Read the original file's JPEG structure: luminance and chroma quantization tables
  (standard IJG tables scaled to a quality, or vendor-specific tables), chroma subsampling, Huffman
  tables, baseline or progressive coding, marker order, the EXIF thumbnail and its own tables. Kee,
  Johnson and Farid (TIFS 2011) showed that such a "header signature" points to the camera model or
  the software that last saved the file; Kornblum (2008) used quantization tables to flag software
  re-saves; Mullan et al. (2019) studied smartphones; Agarwal and Farid (WIFS 2017) describe a
  periodic 8x8 "dimple" that some camera JPEG encoders leave through their rounding.
- **Reported results.** Camera and software identification only; nobody reports AI-image detection
  numbers for these cues. I could not read the full texts of Kee 2011 and the dimples paper, so
  their prevalence figures are unverified.
- **Unseen generators and degradations.** The cue describes the encoder, not the generator. A
  camera-specific table, a consistent thumbnail or dimples are evidence that a camera wrote the
  file; a standard libjpeg table proves nothing, because AI services, social platforms and editors
  all use software encoders. The cue exists only on the `with-metadata` track: on
  `pixels-only/clean` the normalization rewrites the file, and `pixels-only/robust` rewrites it
  again. Headers can be transplanted, so a match is weak evidence even there.
- **Code and weights.** No ready-made code for this use. Building blocks: Pillow exposes
  `Image.quantization`; [jpegio](https://github.com/dwgoon/jpegio) at `3c01f15` (2026-07-04) reads
  tables and DCT coefficients; [jpeglib](https://github.com/martinbenes1996/jpeglib) at `039804f`
  (2025-09-18) wraps several libjpeg versions. The missing piece is a camera-signature database:
  [JPEGsnoop](https://github.com/ImpulseAdventure/JPEGsnoop) at `9732ee0` (2018-07-19) ships one but
  is GPL-2.0; I found no public copy of Kee et al.'s database.
- **License.** Own code would be Apache-2.0. jpegio Apache-2.0; jpeglib MPL-2.0 (weak, file-level
  copyleft); JPEGsnoop GPL-2.0 (copyleft, inspiration only). Pillow's license not re-checked here.
- **Compute.** CPU, milliseconds per file. Profile: fast.
- **Verdict.** try, on the `with-metadata` track only, as a low-weight real-side cue and as evidence
  text ("quantization tables equal libjpeg quality 92; no camera thumbnail"). It must abstain on the
  pixels-only tracks and never feed the pixels-only fusion. Share the parser with the provenance
  pass. G/D/E = 1/5/2.
- **Registry.** papers `kee-jpeg-headers-2011`, `kornblum-quantization-tables-2008`,
  `mullan-jpeg-headers-smartphones-2019`, `jpeg-dimples-2017`; repos `gh-dwgoon-jpegio`,
  `gh-martinbenes1996-jpeglib`, `gh-impulseadventure-jpegsnoop`.

### Compression history from pixels: JPEG grid and double quantization (leakage auditor)

- **Idea.** A decoded JPEG keeps its history in the pixels: an 8x8 blocking grid (ZERO votes for the
  grid origin by counting zero DCT coefficients), periodic DCT-histogram artifacts when it is
  compressed again on the same grid (aligned double JPEG) or on a shifted grid (non-aligned; both
  modelled by Bianchi and Piva, TIFS 2012), and an estimable previous quantizer (Fan and de Queiroz,
  TIP 2003). JPEG ghosts (Farid, TIFS 2009) are a visual variant. In the MKLab toolbox the
  block-grained aligned/non-aligned method is called "NADQ".
- **Reported results.** JPEG-history estimation and splice localization only (TIFS 2012, IPOL 2021);
  no AI-image detection numbers.
- **Unseen generators and degradations.** This is the trap for MPAID. The clean track re-encodes
  both classes, but a camera JPEG then becomes double-compressed while a PNG-born fake is compressed
  once; these detectors, and any learned high-frequency detector, can see the difference. "Fake or
  JPEG?" (ECCV 2024 Workshops) found that GenImage's real images are mostly JPEG at quality 96 while
  its fakes are uncompressed, that detectors learn the compression, and that removing the JPEG and
  size biases raised cross-generator accuracy by more than 11 points for ResNet-50 and Swin-T. On
  the robust track, random recompression only partly masks the history.
- **Code and weights.** [pyIFD](https://github.com/EldritchJS/pyIFD) at `02ec0d5` (2022-01-21):
  Python ports of ADQ1-3, NADQ, BLK, CAGI, CFA1, DCT, ELA, GHOST and NOI1/2/4/5 from the [MKLab
  image-forensics toolbox](https://github.com/MKLab-ITI/image-forensics) (`90db8b9`, 2019-06-26).
  [ZERO](https://github.com/tinankh/ZERO) at `f0fd24d` (2022-10-25), C code; photoholmes also wraps
  ZERO and DQ. No weights.
- **License.** pyIFD is Apache-2.0, but the upstream MKLab toolbox has no top-level LICENSE and
  licenses each algorithm separately: ADQ1, ADQ3, BLK, CAGI, CFA2, CFA3, DCT, ELA, GHO and
  NOI1/2/5 carry Apache-2.0, while ADQ2, CFA1, NADQ and NOI4 ship the GPL-3.0 text. pyIFD's ports of
  those four are therefore doubtful: reimplement them from the papers instead of vendoring. ZERO is
  AGPL-3.0 (copyleft): reimplement from the IPOL article instead of vendoring.
- **Compute.** CPU; numpy-level cost, roughly linear in pixels (not measured). Profile: fast.
- **Verdict.** try, as a Phase 2 leakage auditor, not as a detection pass: add grid strength,
  estimated previous quality and double-quantization scores to the file-level leakage classifier and
  run it on the clean and robust tracks. If these features separate real from AI above chance, the
  normalization leaks. As a pass it would only learn the datasets' format bias. G/D/E = 1/5/2.
- **Registry.** papers `fan-jpeg-history-2003`, `bianchi-block-grained-2012`,
  `bianchi-nonaligned-djpeg-2012`, `zero-jpeg-grid-2021`, `jpeg-ghosts-2009`, `fake-or-jpeg-2024`;
  repos `gh-eldritchjs-pyifd`, `gh-mklab-iti-image-forensics`, `gh-tinankh-zero`.

### SDAIE: self-supervised AI-image detection from camera metadata (TPAMI 2026)

- **Idea.** A small residual network is pretrained on 0.93M YFCC100M photographs only: from 64x64
  scrambled patches after SRM high-pass filtering (covariance pooling, small transformer), it
  classifies categorical EXIF tags (make, model, scene type) and ranks ordinal ones (focal length,
  aperture). One-class SDAIE fits a Gaussian mixture on features of 10k ImageNet/LSUN photos and
  flags low-likelihood images; the binary variant (SDAIE-dagger in the paper) is trained on the
  CNNDetection ProGAN set with the pretext network as a regularizer.
- **Reported results.** Self-reported, Acc/mAP (Tables III-IV): one-class 89.3/96.2 averaged over 9
  diffusion test sets (ADM, Glide, Midjourney, SD1.4, SD1.5, VQDM, Wukong, DALLE2, SDXL) and
  71.7/83.8 over 8 GAN sets; binary 94.8/99.2 and 93.7/98.1. Table V (FLUX.1, FLUX.1-Kontext,
  SD-3.5-Turbo, Qwen-Image, Midjourney, Tongyi, Lummi; accuracy, apparently on fakes only): binary
  94.8 versus 84.2 for NPR. Baselines were retrained by the authors on the same ProGAN set.
- **Unseen generators and degradations.** No independent evaluation found. Self-reported robustness
  with augmentation (Table IX): 94.3 Acc clean, 78.5 under JPEG, 76.7 under blur, 79.5 under
  downsampling, so the residual cue weakens on the robust track. Smartphone computational
  photography (MPAID's hard negatives) is untested.
- **Code and weights.** [Ekko-zn/SDAIE](https://github.com/Ekko-zn/SDAIE) at `532f0fe` (2026-03-15),
  training and evaluation scripts (`MZMMSEC/SDAIE` is a fork). Weights on
  [Google Drive](https://drive.google.com/drive/folders/10cMAWnlo6SFLdp5gR3ykiQHwRRbOJlT-):
  `backbone/pretrained.pth` and `bc/pretrained.pth` (pickle; sizes not shown). The one-class GMM is
  not shipped: `oc_main.py` fits it with scikit-learn and pickles it.
- **License.** Code: no LICENSE file, so all rights reserved. Weights: no license stated. The binary
  model saw the CNNDetection ProGAN set (that repo is CC BY-NC-SA 4.0); the pretext model saw
  YFCC100M images. Flags: no license; non-commercial training data.
- **Compute.** 30 SRM filters, eleven 32-channel conv blocks, covariance pooling and a small
  transformer on non-overlapping 64x64 patches: CPU-friendly (parameter count not stated). Scripts
  hard-code `device = 'cuda'` and `.cuda()`; easy to patch. Profile: fast.
- **Verdict.** maybe, flagged (no license). It is the only released detector
  whose signal is camera-likeness learned from real photos, so it would add a genuinely different
  feature to the fusion, and its one-class form needs no fakes (but a fitted GMM). G/D/E = 2/4/3.
- **Registry.** papers `sdaie-2026`; repos `gh-ekko-zn-sdaie`.

### EXIF as Language (CVPR 2023)

- **Idea.** A CLIP-style contrastive model aligns image patches (ResNet-50, 124-pixel crops) with
  their EXIF metadata written out as text (DistilBERT). The paper uses the embedding for zero-shot
  splice detection by clustering patch embeddings inside one image, and for linear probes on
  low-level camera properties.
- **Reported results.** Self-reported splice detection and localization on CASIA, Columbia, DSO,
  In-the-Wild, Realistic Tampering and Scene Completion; nothing on fully generated images.
- **Unseen generators and degradations.** Not evaluated on AI images by anyone I found. A fully
  generated image is internally consistent, so the zero-shot splice mode does not apply; the
  embedding could feed a tiny head (rule 12) or an image-to-"typical camera EXIF" similarity, both
  untested.
- **Code and weights.**
  [hellomuffin/exif-as-language](https://github.com/hellomuffin/exif-as-language) at `6706f0d`
  (2023-11-03), inference and training code. Weights on [Google
  Drive](https://drive.google.com/drive/folders/1V9g3I2SoQtjAUz71hZeMutqoGpUiPl3u):
  `wrapper_75_new.pth` (pickle; size not shown), trained on a 1.5M YFCC100M subset. Also wrapped by
  photoholmes.
- **License.** Code MIT (LICENSE read). Weights: no separate license; YFCC100M terms apply.
- **Compute.** ResNet-50 image tower plus a DistilBERT text tower (about 25M + 66M parameters);
  device falls back to CPU automatically. Profile: fast to standard.
- **Verdict.** maybe, as a camera-trace embedding for the edited-image track or a last-resort tiny
  head; no evidence for fully generated images. G/D/E = 1/4/3.
- **Registry.** papers `exif-as-language-2023`, `selfconsistency-2018`; repos
  `gh-hellomuffin-exif-as-language`, `gh-minyoungg-selfconsistency`.

### Noise residual and noise-level statistics (SRM, Noisesniffer)

- **Idea.** Camera images carry signal-dependent sensor noise with a characteristic noise level
  function; generators produce smoother or differently structured residuals. Cheap features:
  SRM rich-model residual statistics (Fridrich and Kodovsky, TIFS 2012), block noise-level estimates
  and their spatial consistency (Noisesniffer, J. Imaging 2021; refined in IPOL 2024).
- **Reported results.** For steganalysis and splice localization; no AI-image numbers for the
  handcrafted versions. Learned residual detectors (NPR, AIDE's SRM branch) belong to the `artifact`
  survey.
- **Unseen generators and degradations.** Fragile: JPEG, resizing and denoising rewrite the noise,
  and smartphone pipelines denoise real photos (hard negatives). Likely useful only on the clean
  track, and then only as a weak fusion feature.
- **Code and weights.** Own code (numpy/scipy; scikit-image has a wavelet noise estimator).
  Noisesniffer ships inside photoholmes. No weights.
- **License.** Own code Apache-2.0; photoholmes' Noisesniffer folder is GPL-3.0 (copyleft).
- **Compute.** CPU, sub-second. Profile: fast.
- **Verdict.** maybe, after the core passes exist: a handcrafted score needs a calibration fitted on
  `calib` before it can return P(AI) (see open questions). G/D/E = 1/3/2.
- **Registry.** papers `srm-rich-models-2012`, `noisesniffer-2021`.

### Noiseprint, Noiseprint++ and TruFor (TIFS 2020, CVPR 2023)

- **Idea.** Noiseprint is a CNN camera-model fingerprint learned from real images only; Noiseprint++
  extends it, and TruFor fuses it with RGB (SegFormer-B2) to output a localization map, a
  reliability map and a whole-image integrity score.
- **Reported results.** Self-reported localization and detection of manipulated images (CASIA,
  Columbia, DSO-1, NIST16, CocoGlide, OpenForensics). The TruFor paper lists as a limitation that
  "it cannot detect fully generated images".
- **Unseen generators and degradations.** Independent: OpenSDI (arXiv 2503.19653) retrained TruFor
  and CAT-Net on SD1.5 global and local edits; image-level F1 averaged 0.586 and 0.656 and fell on
  Flux.1 (0.491 and 0.227). No benchmark ran the released models on fully generated images.
- **Code and weights.** [grip-unina/TruFor](https://github.com/grip-unina/TruFor) at `ae54475`
  (2025-05-29): test and training code; Noiseprint++ weights in the repo (`noiseprint++.th`, 2.3 MB,
  pickle), TruFor weights in
  [TruFor_weights.zip](https://www.grip.unina.it/download/prog/TruFor/TruFor_weights.zip).
  [grip-unina/noiseprint](https://github.com/grip-unina/noiseprint) at `c06034e` (2026-03-27):
  TensorFlow 1.2 code with per-JPEG-quality checkpoints in the repo.
- **License.** Code and weights: GRIP-UNINA license, "informational and nonprofit purposes" only
  (non-commercial, custom). TruFor's training lists include compRAISE, i.e. RAISE images, which are
  also Synthbuster's real set (contamination flag).
- **Compute.** SegFormer-B2 dual stream at full resolution; CPU mode exists (`-gpu -1`). Noiseprint
  needs TensorFlow 1.x (obsolete). Profile: standard.
- **Verdict.** skip for v1; revisit for the edited-image track, under the non-commercial flag.
  G/D/E = 1/3/3.
- **Registry.** papers `noiseprint-2020`, `trufor-2023`; repos `gh-grip-unina-trufor`,
  `gh-grip-unina-noiseprint`.

### Projective geometry: "Shadows Don't Lie and Lines Can't Bend!" (CVPR 2024)

- **Idea.** Three classifiers see only derived geometry, never pixels: perspective fields, detected
  line segments, and object-shadow relations. Generated images break projective constraints.
- **Reported results.** Self-reported on 256x256 Kandinsky-generated indoor/outdoor images that were
  "prequalified" to fool signal-based detectors; the geometry classifiers beat local-signal
  detectors there (numbers not re-checked).
- **Unseen generators and degradations.** No independent evaluation found. Geometry should survive
  JPEG and resizing far better than pixel statistics, which is the attraction; but training covered
  one generator at 256 pixels, and the cue only applies to scenes with lines, perspective or
  shadows.
- **Code and weights.**
  [hanlinm2/projective-geometry](https://github.com/hanlinm2/projective-geometry) at `19ec652`
  (2024-06-19), train and test code. Weights on Google Drive (`Lines_*.pt`, `ShadowObject_*.pth`,
  `Fields_*.pt`; pickle); datasets on Hugging Face (`amitabh3/Projective-Geometry`). The repo also
  contains `.pkl` file lists: never unpickle them.
- **License.** Code MIT (LICENSE read). Weights: none stated. Upstream models (perspective-field,
  line and shadow detectors) carry their own licenses, unchecked.
- **Compute.** Several upstream networks plus three classifiers per image. Profile: deep.
- **Verdict.** maybe later: a physics-type cue nearly uncorrelated with everything else, but
  unproven beyond one generator and expensive to assemble. G/D/E = 2/5/4.
- **Registry.** papers `projective-geometry-2024`; repos `gh-hanlinm2-projective-geometry`.

### PRNU sensor fingerprints

- **Idea.** Photo-response non-uniformity is a per-sensor fingerprint (Lukas et al. 2006; Chen et
  al. 2008). Matching needs a reference fingerprint estimated from many images of the same camera.
- **Reported results.** Camera identification and integrity checks with references; no
  reference-free single-image AI detector found. A 2026 DFRWS paper (Klier and Baier) studies how AI
  images affect reference-based camera identification, not detection without references.
- **Unseen generators and degradations.** Not applicable without references; single-image PRNU is a
  very weak signal that JPEG and resizing destroy.
- **Code and weights.** [polimi-ispl/prnu-python](https://github.com/polimi-ispl/prnu-python) at
  `91e1585` (2023-02-02).
- **License.** MIT (LICENSE read).
- **Compute.** CPU. Profile: fast.
- **Verdict.** skip for detection; keep in mind for a future "claimed camera" check when a user
  supplies reference images. G/D/E = 1/4/3.
- **Registry.** papers `prnu-lukas-2006`, `prnu-chen-2008`; repos `gh-polimi-ispl-prnu-python`.

### CFA and demosaicing, chromatic aberration, ELA and JPEG ghosts

- **Idea.** Demosaicing leaves periodic inter-channel correlations (Popescu and Farid, TSP 2005;
  Bammey et al.'s self-supervised Adaptive CFA Net, CVPR 2020); lenses leave lateral chromatic
  aberration (Johnson and Farid, MM&Sec 2006); ELA and JPEG ghosts visualise recompression
  differences.
- **Reported results.** Forgery localization on uncompressed or lightly compressed camera images.
  DCCT (arXiv 2601.22778, 2026) learns CFA-guided colour correlations for AI-image detection and
  reports state-of-the-art generalization over 20+ unseen generators, self-reported, no code.
- **Unseen generators and degradations.** CFA traces vanish under resizing and moderate JPEG, so
  most web photos lack them; their absence is therefore no evidence of synthesis. ELA is unreliable
  even for edits.
- **Code and weights.** pyIFD (CFA1, ELA, GHOST); Sherloq (ELA, ghosts, noise); qbammey's
  [adaptive_cfa_forensics](https://github.com/qbammey/adaptive_cfa_forensics) at `310ceeb`
  (2020-06-14); no chromatic-aberration detector for AI images found.
- **License.** pyIFD Apache-2.0, but its CFA1 port derives from GPL-3.0 code (see above); Sherloq
  GPL-3.0; adaptive_cfa_forensics has no LICENSE file (all rights reserved).
- **Compute.** CPU. Profile: fast.
- **Verdict.** skip as passes; ELA/ghost maps may appear in the evidence report for edited images
  only, labelled as non-diagnostic. Watch DCCT for a code release. G/D/E = 1/3/3.
- **Registry.** papers `cfa-popescu-farid-2005`, `adaptive-cfa-net-2020`, `dcct-2026`,
  `chromatic-aberration-2006`; repos `gh-qbammey-adaptive-cfa-forensics`.

### Toolkits: photoholmes, Sherloq

- **Idea.** photoholmes (Multimedia Tools and Applications 2025) is a Python library and benchmark
  harness for forgery detection with Adaptive CFA Net, CAT-Net, DQ, EXIF as Language, FOCAL,
  Noisesniffer, PSCC-Net, Splicebuster, TruFor and ZERO, plus a CLI that downloads weights. Sherloq
  is a PySide GUI with EXIF dump, thumbnail analysis, quality estimation, ELA, JPEG ghost maps,
  noise separation, PRNU identification and frequency split.
- **Reported results.** Toolkits; the photoholmes paper benchmarks the methods on forgery datasets.
- **Unseen generators and degradations.** Not designed for fully generated images. photoholmes'
  README warns that `mps` "produces different outputs" for some methods.
- **Code and weights.** [photoholmes/photoholmes](https://github.com/photoholmes/photoholmes) at
  `223762c` (2025-02-03); [GuidoBartoli/sherloq](https://github.com/GuidoBartoli/sherloq) at
  `3fe95fc` (2026-07-16).
- **License.** photoholmes: Apache-2.0 base, but per-method LICENSE files: CAT-Net research-only
  (non-commercial), TruFor and Splicebuster GRIP non-profit, Noisesniffer GPL-3.0, ZERO AGPL-3.0,
  EXIF as Language/FOCAL/PSCC-Net MIT, Adaptive CFA Net and DQ without a method-level license file.
  Sherloq: GPL-3.0.
- **Compute.** CPU or GPU per method.
- **Verdict.** photoholmes: reference implementation for the edited-image track and a source of
  test cases; vendor only the MIT/Apache parts. Sherloq: inspiration only (GPL). No G/D/E.
- **Registry.** papers `photoholmes-2025`; repos `gh-photoholmes-photoholmes`,
  `gh-guidobartoli-sherloq`.

### Analyses that should shape the leakage test (no pass)

- **Idea.** "Fake or JPEG?" (ECCV 2024 Workshops) documents JPEG and size biases in GenImage.
  "Processing and acquisition traces in visual encoders" (ICCV 2025) shows that CLIP-like encoders
  encode JPEG quality and camera model; "Invisible Shortcuts" (arXiv 2608.05424, ECCV 2026 per the
  authors) argues that this metadata sensitivity partly explains why some encoders detect generated
  images. "Is JPEG AI going to change image forensics?" (ICCV 2025 Workshops) finds that detectors
  label JPEG-AI-compressed real photos as synthetic.
- **Reported results.** See the notes in the registry entries.
- **Unseen generators and degradations.** Together they say that a detector's apparent skill can
  come from compression and camera traces rather than generation traces, and that neural-codec
  photos are a coming hard negative.
- **Code and weights.** Not needed. Both encoder-trace papers share
  [ryan-caesar-ramos/visual-encoder-traces](https://github.com/ryan-caesar-ramos/visual-encoder-traces).
- **License.** visual-encoder-traces: MIT (GitHub metadata, not read); otherwise n.a.
- **Compute.** n.a.
- **Verdict.** use in Phase 2 design: match compression histories across classes, add JPEG-AI and
  VAE-round-tripped real photos as hard negatives, and report per-real-source FPR. No G/D/E.
- **Registry.** papers `fake-or-jpeg-2024`, `visual-encoder-traces-2025`,
  `invisible-shortcuts-2026`, `jpeg-ai-forensics-2025`.

## Not pursued

- Forensic Self-Descriptions (CVPR 2025), https://arxiv.org/abs/2503.21003: residual-based,
  real-only zero-shot detector; belongs to the `zero_shot` survey (code not found by me).
- RAW-RGB alignment zero-shot detector (CVPR 2026): `zero_shot` survey.
- DCCT, "Color Matters" (arXiv 2601.22778): no code or weights found (checked the paper and the
  authors' GitHub accounts).
- Light2Lie (NDSS 2026),
  https://www.ndss-symposium.org/ndss-paper/light2lie-detecting-deepfake-images-using-physical-reflectance-laws/:
  reflectance-physics cue, "up to 74% precision"; no code found.
- NIRNet, "Revealing the Implicit Noise-based Imprint of Generative Models" (arXiv 2503.09314): no
  code link.
- MCAN, "Aggregating Diverse Cue Experts for AI-Generated Image Detection" (AAAI 2026, arXiv
  2601.08790): includes a chromaticity cue; no code found.
- CAT-Net (IJCV 2022), https://github.com/mjkwon2021/CAT-Net: JPEG-artifact splice localization;
  research-only license; edited images only.
- Self-consistency (ECCV 2018), https://github.com/minyoungg/selfconsistency: EXIF-consistency
  splice detection, TensorFlow 1; superseded by EXIF as Language; edited images only.
- AIGFD_EXIF (ICASSP 2025) and BLADES (ICCV 2025): EXIF-pretext detectors for faces only.
- ISPCloak (arXiv 2607.21897): an attack on camera-pipeline cues (it shows they can be spoofed);
  not a detector.
- Error level analysis as a verdict: unreliable; at most a display aid for edits.

## Open questions

- **Clean-track normalization (harness, rule 2).** Re-encoding both classes leaves camera JPEGs
  double-compressed and PNG fakes single-compressed. Decided on 2026-12-07: both classes are
  compressed once at JPEG quality 75, then center-cropped and downscaled to 256 x 256 (by at least
  8/9) before one JPEG at quality 90 (`docs/PLAN.md` §4.4). The quality-75 step came from the
  leakage test, whose compression-history features (previous section) still saw a real photo's
  low-quality JPEG past through the downscale (`docs/datasets/leakage.md`).
- **Handcrafted scores in the fusion.** Can a forensic pass return an uncalibrated score that the
  stacker calibrates on `calib`, or must each pass return P(AI) from its own calibration fitted on
  `calib`? This decides whether noise and JPEG features are worth building.
- **SDAIE license.** Decided on 2026-12-04: used without asking the authors, flagged (no license).
  Whether a fitted one-class GMM may be shared is still open.
- **Non-commercial forensic weights (TruFor, Noiseprint, CAT-Net).** Decided on 2026-12-04: allowed,
  flagged, for the future edited-image track.
- **Camera-signature database.** A with-metadata JPEG pass is only as good as its table of camera
  quantization tables. Is building one from public, permissively licensed camera images (RAISE,
  FODB) in scope?
