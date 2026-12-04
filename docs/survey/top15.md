# Techniques to try, in order

_Phase 1 summary, 2026-12-04, reordered twice after my review the same day. Every fact here comes
from the family page linked in each entry, where the links, commits and licenses were checked and
the sources are cited. "Self" marks numbers reported by a method's own authors; T = table._

**How the list is ordered.** Each candidate has three scores from 1 to 5, set on its family page:

- **G**: expected gain on unseen generators and degraded images, judged from the evidence
  (self-reported numbers count for less than independent ones);
- **D**: how different it is from the other planned passes (signal, backbone, preprocessing);
- **E**: the effort to wrap it as a pass on this Mac (Apple M5, 24 GB unified memory). 5 means it
  cannot run here at all: it needs training or more memory, that is, cloud compute.

**Every technique this Mac can run (E <= 4) comes first**, ordered by expected value, G x D / E;
ties go to the higher G, then to the more permissive license (permissive, then custom or gated,
then non-commercial or research-only, then none), then to a family not yet higher in the list, then
to the survey's earlier order. Techniques with E = 5 come after all of them (`docs/PLAN.md` §7). The
order only says what is tried first. Whether a pass stays is decided by the merge gate on `val`
(PLAN §5), and several of these will fail it.

**Licenses.** No license rules a candidate out, since MPAID is non-commercial (`CLAUDE.md` rule 8).
Weights are never committed; they are downloaded at install time. Code is copied into
`third_party/` only under a permissive license; otherwise the pass fetches it from upstream at
install time, pinned to a commit and a SHA-256. The "Flag" column is what the registry and every
report flag: non-commercial, research-only, unlicensed or gated.

**Results.** Every technique tried is tracked, whatever the outcome: its issue records the status
and links the result, `EXPERIMENTS.md` holds the numbers, and `docs/CHECKLIST.md` lists every
technique with its status and result (`CLAUDE.md`, "Tracking techniques").

## The checklist: ranks 1 to 22

| # | Issue | Technique | Family | Works on | G/D/E | Score | License: code / weights | Flag | Independent evidence |
|---|---|---|---|---|---|---|---|---|---|
| 1 | [7](https://github.com/ArthurWarlop/mpaid/issues/7) | Forensic Self-Descriptions (FSD) | zero_shot | all tracks | 3/5/1 | 15.0 | CC BY-NC-SA 4.0 / same (presumed) | non-commercial | none usable |
| 2 | [8](https://github.com/ArthurWarlop/mpaid/issues/8) | DWT-DCT decoder for public SD, SDXL and FLUX.1 messages | watermark | pixels, until resized or cropped | 2/5/1 | 10.0 | MIT (vendored decode path) / none | - | none (vendor thresholds) |
| 3 | [9](https://github.com/ArthurWarlop/mpaid/issues/9) | Community Forensics ViT-S/384 | artifact | all tracks | 3/3/1 | 9.0 | MIT / MIT, safetensors | - | one third-party model card |
| 4 | [10](https://github.com/ArthurWarlop/mpaid/issues/10) | CuRe: PE-Core L/14 with a LoRA adapter | vfm | all tracks | 4/4/2 | 8.0 | Apache-2.0 / Apache-2.0 | - | SynthScope (not peer reviewed) |
| 5 | [11](https://github.com/ArthurWarlop/mpaid/issues/11) | SimLBR: MLP head on frozen DINOv3 ViT-L/16 | vfm | all tracks | 4/4/2 | 8.0 | none (re-implement the head) / MIT heads, DINOv3 License backbone | gated (DINOv3) | none |
| 6 | [12](https://github.com/ArthurWarlop/mpaid/issues/12) | C2PA manifest validation (c2pa-python, offline) | provenance | with-metadata | 3/5/2 | 7.5 | MIT OR Apache-2.0 / none | - | n/a (signature check) |
| 7 | [13](https://github.com/ArthurWarlop/mpaid/issues/13) | Unsigned-metadata parser: IPTC DigitalSourceType, AIGC label, UI tags, NovelAI | provenance | with-metadata | 3/5/2 | 7.5 | MPAID code / none | - | n/a (metadata) |
| 8 | [14](https://github.com/ArthurWarlop/mpaid/issues/14) | DDA: DINOv2-L with LoRA, trained on VAE reconstructions | vfm | all tracks | 4/3/2 | 6.0 | Apache-2.0 / Apache-2.0 | - | several |
| 9 | [15](https://github.com/ArthurWarlop/mpaid/issues/15) | B-Free: DINOv2-initialized ViT, five 504 px crops | vfm | all tracks | 4/3/2 | 6.0 | GRIP non-commercial / same | non-commercial | several |
| 10 | [16](https://github.com/ArthurWarlop/mpaid/issues/16) | Smaug AI Image Detector | vfm | all tracks | 3/4/2 | 6.0 | Apache-2.0 / Apache-2.0, safetensors | - | none |
| 11 | [17](https://github.com/ArthurWarlop/mpaid/issues/17) | DINOv2 perturbation stability (RIGID; WePe, ConV, DEnD, WaRPAD as variants) | zero_shot | all tracks | 2/3/1 | 6.0 | MPAID code / DINOv2 Apache-2.0 | - | two neutral studies (weak) |
| 12 | [18](https://github.com/ArthurWarlop/mpaid/issues/18) | nonescape mini | artifact | all tracks | 2/3/1 | 6.0 | Apache-2.0 / project-level Apache-2.0, safetensors | - | QUORUM only (full model) |
| 13 | [24](https://github.com/ArthurWarlop/mpaid/issues/24) | PROBE ResNet-50 | artifact | all tracks | 2/3/1 | 6.0 | none / none stated | unlicensed | none |
| 14 | [20](https://github.com/ArthurWarlop/mpaid/issues/20) | CLIDE: CLIP neighbours in a set of real images | zero_shot | all tracks | 3/3/2 | 4.5 | CC BY-NC 4.0, patent rights reserved / CLIP | non-commercial, patent | none |
| 15 | [19](https://github.com/ArthurWarlop/mpaid/issues/19) | Aligned Datasets and Stay-Positive: ResNet-50 at native resolution | artifact | all tracks | 3/3/2 | 4.5 | Apache-2.0 / none stated | unlicensed weights | competitor-run, conflicting |
| 16 | [27](https://github.com/ArthurWarlop/mpaid/issues/27) | OmniAID: mixture of experts, CLIP v2 first | vfm | all tracks | 3/4/3 | 4.0 | MIT / MIT; DINO variants embed DINOv3 | gated (DINO variants) | none |
| 17 | [28](https://github.com/ArthurWarlop/mpaid/issues/28) | FiSeR: fine-grained source embeddings on DINOv3 | vfm | all tracks | 3/4/3 | 4.0 | MIT / DINOv3 License | gated (DINOv3) | none |
| 18 | [21](https://github.com/ArthurWarlop/mpaid/issues/21) | MLLM pass on Qwen3-VL-8B: zero-shot logit score, Veritas++ as a variant | mllm | all tracks | 2/4/2 | 4.0 | Apache-2.0 / Apache-2.0 | - | several for the zero-shot model |
| 19 | [29](https://github.com/ArthurWarlop/mpaid/issues/29) | Autoencoder distance in the style of AEROBLADE | zero_shot | pixels, unresized | 2/4/2 | 4.0 | MPAID code / MIT and Apache-2.0 VAEs | - | one study (Deja VAE), weak |
| 20 | [30](https://github.com/ArthurWarlop/mpaid/issues/30) | MLLM pass on Gemma-4-12B-it, zero-shot | mllm | all tracks | 2/4/2 | 4.0 | - / Apache-2.0 | - | REALIS |
| 21 | [25](https://github.com/ArthurWarlop/mpaid/issues/25) | RINE: CLIP ViT-L/14 intermediate blocks | vfm | all tracks | 2/2/1 | 4.0 | Apache-2.0 / Apache-2.0 | - | competitor-run |
| 22 | [26](https://github.com/ArthurWarlop/mpaid/issues/26) | ClipDet: linear probe on OpenCLIP ViT-L/14 | vfm | all tracks | 2/2/1 | 4.0 | Apache-2.0 / Apache-2.0 | - | none |

All 51 candidates can run on this Mac. Ranks 1 to 22 are technique issues: the order puts RINE and
ClipDet, which already had issues, at 21 and 22, so the four ranks above them that had none
(OmniAID, FiSeR, the autoencoder-distance pass and Gemma 4) got issues too. The MLLM entry is
scored as its zero-shot pass (2/4/2); Veritas++ (3/4/3) is a variant tried after it.

**Issues.** Each rank has a technique issue (column "Issue") with a Rank section that holds its
place in this order. The issues are on the public GitHub Project
[MPAID technique checklist](https://github.com/users/ArthurWarlop/projects/3), and
`docs/CHECKLIST.md` is generated from them in rank order. Ranks 23 to 51 get an issue one at a
time: when a checklist item is merged or rejected, the next rank is opened.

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
- **License.** CC BY-NC-SA 4.0 (non-commercial, share-alike); the weights presumably the same.
  Flagged non-commercial: the pass fetches code and weights from upstream at install time.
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
  DINOv3 License (custom and gated; its terms flow down to fine-tunes). Access was granted on
  2026-12-04; each user downloads DINOv3 with their own Hugging Face access. Flagged gated.
- **Compute.** DINOv3 ViT-L/16 (303M parameters), about 0.6 GB in bf16, one pass at 256 px. Standard
  profile.
- **Risks.** Without DINOv3 access the pass abstains; only self-reported numbers.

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
  signature proves only who signed. Camera signatures (Leica, Sony, Pixel Camera, ...) are reported
  in the evidence but never lower P(AI) (decided on 2026-12-04).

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
  tooling (pyexiv2, exiv2 bindings, bundled ExifTool). The `identify` module of
  remove-ai-watermarks (Apache-2.0, rank 41) lists further signals; its identification code paths
  may be copied with attribution, never its removal code.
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
- **License.** GRIP-UNINA custom license: non-profit use only, industrial use prohibited. Flagged
  non-commercial: the pass fetches the code and weights from upstream at install time.
- **Compute.** ViT-B/14 (about 86M parameters, inferred), five 504 px crops: heavier than a 224 px
  detector. Standard profile.
- **Risks.** Its COCO-derived training data overlaps DDA's (#8), so measure their correlation.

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
- **License.** MPAID code; DINOv2 is Apache-2.0. WaRPAD's repository has no license, so that
  variant is flagged and fetched from upstream at install time.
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

### 13. PROBE (ICML 2026): [`artifact.md`](artifact.md)

- **Idea.** The paper looks for regions of the generators' output space where detectors fail and
  trains detectors on samples from them (method details not verified). It releases a ResNet-50 and
  a DINOv2 detector; this entry is the ResNet-50.
- **Results.** Self: average balanced accuracy 78.1 for the ResNet-50 checkpoint; the test sets were
  not re-checked. No independent evaluation.
- **Code and weights.** [repo](https://github.com/Amamiya-C/PROBE-AIGI-Detection) at `b145f71`;
  `ResNet50_best_model_step_19343.pth` on ModelScope (`shuinishaojiu/PROBE-AIGI-Detection`),
  94,362,899 B, pickle.
- **License.** No license for the code (all rights reserved) and none stated for the weights.
  Flagged unlicensed: the pass fetches both from upstream at install time and never copies them
  into the repository.
- **Compute.** ResNet-50 (94 MB checkpoint). Fast profile.
- **Risks.** Only self-reported numbers; a pickle checkpoint, so it goes through the audited loader.

### 14. CLIDE (WACV 2026): [`zero_shot.md`](zero_shot.md)

- **Idea.** The conditional likelihood of an image's CLIP ViT-L/14 embedding given its nearest
  neighbours in a reference set of real images. No training; the threshold comes from real scores.
- **Results.** Self: average AUC 0.91 over 20 generators and above 0.8 under the perturbations
  tested; 0.25 s per image. No independent evaluation.
- **Code and weights.**
  [repo](https://github.com/FujitsuResearch/domain-adaptive-image-detection) at `9ce640e`; weights
  `openai/clip-vit-large-patch14`. The reference set could be MPAID's own `calib` reals.
- **License.** CC BY-NC 4.0, with commercial use prohibited and patent rights reserved. Flagged
  non-commercial; a re-implementation would not escape the patent, so the pass fetches the authors'
  code at install time.
- **Compute.** One CLIP-L pass plus a nearest-neighbour search over 5,000 cached embeddings.
  Fast/standard profile.
- **Risks.** No independent evaluation. Whether the reference set may come from `calib` reals is
  open; it is settled before the pass is built.

### 15. Aligned Datasets (ICLR 2025) and Stay-Positive (ICML 2025): [`artifact.md`](artifact.md)

- **Idea.** A Corvi-style ResNet-50 (no first-layer downsampling) trained on real images against
  the same images passed through the Stable Diffusion autoencoder, so the two classes differ only by
  decoder traces. The Stay-Positive variants ignore real-image features.
- **Results.** Run by a competitor (DDA README, 11 benchmarks): 75.0 average accuracy, the best
  after DDA; Chameleon 71.0, WildRF 80.1. Independent: 45.3 mean accuracy over 12 in-the-wild sets
  (So-Fake T9). The two disagree.
- **Code and weights.** [repo](https://github.com/AniSundar18/AlignedForensics) at `e4cc011`;
  ResNet-50 pickles on Google Drive (sizes unverified).
- **License.** Code: Apache-2.0 (in `test_code/` and `training_code/`). Weights: no license stated,
  so they are flagged unlicensed and fetched from upstream at install time.
- **Compute.** About 24M parameters at native resolution, but the stride-1 stem makes activations
  about 4x larger: bound large images with crops. Fast/standard profile.
- **Risks.** Conflicting evidence; pickle weights on Google Drive, which a script must be able to
  download and pin.

### 16. OmniAID (ICML 2026): [`vfm.md`](vfm.md)

- **Idea.** A mixture of low-rank experts inside a ViT (CLIP ViT-L/14 at 336 px, or DINOv3
  ViT-L/16), one per content type (human, animal, object, scene, anime), plus a fixed artifact
  expert trained on VAE-reconstructed reals; a router mixes the top two. Trained on Mirage, the
  authors' modern dataset. The CLIP v2 checkpoint comes first.
- **Results.** Self: the README says the DINOv3 v2 checkpoint generalizes best in the wild in the
  authors' tests; the paper's tables were not transcribed. No independent evaluation.
- **Code and weights.** [repo](https://github.com/yunncheng/OmniAID) at `5217acb`;
  [HF Yunncheng/OmniAID](https://huggingface.co/Yunncheng/OmniAID) rev `279cae7` (not gated):
  `checkpoint_omniaid_v2.pth` (CLIP) and `checkpoint_omniaid_dino_v2.pth` (DINOv3), pickles of
  about 3.2 GB that include optimizer state.
- **License.** MIT for the code and, on the card, the weights; the CLIP variants contain OpenAI CLIP
  (MIT). The DINO variants contain DINOv3, so the DINOv3 License governs them: flagged gated. The
  repository's reward-model script for generator training is not copied.
- **Compute.** One ViT-L pass with per-layer expert branches; the DINOv3 variant is about 1.5x
  slower. The scoring script defaults to CUDA and loads with `weights_only=False`: go through the
  audited loader, probably with a one-time conversion to safetensors. Standard profile.
- **Risks.** No independent evidence; large pickles and custom model code to port; the Mirage
  training data is unverified.

### 17. FiSeR (ICML 2026): [`vfm.md`](vfm.md)

- **Idea.** Fine-tunes DINOv3 ViT-L/16 so that embeddings separate individual generators and real
  domains; detection by kNN against training embeddings or a light head on them.
- **Results.** Self: 98.23 AUROC and 93.43 TPR at 5% FPR averaged over WildFake, Community
  Forensics, AIGIBench, Chameleon and GenImage (trained on WildFake). No independent evaluation.
- **Code and weights.** [repo](https://github.com/heyongxin233/FiSeR) at `ad2637c`;
  [HF heyongxin233/FiSeR-DINOv3-ViT-L16](https://huggingface.co/heyongxin233/FiSeR-DINOv3-ViT-L16)
  rev `0c7bac7` (not gated): `model.safetensors`, 606,300,792 B, bf16. No head and no embedding bank
  are released.
- **License.** MIT for the code; the weights are a fine-tuned DINOv3 under the DINOv3 License:
  flagged gated.
- **Compute.** DINOv3 ViT-L/16, about 0.6 GB in bf16, at 224 px. Standard profile.
- **Risks.** Only self-reported numbers. The missing head means fitting a tiny head on `train` or a
  kNN bank of `train` embeddings (`CLAUDE.md` rule 12: its own checklist item).

### 18. MLLM pass on Qwen3-VL-8B: [`mllm.md`](mllm.md)

- **Idea.** Ask Qwen3-VL-8B-Instruct a fixed yes/no question and read P(yes) from the first answer
  token's logits; the stacker calibrates it. Scored as this zero-shot pass, 2/4/2. Veritas++
  (Qwen3-VL-8B tuned for detection with RL; it reasons before its verdict; 3/4/3) is a variant
  tried after it. Keep whichever does better on `val`, and count them as one vote.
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
- **Compute.** An 8B model in bf16 exceeds the per-backbone memory budget, so it runs in 8-bit
  (9.9 GB) on MLX (`mlx-vlm`), an optional dependency decided on 2026-12-04; the pass abstains where
  MLX is unavailable. Estimated 2-5 s per image for a logit-only answer and 20-90 s with Veritas++'s
  reasoning trace. Deep profile.
- **Risks.** Weak and biased alone. Its explanations are hallucinated in 93-100% of cases (TriDF),
  so a report may quote them only as unverified narrative. It does not count toward the quorum until
  `val` shows that it helps.

### 19. Autoencoder distance in the style of AEROBLADE (CVPR 2024): [`zero_shot.md`](zero_shot.md)

- **Idea.** A latent-diffusion image has already passed through its generator's autoencoder, so
  re-encoding it changes it little: the LPIPS distance to the reconstruction, minimised over a bank
  of autoencoders, is low for generated images. No training; a threshold on `calib`. HFI and RDD
  are variants to try only if this pass helps on `val`.
- **Results.** Self: AP 0.978-0.999 on SD and Midjourney against LAION reals. Independent (Deja
  VAE): TPR at 5% FPR 56.8% on GenImage but 5.2% on Chameleon and 8.9% on Synthbuster, while 48% of
  mildly degraded real photos are flagged; fails outside latent diffusion.
- **Code and weights.** MPAID code. Autoencoders under permissive licenses:
  `stabilityai/sd-vae-ft-mse` and `sdxl-vae` (MIT), the FLUX.1-schnell and FLUX.2-klein-4B
  autoencoders and the Qwen-Image VAE (Apache-2.0); LPIPS weights.
- **License.** MPAID code; MIT and Apache-2.0 autoencoders; LPIPS BSD-2-Clause. No flags.
  AEROBLADE's own repository has no license and is only a reference.
- **Compute.** One encode-decode per autoencoder plus LPIPS: 699 ms per image on an Apple M5 (Deja
  VAE), under 2 GB. Standard profile.
- **Risks.** Nearly useless after resizing and for closed models; preprocessing choices move scores
  a lot; adversarially fragile.

### 20. MLLM pass on Gemma-4-12B-it: [`mllm.md`](mllm.md)

- **Idea.** The same fixed yes/no question as #18, read from the first answer token's logits, on a
  second model family. Worth it only if #18 adds value on `val`.
- **Results.** Independent (REALIS): ROC-AUC 0.633 on the matched expert set and 0.584 after
  distortions, the best distorted-split AUC among the 8-12B models tested (Qwen3-VL-8B: 0.706 and
  0.555).
- **Code and weights.** [google/gemma-4-12B-it](https://huggingface.co/google/gemma-4-12B-it) rev
  `43c9d01`: 23.9 GB in bf16; 8-bit MLX port 12.7 GB (or an own conversion pinned by hash).
- **License.** Apache-2.0. No flags.
- **Compute.** 8-bit on MLX (`mlx-vlm`), 12.7 GB, as the only backbone loaded; the pass abstains
  where MLX is unavailable. Estimated 2-5 s per image. Deep profile.
- **Risks.** Weak and biased alone, one vote together with #18; hallucinated explanations; unknown
  pretraining data.

### 21. RINE (ECCV 2024): [`vfm.md`](vfm.md)

- **Idea.** CLS tokens from every intermediate block of OpenAI CLIP ViT-L/14, weighted by a trained
  importance estimator and fed to a small head. A cheap reference for the CLIP line of detectors.
- **Results.** Self: +10.6% mean accuracy over the previous best across 20 test sets. Run by
  competitors (B-Free tables): 65.0/63.0 balanced accuracy, the best of the CLIP-on-ProGAN line
  there but far below B-Free. Thresholds badly on older sets (`ensembles.md`).
- **Code and weights.** [repo](https://github.com/mever-team/rine) at `9b7fd58`; four checkpoints in
  `ckpt/` (pickles of the trainable parts, 1.1 to 42 MB), trained on ProGAN (1, 2 or 4 classes) or
  on the LDM set of Corvi et al.
- **License.** Apache-2.0 for the code and the in-repo weights; the OpenAI CLIP backbone is MIT. No
  flags.
- **Compute.** One CLIP ViT-L/14 pass at 224 px; the demo hard-codes `cuda:0`. Fast/standard
  profile.
- **Risks.** Trained on old generators, so expect it to be weak on 2025-26 ones. It shares its
  backbone with CLIDE (#14): one quorum group.

### 22. ClipDet (CVPR Workshops 2024): [`vfm.md`](vfm.md)

- **Idea.** A linear classifier on the next-to-last features of OpenCLIP ViT-L/14 (CommonPool.XL),
  trained on 10,000 real and 10,000 LDM images. The authors' script fuses it with the Corvi 2023
  ResNet-50 by a soft OR; the pass uses the CLIP classifier alone (Corvi 2023 is a skip in
  `frequency.md`).
- **Results.** Self: +6% AUC on out-of-distribution generators and +13% under impairments over the
  state of the art (abstract). No independent numbers for the released weights.
- **Code and weights.** [repo](https://github.com/grip-unina/ClipBased-SyntheticImageDetection) at
  `c76ef7f`; `weights/clipdet_latent10k/weights.pth` (5,227 B, pickle, Git LFS) and a `plus`
  variant. Backbone: LAION OpenCLIP weights, safetensors on Hugging Face.
- **License.** Apache-2.0 for the code and weights (LICENSE.md); the OpenCLIP weights are MIT. No
  flags.
- **Compute.** One ViT-L/14 pass at 224 px, about 0.6 GB in bf16. Fast/standard profile.
- **Risks.** Trained on a single LDM, so expect it to be weak on recent generators; what the `plus`
  weights add is unverified.

## Ranks 23 to 51

Same order and scores; each family page owns the details.

| # | Technique | Family | G/D/E | Score | License: code / weights | Flag | Note |
|---|---|---|---|---|---|---|---|
| 23 | BusterX++ | mllm | 2/4/2 | 4.0 | BSD-3-Clause / MIT | gated (click-through) | 10.4 GB |
| 24 | SPAI | frequency | 2/4/2 | 4.0 | Apache-2.0 / Apache-2.0; MFM backbone non-commercial | non-commercial | any resolution |
| 25 | PatchCraft | artifact | 2/4/2 | 4.0 | unclear (none on GitHub, Apache-2.0 on ModelScope) / same | unlicensed | |
| 26 | LOTA | artifact | 2/4/2 | 4.0 | MIT / none stated | unlicensed weights | |
| 27 | AIDE | artifact | 2/4/2 | 4.0 | MIT / none stated | unlicensed weights | a Phase 3 baseline in any case |
| 28 | ZED | zero_shot | 2/5/3 | 3.3 | MPAID code / MIT (SReC coder) | - | the authors' repository is a placeholder: re-implement on SReC |
| 29 | reverse-SynthID, detection path only | watermark | 2/5/3 | 3.3 | custom non-commercial / same | non-commercial | PLAN Phase 5 item 3; `.npz` codebooks only, never its pickles |
| 30 | CO-SPY | artifact | 3/3/3 | 3.0 | MIT / MIT (+ SD VAE, OpenRAIL-M) | - | |
| 31 | FGTS probes on DINOv3-7B | vfm | 3/3/3 | 3.0 | MIT / MIT probes, DINOv3 License backbone | gated (DINOv3) | 13.4 GB in bf16, deep profile |
| 32 | GAPL | vfm | 3/2/2 | 3.0 | none (MIT badge only) / MIT | unlicensed code | |
| 33 | RA-Det | vfm | 3/4/4 | 3.0 | none / "other" (research use) | unlicensed code, research-only weights | 4.37 GB with optimizer state |
| 34 | ReMoT | vfm | 2/3/2 | 3.0 | Apache-2.0 / DINOv3 License | gated (DINOv3) | |
| 35 | Deja VAE, training-free | zero_shot | 2/3/2 | 3.0 | MIT / DINOv3 License, MIT | gated (DINOv3) | |
| 36 | LaDeDa, Tiny-LaDeDa | artifact | 2/3/2 | 3.0 | Yissum research-only / same (presumed) | research-only | |
| 37 | SDAIE | forensic | 2/4/3 | 2.7 | none / none stated | unlicensed | the only learned camera-trace detector |
| 38 | Projective geometry ("Shadows don't lie") | forensic | 2/5/4 | 2.5 | MIT / none stated | unlicensed weights | three extra models |
| 39 | JPEG file structure | forensic | 1/5/2 | 2.5 | MPAID code / n.a. | - | with-metadata track only; evidence for real |
| 40 | Denoising Trajectory Biases (DTB) | zero_shot | 3/3/4 | 2.3 | none / OpenRAIL-M, BSD-3-Clause, MIT | unlicensed code | tens of seconds per image |
| 41 | remove-ai-watermarks `identify`, identification path only | provenance | 3/2/3 | 2.0 | Apache-2.0 / n.a. | - | overlaps #6 and #7; adds xAI, Samsung and Higgsfield markers |
| 42 | AIGI-Holmes | mllm | 2/3/3 | 2.0 | Apache-2.0 / Apache-2.0 | - | its expert models are not released |
| 43 | DRCT (CLIP variant) | vfm | 2/2/2 | 2.0 | none / none stated | unlicensed | |
| 44 | TextureCrop | artifact | 2/2/2 | 2.0 | none / n.a. | unlicensed | a preprocessing option for other passes |
| 45 | So-Fake-R1 | mllm | 2/4/4 | 2.0 | none / none stated | unlicensed | LoRAs on Qwen2.5-VL-7B |
| 46 | TrustMark decoder | watermark | 1/4/2 | 2.0 | MIT / MIT | - | a pointer only |
| 47 | Ivy-xDetector | mllm | 1/4/2 | 2.0 | none / none stated (Qwen Research base) | unlicensed | |
| 48 | FakeScope | mllm | 2/3/4 | 1.5 | academic-research-only / none stated | research-only, gated | its license also bars detection services and real-world decisions |
| 49 | Noise residual and noise-level statistics | forensic | 1/3/2 | 1.5 | MPAID code / n.a. | - | |
| 50 | FakeVLM | mllm | 1/3/2 | 1.5 | none / none stated (Llama 2 base) | unlicensed | 14.1 GB, tight |
| 51 | EXIF as Language | forensic | 1/4/3 | 1.3 | MIT / none stated | unlicensed weights | |

## Not runnable on this Mac today

- **Needs training or more than 24 GB, that is, cloud compute (E = 5).** LaRE^2, FakeInversion,
  TSG, LATTE, DID and SeDID (reconstruction) and LEGION's detection part (mllm) have no released
  weights, and RAW-RGB alignment (zero_shot) has neither code nor weights, so each would have to be
  trained. FakeReasoning (28.6 GB, no 8-bit port) and FakeShield (44.2 GB, CUDA-only ops) do not fit
  in 24 GB; both are skips on `mllm.md` anyway. Training and cloud compute are out of scope until I
  decide otherwise (`CLAUDE.md` rules 11 and 12).
- **No weights a script can download.** MAFDNet (artifact; a Quark netdisk link only) and MIRROR
  (vfm; the official links return 404, and a third-party mirror has unverified provenance). Each
  joins the ranking when official weights are downloadable.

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

## Decisions (2026-12-04)

1. **Order:** every technique this Mac can run first, by expected value G x D / E; anything that
   needs cloud compute after them. (This replaced an effort-first order the same day.)
2. **Licenses:** none rules a candidate out. Weights, and code without a permissive license, are
   fetched at install time; non-commercial, research-only, unlicensed and gated assets are
   flagged. No author is asked to relicense.
3. **DINOv3:** access was granted. Passes that need it (#5 SimLBR, #17 FiSeR, the DINO variants of
   #16 OmniAID; ranks 31, 34 and 35; and MIRROR) download it with each user's own Hugging Face
   access and abstain without it.
4. **MLLM runtime:** MLX (`mlx-vlm`), 8-bit, as an optional dependency (#18, #20).
5. **Camera signatures in C2PA (#6):** reported, never lowering P(AI).
6. **reverse-SynthID:** only its detection files and `.npz` codebooks, fetched from upstream at a
   pinned commit; never its removal code or its pickles. PLAN Phase 5 item 3 stays (rank 29).
7. **Issues:** ranks 1 to 22 have issues; the next rank opens when a checklist item is merged or
   rejected.
8. **Results:** every technique tried is recorded on its issue, in `EXPERIMENTS.md` and in
   `docs/CHECKLIST.md`.

Other open questions are on each family page and in `STATUS.md`.
