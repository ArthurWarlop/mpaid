# AIGI-26 (training split)

<!-- generated:header -->
| | |
|---|---|
| Registry id | `aigi-26` |
| URL | <https://huggingface.co/datasets/Kingsun250/AIGI-26> |
| Version | sha d9ea5b2 (upload complete, 2026-12-14) |
| License and terms | Scientific research only, commercial use prohibited (README); no license file (flags: research-only, non-commercial, custom) |
| Gating | approval |
| Size | 303.3 GB, 253,200 PNG: training split 13.7 GB (6,330 real + 6,330 fake), test split 289.6 GB (26 generators, 4,104 or 4,750 images per class each); fetched the training split and the README, 13.7 GB |
<!-- /generated -->

## Composition

A benchmark of 26 generators of 2025-26 (arXiv 2611.30236): 253,200 PNGs, half real, half AI.
Fifteen open models were run by the authors, six were called through their APIs, and five subsets
reuse the images of T2I-CoReBench.

MPAID fetches the official **training split** only: 6,330 real and 6,330 AI images in
`train/all/{0_real,1_fake}`, numbered, with no record of which generator made which image. The card's counts imply 5% of every generator:
250 AI images from each of 21, and 216 from each of the five taken from T2I-CoReBench.

The official **test split** (240,540 PNGs, 289.6 GB, one folder per generator) is the benchmark of
the release reports (`docs/PLAN.md` section 5). Nothing of it is fetched for, or used in, a fit, a
design choice or the merge gate. A fixed random sample of it is fetched (decided on
2026-12-15, open question 12 in `STATUS.md`): 300 real and 300 AI images from each of the 26
generators, and the release reports say that it is a sample.

## Shortcuts and biases

The authors re-encoded the images as JPEG and removed their metadata (paper), then published them as
PNG. So the set has no provenance signal, and only feeds the pixel tracks. The real images of the
test split are matched by topic to each generator's; whether the training split's are is not stated.

Both classes are RGB PNG without metadata, mostly about 1 megapixel, in the same aspect ratios: in a
sample of 1,500 per class, 1,024 x 1,024, 1,536 x 640, 768 x 1,344, 1,152 x 896 and similar sizes
come up about as often in each. So neither format nor size gives the label away. These are generator
sizes, so the real images were probably cropped or resized to match, which can leave resampling
traces in one class only.

## Contamination

MAFDNet, the authors' own detector, is trained on this split. If it is ever run as a pass, its
numbers on these images are excluded. No pass of MPAID declares this set as training data.

## Labels

Real or AI, from the folder name. The generator of an AI image is not given, so these images can
count in the overall numbers but not in a generator's slice.

The five subsets taken from T2I-CoReBench include Nano Banana 2, whose images MPAID already has
(`t2i-corebench-images`). The near-duplicate check (`docs/datasets/dedupe.md`) links those copies, so
they stay in one split.

## Use in MPAID

An external reference since benchmark 2.0.0: up to 1,500 real and 1,500 fake in `val` and in
`test_sealed`, reported as their own slices. No fit sees it: its fakes include generators of unseen
families, without saying which.

## Personal data

The real images come from LAION-Aesthetics (paper), a public dataset of web images, so some may show
people. The face filter covers camera photos only (`docs/datasets/faces.md`); like the LAION images
of Community Forensics, these are not filtered.

<!-- generated:numbers -->
_Numbers are generated once the dataset has a manifest (benchmark 2.0.0)._
<!-- /generated -->
