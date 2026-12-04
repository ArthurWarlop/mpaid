# Top 15 techniques to try

_Phase 1 summary, 2026-12-04. Every fact here comes from the family page linked in each entry,
where the links, commits and licenses were checked and the sources are cited. "Self" marks numbers
reported by a method's own authors; T = table._

**How the list is ranked.** Each candidate has three scores from 1 to 5, set on its family page:

- **G**: expected gain on unseen generators and degraded images, judged from the evidence
  (self-reported numbers count for less than independent ones);
- **D**: how different it is from the other planned passes (signal, backbone, preprocessing);
- **E**: the effort to wrap it as a pass on a 24 GB Apple-Silicon Mac (higher is more work).

Rank = G x D / E, the priority rule of the technique issue template. Ties go to the higher G, then
to the candidate that can ship under the repo's Apache-2.0 license, then to a family not yet in the
list. The score only orders the backlog. Whether a pass stays is decided by the merge gate on `val`
(PLAN §5), and several of these will fail it.

**Licenses.** "Yes" in the "Ships" column means code and weights allow a default pass in an
Apache-2.0 project. Five entries wait on a license question (#1, #5, #9, #13 and #14) and cannot
ship until it is settled; they keep their rank so that the maintainer can decide whether measuring
them is worth it.

## Ranking

| # | Issue | Technique | Family | Works on | G/D/E | Score | License: code / weights | Ships | Independent evidence |
|---|---|---|---|---|---|---|---|---|---|
| 1 | [7](https://github.com/ArthurWarlop/mpaid/issues/7) | Forensic Self-Descriptions (FSD) | zero_shot | all tracks | 3/5/1 | 15.0 | CC BY-NC-SA 4.0 / same (presumed) | local eval | none usable |
| 2 | [8](https://github.com/ArthurWarlop/mpaid/issues/8) | DWT-DCT decoder for public SD, SDXL and FLUX.1 messages | watermark | pixels, until resized or cropped | 2/5/1 | 10.0 | MIT (vendored decode path) / none | yes | none (vendor thresholds) |
| 3 | [9](https://github.com/ArthurWarlop/mpaid/issues/9) | Community Forensics ViT-S/384 | artifact | all tracks | 3/3/1 | 9.0 | MIT / MIT, safetensors | yes | one third-party model card |
| 4 | [10](https://github.com/ArthurWarlop/mpaid/issues/10) | CuRe: PE-Core L/14 with a LoRA adapter | vfm | all tracks | 4/4/2 | 8.0 | Apache-2.0 / Apache-2.0 | yes | SynthScope (not peer reviewed) |
| 5 | [11](https://github.com/ArthurWarlop/mpaid/issues/11) | SimLBR: MLP head on frozen DINOv3 ViT-L/16 | vfm | all tracks | 4/4/2 | 8.0 | none (re-implement the head) / MIT heads, DINOv3 License backbone | after the DINOv3 decision | none |
| 6 | [12](https://github.com/ArthurWarlop/mpaid/issues/12) | C2PA manifest validation (c2pa-python, offline) | provenance | with-metadata | 3/5/2 | 7.5 | MIT OR Apache-2.0 / none | yes | n/a (signature check) |
| 7 | [13](https://github.com/ArthurWarlop/mpaid/issues/13) | Unsigned-metadata parser: IPTC DigitalSourceType, AIGC label, UI tags, NovelAI | provenance | with-metadata | 3/5/2 | 7.5 | MPAID code / none | yes | n/a (metadata) |
| 8 | [14](https://github.com/ArthurWarlop/mpaid/issues/14) | DDA: DINOv2-L with LoRA, trained on VAE reconstructions | vfm | all tracks | 4/3/2 | 6.0 | Apache-2.0 / Apache-2.0 | yes | several |
| 9 | [15](https://github.com/ArthurWarlop/mpaid/issues/15) | B-Free: DINOv2-initialized ViT, five 504 px crops | vfm | all tracks | 4/3/2 | 6.0 | GRIP non-commercial / same | local eval | several |
| 10 | [16](https://github.com/ArthurWarlop/mpaid/issues/16) | Smaug AI Image Detector | vfm | all tracks | 3/4/2 | 6.0 | Apache-2.0 / Apache-2.0, safetensors | yes | none |
| 11 | [17](https://github.com/ArthurWarlop/mpaid/issues/17) | DINOv2 perturbation stability (RIGID; WePe, ConV, DEnD, WaRPAD as variants) | zero_shot | all tracks | 2/3/1 | 6.0 | MPAID code / DINOv2 Apache-2.0 | yes | two neutral studies (weak) |
| 12 | [18](https://github.com/ArthurWarlop/mpaid/issues/18) | nonescape mini | artifact | all tracks | 2/3/1 | 6.0 | Apache-2.0 / project-level Apache-2.0, safetensors | yes (confirm) | QUORUM only (full model) |
| 13 | [19](https://github.com/ArthurWarlop/mpaid/issues/19) | Aligned Datasets and Stay-Positive: ResNet-50 at native resolution | artifact | all tracks | 3/3/2 | 4.5 | Apache-2.0 / none stated | local eval (ask the authors) | competitor-run, conflicting |
| 14 | [20](https://github.com/ArthurWarlop/mpaid/issues/20) | CLIDE: CLIP neighbours in a set of real images | zero_shot | all tracks | 3/3/2 | 4.5 | CC BY-NC 4.0, patent rights reserved / CLIP | local eval | none |
| 15 | [21](https://github.com/ArthurWarlop/mpaid/issues/21) | MLLM pass on Qwen3-VL-8B: zero-shot logit score, Veritas++ as the tuned variant | mllm | all tracks | 3/4/3 | 4.0 | Apache-2.0 / Apache-2.0 | yes (needs an 8-bit runtime) | several for the zero-shot model |

Rank 15 is a tie at 4.0 with OmniAID and FiSeR (both 3/4/3). The MLLM pass takes it because no
other entry comes from its family, and an independent study shows MLLMs adding to artifact
detectors in a fusion (`ensembles.md`).

Shippable today, in rank order: #2, #3, #4, #6, #7, #8, #10, #11, #12 and #15. #5 joins them if the
DINOv3 License is accepted, and #13 if its authors license their weights.

**Issues.** Each entry has a technique issue (column "Issue"), opened in rank order on 2026-12-04
with the labels `technique` and `status:backlog`. The issues are on the public GitHub Project
[MPAID technique checklist](https://github.com/users/ArthurWarlop/projects/3), and
`docs/CHECKLIST.md` is generated from them.

## Candidates

### 1. Forensic Self-Descriptions (CVPR 2025): [`zero_shot.md`](zero_shot.md)

- **Idea.** Small predictive filters learned from real images only. Each test image gets its own
  "self-description" (filter residual statistics), scored under a Gaussian mixture fitted on real
  images: low likelihood means synthetic. The model never saw a generated image, and MPAID only
  sets the threshold on `calib`.
- **Results.** Self: average AUC 0.960 over 24 generators (GANs, diffusion and commercial models),
  ahead of AEROBLADE (0.674) and ZED (0.723) in its tables. Independent: one re-run, 0.683 average
  pairwise AUC under the RAW-RGB alignment paper's non-standard protocol.
- **Code and weights.** [repo](https://github.com/ductai199x/Forensic-Self-Descriptions-CVPR25) at
  `50f2eae`; release v1.2.0 holds `fre.pt` (9.9 kB), `fsd_transforms.pt` (42.2 MB) and `gmm.pt`
  (14.8 MB). All are pickles; the repo loads them with `weights_only=True`.
- **License.** CC BY-NC-SA 4.0 (non-commercial, share-alike); the weights presumably the same. Local
  evaluation only unless the authors relicense.
- **Compute.** Eight 15x15 filters, then a per-image least-squares solve in float64. mps has no
  float64, so it runs on CPU. Fast profile; time per image unmeasured.
- **Risks.** A shift in the real-image distribution (phone pipelines, heavy editing) is untested,
  and what the released transforms were fitted on is not stated.

### 2. DWT-DCT watermark decoder: [`watermark.md`](watermark.md)

- **Idea.** `invisible-watermark` hides bits in DWT-then-DCT coefficients. The SD 1.x and 2.x
  reference scripts, SDXL (diffusers pipelines by default when the package is installed) and the
  FLUX.1 reference CLI embed fixed public messages, so decoding and counting matching bits
  identifies their images.
- **Results.** Stability's detection script (self): 34-35 of 48 bits matched means "likely", with
  0.02% false positives on 10,000 real images; 36 or more, "very likely". Robust to JPEG, noise and
  colour filters, not to resizing or cropping (library README). No independent prevalence study.
- **Code and weights.** [invisible-watermark](https://github.com/ShieldMnt/invisible-watermark) at
  `68d0376` (unmaintained since 2023). Vendor only the 134-line decode path of `maxDct.py`, because
  `import imwatermark` pulls in torch. No weights.
- **License.** MIT; OpenCV is Apache-2.0 and PyWavelets MIT AND BSD-3-Clause.
- **Compute.** CPU, about 60 ms at 600x600 and 150-200 ms at 1920x1080 (README). Fast profile.
- **Risks.** Low recall: A1111, ComfyUI, Fooocus and newer reference code (FLUX.2, SD 3.5,
  Qwen-Image) never embed it, and social-media resizing erases it. Anyone can add it, so a hit is
  strong but forgeable evidence; set the thresholds on real `calib` images.

### 3. Community Forensics (CVPR 2025): [`artifact.md`](artifact.md)

- **Idea.** A ViT-S/16 at 384 px, fully fine-tuned on about 2.7M fakes from about 4,800 generators
  (mostly Hugging Face diffusers checkpoints) paired 1:1 with real images: generator diversity
  rather than model size.
- **Results.** Self: mean mAP 0.986 and accuracy 0.923 over ForenSynths, Ojha, Synthbuster, GenImage
  and its held-out commercial generators (T2). Third-party, not peer reviewed (Thermostatic model
  card, 3,912 OpenFake-based images): balanced accuracy 0.79 clean and 0.645 after long edge 512
  plus JPEG q40; recall on 90 recent images 0.86 clean and 0.04 after that degradation. It tops
  arXiv 2602.07814, which is unreliable and not used.
- **Code and weights.** [repo](https://github.com/JeongsooP/Community-Forensics) at `ee5b71d`;
  [OwensLab/commfor-model-384](https://huggingface.co/OwensLab/commfor-model-384) rev `6076002`,
  safetensors, 87,262,324 B.
- **License.** MIT code and MIT weights. The full training set says "research purposes only": record
  it in the contamination ledger.
- **Compute.** About 22M parameters (44 MB in bf16), one pass at 384 px, CPU-friendly. Build it with
  `pretrained=False` (otherwise the constructor downloads ImageNet weights) and ignore the
  `"device": "cuda"` in its config. Fast profile.
- **Risks.** Thin independent evidence; the logit boundary fitted on the card's data was -9.4375, so
  it needs calibration; weak recall after heavy recompression. It is also a Phase 3 baseline, so
  this item is to wrap that baseline as a pass.

### 4. CuRe (arXiv 2026): [`vfm.md`](vfm.md)

- **Idea.** A frozen Perception Encoder PE-Core L/14 (336 px) with a rank-64 LoRA trained to regress
  the mixing ratio of pixel-blended real and generated images, then a linear classifier restricted
  to a small "source-response" subspace.
- **Results.** Self, trained on GenImage SD v1.4 only: 89.7 mean balanced accuracy over ten
  benchmarks. Third-party, not peer reviewed (SynthScope, published adapter): the paper reproduces
  on six in-the-wild sets, mean 90.0, first of 20 detectors; on RealChain (seven 2025 generators,
  every image JPEG q60) 79.7 balanced accuracy, AUROC 85.5. Whether SynthScope is independent of
  the CuRe authors was not established, and the paper has no venue yet.
- **Code and weights.** [repo](https://github.com/manic-cui/CuRe) at `5d87c92`. Adapter
  `cure_adapter.pt` (pickle, 25,728,649 B, published SHA-256), also on
  [HF mannicui0/CuRe](https://huggingface.co/mannicui0/CuRe) rev `4a60341`. Backbone
  [facebook/PE-Core-L14-336](https://huggingface.co/facebook/PE-Core-L14-336) rev `bafb0f7` (pickle,
  2.68 GB); the timm safetensors port may replace it after an equivalence check.
- **License.** Apache-2.0 for the code, the adapter and the PE-Core weights. No flags.
- **Compute.** About 317M parameters, about 0.6 GB in bf16, one pass at 336 px. There is no mps path
  yet: add one and compare it with CPU fp32. Standard profile.
- **Risks.** Two pickles need the audited loader; the generalization claim rests on one third-party
  source.

### 5. SimLBR (CVPR 2026): [`vfm.md`](vfm.md)

- **Idea.** A 3-layer MLP head on the frozen DINOv3 ViT-L/16 CLS embedding, trained with latent
  blending so that it models real images tightly instead of memorizing generator traces.
- **Results.** Self (model card, after an erratum): Chameleon accuracy 84.33 with the ProGAN-trained
  head and 85.57 with the SD v1.4-trained head; 73.48 at JPEG q50. No independent evaluation. A
  frozen-DINOv3 linear probe reaches 0.940 mean accuracy in the wild in Simplicity Prevails, but
  SynthScope's own frozen-DINOv3 probe averages only 64.4, so the backbone alone proves little.
- **Code and weights.** [repo](https://github.com/mvrl/SimLBR) at `ac90f86`; heads on
  [HF MVRL/SimLBR](https://huggingface.co/MVRL/SimLBR) rev `d92b9a5`, two safetensors files of
  2.6 MB. The code fetches DINOv3 with `torch.hub.load` (banned by lint): use the transformers port
  and check that it reproduces the CLS output.
- **License.** Code: no LICENSE file, so re-implement the head from the paper. Heads: MIT. Backbone:
  DINOv3 License (custom and gated; its terms flow down to fine-tunes).
- **Compute.** DINOv3 ViT-L/16 (303M parameters), about 0.6 GB in bf16, one pass at 256 px. Standard
  profile.
- **Risks.** Blocked on the DINOv3 License decision; only self-reported numbers.

### 6. C2PA manifest validation: [`provenance.md`](provenance.md)

- **Idea.** Read the embedded C2PA manifest and validate its claim signature, content hash,
  timestamp and signing certificate against a pinned trust list. Then read what the signer
  declares: a `digitalSourceType` such as `trainedAlgorithmicMedia`, or the `c2pa.ai-disclosure`
  assertion.
- **Results.** Not a detector: near-perfect precision for trusted signatures, and recall equal to
  the share of files that still carry a manifest, which no benchmark measures. Signers verified in
  this survey include OpenAI, Microsoft, Google (Nano Banana Pro, Pixel Studio), Adobe Firefly,
  Amazon, Stability, Runway, Luma, Mistral, Getty/iStock AI and TikTok.
- **Code and weights.** [c2pa-python](https://github.com/contentauth/c2pa-python) at `26ef635`
  (v0.39.1, wheels for macOS arm64), a wrapper around c2pa-rs. Trust lists from
  `c2pa-org/conformance-public` (CC-BY-4.0), pinned at a commit.
- **License.** MIT OR Apache-2.0. Its dependency certifi is MPL-2.0: fine unmodified, but record it.
- **Compute.** Native Rust on CPU, milliseconds per image. Fast profile. Run it offline: turn off
  remote manifest fetch (on by default) and OCSP.
- **Risks.** Zero recall on stripped files. A missing manifest must never mean "real", and a valid
  signature proves only who signed.

### 7. Unsigned-metadata parser: [`provenance.md`](provenance.md)

- **Idea.** One parser for unsigned AI labels:
  - IPTC `DigitalSourceType` and the 2025.1 AI fields in XMP;
  - generation parameters written by A1111, Forge, SD.Next, Fooocus, ComfyUI, InvokeAI and the FLUX
    reference CLIs (keys verified in each tool's code);
  - NovelAI's metadata, whose Ed25519 signature can be checked offline;
  - the `AIGC` implicit label of China's mandatory standard GB 45438-2025 (in force since
    2025-09-01).
- **Results.** Not a detector. Unsigned fields are trivial to write or strip, so precision depends
  on forgery and recall on how many files keep their metadata.
- **Code and weights.** MPAID code on Pillow and defusedxml. NovelAI's MIT repository
  [novelai-image-metadata](https://github.com/NovelAI/novelai-image-metadata) at `3428907` holds the
  public verification key. No weights.
- **License.** MPAID code; the IPTC vocabulary is CC-BY-4.0 (attribution). Avoid GPL metadata
  tooling (pyexiv2, exiv2 bindings, bundled ExifTool).
- **Compute.** Milliseconds on CPU. Fast profile.
- **Risks.** Weight these labels below C2PA and below pixel evidence; their absence never implies
  "real". The combined 3/5/2 merges the AIGC label (3/5/2), IPTC and UI tags (2/5/1) and NovelAI
  (1/5/1).

### 8. DDA (NeurIPS 2025): [`vfm.md`](vfm.md)

- **Idea.** The training fakes are VAE reconstructions of real COCO images, aligned with their reals
  in pixels, frequency content and JPEG quality, so the detector cannot learn format or content
  shortcuts. Detector: DINOv2 ViT-L/14 with LoRA and a linear head.
- **Results.** Self: 90.7 mean accuracy over 11 benchmarks. Independent: 85.00 mean accuracy over
  six benchmarks (fuzzy-tree paper T-II) and 0.850 in the wild (Simplicity Prevails). Third-party
  SynthScope: 86.2 mean balanced accuracy, second of 20, but 67.2 (AUROC 75.0) on RealChain's 2025
  generators.
- **Code and weights.** [repo](https://github.com/roy-ch/Dual-Data-Alignment) at `08d6b41`;
  [HF Junwei-Xi/Dual-Data-Alignment](https://huggingface.co/Junwei-Xi/Dual-Data-Alignment) rev
  `4390d90`, `DDA_ckpt.pth` (pickle, 1,255,621,296 B).
- **License.** Apache-2.0 for code and weights; DINOv2 is Apache-2.0. No flags.
- **Compute.** About 0.6 GB in bf16, one 336 px centre crop. The code uses `torch.hub.load` and
  hard-codes CUDA: port it to timm or transformers and check equivalence. Standard profile.
- **Risks.** Pickle checkpoint; scores depend on the JPEG decoder build (README); it shares DINOv2
  with #9 and #11, so the three form one quorum group.

### 9. B-Free (CVPR 2025): [`vfm.md`](vfm.md)

- **Idea.** Bias-free training data: fakes made from real COCO images by Stable Diffusion 2.1
  reconstruction and inpainting, with heavy augmentation. A DINOv2-initialized ViT with registers,
  fully fine-tuned, scores five 504 px crops at native resolution.
- **Results.** Self: 96.3 mean balanced accuracy (paper T5). Independent: 78.9 mean accuracy over 12
  in-the-wild sets, the best of nine released checkpoints (So-Fake T9). Third-party SynthScope: 85.9
  mean, third of 20, and 67.6 (AUROC 70.1) on RealChain.
- **Code and weights.** [repo](https://github.com/grip-unina/B-Free) at `c6a9f89`;
  `BFREE_dino2reg4.zip` from the GRIP server (321,653,488 B, MD5 `f3f53fa647848b16cf81c913f148a198`,
  a pickle inside).
- **License.** GRIP-UNINA custom license: non-profit use only, industrial use prohibited. Local
  evaluation only.
- **Compute.** ViT-B/14 (about 86M parameters, inferred), five 504 px crops: heavier than a 224 px
  detector. Standard profile.
- **Risks.** The license blocks shipping; its COCO-derived training data overlaps DDA's, so measure
  their correlation.

### 10. Smaug AI Image Detector (no paper): [`vfm.md`](vfm.md)

- **Idea.** Abacus.AI's detector: the image encoder of `google/embeddinggemma-2`, trimmed to a
  vision-only model and fully fine-tuned with a linear head (439M parameters).
- **Results.** Self (model card, 26,070 images): AUC 0.973 on OpenFake Reddit, 0.991 on OpenFake
  Core and 0.981 on Community Forensics. No paper and no independent evaluation; the training data
  is undisclosed.
- **Code and weights.**
  [HF abacusai/Smaug-AI-Image-Detector](https://huggingface.co/abacusai/Smaug-AI-Image-Detector) rev
  `c7c9595`: safetensors (877,599,816 B, bf16) and a custom script to read before use. No GitHub
  repository.
- **License.** Apache-2.0 (card and LICENSE file).
- **Compute.** About 0.9 GB in bf16, three passes at 528 px; the script already selects mps.
  Standard profile.
- **Risks.** Its claims cannot be audited and no contamination ledger is possible. Its value is a
  backbone family that no other pass uses.

### 11. DINOv2 perturbation stability: [`zero_shot.md`](zero_shot.md)

- **Idea.** The DINOv2 embeddings of real images move less than those of generated images when tiny
  noise is added to the pixels. Score: the cosine distance between the embeddings of the image and
  of a noisy copy. One shared pass, RIGID first; WePe, ConV, DEnD and WaRPAD are variants to choose
  on `val`.
- **Results.** Independent (Deja VAE, thresholds at 5% FPR on real images): TPR 32.1% on GenImage,
  4.6% on Chameleon and 5.4% on Synthbuster, while 16-20% of mildly degraded real photos are
  flagged. An independent audit (arXiv 2606.20488) finds that the score's direction flips with the
  noise level.
- **Code and weights.** No official RIGID code. A re-implementation is a few lines, and Deja VAE's
  MIT code has variants and per-image scores to check it against. Backbone: DINOv2 ViT-L/14.
- **License.** MPAID code; DINOv2 is Apache-2.0. WaRPAD's repository has no license: re-implement
  it.
- **Compute.** Two DINOv2-L passes: 106 ms per image measured on an Apple M5 (Deja VAE).
  Fast/standard profile.
- **Risks.** Weak at strict FPR. It shares DINOv2 with #8 and #9 (one quorum group). Fix the noise
  level and the score's sign on `calib`.

### 12. nonescape mini (no paper): [`artifact.md`](artifact.md)

- **Idea.** An open-weight detector from industry. "mini" is a distilled EfficientNetV2-S (about 22M
  parameters) of a DINOv2-L plus EfficientNetV2-L model.
- **Results.** No paper, and the mirror card's claims are unverified. The only independent numbers
  are for the full v0 model, on narrow sets: AUC 0.9567 on StyleGAN faces and 0.4620 on 80
  screenshots (QUORUM; see `ensembles.md`).
- **Code and weights.** [repo](https://github.com/e3ntity/nonescape) at `52619d5`;
  `nonescape-mini-v0.safetensors` (86,666,672 B) on an unversioned CDN URL. Pin it by the SHA-256
  that a third-party mirror lists.
- **License.** Apache-2.0 for the project; no separate license for the weights.
- **Compute.** About 22M parameters; 224 px centre crop after a JPEG q100 re-encode. Fast profile.
- **Risks.** Unknown training data ("1M+ images scraped from across the internet") and unversioned
  weight URLs.

### 13. Aligned Datasets (ICLR 2025) and Stay-Positive (ICML 2025): [`artifact.md`](artifact.md)

- **Idea.** A Corvi-style ResNet-50 (no first-layer downsampling) trained on real images against
  the same images passed through the Stable Diffusion autoencoder, so the two classes differ only by
  decoder traces. The Stay-Positive variants ignore real-image features.
- **Results.** Run by a competitor (DDA README, 11 benchmarks): 75.0 average accuracy, the best
  after DDA; Chameleon 71.0, WildRF 80.1. Independent: 45.3 mean accuracy over 12 in-the-wild sets
  (So-Fake T9). The two disagree.
- **Code and weights.** [repo](https://github.com/AniSundar18/AlignedForensics) at `e4cc011`;
  ResNet-50 pickles on Google Drive (sizes unverified).
- **License.** Code: Apache-2.0 (in `test_code/` and `training_code/`). Weights: no license stated.
- **Compute.** About 24M parameters at native resolution, but the stride-1 stem makes activations
  about 4x larger: bound large images with crops. Fast/standard profile.
- **Risks.** Ask the authors for a weights license; conflicting evidence.

### 14. CLIDE (WACV 2026): [`zero_shot.md`](zero_shot.md)

- **Idea.** The conditional likelihood of an image's CLIP ViT-L/14 embedding given its nearest
  neighbours in a reference set of real images. No training; the threshold comes from real scores.
- **Results.** Self: average AUC 0.91 over 20 generators and above 0.8 under the perturbations
  tested; 0.25 s per image. No independent evaluation.
- **Code and weights.**
  [repo](https://github.com/FujitsuResearch/domain-adaptive-image-detection) at `9ce640e`; weights
  `openai/clip-vit-large-patch14`. The reference set could be MPAID's own `calib` reals.
- **License.** CC BY-NC 4.0, with commercial use prohibited and patent rights reserved. Local
  evaluation only; a re-implementation may still need a patent license.
- **Compute.** One CLIP-L pass plus a nearest-neighbour search over 5,000 cached embeddings.
  Fast/standard profile.
- **Risks.** License and patent. Whether fitting the reference set counts as calibration is a
  maintainer question.

### 15. MLLM pass on Qwen3-VL-8B: [`mllm.md`](mllm.md)

- **Idea.** Ask Qwen3-VL-8B-Instruct a fixed yes/no question and read P(yes) from the first answer
  token's logits; the stacker calibrates it. Veritas++ (Qwen3-VL-8B tuned for detection with RL; it
  reasons before its verdict) is the tuned variant. Keep whichever does better on `val`, and count
  them as one vote.
- **Results.** Zero-shot Qwen3-VL-8B, independent: 81.00 mean accuracy over six benchmarks and 95.81
  on WildRF (fuzzy-tree paper T-II); ROC-AUC 0.706 on the hard matched set of REALIS and 0.555 after
  distortions. Veritas++, self: accuracy 88.9 on Chameleon, 96.4 on WildRF and 73.6 on GPT-Image-2;
  no independent evaluation.
- **Code and weights.**
  [Qwen/Qwen3-VL-8B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct) rev `0c351dd`:
  safetensors, 17.5 GB in bf16; ports MLX 8-bit (9.9 GB) and GGUF Q8_0 (8.7 GB).
  [EricTan7/VeritasPP](https://huggingface.co/EricTan7/VeritasPP) rev `22ba6c6` (safetensors, 17.55
  GB); its code is at `9a1f00b`.
- **License.** Apache-2.0 for both models and for the Veritas++ code. No flags.
- **Compute.** An 8B model in bf16 exceeds the per-backbone memory budget; 8-bit (9-10 GB) through
  MLX or llama.cpp fits, which needs a runtime decision. Estimated 2-5 s per image for a logit-only
  answer and 20-90 s with Veritas++'s reasoning trace. Deep profile.
- **Risks.** Weak and biased alone. Its explanations are hallucinated in 93-100% of cases (TriDF),
  so a report may quote them only as unverified narrative. It does not count toward the quorum until
  `val` shows that it helps.

## Next in line

The score is in brackets; the family page owns the details.

- **4.0:** OmniAID (vfm; MIT, CLIP variant first, its DINOv3 variants need the DINOv3 decision),
  FiSeR (vfm), an autoencoder-distance pass in the style of AEROBLADE over permissively licensed
  VAEs (zero_shot; HFI/RDD as a variant), SPAI (frequency; local evaluation only, non-commercial
  terms inherited from MFM), PatchCraft and LOTA (artifact), Gemma-4-12B (mllm; a second MLLM family
  if
  #15 helps), BusterX++ (mllm), RINE and ClipDet (vfm; cheap reference baselines), AIDE (artifact;
  a Phase 3 baseline in any case).
- **3.0-3.3:** ZED (zero_shot; a re-implementation on the MIT SReC coder), CO-SPY (artifact), FGTS
  probes on DINOv3-7B, GAPL, RA-Det and ReMoT (vfm), LaDeDa (artifact), Deja VAE-TF (zero_shot;
  DINOv3 License).
- **Below 3:** JPEG file structure (forensic; with-metadata only and real-side evidence),
  projective geometry (forensic), Denoising Trajectory Biases (zero_shot; tens of seconds per
  image, no license), TrustMark (watermark; a pointer only), DRCT (vfm; no LICENSE file),
  TextureCrop (artifact; a preprocessing option for other passes).

## Blocked

- **reverse-SynthID** (watermark): a custom non-commercial license with a revenue share, pickled
  codebooks, self-reported results only, and a repository mainly about removal. PLAN Phase 5 item 3
  depends on it.
- **SDAIE** (forensic): the only learned camera-trace detector, but its repository has no license.
  Ask the authors.
- **No usable weights or license:** MIRROR (vfm); MAFDNet and PROBE (artifact); So-Fake-R1, FakeVLM,
  Ivy-xDetector, FakeScope and LEGION (mllm); LaRE^2, FakeInversion, TSG, LATTE, DID and SeDID
  (reconstruction); RAW-RGB alignment (zero_shot); FreqNet, DFFreq and the Synthbuster detector
  (frequency), which are also near chance on modern generators.

## Not passes, but needed

- **Leakage auditor** (`forensic.md`): pixel-level JPEG grid and double-quantization features in the
  leakage test of PLAN §4.4. A harness change in its own PR (rule 2).
- **Fusion** (`ensembles.md`): failure handling outside the stacker (quorum rule, all missing ->
  inconclusive, never 0.0 as an error value), with QUORUM's failure cases as unit tests; per-pass
  calibration on `calib`, possibly conditioned on image quality (QuAD); every ensemble compared with
  its best member plus a calibrator.
- **Hard negatives** (`frequency.md`, `ensembles.md`): real photos round-tripped through a VAE or
  compressed with JPEG AI, and human art.
- **A CPU-vs-mps parity test for every pass** (`ensembles.md`): one study saw AIDE return all-NaN
  logits on MPS.

## Questions for the maintainer

1. **DINOv3 License.** May MPAID use DINOv3 weights (gated with manual approval, custom terms that
   flow down to fine-tunes, trade-control clauses, and Meta may change them with immediate effect)?
   For local evaluation only, or in shipped passes too? This decides #5 and OmniAID's DINO
   variants, FGTS and Deja VAE-TF.
2. **Local-evaluation-only passes.** May #1 FSD, #9 B-Free, #13 Aligned Datasets (until its authors
   answer) and #14 CLIDE run as non-default passes that never ship? Should the authors of FSD and
   Aligned Datasets be asked to relicense?
3. **MLLM runtime for #15.** MLX or llama.cpp (GGUF) for 8-bit inference, as a new optional
   dependency?
4. **Camera signatures in C2PA (#6).** May signed capture (Leica, Sony, Nikon, Pixel Camera, ...)
   count as positive evidence of capture, given that its absence must never mean "real"?
5. **reverse-SynthID.** It is blocked by its license, so PLAN Phase 5 item 3 cannot go ahead as
   written: drop it, or ask its author?
6. **Issues.** Entries 1-15 are now issues 7 to 21, on the Project board. Should the "next in line"
   entries get issues now too?

Other open questions are on each family page and in `STATUS.md`.
