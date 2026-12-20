# Dataset download plan for benchmark v1.0.0

_Phase 2, steps 1 and 2. Checked on 2026-12-04 against each dataset's own page, its Hugging Face
or Zenodo API, and for Parquet sets the file footers. I approved batches A and B on 2026-12-04;
`scripts/download.py` fetches them (see "How the data is fetched"). Every dataset below has an
entry in [`registry/datasets.yaml`](../../registry/datasets.yaml) with its version, license,
gating, size, generators, real sources and contamination notes. Datasheets follow after the
download (`docs/datasets/<id>.md`)._

## What the benchmark needs

- **`val` and `test_sealed`**: 20-40k images each (PLAN §4.3), about 45,700 since 2.0.0, from
  2025-26 generators with
  per-image generator labels, so that whole generators can be held out. The roadmap names Gemini
  (Nano Banana), GPT-Image, Midjourney, FLUX, Seedream, Qwen-Image and HunyuanImage; Gemini images
  at native resolution also let the reverse-SynthID pass be measured honestly.
- **`calib`**: labelled images from generators and real sources disjoint from `val` and
  `test_sealed`, for the fusion and calibration fit.
- **Robust track**: MPAID's own degradations (PLAN §4.5), plus two external references with real
  degradations: the NTIRE 2026 distortion chains and RRDataset's social-app transfers and
  re-digitization.
- **Hard negatives** (PLAN §4.6): 500-3,000 real images per category, each reported as its own
  false-positive slice.

## Coverage of the generators the roadmap names

| Generator family | Open sets (batches A, B) | Sets needing access (batch C) |
|---|---|---|
| Gemini / Nano Banana | OpenFake (Nano Banana Pro), So-Fake-OOD (Nano Banana, 2), T2I-CoReBench (2, Pro) | Treasure (Nano Banana, Pro), AIGI-26 (Pro, 2, Gemini 2.0 Flash) |
| GPT-Image | OpenFake (1.5, 2), So-Fake-OOD (GPT-4o, 1.5, 2) | Treasure (1.5, sora-image), AIGI-26 (1.5, 2) |
| Midjourney | OpenFake (7), Community Forensics (5.2, 6.1), Synthbuster (5) | Treasure (7, 6.1), AIGI-26 (7) |
| FLUX | OpenFake (FLUX.2 klein 9B), So-Fake-OOD (1 pro, 2), EvalGEN, Community Forensics (1 dev, schnell) | Treasure (FLUX.2), AIGI-26 (FLUX.2 klein 4B) |
| Seedream | OpenFake (5.0), So-Fake-OOD (3.0, 4.5) | Treasure (3.0, 4.0), AIGI-26 (4.0, 4.5) |
| Qwen-Image | none | Treasure, AIGI-26 (3.0) |
| HunyuanImage | none | Treasure (3.0), AIGI-26 (3.0) |

Qwen-Image and HunyuanImage come only from the two gated sets, so the benchmark needs batch C.
Other recent generators in the plan include Imagen 3/4, Ideogram 2/3, Recraft, Z-Image, ERNIE,
HiDream, Kolors, LongCat, CogView and video-model frames (Veo 3, Sora 2, Wan).

## Batch A: open downloads, each under 20 GB

No login needed. These can start as soon as the downloaders exist (next step).

| Dataset (registry id) | What to fetch | Transfer | Kept | Images kept |
|---|---|---|---|---|
| `ntire-2026-robust-aigi` | val, val-hard, test-public | 4.9 GB | 4.9 GB | 15,000 |
| `openfake-core-v2` | core/test shards 0-2 | 15.6 GB | 15.6 GB | about 21,100 |
| `so-fake-ood-v3` | 3 of 46 shards, fully synthetic rows only | 8.7 GB | about 3 GB | about 2,200 |
| `t2i-corebench-images` | Nano-Banana-2 and Nano-Banana-Pro tars | 15.1 GB | 15.1 GB | 8,640 |
| `evalgen` | the zip | 14.5 GB | 14.5 GB | about 55,300 |
| `synthbuster` | the zip | 12.4 GB | 12.4 GB | 9,000 |
| `genimage-sd14-test` | data/test/SD1.4 | 3.6 GB | 3.6 GB | 12,000 |
| `hdrplus-final` | 1,000 final.jpg (2,000 since 2026-12-06, see below) | 4.5 GB | 4.5 GB | 1,000 |
| `domainnet-art` | clipart and painting zips | 5.0 GB | 0.5 GB | 2,500 |
| `rico` | unique_uis.tar.gz | 6.5 GB | 0.5 GB | 1,500 |
| `hypersim` | preview JPEGs, by range read | 0.5 GB | 0.5 GB | 1,500 |
| `rvl-cdip-redact` | one test shard | 0.5 GB | 0.2 GB | 2,000 |
| **Total** | | **91.8 GB** | **75.3 GB** | **about 131,700** |

On 2026-12-06 HDR+ grew to 2,000 bursts (about 9 GB): the face filter excludes about 40% of its
photos (`faces.md`), which left too few for its false-positive slice. The first 1,000 are
unchanged; the totals above are as approved.

## Batch B: over 20 GB in one go (I approved it on 2026-12-04, `CLAUDE.md` rule 11)

| Dataset | What to fetch | Transfer | Kept | Images kept | Why |
|---|---|---|---|---|---|
| `openfake-core-v2` | the other 10 test shards | 52.1 GB | 52.1 GB | about 70,300 | Rows are mixed across shards, so the rare frontier generators (about 19 Nano Banana Pro and 41 GPT-Image-2 images per shard) need all 13 |
| `community-forensics-eval` | the 222 files of the 11 commercial generators, with their LAION reals | 16.5 GB | 16.5 GB | 27,860 | 2023-24 commercial generators with per-image labels: the natural `calib` pool |
| `rrdataset` | the test archive | 20.1 GB | 20.1 GB | 50,999 | The only re-digitization (print-scan, photographed screens) in the plan |
| `mit-adobe-fivek` | expert C TIFFs of 800 images without people (2,000 since 2026-12-06, see below) | 41.5 GB | 41.5 GB | 800 | Professionally retouched photos, kept as published (16-bit) |
| **Total** | | **about 130 GB** | **about 130 GB** | **about 150,000** | |

On 2026-12-06 I approved growing FiveK to 2,000 images (about 62 GB more, `CLAUDE.md` rule 11):
the face filter excludes about 20% of its photos, which left its retouched-photo slice under the
500 images per split the merge gate uses. The first 800 are unchanged; the totals above are as
approved on 2026-12-04.

## Batch C: needs my login, an access request or a form

| Dataset | What I have to do | Then fetched | Transfer |
|---|---|---|---|
| (all gated Hugging Face sets) | `hf auth login` with a read token | | |
| `treasure-2026` | Request access (form: country, affiliation, field, intended use) | 800 images from each of 12 generators: Nano Banana, Nano Banana Pro, GPT-Image-1.5, sora-image, Midjourney V7, Seedream 4.0, Qwen-Image, HunyuanImage-3.0, FLUX.2, Imagen 4, Z-Image-Turbo, LongCat-Image | about 13 GB |
| `aigi-26` | Request access (granted on 2026-12-14) | the official training split: 6,330 real + 6,330 fake from 26 generators. The official test split (240,540 PNGs, 289.6 GB) is kept for the release reports | 13.7 GB |
| `raise-1k` | Fill in the RAISE form (name, affiliation, e-mail, project) | the 1,000 TIFFs, the real half of Synthbuster | 22.9 GB (over 20 GB: also a batch B item) |
| `scmi30-iitrpr` | A Kaggle API token | 1,500 "Random" phone photos | about 5 GB |

Status on 2026-12-10: `hf auth login` is done. RAISE-1k (22.9 GB) and scmi30-iitrpr (1,500 photos,
6.1 GB) are on disk. Treasure access was granted on 2026-12-10: its Nano-Banana-Pro and Seedream 4.0
files average 5.6 and 8.5 MB, so the 12 generators above are 25.6 GB, not 13 GB; I approved that on
2026-12-10 (`CLAUDE.md` rule 11), and the 9,600 PNGs are on disk. AIGI-26's access was
granted on 2026-12-14.

AIGI-26 on 2026-12-14: the repository is complete, 253,200 PNGs and 303.3 GB. The plan was to take
2,000 images from each of 8 generators of its test split. That split is also the official benchmark
of the release reports (`docs/PLAN.md` §5), so nothing of it may feed a fit, a design choice or the
merge gate, and I fetch the training split instead. The whole of the test split does not fit on the
disk (about 150 GB free), so on 2026-12-15 I chose a fixed random sample of it (open question 12 in
`STATUS.md`): 300 real and 300 AI images from each of the 26 generators, 15,600 PNGs, about 19 GB.

Benchmark 2.0.0 (2026-12-14) uses all of batch C. It also fetches two of the 72 shards of WikiArt
(0.97 GB), a second source of human art for `val` and `test_sealed`.

Optional: Chameleon (AIDE) is available only by e-mail to its authors ("academic research only").
It is a common benchmark, so it would make MPAID's numbers comparable with published ones. The
Google Drive copy posted in an issue is not endorsed by the authors and is not used.

## Batch F: the `fresh` sets (release only)

| Id | What | Download | Images |
|---|---|---:|---:|
| `frontier-2026-10` | WasItAIGenerated's October 2026 benchmark, public part: originals only, no social copies or videos (2026-12-20) | 2.7 GB | 747 |

Under 20 GB and open (CC BY 4.0 for the AI images, Commons licenses for the photos), so no
approval was needed (`CLAUDE.md` rule 11). Its images go to the sealed `fresh` split alone
(`docs/datasets/frontier-2026-10.md`).

## Totals and disk

- All three batches: about 283 GB transferred and about 266 GB kept under `~/mpaid-data/raw/`.
- The clean-normalized and robust copies of `val` and `test_sealed` add an estimated 60-80 GB
  under `derived/`.
- This Mac has about 568 GiB free, so the plan fits with room for model weights.

## Decisions for me

1. Approve batch B, or name the parts to drop.
2. Recent phone photos from Wikimedia Commons, yes or no. About 1,500 camera originals (2023-26
   iPhone 15-17 Pro, Pixel 9-10, Galaxy S24 Ultra, unedited according to their EXIF `Software`
   tag), about 10 GB, with per-file licenses (CC0, CC BY, CC BY-SA). This is the only source of
   2023+ phone photos with full EXIF, and it would seed the `fresh` split. But it is not an
   established dataset (`CLAUDE.md` rule 9), so it needs a face filter and a check that no image
   is AI-generated.

   Decided on 2026-12-09: yes. The images live only under the data root, never in the repository
   or any release. The repository holds the manifest, the download script, the datasheet and the
   attribution data (author and license per file). The face filter and the AI-image check run
   before the files enter any split; the set becomes the phone-photo slice of benchmark 2.0.0.
   Downloaded on 2026-12-10: 1,500 photos, 500 per brand, 7.46 GB
   (`docs/datasets/commons-phone-photos.md`).
3. The open question on evaluation-only data (`STATUS.md`, question 5) decides whether NTIRE
   (research and educational use only) may ever feed `calib`. This plan uses it for evaluation
   only.

   Decided on 2026-12-09: the fusion and calibration models may be fitted on Deepfake-Eval-2024
   and NTIRE 2026 data. The images are never redistributed, and their terms stay flagged in
   `registry/` and in reports.

## Not planned

| Dataset | Reason |
|---|---|
| AIGIBench (236.6 GB) | Generators up to 2024 (no GPT-Image, Nano Banana, Seedream, Qwen or Hunyuan); half of its subsets are face swaps and personalization |
| Co-Spy-Bench (469 GB) | Open generators up to FLUX.1, no reals in the repository |
| GenImage beyond SD v1.4 | Obsolete generators; one seen slice is enough |
| Deepfake-Eval-2024 | Face-centric social-media posts; access needs an institutional e-mail; evaluation only |
| ITW-SM | Social-media images of identifiable people (rule 9); research only |
| WildRF, SynthWildX | Scraped social-media posts without a dataset license; SynthWildX links are rotting (175 of 200 sampled still live) |
| TrueFake (647 GB) | FFHQ portraits of private individuals (rule 9); Google Drive only |
| DF40 | Face forgeries only, out of v1 scope |
| WildFake | License unverified, crawled images |
| So-Fake-Set (1.28 TB) | A training set; MPAID does not train |
| OpenFake `reddit` and `supplement_*` | Scraped posts; FFHQ portrait edits (rule 9) |
| AIGI-Now | No license stated |
| PPR10K | Portraits of people (rule 9) |
| Unsplash Lite | Its terms forbid publishing comparisons with other datasets |
| HEIC phone photos | None needed: pillow-heif's binary wheels are GPLv2 because of the bundled codecs; keep it out until a set requires it |

## How the data is fetched

- Every download lands in `~/mpaid-data/raw/<registry id>/`, pinned to the revision in the
  registry and resumable. Each file's SHA-256 goes into the registry entry, which `make test`
  validates.
- Hugging Face repositories are fetched with `huggingface_hub` and `allow_patterns` per folder or
  shard. Zip archives that support HTTP ranges (Zenodo, Hypersim, DomainNet) are read member by
  member, so only the needed folders are transferred.
- `raw/` keeps files exactly as published. 16-bit TIFF input (FiveK, RAISE) is converted to
  8-bit sRGB when the derived tracks are built; that is how this plan answers the roadmap's
  question on high-bit-depth images, and `LoadedImage` keeps refusing them.
- `uv run python scripts/download.py list` shows the recipes; `fetch <id> --record` downloads one
  dataset, writes `SHA256SUMS` next to it, copies that to `registry/checksums/<id>.sha256` and pins
  its digest in the registry. Fixed selections (Community Forensics files, HDR+ bursts, FiveK
  images, Hypersim frames) are in `scripts/sources/`; the samples use seed 0.
- Transfers use `curl` (resuming with `--continue-at -`), which ran several times faster here than
  Python's `urllib`; listings and zip range reads use `urllib`. Files are checked against the
  publisher's checksum where there is one: the SHA-256 of Hugging Face LFS files, the MD5 of Zenodo
  and Google Cloud Storage objects. DomainNet, FiveK and Hypersim publish none, so their SHA-256 is
  recorded on first download (Hypersim members are also CRC-checked by `zipfile`).

## Splits (sketch for the split step)

_The split step is done; the rules as built, and the resulting sizes, are in
[`splits.md`](splits.md). This sketch is kept as the plan it started from._

- Group generators by vendor family (for example, all Nano Banana versions together), so that no
  family straddles `calib` and `val`/`test_sealed`.
- `calib` takes the 2023-24 commercial generators (Community Forensics), the open 2024 generators
  (Synthbuster, EvalGEN) and a few 2025-26 families. The remaining 2025-26 families are split
  image-wise between `val` and `test_sealed`, with disjoint real sources.
- NTIRE and RRDataset have no generator labels. They stay external robust-track references,
  reported beside `val`, never in `calib`.
- Hard negatives go into `val` and `test_sealed` as their own slices.
- Deduplicate across everything with perceptual hashes first (PLAN §4.3).
