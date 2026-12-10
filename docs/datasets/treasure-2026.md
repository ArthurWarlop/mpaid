# Treasure (released part)

<!-- generated:header -->
| | |
|---|---|
| Registry id | `treasure-2026` |
| URL | <https://huggingface.co/datasets/ThreeLiu/Treasure> |
| Version | sha 99a2cc5 |
| License and terms | CC-BY-NC-4.0, plus provider and upstream terms (flags: non-commercial, custom) |
| Gating | approval |
| Size | 311.0 GB, 185,623 PNG in 37 generator folders (about 7-8 GB each; Nano-Banana-Pro 28 GB, Seedream 4.0 42.7 GB, Imagen 4 19.1 GB); fetched 9,600 PNG (800 from each of 12 generators) and 4 documentation files, about 25.6 GB |
<!-- /generated -->

## Composition

The released part of the benchmark that comes with the Fleet detector (ICML 2026): 37 of its 64
generator folders, about 5,000 PNGs each, kept as generated (no re-encoding, no cropping). The
other 27 folders and the real branch are placeholders that point to their upstream datasets.

MPAID fetches 800 PNGs (seed 0, `scripts/sources/treasure-2026.txt`) from each of 12 recent
generators: Nano Banana, Nano Banana Pro, GPT-Image-1.5, sora-image, Midjourney V7, Seedream 4.0,
Qwen-Image, HunyuanImage-3.0, FLUX.2, Imagen 4, Z-Image-Turbo and LongCat-Image, 9,600 images in
all. Nano Banana Pro and Seedream 4.0 average 5.6 and 8.5 MB a file, which brings the download to
25.6 GB instead of the planned 13 GB; I approved it on 2026-12-10 (`CLAUDE.md` rule 11).

Prompts come from four caption pools, named in each file name: DiffusionDB (`cls0`), BLIP3o long
captions (`cls1`), BLIP3o short captions (`cls2`) and LAION-COCO aesthetic (`cls3`). The images
range from photo-like scenes to illustration; `annotations/art_style/` holds the publishers'
per-image style labels (Qwen-VL predictions), which are not fetched yet.

## Shortcuts and biases

Fakes only, all RGB PNG at each generator's native sizes: mostly about 1 megapixel (1,024 x 1,024
for GPT-Image-1.5, sora-image, HunyuanImage-3.0 and Z-Image-Turbo; several aspect ratios for FLUX.2,
Midjourney V7, Nano Banana and Qwen-Image), up to 2,816 x 1,536 for Imagen 4. Nano Banana Pro
(1,408 x 768 to 5,632 x 3,072) and Seedream 4.0 (1,152 x 864 to 4,704 x 3,520) reach 4K, so image
size alone separates them from the other generators. They are compared only with reals from other sets, so format and size must be removed by
the clean track. The same caption pools feed every generator, so content does not tell generators
apart.

## Contamination

The Fleet detector is fitted on the full benchmark. If Fleet is ever run as a pass, its numbers on
these images are excluded.

## Labels

All fake. The generator is the folder name. Several generators share prompts from the same caption
pools; the prompt key is not published per file, so near-duplicate prompts across generators are
handled by the split's near-duplicate check (`docs/datasets/dedupe.md`).

## Use in MPAID

A second, independent source for the 2025-26 commercial and open generators of benchmark 2.0.0
(Nano Banana, GPT-Image, Midjourney, FLUX.2, Imagen 4, Qwen-Image, HunyuanImage, Seedream) and the
first for Z-Image-Turbo and LongCat-Image. Splits are assigned when the 2.0.0 manifest is built.

## Personal data

Synthetic images only. The publishers withheld 47 images under their NSFW policy
(`annotations/nsfw_removed.csv`). Generated people are not personal data; images that depict real
public figures are not expected from these caption pools but are not checked for.

<!-- generated:numbers -->
_Numbers are generated once the dataset has a manifest (benchmark 2.0.0)._
<!-- /generated -->
