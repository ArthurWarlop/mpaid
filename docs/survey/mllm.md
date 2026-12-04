# Multimodal LLMs as detectors and explainers (`mllm`)

_Surveyed 2026-12-03 and 2026-12-04. Links opened and licenses read on those dates; commits are the
default-branch HEAD when checked; Hugging Face (HF) revisions are the `sha` returned by the HF API.
Numbers are self-reported unless marked independent. Times per image are estimates, not
measurements._

**Role in MPAID.** An `mllm` pass shows the image to an open multimodal LLM (vision encoder plus a
4-9B language model) with a fixed question and turns the answer-token logits into a P(AI) for the
stacker, optionally with a short rationale for the report. MLLMs judge mostly semantics and physics
(hands, text, lighting, object coherence) on a resized image, so their errors should correlate less
with pixel and frequency detectors. They need 9-18 GB and seconds to a minute per image, so they
belong to the `deep` profile only, one model loaded at a time, off by default.

**Bottom line.**

- Zero-shot open MLLMs are weak and biased detectors in every independent study found. 2024-era
  7-8B models sit at chance on LOKI (45-55% judgment accuracy) and miss most fakes in FakeBench and
  DFBench (Qwen2.5-VL-7B catches 43.9% of DFBench fakes, LLaVA-OneVision-7B 7.7%). Newer models are
  better but modest: REALIS (2026) measures ROC-AUC 0.706 for Qwen3-VL-8B on its hard matched set
  and 0.555 after distortions; "thinking" variants scored lower. No NTIRE 2026 team used an MLLM.
- One training-free pass is still worth a try: Qwen3-VL-8B-Instruct (Apache-2.0) scored through
  answer-token logits and calibrated by the stacker. Its value would be a weak signal from a
  different architecture and preprocessing, not accuracy; it should not count toward the quorum
  until `val` shows it helps.
- Among detection-tuned MLLMs, only Veritas++ (arXiv 2026, on Qwen3-VL-8B, Apache-2.0 code and
  weights) combines a usable license, a standard checkpoint and broad in-the-wild results
  (self-reported: Chameleon 88.9% accuracy, WildRF 96.4%, GPT-Image-2 73.6%). Nobody has evaluated
  it independently yet, and it writes a reasoning trace before answering (slow). AIGI-Holmes
  (ICCV 2025) and BusterX++ (2026) are second-tier maybes.
- Most well-known 2025 MLLM detectors are weak or hard to use for MPAID: FakeVLM, So-Fake-R1,
  LEGION and Ivy-xDetector publish weights with no license (usable since 2026-12-04, flagged);
  LEGION's detection weights are lost; FakeScope's license allows academic research only; SIDA, FakeShield and FakeReasoning are pickle and/or
  13-22B and partly about editing; AntifakePrompt catches 9.2% of modern fakes in DFBench.
- MLLM explanations are not evidence. TriDF (CVPR 2026, independent) finds at least one
  hallucinated artifact in 93-100% of the image explanations of each of the 8 models in its image
  table (FakeVLM 100%, Qwen3-VL-8B 99.9%, Gemini 2.5 Pro 93.3%). The report may quote MLLM text
  only as an unverified narrative.
- Memory: the 8-9B candidates need 15-18 GB in bf16, above the 13.4 GB per-backbone budget. An
  8-bit copy (about 9-10 GB; MLX and GGUF ports exist for the base models, fine-tunes would need a
  local conversion) is the realistic route. Decided on 2026-12-04: MLX (`mlx-vlm`).

## Summary

| Candidate | Venue | Code | Weights | License (code / weights) | 24 GB mps | Verdict (G/D/E) |
|---|---|---|---|---|---|---|
| Qwen3-VL-8B-Instruct, zero-shot logit score | arXiv 2025 (tech report) | QwenLM/Qwen3-VL | HF safetensors, 17.5 GB bf16; MLX 8-bit 9.9 GB; GGUF Q8_0 8.7 GB | Apache-2.0 / Apache-2.0 | 8-bit only | try, 2/4/2 |
| Veritas++ | arXiv 2026 | EricTan7/VeritasPP | HF safetensors, 17.6 GB | Apache-2.0 / Apache-2.0 (card) | 8-bit only | try, 3/4/3 |
| AIGI-Holmes | ICCV 2025 | wyczzy/AIGI-Holmes | HF safetensors, 15.1 GB (MLLM only, experts missing) | Apache-2.0 / Apache-2.0 (card); NC training data | tight in fp16 | maybe, 2/3/3 |
| BusterX++ (2026 revision) | arXiv | l8cv/BusterX | HF safetensors, 10.4 GB, click-through gate | BSD-3-Clause / MIT | fits | maybe, 2/4/2 |
| Gemma-4-12B-it, zero-shot | model card | not needed | HF, 23.9 GB bf16; MLX 8-bit 12.7 GB | - / Apache-2.0 | 8-bit only | maybe, 2/4/2 |
| Qwen2.5-VL-7B and other open MLLMs, zero-shot | various | various | HF | mostly Apache-2.0 or MIT; Gemma 3, Llama, Qwen2.5-VL-3B custom | 8-bit | skip, 1/4/2 |
| So-Fake-R1 | arXiv | hzlsaber/So-Fake | HF: 2 LoRA (safetensors) + 4 heads (.pt pickle) on Qwen2.5-VL-7B | none / none stated | 8-bit only | maybe, no license, 2/4/4 |
| FakeVLM | NeurIPS 2025 | opendatalab/FakeVLM | HF safetensors, 14.1 GB | none / none stated (Llama 2 base) | tight | maybe, no license, 1/3/2 |
| Ivy-xDetector | ICMR 2026 | Pi3AI/Ivy-Fake | HF safetensors, 7.5 GB | none / none stated (Qwen Research base) | fits | maybe, no license, 1/4/2 |
| FakeScope | arXiv | Yixuanli423/FakeScope | HF, gated (manual approval) | academic-research-only / none stated | tight | maybe, research-only, 2/3/4 |
| SIDA | CVPR 2025 | hzlsaber/SIDA | HF pickle .bin, 16.2 GB (7B), 28.8 GB (13B) | none / Llama 2 license | 7B tight, 13B no | skip, 1/3/4 |
| AntifakePrompt | ICLR 2025 workshop | nctu-eva-lab/AntifakePrompt | Google Drive .pth (pickle) + Vicuna-7B v1.3 | BSD-3-Clause / none stated; base non-commercial | fits | skip, 1/3/4 |
| FakeReasoning | IEEE TIP 2026 | PRIS-CV/FakeReasoning | HF safetensors, 28.6 GB + DINOv2 .pth | none / Apache-2.0 (card); NC training data | no | skip, 2/3/5 |
| FakeShield | ICLR 2025 | zhipeixu/FakeShield | HF, 44.2 GB (safetensors + pickle) | Apache-2.0 / Apache-2.0 (card), Llama 2 base | no | skip for v1, 1/3/5 |
| LEGION | ICCV 2025 | opendatalab/LEGION | localization weights only (pickle, 16.8 GB); detection weights lost | none / none stated | - | blocked |

## Candidates

### Open MLLMs used zero-shot: Qwen3-VL-8B-Instruct, Gemma-4-12B-it, Qwen2.5-VL-7B and others

- **Idea.** Ask an off-the-shelf instruction-tuned MLLM a fixed question ("Is this image
  AI-generated? Answer yes or no.") and read P(yes) from the first answer token's logits, or
  compare the likelihoods of two options. No training. Several papers already score MLLMs this way:
  DFBench (softmax over the log-probabilities of options A/B), AntifakePrompt (ranks "yes"/"no"),
  AIGI-Holmes (real/fake token probabilities), FakeScope ("token soft-scoring"). Free-text answers
  make poor scores: refusals (up to 100% for some GPT-4V prompts, Jia et al.) and unparsable
  outputs (zero-shot Qwen3.5-4B answers correctly on 25.6% of real and 11.5% of fake images in the
  BusterX++ paper).
- **Reported results.** None from the model authors.
- **Unseen generators and degradations (all independent of the model authors).**

| Study (venue) | Data | Models | Result |
|---|---|---|---|
| Jia et al. (CVPRW 2024) | 1k FFHQ real faces, 1k StyleGAN2, 1k LDM faces | GPT-4V, Gemini 1.0 (closed) | AUC raw StyleGAN2/LDM: GPT-4V 77.2/79.5, Gemini 76.6/75.1; GPT-4V accuracy on real faces 51.2%. Faces only |
| FakeBench (IEEE TIFS 2025) | 6k images: 3k real (ImageNet, DIV2K), 3k from 10 generators | 14 LMMs | Overall accuracy: GPT-4V 78.0, mPLUG-Owl2 71.8, InternLM-XC2-VL 62.3, LLaVA-1.5 57.7, Qwen-VL 56.4 (chance 50.2); fake accuracy below 50% for all open models but InstructBLIP (67.8) |
| LOKI (ICLR 2025) | image judgment questions | 22 open, 6 closed | Judgment accuracy: Qwen2-VL-7B 47.8, LLaVA-OV-7B 49.8, InternVL2-8B 49.7, Qwen2-VL-72B 53.2, GPT-4o 63.4; AIDE 63.1; humans 80.1; random 50.5 |
| Forensics-Bench (CVPR 2025) | 63k multiple-choice questions, 112 forgery types | 22 open, 3 closed | Best overall 66.7% (LLaVA-NeXT-34B); GPT-4o 57.9% |
| DFBench (arXiv 2025) | 12 open generators (FLUX, SD3.5, PixArt-Sigma, Kolors, Infinity, Janus, ...) | Qwen2.5-VL, InternVL2.5/3, LLaVA-OV, Gemini 1.5 Pro | Accuracy on AI-generated / real: Qwen2.5-VL-7B 43.9/84.7, InternVL3-9B 35.0/79.7, LLaVA-OV-7B 7.7/86.5, Qwen2.5-VL-72B 67.6/86.4; AntifakePrompt 9.2/82.5; UnivFD 10.3/94.2 |
| PGT (arXiv; NeurIPS 2025 workshop) | D3, DF40, GenImage (2k subsets) | Qwen2.5-VL-7B, LLaVA-OV-7B, Llama-3.2-11B-Vision | Macro-F1 40.1-60.4 plain, 52.1-71.8 with a response prefill |
| REALIS (arXiv 2026) | REALIS-Expert (matched real/synthetic), plus distortions | Qwen3-VL, Qwen2.5-VL, InternVL3.5, Gemma 4 | ROC-AUC Expert / Expert-Distorted: Qwen3-VL-8B 0.706/0.555 (thinking 0.613/0.522), Qwen3-VL-4B 0.639/0.516, Qwen2.5-VL-7B 0.617/0.508, InternVL3.5-8B 0.536/0.490, Gemma-4-12B 0.633/0.584, Gemma-4-31B 0.705/0.622; best pretrained conventional detector 0.550 on the hardest processed split |
| LITE (arXiv 2026) | B-RRDataset: original, social-media transferred, re-digitized | 6 VLMs, 7-12B | Accuracy 0.41-0.71; best Qwen2.5-VL-7B 0.706 (original), Pixtral-12B 0.652 (social), 0.581 (re-digitized) |
| TriDF (CVPR 2026) | 16 deepfake types; image part not limited to fully generated images | Qwen3-VL, InternVL3.5, FakeVLM, FakeShield, GPT-5, Gemini 2.5 Pro | Image accuracy: Qwen3-VL-8B 0.621, InternVL3.5-8B 0.418, FakeVLM 0.474, FakeShield 0.405, GPT-5 0.657, Gemini 2.5 Pro 0.731; share of explanations with a hallucinated artifact 0.93-1.00 |
| ForeAgent paper (arXiv 2026), baselines | Chameleon | Qwen3-VL-8B/32B, Llama-3.2-11B-Vision | Qwen3-VL-8B 60.6% (real 98.7, fake 10.0), 32B 62.3%, Llama-3.2-11B 55.6%; AIDE 65.8%, GPT-5 81.9% |
| Veritas++ paper (arXiv 2026), baselines | Chameleon and 11 other sets | Qwen3-VL-8B | Chameleon 77.3%, WildRF 93.0%, SocialRF 90.9%; means 74.0 (standard OOD), 82.0 (in-the-wild), 62.9 (TFR, GPT-Image-2) |
| NTIRE 2026 robust AIGI challenge (CVPRW 2026) | 42 generators, 36 transformations | 20 teams | No team used an MLLM; the top 5 used DINOv3, EVA-CLIP, MetaCLIP2 and SigLIP2 encoders |

  Not covered anywhere else: AIGIBench (NeurIPS 2025), the 16-detector benchmark (arXiv
  2602.07814), AIGI-26 and Deepfake-Eval-2024 (v4) evaluate no MLLM detector.

  Reading: open MLLMs default to "real" (high real accuracy, low fake recall), so accuracy at the
  default answer understates their ranking signal. Threshold-free ROC-AUC on REALIS-Expert is
  0.6-0.7 for the best 4-12B models (how REALIS scored the VLMs is not stated) and drops by
  0.05-0.15 on the distorted split (median over 18 VLMs 0.625 to 0.538; averaged over generators
  0.73 to 0.59). Results swing with prompt wording and protocol: the same Qwen3-VL-8B scores 60.6%
  and 77.3% on Chameleon in two 2026 papers, and a response prefill moves macro-F1 by up to 20
  points (PGT).
- **Contamination.** Pretraining data are undisclosed; public real-photo corpora and AIGI benchmark
  images may have been seen (the PGT authors say pretraining exposure cannot be ruled out). Treat as
  unknown and judge on generators released after each model's cutoff.
- **Explanations.** Mostly confabulated: hallucinated artifacts in nearly every explanation (TriDF);
  GPT-4V labels unusual but real faces as fake (Jia et al.). Useless as evidence.
- **Code and weights.** Qwen3-VL: [repo](https://github.com/QwenLM/Qwen3-VL) at `9658872` (last
  commit 2026-01-30; the Qwen2.5-VL repo redirects here), inference through `transformers`.
  [Qwen/Qwen3-VL-8B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct) rev `0c351dd`,
  safetensors, 8.77B parameters, 17.5 GB bf16; ports: mlx-community 4-bit 5.8 GB and 8-bit 9.9 GB,
  official GGUF Q8_0 8.7 GB plus 0.75-1.2 GB projector. Qwen3-VL-4B-Instruct (4.44B, 8.9 GB bf16)
  fits without quantization. [google/gemma-4-12B-it](https://huggingface.co/google/gemma-4-12B-it)
  rev `43c9d01`, 11.95B parameters (23.9 GB bf16), mlx-community 8-bit 12.7 GB.
  [Qwen/Qwen2.5-VL-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct) rev `cc59489`,
  8.29B (16.6 GB bf16), MLX and GGUF ports exist.
- **License.** Apache-2.0 per HF cards: Qwen3-VL-4B/8B, Qwen2.5-VL-7B/32B, InternVL3.5-8B,
  LLaVA-OneVision-1.5-8B, MiniCPM-V 4.5, Pixtral-12B, Molmo-7B-D; Gemma 4 links to a verbatim Apache
  2.0 page. MIT: Phi-4-multimodal, GLM-4.1V-9B-Thinking, Kimi-VL-A3B, MiMo-VL-7B. InternVL3-8B: card
  metadata mixes Apache-2.0 and the Qwen license, text says MIT. Flags: Qwen2.5-VL-3B uses the Qwen
  Research License (non-commercial); Gemma 3 uses the Gemma Terms of Use (custom, prohibited-use
  policy; HF gate "manual"); the Llama 4 acceptable use policy grants no rights in its multimodal
  models to individuals domiciled in, or companies based in, the EU (checked); Llama 3.2-Vision is
  under the custom Llama 3.2 license (EU clause not re-checked).
- **Compute.** One forward pass for a logit-only answer: about 1,000 visual tokens at 1 MP for
  Qwen3-VL (16 px patches merged 2x2; cap `max_pixels`), so preprocessing differs from every pixel
  pass. bf16 8B exceeds the budget; 8-bit via MLX or llama.cpp fits, torch int8 on mps unverified.
  Estimate (unmeasured): 2-5 s per image logit-only on the M5; 20-90 s if a 300-1,000-token
  reasoning trace is generated (decode is memory-bound, roughly 12-15 tokens/s for an 8B 8-bit model
  on a base M5). No CUDA-only parts. Profile: deep.
- **Verdict.** Qwen3-VL-8B-Instruct: try, G/D/E = 2/4/2: best independent numbers among open
  models, permissive, training-free; a weak semantic signal for the stacker. Gemma-4-12B-it: maybe,
  2/4/2, as a second model family if the first one adds value (in REALIS, Gemma 4 keeps the highest
  AUC on the distorted split: 0.584 at 12B vs 0.555 for Qwen3-VL-8B; 0.622 at 31B, best of 18).
  Qwen2.5-VL-7B, InternVL3/3.5, LLaVA-OneVision(-1.5), Pixtral-12B, Gemma 3, Llama: skip, 1/4/2
  (weaker in every study above, same family as the pick, or license/size issues).
- **Registry.** papers `qwen3-vl-2025`, `qwen2.5-vl-2025`, `chatgpt-deepfakes-2024`,
  `fakebench-2025`, `loki-2025`, `forensics-bench-2025`, `dfbench-2025`, `pgt-2025`,
  `realis-2026`, `lite-2026`, `tridf-2026`, `foreagent-2026`; repos `gh-qwenlm-qwen3-vl`,
  `gh-intmegroup-dfbench`.

### Veritas++ (arXiv 2026)

- **Idea.** Qwen3-VL-8B trained in three stages: a cold start on about 10K samples, then
  perception-oriented RL with verifiable rewards (fine details, semantic anomalies, pixel
  discrepancies; about 20K samples), then "value-aware on-policy distillation" from an EMA
  self-teacher (about 11K). It reasons, then gives a real/fake verdict. Successor of Veritas
  (ICLR 2026), which is face-only.
- **Reported results.** Accuracy: Chameleon 88.9, GenBuster++ 92.8, EvalGen 99.5, HydraFake 88.1,
  AIGI-Now 97.8 (pixel) / 96.7 (semantic), mean 94.0 over 8 "standard OOD" sets; in the wild
  RealChain 82.3, CommunityAI 87.6, SocialRF 93.7, WildRF 96.4 (mean 90.0); emerging TFR 67.0,
  GPT-Image-2 73.6 (a variant trained with such samples: 76.4/84.8). Same paper's baselines: FakeVLM
  76.3/66.9/58.0, Effort 64.1/68.5/57.8, AIDE 57.6/63.0/50.8, zero-shot Qwen3-VL-8B 74.0/82.0/62.9
  (standard / in-the-wild / emerging means). Accuracy only, no AUC or AP.
- **Unseen generators and degradations.** No independent evaluation found (posted 2026-07-29). No
  JPEG/resize robustness results. The honest signal is the newest generators: 67.0 (TFR) and 73.6
  (GPT-Image-2), 16-27 points below its other means.
- **Contamination.** Training data per the paper: SynthScars, AbHuman, SynthArtifact, X-AIGD,
  HydraFake (MiPO split), ZwZ, Vero, MagicData, Next-IMDL; real images from Flickr and Visual
  Genome. Chameleon and WildRF are not listed. Keep SynthScars-derived images out of MPAID `val`.
- **Explanations.** Not evaluated for faithfulness; base model hallucinates heavily (TriDF).
- **Code and weights.** [repo](https://github.com/EricTan7/VeritasPP) at `9a1f00b` (last commit
  2026-08-25): ms-swift fork; inference is a vLLM server plus a short OpenAI-client script (sampling
  at temperature 0.7, verdict in `<answer>` tags). Weights
  [EricTan7/VeritasPP](https://huggingface.co/EricTan7/VeritasPP) rev `22ba6c6`, safetensors,
  4 shards, 17.55 GB, bf16 `Qwen3VLForConditionalGeneration` (also on ModelScope).
- **License.** Code: Apache-2.0 (LICENSE file). Weights: Apache-2.0 per the HF card, which has no
  other text; base Qwen3-VL-8B Apache-2.0. No flags. Training-set licenses not checked.
- **Compute.** 8.8B parameters: 17.5 GB in bf16, over budget; 8-bit (about 9-10 GB) needs a local
  MLX conversion (standard `qwen3_vl` architecture) or torch int8, both unverified.
  Native-resolution input (cap `max_pixels`). Reasoning trace (training allowed 2,048 new tokens)
  before the answer: estimate 20-90 s per image. Loadable with `transformers` instead of vLLM, so no
  CUDA-only parts. Output is text; P(AI) can be read from the answer-token logits after a greedy
  trace (the authors report no probability). Profile: deep.
- **Verdict.** try (deep). G/D/E = 3/4/3. The only licensed, standard-format tuned MLLM with broad
  in-the-wild results; shares its base with the zero-shot Qwen3-VL pass, so keep whichever of the
  two does better on `val` and count them as one vote.
- **Registry.** papers `veritaspp-2026`; repos `gh-erictan7-veritaspp`.

### AIGI-Holmes (ICCV 2025)

- **Idea.** LLaVA-1.6-Mistral-7B (LoRA) tuned with SFT and DPO on Holmes-Set explanations (65K SFT
  images built from CNNDetection, GenImage and DRCT plus generated defect images; 65K DPO pairs).
  At inference, two visual experts (LoRA CLIP-ViT-L/14 and an NPR ResNet) add their logits to the
  MLLM's real/fake token logits ("collaborative decoding").
- **Reported results.** Protocol III (unseen Janus, Janus-Pro, VAR, Infinity, Show-o, LlamaGen,
  PixArt-XL, FLUX, SD3.5): mean accuracy 99.2, AP 99.9; on the same, JPEG 70 98.7, Gaussian blur
  sigma 2 97.9, resize 0.5 95.9. Explanations beat GPT-4o (BLEU-1 0.622 vs 0.433).
- **Unseen generators and degradations.** Independent: the ForeAgent paper (arXiv 2026) lists
  AIGI-Holmes at 75.9% on Chameleon without saying how it was run. Nothing else found.
- **Contamination.** Trained on CNNDetection (ProGAN), GenImage and DRCT-2M images: flag those in
  the ledger.
- **Code and weights.** [repo](https://github.com/wyczzy/AIGI-Holmes) at `bae30b9` (last commit
  2025-07-22): visual-expert and SFT training code; inference only as a vLLM server command; DPO
  code, collaborative decoding and weights are still TODO in the README. Weights exist anyway at
  [zzy0123/AIGI-Holmes-Model](https://huggingface.co/zzy0123/AIGI-Holmes-Model) rev `98e2fd6`
  (uploaded 2025-09-11 by the account that hosts the official dataset; not linked from the README;
  empty model card): safetensors, 15.1 GB fp16, `LlavaNextForConditionalGeneration`. The visual
  experts are not included, so the paper's numbers cannot be reproduced with this checkpoint.
- **License.** Code: Apache-2.0. Weights: Apache-2.0 per the card (no other text); bases
  llava-v1.6-mistral-7b-hf and Mistral-7B-Instruct-v0.2 are Apache-2.0. The training data
  (Holmes-Set) are CC-BY-NC-SA-4.0. Flag: weights trained on NC data.
- **Compute.** 7.57B parameters, 15.1 GB fp16 (tight; 8-bit via MLX `llava_next` conversion,
  unverified). AnyRes input: 336 px tiles, up to 5 x 576 visual tokens. The detection prompt is not
  documented (it would have to be taken from the SFT JSONL). Estimate 3-8 s per image for a short
  answer, more with an explanation. Profile: deep.
- **Verdict.** maybe. G/D/E = 2/3/3. A different base from Qwen, but its CLIP-L/14 tower overlaps
  the CLIP-based `vfm` passes, the released checkpoint lacks the experts, and provenance is
  informal.
- **Registry.** papers `aigi-holmes-2025`; repos `gh-wyczzy-aigi-holmes`.

### BusterX++ (arXiv; 2026 revision)

- **Idea.** One MLLM for image and video AIGC detection with explanations, trained by pure RL
  (DAPO/GSPO scripts, mostly outcome rewards, no SFT). The June 2026 revision moved to Qwen3.5-4B
  and trains on GenBuster-Unified (10K samples from So-Fake-Set and GenBuster-200K).
- **Reported results.** GenBuster-Bench++ images: real 85.4%, fake 76.3% (zero-shot Qwen3.5-4B
  25.6/11.5, Qwen3.5-122B-A10B 82.1/23.9). Image plus video overall 81.8; JPEG 70 78.9, Gaussian
  noise 76.1, blur 80.4, cascade 75.3.
- **Unseen generators and degradations.** No independent evaluation; no external image benchmark
  in the paper.
- **Contamination.** So-Fake-Set (real from Flickr30k, OpenImages, OpenForensics; 35 generators).
- **Code and weights.** [repo](https://github.com/l8cv/BusterX) at `0463afa` (last commit
  2026-11-13): uv project on ms-swift, evaluation through vLLM, CUDA 12 default. Weights
  [l8cv/BusterX-plusplus](https://huggingface.co/l8cv/BusterX-plusplus) rev `4ec9633`, safetensors,
  10.4 GB bf16, `Qwen3_5ForConditionalGeneration`, gated with automatic approval. The 2025 version
  (`l8cv/BusterX-plusplus-2025`, Qwen2.5-VL-7B, 16.6 GB) has a manual gate.
- **License.** Code: BSD-3-Clause. Weights: MIT (card); base Qwen3.5-4B Apache-2.0. Flag:
  click-through gate.
- **Compute.** About 10 GB in bf16: fits. Only 64 visual tokens per image (low resolution, semantic
  cues). Reasoning trace (up to 4,096 tokens) then a boxed letter; estimate 20-60 s per image;
  logits of the letter give a score. Profile: deep.
- **Verdict.** maybe. G/D/E = 2/4/2. Small and permissive, but only self-reported results on the
  authors' own benchmark.
- **Registry.** papers `busterxpp-2025`; repos `gh-l8cv-busterx`.

### So-Fake-R1 (arXiv)

- **Idea.** Three roles on Qwen2.5-VL-7B: a Visual Observer (LoRA) for semantic cues; a Forensic
  Evidence Provider, small heads on frozen Qwen2.5-VL layer-19 features plus a residual branch, that
  outputs softmax probabilities over REAL / FULL_SYNTHETIC / TAMPERED and a box; a Decision Maker
  (LoRA, GRPO) called only when a deterministic gate finds the evidence weak or conflicting (21% of
  OOD cases).
- **Reported results.** So-Fake-Set accuracy 91.2; So-Fake-OOD (100K; real from Reddit, X,
  Instagram, Bluesky, Tumblr; unseen commercial generators) accuracy 72.0, F1 70.9, fully synthetic
  class 71.2%; re-encoding, web distortion, reposting and cross-platform cost 2.5-6.1 points;
  external social-media and in-the-wild sets average 82.2.
- **Unseen generators and degradations.** No independent evaluation; the OOD benchmark is by the
  same authors (who also wrote SIDA).
- **Contamination.** So-Fake-Set (2M images, 35 generators).
- **Code and weights.** [repo](https://github.com/hzlsaber/So-Fake) at `f81d1b6` (last commit
  2026-08-01): inference-only release built on ms-swift `swift infer`, versioned research scripts,
  CUDA environment variables. Weights
  [saberzl/So-Fake-R1](https://huggingface.co/saberzl/So-Fake-R1) rev `405368d`: two LoRA adapters
  (safetensors, 0.16 GB each), four provider heads (`.pt` pickle, 1-2 MB each) with SHA256SUMS;
  needs Qwen/Qwen2.5-VL-7B-Instruct (16.6 GB).
- **License.** Code: no LICENSE file (all rights reserved). Weights: no license stated; base
  Apache-2.0. So-Fake-OOD is CC-BY-NC-4.0.
- **Compute.** 16.6 GB base (8-bit needed), adapters swapped on one base; up to three model calls
  (384 + 512 new tokens). The provider alone is one forward pass plus tiny heads with probability
  outputs, the most MPAID-friendly part. Profile: deep.
- **Verdict.** maybe, flagged (no license). G/D/E = 2/4/4. The provider (a probe on frozen MLLM
  features) is the part worth a look.
- **Registry.** papers `so-fake-2025`; repos `gh-hzlsaber-so-fake`.

### FakeVLM (NeurIPS 2025)

- **Idea.** LLaVA-1.5-7B fine-tuned on FakeClue (over 100K images in 7 categories with artifact
  explanations) to answer "Does the image look real/fake?" with "This is a real/fake image ..." and
  an explanation.
- **Reported results.** FakeClue accuracy 98.6, F1 98.1; LOKI 84.3/83.7; DMimage 94.0/94.3; DD-VQA
  93.2; FF++ mean AUC 96.3; on FakeClue JPEG 70 91.2, resize 0.5 96.4, blur 89.5.
- **Unseen generators and degradations.** Independent: TriDF image accuracy 0.474 with hallucinated
  artifacts in every explanation; the Veritas++ paper measures 63.0% on Chameleon and 58.0% on the
  newest generators.
- **Contamination.** FakeClue draws images from GenImage, FF++ and Chameleon, so FakeVLM numbers on
  Chameleon and GenImage are contaminated.
- **Code and weights.** [repo](https://github.com/opendatalab/FakeVLM) at `fdcdcf1` (last commit
  2025-09-24): train and eval scripts (lmms-finetune; flash-attn in the install; vLLM optional).
  Weights [lingcco/fakeVLM](https://huggingface.co/lingcco/fakeVLM) rev `dce9e88`, safetensors,
  14.1 GB, `LlavaForConditionalGeneration`, no model card.
- **License.** Code: no LICENSE file (all rights reserved). Weights: no license stated; base
  llava-1.5-7b-hf is under the Llama 2 Community License (custom). FakeClue card: Apache-2.0.
- **Compute.** 7.06B parameters, 14.1 GB fp16 (tight); one 336x336 view (576 tokens); estimate
  2-5 s per image for a short answer.
- **Verdict.** maybe, flagged (no license). G/D/E = 1/3/2. Weak independent numbers.
- **Registry.** papers `fakevlm-2025`; repos `gh-opendatalab-fakevlm`.

### Ivy-xDetector (Ivy-Fake, ICMR 2026)

- **Idea.** Qwen2.5-VL-3B trained with GRPO to write `<think>` reasoning and a
  `<conclusion>real/fake</conclusion>` for images and videos.
- **Reported results.** GenImage accuracy raised from 86.88% to 96.32% (abstract); Ivy-Fake test
  set.
- **Unseen generators and degradations.** No independent evaluation found.
- **Code and weights.** [repo](https://github.com/Pi3AI/Ivy-Fake) at `2226744` (last commit
  2025-12-11): explanation-evaluation scripts that call an OpenAI-compatible API, plus an ms-swift
  copy. Weights [AI-Safeguard/Ivy-Fake](https://huggingface.co/AI-Safeguard/Ivy-Fake) rev
  `aadb4ce`, safetensors, 7.5 GB, `qwen2_5_vl`; the card shows a `transformers` snippet.
- **License.** Code: none (all rights reserved). Weights: none stated; base Qwen2.5-VL-3B-Instruct
  is under the Qwen Research License (non-commercial). Dataset card: Apache-2.0.
- **Compute.** 3.75B parameters, 7.5 GB bf16: fits.
- **Verdict.** maybe, flagged (no license; non-commercial base). G/D/E = 1/4/2.
- **Registry.** papers `ivy-fake-2026`; repos `gh-pi3ai-ivy-fake`.

### FakeScope (arXiv)

- **Idea.** Two 7B experts (mPLUG-Owl2 and LLaVA-1.5) tuned on FakeInstruct (about 2M instructions
  over FakeChain: 47,594 images, 17 generators, real from DIV2K, RAISE, ImageNet). "Token
  soft-scoring" turns authenticity-token logits into a score.
- **Reported results.** FakeClass (FakeBench) accuracy 99.68 (M) / 98.30 (L); unseen generators
  mAP 95.67/94.68; WildRF plus SynthWildX mAP 88.49/78.46.
- **Unseen generators and degradations.** No independent evaluation; FakeBench is by the same group.
- **Code and weights.** [repo](https://github.com/Yixuanli423/FakeScope) at `fe2d440` (last commit
  2026-10-27; the old Yixuan423 URL redirects): inference, logit export for FakeScope-L, training
  launchers. Weights: `FakeScope/llava_1.5_fakeinstruct_v3` (safetensors) and
  `FakeScope/mplug_owl_2_fakeinstruct_v3` (pickle `.bin`), gated with manual approval, no card.
- **License.** Code and docs: FakeScope Academic Research License 1.0 (2026-10-27), non-commercial
  academic research only, explicitly no operational use, no detection or verification services, no
  use to inform real-world decisions (earlier repo versions were MIT). Weights: none stated; Llama 2
  bases. Flags: non-commercial, research-only, custom.
- **Compute.** 7B, about 14 GB fp16.
- **Verdict.** maybe, flagged: its license allows academic research only. G/D/E = 2/3/4.
- **Registry.** papers `fakescope-2025`; repos `gh-yixuanli423-fakescope`.

### SIDA (CVPR 2025)

- **Idea.** LISA (LLaVA plus SAM ViT-H) tuned on SID-Set (300K social-media-style images: real,
  FLUX-generated, latent-diffusion tampered) to classify real / fully synthetic / tampered with a
  3-class head on a `[CLS]` token, segment tampering via `[SEG]` and, in the description variants,
  explain.
- **Reported results.** SID-Set accuracy 97.3 (7B) / 97.6 (13B); DMimage 91.8; JPEG 70 94.4,
  resize 0.5 94.3.
- **Unseen generators and degradations.** No independent evaluation; So-Fake (same authors) puts
  SIDA at 65.6% on So-Fake-OOD.
- **Contamination.** SID-Set; FLUX is its only full-synthesis generator (narrow).
- **Code and weights.** [repo](https://github.com/hzlsaber/SIDA) at `6b1c3aa` (last commit
  2025-08-06): chat and test scripts; model code hard-codes `.cuda()`; DeepSpeed. Weights
  [saberzl/SIDA-7B](https://huggingface.co/saberzl/SIDA-7B) rev `5caf72a` (16.2 GB) and SIDA-13B rev
  `d62e8c3` (28.8 GB), pickle `.bin` shards; SAM ViT-H downloaded separately.
- **License.** Code: none (all rights reserved). Weights: Llama 2 Community License (card `llama2`,
  custom). SID-Set: CC-BY-4.0.
- **Compute.** 7B tight, 13B does not fit; 1024x1024 input; CUDA calls to patch.
- **Verdict.** skip. G/D/E = 1/3/4.
- **Registry.** papers `sida-2025`; repos `gh-hzlsaber-sida`.

### AntifakePrompt (ICLR 2025 workshop)

- **Idea.** Frozen InstructBLIP (Vicuna-7B v1.3) with a learned soft prompt; "Is this photo real
  [*]?" is answered by ranking "yes" against "no", which gives a likelihood score.
- **Reported results.** Mean accuracy over unseen domains raised from 71.06% to 92.11%; README
  checkpoints 91.81% and 94.50% on its test sets (SD2, SD3, SDXL, IF, DALL-E 2/3, Playground v2.5,
  editing and attacks).
- **Unseen generators and degradations.** Independent: DFBench (2025) measures 9.2% accuracy on
  images from 12 recent open generators and 82.5% on real images.
- **Code and weights.** [repo](https://github.com/nctu-eva-lab/AntifakePrompt) at `e261aa6` (last
  commit 2024-08-15): LAVIS fork, `test.py` for one image or folders. Checkpoints: two `.pth` files
  on Google Drive (pickle; size unverified), plus the InstructBLIP `.pth` (pickle) and Vicuna-7B
  v1.3.
- **License.** Code: BSD-3-Clause (Salesforce LAVIS). Checkpoints: none stated. Vicuna-7B v1.3:
  "Non-commercial license" (LLaMA 1 based). Flag: non-commercial base.
- **Compute.** 7B LLM plus ViT-g at 224x224; one forward pass.
- **Verdict.** skip. G/D/E = 1/3/4.
- **Registry.** papers `antifakeprompt-2025`; repos `gh-nctu-eva-lab-antifakeprompt`.

### FakeReasoning (IEEE TIP 2026)

- **Idea.** A LLaVA-style MLLM with a dual CLIP plus DINOv2 encoder, a forgery-aware fusion module
  and a "classification probability mapper" that couples the language output with a detection
  probability; trained on MMFR (120K images from 10 generators: 50K fake and 50K real for training,
  20K for evaluation).
- **Reported results.** State of the art on the MMFR evaluation sets (numbers not extracted).
- **Unseen generators and degradations.** No independent evaluation found.
- **Code and weights.** [repo](https://github.com/PRIS-CV/FakeReasoning) at `95ffbad` (last commit
  2026-04-20): inference and evaluation scripts; torch 2.1.2+cu121, flash-attn; the README asks for
  at least 30 GB on one GPU. Weights
  [AnnaGao/FakeReasoning](https://huggingface.co/AnnaGao/FakeReasoning) rev `d9c2f44`, safetensors,
  28.6 GB, plus the DINOv2 ViT-L/14 `.pth` (pickle) and the MoF_Models base (no license on its
  card).
- **License.** Code: no top-level LICENSE (the vendored dinov2 folder keeps its own). Weights:
  Apache-2.0 per card; LLaVA/Vicuna (Llama 2) lineage; MMFR is CC-BY-NC-SA-4.0. Flags: custom
  base, NC training data.
- **Compute.** Does not fit 24 GB unquantized; custom architecture with no MLX or GGUF port.
- **Verdict.** skip. G/D/E = 2/3/5.
- **Registry.** papers `fakereasoning-2026`; repos `gh-pris-cv-fakereasoning`.

### FakeShield (ICLR 2025)

- **Idea.** Explainable detection and localization of edited images: DTE-FDM (LLaVA-1.5-13B-class
  with domain tags) decides and explains, MFLM (LISA-style with SAM) segments the tampered region.
  Targets Photoshop edits, face manipulation and AIGC inpainting, not fully generated images.
- **Reported results.** Detection accuracy CASIA1+ 0.95, IMD2020 0.83, Columbia 0.98, DeepFake 0.93,
  AIGC-Editing 0.98; localization IoU 0.54 (CASIA1+) and 0.18 (AIGC-Editing).
- **Unseen generators and degradations.** Independent: TriDF image accuracy 0.405.
- **Code and weights.** [repo](https://github.com/zhipeixu/FakeShield) at `b22717d` (last commit
  2026-02-21): CLI demo; Python 3.9, PyTorch 1.13, CUDA 11.6, mmcv 1.4.7 with CUDA ops, flash-attn.
  Weights [zhipeixu/fakeshield-v1-22b](https://huggingface.co/zhipeixu/fakeshield-v1-22b) rev
  `db861d3`: 44.2 GB (DTE-FDM safetensors 27.3 GB, MFLM pickle 16.8 GB, `DTG.pth` pickle) plus SAM.
- **License.** Code: Apache-2.0. Weights: Apache-2.0 per card, but built on LLaVA-1.5-13B (Llama 2
  Community License). Flag: custom base.
- **Compute.** Does not fit; CUDA-only ops.
- **Verdict.** skip for v1; revisit only for the later editing/localization track. G/D/E = 1/3/5.
- **Registry.** papers `fakeshield-2025`; repos `gh-zhipeixu-fakeshield`.

### LEGION (ICCV 2025)

- **Idea.** GLaMM-based (Vicuna LLM, CLIP ViT-H/14, SAM) artifact localization and explanation,
  trained on SynthScars (12,236 synthetic images with human masks and explanations). Detection is a
  separate two-layer MLP on the CLIP global feature, trained on ProGAN.
- **Reported results.** SynthScars localization 3.31 mIoU above the next method; per-generator
  UniversalFakeDetect accuracies (table could not be mapped reliably).
- **Code and weights.** [repo](https://github.com/opendatalab/LEGION) at `d21535d` (last commit
  2025-10-22). The README says the final weights were lost; only intermediate
  localization/explanation weights `khr0516/legion_LE` remain (pickle `.bin`, 16.75 GB, no card),
  and users should train detection themselves. mmcv 1.4.7 ops.
- **License.** Code: none. Weights: none stated. SynthScars card: Apache-2.0.
- **Verdict.** blocked (detection weights missing; the detection part is a ProGAN-trained probe that
  belongs to the `vfm` family anyway). G/D/E = 1/3/5.
- **Registry.** papers `legion-2025`; repos `gh-opendatalab-legion`.

## Not pursued

- HEIE (CVPR 2025), https://arxiv.org/abs/2411.17261: implausibility heatmap/score evaluator for
  AIGC image quality, not a real/fake detector; project page and dataset only (yfthu/HEIE, MIT).
  Registry `heie-2025`.
- ThinkFake (arXiv 2509.19841): GRPO-trained MLLM; "code will be released upon acceptance"; no code
  or weights found. Registry `thinkfake-2025`.
- RAIDX (arXiv 2508.04524): retrieval plus GRPO; code and models promised, none found. Registry
  `raidx-2025`.
- Veritas (ICLR 2026), https://github.com/EricTan7/Veritas: face deepfakes only (HydraFake);
  superseded for MPAID by Veritas++. Registry `veritas-2026`, `gh-erictan7-veritas`.
- REVEAL (arXiv 2511.23158), Forensic-Chat "Seeing Before Reasoning" (arXiv 2509.25502),
  FakeVLM-R1 (arXiv 2605.30062): no code or weights found.
- ForeAgent (arXiv 2606.26552): self-refining forensics agent built on a fine-tuned Qwen3-VL-8B; no
  code or weights; cited only for its baseline table.
- AlignGemini, "Align, Don't Blend" (arXiv 2512.06746): VLM plus vision-expert detector; code at
  https://github.com/GzZning/Align-Don-t-Blend, no weights mentioned.
- LITE (arXiv 2611.41196): LoRA-tuned Qwen2.5-VL-7B and Pixtral-12B experts routed by a DINOv3
  condition classifier; code only (no license, no weights); cited for its zero-shot table.
- DFBench MoA-DF (arXiv 2506.03007): LoRA-tuned Qwen2.5-VL/InternVL ensemble; training scripts only,
  no weights; its A/B log-probability scoring code is a useful reference.
- mllm-defake, https://github.com/Gennadiyev/mllm-defake (papers arXiv 2504.14245, 2506.07045):
  prompting toolkit for API-served MLLMs (MIT or Apache-2.0); no tuned weights; network-oriented.
- BusterX (NeurIPS 2026 per its README, unverified): video only.
- Closed MLLM APIs (GPT-4o, GPT-5, Gemini, Claude): networked and paid, against MPAID's local-first
  default (an online pass would be opt-in, and paid use needs a go-ahead). For scale only: GPT-5
  81.9% on Chameleon (ForeAgent table), Gemini 2.5 Pro 0.731 on TriDF images.
- Llama 4 (Scout alone has 109B total parameters) and Llama 3.2-Vision 11B: too large (Llama 4),
  custom licenses with an EU exclusion for Llama 4 multimodal models, and no sign they beat
  Qwen3-VL (Llama-3.2-11B-Vision 55.6% on Chameleon, ForeAgent table).
- 2024-era open LMMs (LLaVA-1.5, InstructBLIP, mPLUG-Owl2, Qwen-VL, InternVL2): chance level in
  FakeBench and LOKI.

## Open questions

- Runtime for 8-9B models: bf16 on PyTorch-mps exceeds the 13.4 GB budget. Allow an MLX (mlx-vlm)
  or llama.cpp backend for 8-bit `mllm` passes, or test torch int8 on mps first? MLX would be a
  second runtime next to `mpaid.device.get_device()`.
- Should an `mllm` pass ever count as a vote in the two-pass quorum? Suggestion: no, until `val`
  shows it raises recall at the 1% real-image FPR over the pixel passes.
- Evidence report: show MLLM rationales at all? If yes, labelled as model narrative, not evidence
  (TriDF hallucination rates).
- Ask the authors of FakeVLM, So-Fake-R1, Ivy-Fake and LEGION to add licenses? Decided on
  2026-12-04: no; their weights are used as they are, flagged.
- Weights trained on NC data (AIGI-Holmes on Holmes-Set and FakeReasoning on MMFR, both
  CC-BY-NC-SA-4.0): treat them as research-only even when the card says Apache-2.0?
- Gated weights need their terms accepted on Hugging Face first: BusterX++ (automatic approval
  after a click-through), Gemma 3 (HF gate "manual", Gemma Terms of Use).
- Zero-shot results move with prompt wording: freeze prompt, answer tokens and image size on
  `train`/`calib` before any `val` run, and record them in the pass version.
- Phase 2: measure seconds per image and peak memory of Qwen3-VL-8B (8-bit) and Veritas++ on the M5.
- Contamination ledger entries: FakeVLM (GenImage, FF++, Chameleon), AIGI-Holmes (CNNDetection,
  GenImage, DRCT), Veritas++ (SynthScars, X-AIGD, HydraFake and others), So-Fake-R1 and BusterX++
  (So-Fake-Set), SIDA (SID-Set), FakeReasoning (MMFR).
