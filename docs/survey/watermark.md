# Invisible watermarks (`watermark`)

_Surveyed 2026-12-03 and 2026-12-04. Links opened and licenses read on those dates; commits are the
default-branch HEAD when checked._

**Role in MPAID.** The watermark pass decodes invisible watermarks that real generators embed with a
public message or key. A decoded message lives in the pixels, so unlike metadata it can survive
stripping and counts on the pixels-only tracks. It only helps when three things hold: a public
decoder exists, a known in-the-wild generator embeds a message that decoder can check, and the
watermark survives the degradations of the track. A match far above chance is strong evidence; no
match proves nothing.

**Bottom line.**

- **Try (fast, CPU): a vendored DWT-DCT decoder** (from `invisible-watermark`, MIT) that checks the
  known public messages: SDXL 48-bit `0xB3EC907BB19E` (Stability reference code; diffusers SDXL
  pipelines by default when `invisible-watermark` is installed), FLUX.1 reference CLI `0x2AFE879CF52E`
  (46 bits), and the legacy SD 1.x "StableDiffusionV1" and SD 2.x "SDV2" scripts. Low recall: it
  breaks under resizing and cropping, and most UIs (A1111, ComfyUI, Fooocus) and newer reference code
  (FLUX.2, SD3.5, Qwen-Image, HiDream, Kandinsky) never embed it.
- **Maybe, as a pointer only: TrustMark** (MIT code and weights). It finds Adobe Durable Content
  Credentials and other C2PA soft bindings, but anyone can watermark any image, so presence is not
  evidence of AI; the payload only resolves to a manifest online.
- **Skip for detection: WAM, Video Seal, Pixel Seal** (MIT): public decoders, but no in-the-wild
  generator found that embeds them with a public message. Also skip **Stable Signature** (CC-BY-NC,
  only a demo key) and **InvisMark** research weights (Microsoft's production format differs).
- **reverse-SynthID, detection path only** (custom non-commercial license with revenue share,
  pickled codebooks, self-reported results only; the repository is mainly about removal). Decided
  on 2026-12-04: use only its detection code and its `.npz` codebooks (PLAN Phase 5 item 3).
- **Online only, no public decoder:** SynthID (Google; also on OpenAI images since May 2026), Meta
  Content Seal, Amazon Titan/Nova, TikTok. Google's AI Content Detection API is a Private Preview
  classifier, an optional online plugin only if access is granted.

## Summary

| Candidate | Venue | Code | Weights | License (code / weights) | 24 GB mps | Verdict (G/D/E) |
|---|---|---|---|---|---|---|
| DWT-DCT decoder for SDXL / FLUX.1 / SD 1-2 messages (invisible-watermark) | none (library) | yes | none (signal processing) | MIT / n.a. | CPU, 60-200 ms | try (2/5/1) |
| TrustMark | ICCV 2025 | yes | yes (.ckpt and ONNX, Adobe CDN) | MIT / MIT | CPU OK, decoders about 20-35 MB | maybe, pointer only (1/4/2) |
| Watermark Anything (WAM) | ICLR 2025 | yes (archived) | yes (.pth, 378 MB) | MIT / MIT (SA-1B model; COCO model CC-BY-NC) | mps or CPU, ViT at 256 px | skip (1/3/3) |
| Video Seal / Pixel Seal | arXiv | yes | yes (.pth, 165 MB) | MIT / MIT | mps or CPU | skip (1/3/3) |
| Stable Signature | ICCV 2023 | yes | yes (TorchScript extractor) | CC-BY-NC-4.0 / CC-BY-NC-4.0 | CPU | skip (1/3/2), non-commercial |
| InvisMark | WACV 2025 | yes | research weights (OneDrive) | MIT / unverified | mps or CPU | skip (1/3/3) |
| reverse-SynthID (spectral SynthID detection) | none | yes | codebooks in repo (.pkl, .npz) | custom non-commercial / same | CPU | maybe, detection path only (2/5/3) |
| SynthID, Content Seal, Amazon, TikTok watermarks | SynthID-Image: arXiv | no public decoder | no | proprietary | online only | skip offline |

## Candidates

### DWT-DCT decoder for public generator messages (invisible-watermark; no venue)

- **Idea.** `invisible-watermark` hides a bit string in DWT-then-DCT coefficients of one colour
  channel. Generators that call it with a fixed public message can be recognised by decoding the bits
  and counting matches. Messages verified in code:
  - SD 1.x CompVis `txt2img.py` (CreativeML Open RAIL-M): bytes "StableDiffusionV1";
  - SD 2.x reference scripts: "SDV2" (`Stability-AI/stablediffusion` now returns 404; verified in a
    vendored copy);
  - SDXL: 48 bits `0xB3EC907BB19E` (`sgm/inference/helpers.py` in Stability generative-models;
    `StableDiffusionXLWatermarker` in diffusers). diffusers SDXL pipelines add it by default when the
    package is installed (`add_watermarker` defaults to `is_invisible_watermark_available()`) and skip
    images smaller than 256 px;
  - FLUX.1 reference CLI (`save_image` in black-forest-labs/flux): `0x2AFE879CF52E`, embedded as 46
    bits because `bin()` drops the leading zeros;
  - FLUX.2 reference: the embedding call is commented out in `scripts/cli.py`;
  - no watermark code found in the Stability-AI/sd3.5, StableCascade, Kandinsky-3, kandinsky-5,
    HiDream-I1 or Qwen-Image repositories; A1111, ComfyUI and Fooocus never call it; SD.Next and
    InvokeAI offer optional user watermarks (InvokeAI's default text is "InvokeAI").
  DeepFloyd IF in diffusers uses a visible 62x62 corner logo, not this library.
- **Reported results.** Stability's `scripts/demo/detect.py` (self-reported, matched bits out of 48):
  27 or fewer means no watermark; 28-33 partial; 34-35 likely, with 0.02% false positives on 10,000
  real images; 36 or more very likely, with no false positives in their test. The script warns to
  decode at the original size and that anyone can add the watermark.
- **Unseen generators and degradations.** The library README: robust to JPEG, noise, colour filters
  and brightness; not robust to resizing or aspect-changing crops; weak on screenshots of web pages
  and flat backgrounds. So screenshots and social-media resizing usually erase it. No independent
  prevalence study found (unverified). FLUX's 46-bit message needs its own threshold.
- **Code and weights.** [invisible-watermark](https://github.com/ShieldMnt/invisible-watermark) at
  `68d0376` (last commit 2023-08-25; unmaintained). No weights. `import imwatermark` pulls in torch
  through `rivaGan.py`, so vendor only the decode path of `maxDct.py` (134 lines; numpy, OpenCV,
  PyWavelets) into `third_party/`, not the embedding code.
- **License.** MIT. Dependencies: opencv-python-headless (Apache-2.0), PyWavelets (MIT AND
  BSD-3-Clause).
- **Compute.** CPU: decode about 60 ms at 600x600 and 150-200 ms at 1920x1080 (README). Profile:
  fast.
- **Verdict.** try. G/D/E = 2/5/1. A strong, source-specific signal that survives metadata
  stripping; low recall, forgeable, so calibrate thresholds on real `calib` images.
- **Registry.** repos `gh-shieldmnt-invisible-watermark`, `gh-stability-ai-generative-models`,
  `gh-compvis-stable-diffusion`, `gh-huggingface-diffusers`, `gh-black-forest-labs-flux`,
  `gh-black-forest-labs-flux2`.

### TrustMark (ICCV 2025)

- **Idea.** A learned encoder/decoder watermark for images of any resolution with a 100-bit payload
  and selectable BCH error correction (BCH_SUPER 40 data bits, BCH_5 61, BCH_4 68, BCH_3 75).
  Presence is decided by a successful ECC decode. Variants Q (default), B, C (compact) and P
  (perceptual, decodes at 224 px); the C2PA soft-binding list registers Q, C, P and F (F added
  2026-10-14). Adobe uses it for Durable Content Credentials: the payload is an identifier used to
  look up a C2PA manifest in a cloud repository.
- **Reported results.** Self-reported (FAQ, paper): variant Q exceeds 96% bit accuracy at about
  42-45 dB PSNR under severe noise; trained to survive resharing, screenshots and printing.
- **Unseen generators and degradations.** Embedded by Adobe's Content Authenticity tools and other
  soft-binding adopters on any content, AI or not. No large published false-positive study found;
  remove-ai-watermarks (secondary) rejects schema BCH_3 because of persistent false positives on
  unmarked images. W-Bench (independent) finds most watermarks fail after generative editing.
- **Code and weights.** [adobe/trustmark](https://github.com/adobe/trustmark) at `4c60b9f`
  (2026-11-11). Weights are downloaded on first use from the Adobe CDN
  (`cai-watermark.adobe.net/watermarking/trustmark-models/`, moved from Netlify in April 2026) as
  `.ckpt` (pickle, loaded with a plain `torch.load` in the package) and ONNX, checked only by MD5;
  decoders about 35 MB (C about 20 MB). The repository also includes watermark-removal functions.
- **License.** Code MIT; models MIT (README and LICENSE). PyPI `trustmark` 0.9.2 is MIT.
- **Compute.** ResNet-class decoders; CPU-friendly through onnxruntime (MIT). Profile: fast.
- **Verdict.** maybe, as a pointer only. G/D/E = 1/4/2. Report "durable credential present" in the
  evidence, never as an AI vote; use the ONNX decoders with SHA-256-pinned files, not the pickles.
- **Registry.** papers `trustmark-2025`; repos `gh-adobe-trustmark`,
  `gh-c2pa-org-softbinding-algorithm-list`.

### Watermark Anything (ICLR 2025)

- **Idea.** Localized watermarking: the extractor (a SAM-style ViT at 256 px) predicts a per-pixel
  detection mask plus a 32-bit message, so presence can be detected without knowing the message.
- **Reported results.** Self-reported (ICLR 2025): competitive imperceptibility and robustness,
  especially against inpainting and splicing; distinct 32-bit messages recovered with less than 1 bit
  error from several small regions (each no larger than 10% of the image).
- **Unseen generators and degradations.** No in-the-wild generator found that embeds WAM with the
  public model. Meta's 2026 product watermark is "Content Seal", which is proprietary. A hit would
  only mean someone used the open embedder.
- **Code and weights.** [watermark-anything](https://github.com/facebookresearch/watermark-anything)
  (archived) at `2c08af0` (2025-06-20). Weights: [Hugging Face](https://huggingface.co/facebook/watermark-anything)
  `checkpoint.pth`, 377,825,938 bytes, pickle (also on dl.fbaipublicfiles.com).
- **License.** Code MIT. The released model trained on SA-1B is MIT; the paper's COCO model is
  CC-BY-NC.
- **Compute.** ViT encoder at 256 px; fine on mps or CPU. Profile: standard.
- **Verdict.** skip. G/D/E = 1/3/3. Nothing in the wild to detect; pickle checkpoint.
- **Registry.** papers `wam-2025`; repos `gh-facebookresearch-watermark-anything`.

### Video Seal and Pixel Seal (arXiv)

- **Idea.** Meta's open image and video watermarking family: Video Seal (v1.0, 256 bits), Pixel Seal
  (adversarial-only training, December 2025) and ChunkySeal (high capacity, arXiv 2510.12812).
- **Reported results.** Self-reported state-of-the-art robustness/imperceptibility trade-off (README).
- **Unseen generators and degradations.** Third-party C2PA soft-binding deployments register
  VideoSeal/PixelSeal identifiers (aiwatermark, Reconize, ImmoStory, Original Pictures, Jeevo) for
  provenance of arbitrary content; presence is not evidence of AI. No major generator found that
  embeds them with a public message.
- **Code and weights.** [videoseal](https://github.com/facebookresearch/videoseal) at `f12875a`
  (2026-11-10). Weights: [Hugging Face](https://huggingface.co/facebook/video_seal) `checkpoint.pth`
  164.9 MB (pickle); Pixel Seal on dl.fbaipublicfiles.com. The repository also contains `wmforger/`,
  a watermark-forging attack (NeurIPS 2025 paper).
- **License.** Code and models MIT.
- **Compute.** Small models; mps or CPU. Profile: fast to standard.
- **Verdict.** skip. G/D/E = 1/3/3.
- **Registry.** papers `videoseal-2024`, `pixelseal-2025`; repos `gh-facebookresearch-videoseal`.

### Stable Signature (ICCV 2023)

- **Idea.** Fine-tune the latent-diffusion VAE decoder so that every generated image carries a fixed
  48-bit signature, read by a pre-trained extractor followed by a statistical test.
- **Reported results.** Self-reported (ICCV 2023): after cropping a text-to-image output to 10% of its
  content, the origin is detected with 90+% accuracy at a false-positive rate below 1e-6.
- **Unseen generators and degradations.** The only public key is the demo SD2 decoder key
  (`111010110101000001010111010011010100010000100111`). IMATAG publishes a detector for its own "BZH"
  SDXL VAE ([HF](https://huggingface.co/imatag/stable-signature-bzh-detector-resnet18), MIT,
  `pytorch_model.bin` 44.8 MB); in-the-wild use unknown.
- **Code and weights.** [stable_signature](https://github.com/facebookresearch/stable_signature) at
  `c91217c` (2026-05-11); extractor `dec_48b_whit.torchscript.pt`.
- **License.** Code and models CC-BY-NC-4.0 (non-commercial).
- **Compute.** Small CNN, CPU.
- **Verdict.** skip. G/D/E = 1/3/2. Non-commercial and no in-the-wild key.
- **Registry.** papers `stable-signature-2023`; repos `gh-facebookresearch-stable-signature`.

### InvisMark (WACV 2025)

- **Idea.** Microsoft's high-capacity neural watermark for high-resolution AI images (the paper
  demonstrates 256-bit payloads); the released research weights carry 100 bits without error
  correction.
- **Reported results.** Self-reported (WACV 2025): PSNR about 51 and SSIM about 0.998, with over 97%
  bit accuracy across various image manipulations.
- **Unseen generators and degradations.** Microsoft Paint registers C2PA soft binding
  `com.microsoft.invismark.1`; per remove-ai-watermarks (secondary) production uses a different
  local 144-bit format, so decoding production outputs with the research weights is unverified.
- **Code and weights.** [InvisMark](https://github.com/microsoft/InvisMark) at `8d5ce55`
  (2024-11-18); research weights on OneDrive.
- **License.** Code MIT; weights have no separate license text (unverified).
- **Compute.** mps or CPU.
- **Verdict.** skip. G/D/E = 1/3/3.
- **Registry.** papers `invismark-2025`; repos `gh-microsoft-invismark`.

### reverse-SynthID (GitHub project, no venue)

- **Idea (detection part only).** Estimates SynthID's spectral carrier frequencies from many Gemini
  outputs and scores phase coherence at those carriers. The v3 path downsamples to 512 px with
  hard-coded carriers (confidence = 0.8 * phase + 0.2 * cvr, threshold 0.5); the v4 path uses one
  profile per (model, height, width) at native resolution. v3 codebook profiles: 1024x1024 and
  1536x2816; v4 per-model profiles for gemini-3.1-flash-image-preview and nano-banana-pro-preview
  (the README says 14 profiles over 7 resolutions; the exact list is unverified).
- **Reported results.** A self-reported "90% detection" badge; no independent evaluation found; no
  false-positive rate on real photos.
- **Unseen generators and degradations.** Gemini models and listed resolutions only; behaviour after
  resizing, cropping or JPEG is unverified. SynthID on OpenAI images (since May 2026) is not covered.
- **Code and weights.** [reverse-SynthID](https://github.com/aloshdenny/reverse-SynthID) at `b110836`
  (2026-07-17), about 5.1k stars. Codebooks in the repo: pickles `robust_codebook.pkl` (12.6 MB) and
  `synthid_codebook.pkl` (9.4 MB, loaded with `pickle.load`) and `.npz` files (22.9, 47.4, 24.3 MB),
  built from Gemini outputs. The repository is mainly a watermark-removal project.
- **License.** Custom "reverse-SynthID Research License v1.0": non-commercial only, attribution and
  citation, commercial use only under a license with at least 7.5% revenue share, no sublicensing,
  copyleft on derivatives of the detection method. The codebooks fall under the same terms, so they
  cannot be redistributed with Apache-2.0 MPAID. Flags: non-commercial, research-only, custom,
  copyleft.
- **Compute.** CPU FFTs. Profile: fast.
- **Verdict.** maybe, detection path only. G/D/E = 2/5/3. Decided on 2026-12-04: a pass may use its
  detection files only (rule 6), fetched from upstream at a pinned commit, and its `.npz` codebooks
  with `allow_pickle=False`, never the pickles. Its license is flagged non-commercial.
- **Registry.** repos `gh-aloshdenny-reverse-synthid`.

### SynthID and other proprietary watermarks (online only)

- **SynthID-Image** ([arXiv 2510.09263](https://arxiv.org/abs/2510.09263), Gowal et al.,
  2025-10-10, no venue) describes Google's deployed image watermark (over ten billion images and
  video frames; verification for trusted testers) and benchmarks an external variant, SynthID-O,
  available through partnerships. No public decoder or weights. Verification: SynthID Detector
  portal and the Gemini app (never automate either; rule 7), and OpenAI's verifier for its own
  images.
- **Google AI Content Detection API** ([docs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/ai-content-detection)):
  Private Preview, a classifier for Google and third-party AI images (not SynthID-only), no C2PA
  support. Optional online plugin (`needs_network=True`) only if access is granted.
- **Amazon** Titan Image Generator and Nova Canvas embed an invisible watermark with online
  detection in Bedrock ([docs](https://docs.aws.amazon.com/bedrock/latest/userguide/watermarking.html)).
- **Meta** Muse Image uses "Content Seal", checked at meta.ai/identification. **TikTok** is testing
  an invisible watermark only it can read. **Midjourney**: none found. **Chinese vendors**:
  GB 45438-2025 permits but does not require watermarks; vendor schemes are undocumented.
- **Verdict.** skip offline (no decoder). G/D/E not scored.
- **Registry.** papers `synthid-image-2025`.

## C2PA soft-binding algorithm list

[c2pa-org/softbinding-algorithm-list](https://github.com/c2pa-org/softbinding-algorithm-list) at
`2ed92bb` (2026-12-03, CC-BY-4.0) has 83 entries, watermarks and fingerprints, including Digimarc,
ATSC, ISCC, TrustMark Q/C/P/F, Adobe ICN fingerprint, Steg.AI, Trufo PawPrint, Imatag LaMark,
NexGuard, Mentaport, Microsoft InvisMark and WavMark, ContentLens, MarkAny, VideoSeal/PixelSeal
deployments, Adobe FlowMark/HierMark and BlockFact. It tells a validator which decoder to run and
which manifest repository to query; no entry declares "AI". MPAID can use it to name a decoded soft
binding in the evidence report.

## Benchmarks

**WAVES** ([ICML 2024](https://proceedings.mlr.press/v235/an24a.html)) benchmarks image-watermark
robustness with a standardised protocol of 26+ stress tests, from classic distortions to diffusion
(regeneration) and adversarial attacks, scored on image-quality loss versus detection after
attack. Repository [umd-huang-lab/WAVES](https://github.com/umd-huang-lab/WAVES) has no license
file (all rights reserved). Relevance: expect any watermark negative to mean little
after regeneration-style processing.

**W-Bench and VINE** ([ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/d077bc9ea82a2998ca6b2d0158b5ac6e-Abstract-Conference.html))
evaluate 11 watermarking methods against image editing (regeneration, global and local editing,
image-to-video) and find that most fail after editing; VINE, built on SDXL-Turbo, is proposed as a
more robust watermark. Repository [Shilin-LU/VINE](https://github.com/Shilin-LU/VINE) is under the
NTUITIVE non-commercial license, while the Hugging Face VINE-B-Dec and VINE-R-Dec cards say MIT:
conflicting, treat as non-commercial.

## Not pursued

- Tree-Ring ([NeurIPS 2023](https://proceedings.neurips.cc/paper_files/paper/2023/hash/b54d1757c190ba20dbc4f9e4a2f54149-Abstract-Conference.html)),
  Gaussian Shading ([CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/html/Yang_Gaussian_Shading_Provable_Performance-Lossless_Image_Watermarking_for_Diffusion_Models_CVPR_2024_paper.html)),
  RingID ([ECCV 2024](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/4104_ECCV_2024_paper.php)):
  keyed watermarks in the initial noise; detection needs the secret key and diffusion inversion of
  the generator; no public in-the-wild key. Same for "Hidden in the Noise" and "An Undetectable
  Watermark for Generative Image Models" (both ICLR 2025).
- RivaGAN (inside invisible-watermark): needs torch and an ONNX model; no generator known to use it.
- IMATAG BZH Stable Signature detector: no known in-the-wild use.
- VINE: non-commercial license; no generator known to embed it.
- [hackerfactor/reverse-SynthID-C](https://github.com/hackerfactor/reverse-SynthID-C) (C port of
  reverse-SynthID; GitHub reports NOASSERTION, license text not read): same method and blockers.

## Open questions

- **DWT-DCT thresholds.** Calibrate on real `calib` images to keep false positives well below the
  1% target (Stability's 36-of-48 rule had none in 10,000); derive the 46-bit FLUX threshold the
  same way.
- **TrustMark.** Is "durable credential present" worth an evidence line, and may an optional online
  plugin resolve the manifest (`needs_network=True`)?
- **reverse-SynthID.** Decided on 2026-12-04: it stays in the Phase 5 plan, as its detection files
  and `.npz` codebooks only (see its entry).
- **Google AI Content Detection API.** Optional online plugin only if access is granted.
- **Fixtures.** Watermarked test images need a lawful source: locally generated SDXL images (model
  weights under their own licenses) or permissively licensed samples.
