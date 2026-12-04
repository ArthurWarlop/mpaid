# Technique checklist

_Generated from the GitHub Issues labelled `technique` by `scripts/gen_checklist.py`; do not edit
by hand. Status is the issue's `status:*` label; within each status, issues follow the Rank section
of their body (unranked ones last). See [`docs/survey/top15.md`](survey/top15.md) for the ranking
and [`docs/PLAN.md`](PLAN.md) section 7 for the process. The same issues are on the
[Project board](https://github.com/users/ArthurWarlop/projects/3)._

22 techniques: 22 backlog.

| Rank | Issue | Technique | Family | Status | License | Result |
|---|---|---|---|---|---|---|
| 1 | [#7](https://github.com/ArthurWarlop/mpaid/issues/7) | Forensic Self-Descriptions (FSD) | zero_shot | backlog | Code: CC BY-NC-SA 4.0 (non-commercial, share-alike). Weights: no separate statement, presumably the same. Flagged non-commercial: the pass fetches code and weights from upstream at install time. |  |
| 2 | [#8](https://github.com/ArthurWarlop/mpaid/issues/8) | DWT-DCT watermark decoder for SD, SDXL and FLUX.1 | watermark | backlog | MIT (invisible-watermark; vendor only the decode path). Dependencies: OpenCV Apache-2.0, PyWavelets MIT AND BSD-3-Clause. No weights. |  |
| 3 | [#9](https://github.com/ArthurWarlop/mpaid/issues/9) | Community Forensics ViT-S/384 | artifact | backlog | Code: MIT. Weights: MIT. The training set is "research purposes only": record it in the contamination ledger. |  |
| 4 | [#10](https://github.com/ArthurWarlop/mpaid/issues/10) | CuRe: PE-Core L/14 with a LoRA adapter | vfm | backlog | Apache-2.0 for the code, the adapter and the PE-Core weights. No flags. |  |
| 5 | [#11](https://github.com/ArthurWarlop/mpaid/issues/11) | SimLBR: MLP head on frozen DINOv3 ViT-L/16 | vfm | backlog | Code: no LICENSE file (all rights reserved). Heads: MIT. Backbone: DINOv3 License (custom, gated; its terms flow down to fine-tunes). Access was granted on 2026-12-04; each user downloads DINOv3 with their own Hugging Face access. Flagged gated. |  |
| 6 | [#12](https://github.com/ArthurWarlop/mpaid/issues/12) | C2PA manifest validation (c2pa-python, offline) | provenance | backlog | MIT OR Apache-2.0 (c2pa-python, c2pa-rs). Dependency certifi is MPL-2.0: fine unmodified, record it. Trust lists CC-BY-4.0. No weights. |  |
| 7 | [#13](https://github.com/ArthurWarlop/mpaid/issues/13) | Unsigned-metadata parser: IPTC DigitalSourceType, AIGC label, UI tags, NovelAI | provenance | backlog | MPAID code (Apache-2.0). NovelAI repository MIT; IPTC vocabulary CC-BY-4.0 (attribution). Avoid GPL metadata tooling. The identification code paths of remove-ai-watermarks (Apache-2.0) may be copied with attribution, never its removal code. No weights. |  |
| 8 | [#14](https://github.com/ArthurWarlop/mpaid/issues/14) | DDA: DINOv2-L with LoRA, trained on VAE reconstructions | vfm | backlog | Apache-2.0 for code and weights; DINOv2 Apache-2.0. No flags. |  |
| 9 | [#15](https://github.com/ArthurWarlop/mpaid/issues/15) | B-Free: DINOv2-initialized ViT, five 504 px crops | vfm | backlog | GRIP-UNINA custom license for code and weights: non-profit use only, industrial use prohibited. Flagged non-commercial: the pass fetches code and weights from upstream at install time. |  |
| 10 | [#16](https://github.com/ArthurWarlop/mpaid/issues/16) | Smaug AI Image Detector | vfm | backlog | Apache-2.0 (model card and LICENSE file). No flags. |  |
| 11 | [#17](https://github.com/ArthurWarlop/mpaid/issues/17) | DINOv2 perturbation stability (RIGID; WePe, ConV, DEnD, WaRPAD as variants) | zero_shot | backlog | MPAID code (re-implementation); DINOv2 weights Apache-2.0. WaRPAD has no license, so that variant is flagged and fetched from upstream at install time. |  |
| 12 | [#18](https://github.com/ArthurWarlop/mpaid/issues/18) | nonescape mini | artifact | backlog | Apache-2.0 for the project; no separate license for the weights. |  |
| 13 | [#24](https://github.com/ArthurWarlop/mpaid/issues/24) | PROBE ResNet-50 | artifact | backlog | Code: no license file (all rights reserved). Weights: no license stated. Flagged unlicensed: the pass fetches both from upstream at install time and never copies them into the repository. |  |
| 14 | [#20](https://github.com/ArthurWarlop/mpaid/issues/20) | CLIDE: CLIP neighbours in a set of real images | zero_shot | backlog | Code: CC BY-NC 4.0, commercial use prohibited, patent rights reserved. Weights: the CLIP model card states no license (OpenAI's CLIP code is MIT). Flagged non-commercial; a re-implementation would not escape the patent, so the pass fetches the authors' code at install time. |  |
| 15 | [#19](https://github.com/ArthurWarlop/mpaid/issues/19) | Aligned Datasets and Stay-Positive: ResNet-50 at native resolution | artifact | backlog | Code: Apache-2.0 (in `test_code/` and `training_code/`). Weights: no license stated, so they are flagged unlicensed and fetched from upstream at install time. |  |
| 16 | [#27](https://github.com/ArthurWarlop/mpaid/issues/27) | OmniAID: mixture-of-experts detector (CLIP v2 first) | vfm | backlog | Code: MIT. Weights: MIT on the card; the CLIP variants contain OpenAI CLIP (MIT). The DINO variants contain DINOv3 ViT-L/16, so the DINOv3 License governs them: flagged gated, used with each user's own access. Not copied: the script that uses the detector as a reward model for generator training. |  |
| 17 | [#28](https://github.com/ArthurWarlop/mpaid/issues/28) | FiSeR: fine-grained source embeddings on DINOv3 | vfm | backlog | Code: MIT. Weights: DINOv3 License (a fine-tuned DINOv3, stated on the card): flagged gated. |  |
| 18 | [#21](https://github.com/ArthurWarlop/mpaid/issues/21) | MLLM pass on Qwen3-VL-8B, with Veritas++ as a variant | mllm | backlog | Apache-2.0 for both models and the Veritas++ code. No flags. Veritas++ (3/4/3) is a variant tried after the zero-shot pass. |  |
| 19 | [#29](https://github.com/ArthurWarlop/mpaid/issues/29) | Autoencoder distance in the style of AEROBLADE | zero_shot | backlog | MPAID code; the autoencoders above are MIT or Apache-2.0 and LPIPS is BSD-2-Clause. No flags. (AEROBLADE's own repository has no license and is not used.) |  |
| 20 | [#30](https://github.com/ArthurWarlop/mpaid/issues/30) | MLLM pass on Gemma-4-12B-it, zero-shot | mllm | backlog | Apache-2.0 (the card links a verbatim Apache 2.0 page). No flags. |  |
| 21 | [#25](https://github.com/ArthurWarlop/mpaid/issues/25) | RINE: CLIP ViT-L/14 intermediate blocks | vfm | backlog | Apache-2.0 for the code and the in-repo weights; the OpenAI CLIP backbone is MIT. No flags. |  |
| 22 | [#26](https://github.com/ArthurWarlop/mpaid/issues/26) | ClipDet: linear probe on OpenCLIP ViT-L/14 | vfm | backlog | Apache-2.0 for the code and weights (LICENSE.md); the OpenCLIP weights are MIT. No flags. |  |
