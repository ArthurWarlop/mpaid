# Literature and repository survey

Phase 1 deliverable (`docs/PLAN.md` §8), surveyed on 2026-12-03 and 2026-12-04. Start with
[`top15.md`](top15.md), the order in which techniques are tried. Each family page owns the full
entries and verdicts of its candidates; other pages link to it instead of repeating them.

| Page | Covers | In one line |
|---|---|---|
| [`provenance.md`](provenance.md) | C2PA, IPTC, generator and UI tags, NovelAI, the GB 45438-2025 AIGC label | Try C2PA validation and one unsigned-metadata parser (with-metadata track only). |
| [`watermark.md`](watermark.md) | Open and proprietary invisible watermarks | Try the DWT-DCT decoder for public SD, SDXL and FLUX.1 messages; reverse-SynthID's detection path, flagged non-commercial. |
| [`forensic.md`](forensic.md) | Camera and compression forensics | No pixels-only pass; JPEG file structure on the with-metadata track; compression history belongs in the leakage test. |
| [`artifact.md`](artifact.md) | Trained low-level artifact detectors | Try Community Forensics and Aligned Datasets; AIDE as a reference baseline. |
| [`frequency.md`](frequency.md) | Spectral detectors | SPAI, flagged non-commercial; the ProGAN-era spectral CNNs are near chance. |
| [`reconstruction.md`](reconstruction.md) | Reconstruction and inversion detectors with released weights | Nothing for v1. |
| [`vfm.md`](vfm.md) | Detectors on vision foundation models | Try CuRe, DDA and SimLBR; then B-Free (non-commercial) and OmniAID. |
| [`zero_shot.md`](zero_shot.md) | Training-free detectors | Try FSD (non-commercial); one DINOv2 perturbation pass and one autoencoder-distance pass. |
| [`mllm.md`](mllm.md) | Multimodal LLMs, zero-shot and detection-tuned | Qwen3-VL-8B scored by answer-token logits, Veritas++ as the tuned variant (deep profile). |
| [`ensembles.md`](ensembles.md) | Fusion, evaluation lessons and benchmarks, negative results included | Keep the logistic-regression stacker, handle failures outside it, and expect released detectors to drop on 2025-26 generators. |
| [`top15.md`](top15.md) | The order | All 51 candidates this Mac can run, by expected value; ranks 1 to 22 are checklist issues. |

## Conventions

- **Scores.** G is the expected gain on unseen generators and degraded images, D the difference from
  the other planned passes, E the effort on this Mac; 1 to 5 each, and E = 5 means it needs
  training or more than 24 GB. What this Mac can run comes first, by G x D / E (`docs/PLAN.md` §7).
- **Licenses.** None rules a candidate out; non-commercial, research-only, unlicensed and gated
  assets are fetched at install time and flagged (`CLAUDE.md` rule 8).
- **Verdicts.** try, maybe, skip, blocked (no downloadable weights), reference (toolkits and
  benchmarks).
- **Numbers.** "Self" marks a method's own results; every other number says who produced it and
  with which weights. T = table.
- **arXiv 2602.07814** (an out-of-the-box benchmark of 16 detectors) is unreliable: its tables
  duplicate columns and its reference list is fabricated. No verdict rests on it.
- **Registry.** Every paper and repository surveyed has an entry in `registry/papers.yaml` or
  `registry/repos.yaml` (`usage: reference`), with its license and flags.

## What each entry records

- the core idea;
- reported results **and on which benchmark**;
- evidence of generalization to unseen generators and to degraded images;
- code and weights availability (links checked, commit noted);
- the license of the code and of the weights;
- compute needs on a 24 GB Apple-Silicon Mac.

Verify every link and license yourself. Each paper and repository also gets an entry in
`registry/papers.yaml` or `registry/repos.yaml`.
