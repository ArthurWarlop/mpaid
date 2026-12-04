# Technique checklist

_Generated from the GitHub Issues labelled `technique` by `scripts/gen_checklist.py`; do not edit
by hand. Status is the issue's `status:*` label. Priority follows the issue number within each
status. See [`docs/survey/top15.md`](survey/top15.md) for the ranking and
[`docs/PLAN.md`](PLAN.md) section 7 for the process. The same issues are on the
[Project board](https://github.com/users/ArthurWarlop/projects/3)._

15 techniques: 15 backlog.

| Issue | Technique | Family | Status | License | Result |
|---|---|---|---|---|---|
| [#7](https://github.com/ArthurWarlop/mpaid/issues/7) | Forensic Self-Descriptions (FSD) | zero_shot | backlog | Code: CC BY-NC-SA 4.0 (non-commercial, share-alike). Weights: no separate statement, presumably the same. Local evaluation only unless the authors relicense. |  |
| [#8](https://github.com/ArthurWarlop/mpaid/issues/8) | DWT-DCT watermark decoder for SD, SDXL and FLUX.1 | watermark | backlog | MIT (invisible-watermark; vendor only the decode path). Dependencies: OpenCV Apache-2.0, PyWavelets MIT AND BSD-3-Clause. No weights. |  |
| [#9](https://github.com/ArthurWarlop/mpaid/issues/9) | Community Forensics ViT-S/384 | artifact | backlog | Code: MIT. Weights: MIT. The training set is "research purposes only": record it in the contamination ledger. |  |
| [#10](https://github.com/ArthurWarlop/mpaid/issues/10) | CuRe: PE-Core L/14 with a LoRA adapter | vfm | backlog | Apache-2.0 for the code, the adapter and the PE-Core weights. No flags. |  |
| [#11](https://github.com/ArthurWarlop/mpaid/issues/11) | SimLBR: MLP head on frozen DINOv3 ViT-L/16 | vfm | backlog | Code: no LICENSE file (all rights reserved). Heads: MIT. Backbone: DINOv3 License (custom, gated; its terms flow down to fine-tunes). Waits on the DINOv3 decision. |  |
| [#12](https://github.com/ArthurWarlop/mpaid/issues/12) | C2PA manifest validation (c2pa-python, offline) | provenance | backlog | MIT OR Apache-2.0 (c2pa-python, c2pa-rs). Dependency certifi is MPL-2.0: fine unmodified, record it. Trust lists CC-BY-4.0. No weights. |  |
| [#13](https://github.com/ArthurWarlop/mpaid/issues/13) | Unsigned-metadata parser: IPTC DigitalSourceType, AIGC label, UI tags, NovelAI | provenance | backlog | MPAID code (Apache-2.0). NovelAI repository MIT; IPTC vocabulary CC-BY-4.0 (attribution). Avoid GPL metadata tooling. No weights. |  |
| [#14](https://github.com/ArthurWarlop/mpaid/issues/14) | DDA: DINOv2-L with LoRA, trained on VAE reconstructions | vfm | backlog | Apache-2.0 for code and weights; DINOv2 Apache-2.0. No flags. |  |
| [#15](https://github.com/ArthurWarlop/mpaid/issues/15) | B-Free: DINOv2-initialized ViT, five 504 px crops | vfm | backlog | GRIP-UNINA custom license for code and weights: non-profit use only, industrial use prohibited. Local evaluation only. |  |
| [#16](https://github.com/ArthurWarlop/mpaid/issues/16) | Smaug AI Image Detector | vfm | backlog | Apache-2.0 (model card and LICENSE file). No flags. |  |
| [#17](https://github.com/ArthurWarlop/mpaid/issues/17) | DINOv2 perturbation stability (RIGID; WePe, ConV, DEnD, WaRPAD as variants) | zero_shot | backlog | MPAID code (re-implementation); DINOv2 weights Apache-2.0. WaRPAD has no license: re-implement it, do not vendor it. |  |
| [#18](https://github.com/ArthurWarlop/mpaid/issues/18) | nonescape mini | artifact | backlog | Apache-2.0 for the project; no separate license for the weights (confirm). |  |
| [#19](https://github.com/ArthurWarlop/mpaid/issues/19) | Aligned Datasets and Stay-Positive: ResNet-50 at native resolution | artifact | backlog | Code: Apache-2.0 (in `test_code/` and `training_code/`). Weights: no license stated (flag). Local evaluation only until the authors license them. |  |
| [#20](https://github.com/ArthurWarlop/mpaid/issues/20) | CLIDE: CLIP neighbours in a set of real images | zero_shot | backlog | Code: CC BY-NC 4.0, commercial use prohibited, patent rights reserved. Weights: the CLIP model card states no license (OpenAI's CLIP code is MIT). Local evaluation only. |  |
| [#21](https://github.com/ArthurWarlop/mpaid/issues/21) | MLLM pass on Qwen3-VL-8B, with Veritas++ as the tuned variant | mllm | backlog | Apache-2.0 for both models and the Veritas++ code. No flags. |  |
