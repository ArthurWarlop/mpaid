# MPAID: Multi-Pass AI Image Detector

*Project brief for Claude Code: an open, local-first, multi-pass AI-image detector.*

**Names:** GitHub repo `mpaid`, Python package and import name `mpaid`, CLI command `mpaid`. README title: **MPAID: Multi-Pass AI Image Detector**. Tagline: *Open, local-first, multi-pass AI-image detection, with honest benchmarks.* (In Phase 0, check that `mpaid` is free on PyPI; if not, keep the repo name and use `mpaid-detect` for the PyPI distribution name.)

You are the lead engineer on a long-term open-source project. The goal is to build, step by step, the most reliable AI-generated-image detector that can run locally, and to prove every claim with honest, reproducible measurements.

Read this whole file before you do anything. It is the source of truth for the project until Phase 0 turns it into `CLAUDE.md` (permanent rules) and `docs/PLAN.md` (the roadmap). After that, those two files are the source of truth, and this file moves to `docs/archive/PROJECT_PROMPT.md`.

---

## 1. Mission and scope

- **Mission.** Given an image, return **AI / real / inconclusive**, with a calibrated probability and a human-readable evidence report showing which passes fired, what they found and how confident they are.
- **Primary scope (v1).** Fully AI-generated images: text-to-image, image-to-image and AI-upscaled outputs presented as photos or art.
- **Secondary scope (later track, separate metrics).** AI-edited or inpainted real photos, and localizing *which region* was edited. Do not mix these into the v1 metrics.
- **Local-first.** Everything runs offline on the maintainer's machine. Online checks (for example a SynthID API, if access is granted) are optional plugins, off by default, and clearly labelled.
- **Honesty over hype.** A detector that says "inconclusive" is better than one that is confidently wrong. Being wrong about a real photo is the most expensive kind of mistake.

## 2. Maintainer environment

- MacBook Pro, Apple Silicon (verify the chip with `sysctl -n machdep.cpu.brand_string`), **24 GB unified memory**. PyTorch runs on the GPU through `mps`.
- All inference runs locally on this machine, including 7B-class vision backbones in bf16 (one at a time, ~13.4 GB).
- **No fine-tuning and no paid compute.** The maintainer does not want to spend money or time training models. MPAID is built from **ready-made, already-trained open-weight detectors** plus our own fusion. Never fine-tune a backbone or detector, and never rent cloud GPUs.
- The only "training" allowed is cheap, local and fast (minutes on the Mac, at no cost): fitting the fusion/calibration model on `calib`, and, as an optional checklist item, a tiny linear or MLP head on frozen features *only if* no ready-made detector covers a gap (for example a new generator family). Prefer a downloaded detector whenever one exists.
- Disk is finite. Never download more than ~20 GB in one go without asking. Datasets live **outside the Git repo** (see §6).
- Python ≥ 3.11, managed with `uv`. Pin dependencies. Code must run on `cpu` and `mps` (and `cuda` when available) through one `device` helper.

## 3. Non-negotiable rules

### Evaluation integrity
1. **Never look at the sealed test split** except through the release workflow (§8), and never tune anything on it: not thresholds, not fusion weights, not model selection.
2. **The evaluation harness, metrics and split definitions are never changed in the same PR as a detector or fusion change.** Harness changes go in their own PR, bump the benchmark version, and re-score the baselines.
3. **Validation decides merges.** Train/calibration fits things. Validation gates merges. Test is reported only at releases.
4. Every reported number carries a benchmark version, a split, a track, a sample count and a 95% bootstrap confidence interval.
5. Log negative and inconclusive results in `EXPERIMENTS.md` as carefully as wins.

### Legal, licensing and ethics
6. **Detection only. This repository never contains watermark-removal, watermark-forging or detector-evasion code**, not even "for testing". When you vendor or wrap a third-party project that also removes watermarks (for example `reverse-SynthID` or `remove-ai-watermarks`), include only its detection or identification code paths, with attribution and a license check.
7. **SynthID.** Do not automate or scrape synthid.com or the Gemini app. Do not use the Gemini API (or any vendor API) to generate images for reverse-engineering a watermark or building watermark codebooks. Use the codebooks already published by `reverse-SynthID` only if its license allows redistribution; otherwise download them at install time from upstream. Google's Content Detection API (preview) may be added as an optional online plugin only if the maintainer obtains access.
8. **Record the license of every model, dataset and code dependency** in `registry/` (§6). Do not ship anything whose license conflicts with the repo license. Flag non-commercial and research-only assets clearly. Respect dataset gating and terms; never re-host a dataset that forbids redistribution.
9. Never put people's personal data, scraped private images or photos of private individuals into datasets. Use established public datasets.

### Safety of the machine
10. Treat downloaded files as untrusted. Prefer `safetensors`. If a checkpoint is a pickle, load it with `torch.load(..., weights_only=True)`, and only after recording its SHA-256 in the registry. Never run setup scripts from downloaded repos without reading them first. Vendor code into `third_party/` with a pinned commit hash.
11. Ask the maintainer before you: spend money (for example paid APIs), download >20 GB, push to `main`, create releases, change repo visibility, or delete data.

## 4. Session protocol (every Claude Code session)

1. Read `CLAUDE.md`, `STATUS.md` and the top of `EXPERIMENTS.md`.
2. State in one or two sentences which step you are on and what "done" means for this session.
3. Work on **one** step or **one** checklist item. Keep PRs small.
4. Before you finish: update `STATUS.md` (what changed, what's next, any blockers), add an `EXPERIMENTS.md` entry if you ran an experiment, and make sure `make test` passes.
5. If you are blocked on a decision only the maintainer can make (license, money, scope, data storage), write it under "Open questions" in `STATUS.md` and ask.

## 5. Architecture

### 5.1 Passes (plugins)
Every technique is a **pass** with a common interface. Each pass returns a score **or abstains**, plus the evidence it found.

```python
# src/mpaid/passes/base.py  (sketch)
@dataclass
class PassResult:
    pass_id: str            # e.g. "c2pa", "synthid_spectral", "dinov3_head_v2"
    version: str            # bump when weights or logic change; this is part of the score-cache key
    family: str             # provenance | watermark | forensic | artifact | frequency | reconstruction | vfm | zero_shot | mllm
    score: float | None     # P(AI) in [0,1], or None to abstain
    abstain_reason: str | None
    evidence: dict          # human-readable findings (manifest issuer, carrier SNR, heatmap path, ...)
    runtime_ms: float

class Pass(Protocol):
    meta: PassMeta          # id, family, license, needs_network, min_memory_gb, input requirements
    def run(self, image: LoadedImage) -> PassResult: ...
```

Pass families, in pipeline order:
1. **Provenance.** C2PA manifests (`c2pa-python` / `c2patool`), EXIF/XMP generator tags, IPTC "digital source type" / "Made with AI", known vendor signatures. A *positive* is near-proof; a *negative* proves nothing.
2. **Open watermarks.** Stable Diffusion `invisible-watermark` (DWT-DCT), Adobe TrustMark, Meta Watermark Anything / Stable Signature where public decoders exist, `reverse-SynthID` spectral detection (experimental; Gemini only; resolution-profiled).
3. **Classic forensics.** JPEG quantization and double-compression, noise residual statistics, PRNU-style consistency, error level analysis. These are mainly weak features for fusion and explanations, not standalone verdicts.
4. **Learned pixel detectors.** Downloaded, already-trained open-weight detectors, preferably ones built on different backbones and families for diversity: for example DINOv3-based (SimLBR, RA-Det, FiSeR), CLIP-based (UnivFD, C2P-CLIP, DRCT), artifact/frequency-based (NPR, SPAI, AIDE) and multi-generator ensembles (Community Forensics). Use multiple scales and crops where it helps. Our own small heads on frozen features are an optional last resort (§2).
5. **Optional / heavy.** Reconstruction-based detectors, zero-shot methods, multimodal-LLM reasoning. Off by default, enabled by a "deep check" profile.

### 5.2 Fusion
- A learned stacker (start with logistic regression; try gradient boosting only if it wins on validation) fitted on the **calibration** split, followed by explicit calibration (temperature/isotonic).
- **Missing values are first-class.** The stacker is trained with realistic abstention patterns, and every fusion model is tested with all-missing and single-survivor inputs. All-missing inputs must yield "inconclusive", never a confident verdict.
- **Quorum rule.** Saying "AI" from pixel evidence alone requires agreement from at least two passes with **different architectures and different preprocessing**. Correlated passes (same backbone, same preprocessing) count as one vote.
- **Short-circuits.** A verified provenance or watermark positive can decide "AI" on its own, and the evidence report says so. Provenance or watermark negatives never decide "real".
- **Tri-state output.** Thresholds for AI / inconclusive / real are set on calibration data to hit a target false-positive rate on real images (default ≤ 1%).

### 5.3 Hardware profiles
`--profile fast` (CPU-friendly: provenance + watermarks + 1–2 small detectors), `--profile standard` (Huge/giant backbones on `mps`), `--profile deep` (adds 7B-class backbones and heavy passes, loaded one at a time). Profiles are auto-selected from available memory but can be overridden.

### 5.4 Interfaces
- CLI: `mpaid scan path/or/folder --profile standard --report out.html --json out.json`
- Python API: `detect(image, profile=...) -> Verdict`
- Later: a small local web UI. No telemetry, ever.

## 6. Data protocol

### 6.1 Registry (in Git)
`registry/datasets.yaml`, `registry/models.yaml`, `registry/papers.yaml`, `registry/repos.yaml`. Every entry records: name, URL, version/commit, license, gating, size, SHA-256 (files or manifest), generators covered, real-image sources, known training contamination ("which public detectors were trained on this"), and notes. Each dataset also gets a short datasheet in `docs/datasets/<name>.md`.

### 6.2 Storage (not in Git)
Image data lives in a data root outside the repo (`$DATA_ROOT`, default `~/mpaid-data`). It is mirrored, if the maintainer agrees, to a private Hugging Face dataset or an S3/R2 bucket. The repo stores only **manifests** (Parquet: image id, relative path, SHA-256, perceptual hash, label, generator, source, split, track flags) and download scripts. Downloads must be resumable and checksum-verified.

### 6.3 Splits
- **train**: kept small. Used only if an optional local head is ever needed; otherwise unused.
- **calib**: for fusion and calibration fitting (disjoint from train).
- **val**: the merge gate.
- **test_sealed**: release-only. Its manifest is in the repo, but evaluation code refuses to score it outside the release workflow (check an env flag that only the release job sets).
- **fresh**: a rolling in-the-wild set of newly released generators and recent real photos, added quarterly and versioned.

Split rules:
- Split **by generator and by source**, not at random. Hold out entire generators (and some real-image sources) from train/calib so that val and test measure generalization to **unseen generators**. Report "seen" and "unseen" generator groups separately.
- **Deduplicate across all splits** with perceptual hashes (and exact SHA-256). Remove near-duplicates and same-prompt siblings that cross splits.
- **Contamination ledger.** For each downloaded detector, mark which datasets it trained on. Exclude those images from that detector's reported numbers (or report them flagged).
- Balanced real/AI within each slice where possible. Target sizes: val ≈ 20–40k images, test_sealed ≈ 20–40k, stratified by generator, content type and degradation. Training data can be larger.

### 6.4 Removing shortcuts
- Real photos tend to be camera JPEGs and fakes tend to be PNGs. **Normalize format.** Every image in val and test exists in a "clean-normalized" version in which both classes went through the same re-encoding pipeline, so file format, JPEG tables, EXIF presence and size cannot give away the label.
- Add a unit test that trains a trivial classifier on file-level features only (format, size, JPEG quantization tables, metadata presence). If it beats chance by more than a few points on any split, the split is leaking and must be fixed.

### 6.5 Tracks (every metric is reported per track)
- **pixels-only/clean**: metadata stripped, normalized encoding. **This is the primary track.**
- **pixels-only/robust**: degradations like NTIRE 2026: JPEG at various qualities, resizing, cropping, blur, noise, color shifts, screenshots, social-media-style recompression chains.
- **with-metadata**: original files, so the provenance passes get credit. Reported separately so they don't inflate the pixel numbers.

### 6.6 Hard negatives (real images that are easy to mistake for AI)
Include heavily processed smartphone photos (computational photography, portrait mode, night mode), edited/retouched photos, HDR, digital art and illustrations made by people, renders/CGI (label decided in the datasheet), screenshots and scanned documents. Report the false-positive rate on each.

## 7. Metrics and the merge gate

Report on every run, per track and per slice (generator, seen/unseen, content type, degradation, real-image source):
- ROC-AUC, **TPR at 1% FPR** (primary operating metric), TPR at 0.1% FPR, balanced accuracy at the chosen operating point.
- **False-positive rate on real images** per real-image source.
- Calibration: ECE and Brier score.
- Tri-state: coverage (share not "inconclusive") and accuracy on decided cases.
- Runtime and peak memory per profile.

**Primary metric:** macro-average over generators of TPR@1%FPR on `val`, track `pixels-only/robust`. Secondary metric: the same on `pixels-only/clean`.

**Merge gate (enforced by CI):** a PR that changes detection behaviour may merge only if all of these hold:
1. The **paired bootstrap 95% CI** of the change in the primary metric is entirely above 0.
2. No slice with ≥ 500 images loses more than 2.0 points of TPR@1%FPR (or its CI-adjusted equivalent).
3. Real-image FPR at the operating threshold stays ≤ the budget (default 1%) on every real-source slice with ≥ 500 images.
4. Calibration does not get noticeably worse (ECE increase ≤ 0.01).
5. Runtime of the `standard` profile does not regress by more than 25% without an explicit justification in the PR.

The gate script prints a table that is posted as a PR comment. "Better on validation" always means "passes this gate", not "a higher number once".

## 8. CI/CD

- **Score cache.** Every pass writes its outputs to a cache keyed by `(pass_id, pass_version, image_sha256, preprocessing_hash)` (Parquet or SQLite in `$DATA_ROOT/cache`). A fusion-only change is re-evaluated in seconds; only new or changed passes need inference.
- **On every PR (GitHub-hosted runner):** lint (ruff), type checks (pyright or mypy), unit tests, the file-level-leakage test, and a smoke evaluation on a tiny bundled subset (a few hundred images with permissive licenses) to catch crashes.
- **On every PR that changes detection (self-hosted runner on the maintainer's Mac, label `mac-mps`):** full `val` evaluation using the score cache, then the merge gate, then the PR comment with the results table.
- **On merge to `main`:** update `results/leaderboard.json` and regenerate the README section between `<!-- LEADERBOARD:START -->` and `<!-- LEADERBOARD:END -->` (val metrics, benchmark version, active pass list and fusion version).
- **On a release tag (manual approval through a protected GitHub Environment):** score `test_sealed` and `fresh` exactly once for that release, publish the results in the release notes and `results/releases/`, and attach a model/config bundle.
- Benchmark versions use semantic versioning. Old numbers are never compared across benchmark versions without re-scoring.
- Branch protection on `main`: PRs only, CI must pass, no force-push.

## 9. Experiment tracking and the technique checklist

- `EXPERIMENTS.md`: newest first. Each entry has a date, hypothesis, technique/issue link, exact config, results table with CIs, gate outcome (merged / rejected / inconclusive) and the lesson learned.
- Use MLflow (local file store) or plain JSON in `results/experiments/`. Keep it simple.
- **The technique checklist is a set of GitHub Issues on a GitHub Project board**, one issue per technique, using a template with these fields: paper, code URL, weights URL, license, family, compute needs, expected gain and why, risks, status (`backlog / in-progress / merged / rejected`), result link. `docs/CHECKLIST.md` is generated from the issues by a script and committed by CI, so the README can link to a readable list.
- Prioritize techniques by expected value, roughly *(likely gain on unseen generators × difference from what we already have) ÷ effort*. A new family that is uncorrelated with existing passes usually beats another member of an existing family.

## 10. Roadmap: phases with deliverables and exit criteria

Do the phases in order. Each phase ends with a short summary in `STATUS.md` and a check-in with the maintainer.

### Phase 0: Bootstrap the repo
- Turn this brief into `CLAUDE.md` (rules §3–§4 and conventions, kept under ~200 lines) and `docs/PLAN.md` (everything else). Move this file to `docs/archive/`.
- Repo skeleton (see §11), `pyproject.toml` with `uv`, ruff, pyright/mypy, pytest, pre-commit, `Makefile` (`make test`, `make eval`, `make gate`), MIT or Apache-2.0 license (**ask the maintainer**), `README.md`, `STATUS.md`, `EXPERIMENTS.md`, issue templates, PR template.
- Ask the maintainer for: the GitHub owner/organization and repo visibility (the repo name is `mpaid`), whether `gh` is authenticated, the data root location, and whether a HF/S3 mirror is wanted.
- **Exit:** `make test` passes on the Mac; the repo is pushed; branch protection is on.

### Phase 1: Literature and repository survey → the checklist
- Organize by family (§5.1). For each candidate record: core idea, reported results *and on which benchmark*, generalization evidence on unseen generators and degraded images, code and weights availability, license, and compute needs. Verify every link and license yourself; do not trust this seed list (§12) blindly, because the field moves fast and some details may be outdated.
- Include ensemble and evaluation lessons (negative results matter as much as SOTA claims).
- **Deliverables:** `registry/papers.yaml`, `registry/repos.yaml`, `docs/survey/` (one page per family plus a summary of the top 15 candidates), and one GitHub Issue per technique worth trying.
- **Exit:** the maintainer has reviewed the top-15 list.

### Phase 2: Datasets
- Inventory candidate datasets (§12), record them in `registry/datasets.yaml` with licenses and contamination notes, and present a download plan with sizes **before** downloading.
- Write resumable, checksum-verified downloaders; build manifests; deduplicate; assign splits by the rules in §6.3; create the normalized and robust tracks; add hard negatives; write datasheets.
- Make sure val/test contain recent generators (including Gemini/Nano Banana, GPT-Image, Midjourney, Flux, Seedream, Qwen-Image, Hunyuan and similar) and the resolutions `reverse-SynthID` has profiles for, so that pass can be measured honestly.
- **Exit:** the leakage test passes; split statistics are documented; benchmark v1.0.0 is frozen.

### Phase 3: Evaluation harness, score cache and baselines
- Implement metrics, bootstrap CIs, slicing, the gate script and the score cache.
- Run downloaded baselines as-is, applying the contamination ledger: at least Community Forensics and AIDE, plus any other strong open detector from Phase 1 with usable weights and license.
- **Exit:** a baseline leaderboard on val (all tracks) is in the README. This is the number to beat.

### Phase 4: CI/CD
- Set up the workflows in §8, the self-hosted Mac runner (give the maintainer exact setup steps), the leaderboard auto-update and the protected release environment.
- **Exit:** a dummy PR shows the full loop working: evaluation, gate, PR comment, merge and README update.

### Phase 5: First detection passes
1. Provenance pass (C2PA, EXIF/XMP/IPTC, vendor signatures).
2. Open-watermark pass (SD invisible-watermark, TrustMark, WAM where decodable).
3. `reverse-SynthID` spectral detection pass (detection code only; experimental flag; abstains on unprofiled resolutions).
4. The best one or two downloaded pixel detectors as passes.
5. First fusion with abstention handling, the quorum rule and calibration.
- Each lands in its own PR through the gate.
- **Exit:** v0.1.0 release, scored once on `test_sealed` and `fresh`.

### Phase 6: Iteration loop (ongoing)
For each checklist issue, highest priority first:
1. Write the hypothesis in `EXPERIMENTS.md`.
2. Implement it as a pass (or a fusion change), with unit tests, a license entry and a registry entry.
3. Fit fusion/calibration only on `calib` (and any optional local head only on `train`), then evaluate on `val` through the cache.
4. Open a PR. CI runs the gate. Merge only if it passes; otherwise close the PR, label the issue `rejected` with the reason, and keep the code on a branch.
5. Every few merged improvements, cut a release.

Expected early wins to test, all using ready-made weights: the DINOv3-based detectors with released weights (SimLBR, RA-Det, FiSeR), multi-scale crops, adding a detector from a family not yet in the ensemble (frequency/residual-based, reconstruction-based, zero-shot), and better fusion (quorum rules, calibration, per-family weighting). Only if a gap remains that no downloadable detector covers, try a tiny local head on frozen features (§2).

### Phase 7: Maintenance (quarterly)
Add new generators to `fresh`; refresh the hard negatives; re-run the survey for new papers; consider rotating to a new sealed test set (new benchmark major version) once the old one has been used for several releases.

## 11. Repository layout

```
.
├── CLAUDE.md               # permanent rules for Claude Code (from this brief)
├── README.md               # overview, quickstart, auto-generated leaderboard
├── STATUS.md               # current phase, last session, next steps, open questions
├── EXPERIMENTS.md          # experiment log, newest first
├── docs/
│   ├── PLAN.md  CHECKLIST.md (generated)  survey/  datasets/  archive/
├── registry/               # datasets.yaml models.yaml papers.yaml repos.yaml
├── src/mpaid/
│   ├── passes/             # one module per pass + base.py
│   ├── fusion/             # stacker, calibration, quorum, tri-state
│   ├── data/               # manifests, loaders, normalization, degradations, dedupe
│   ├── eval/               # metrics, bootstrap, slicing, gate, leaderboard
│   ├── cache/              # score cache
│   ├── cli.py  device.py  report/   # HTML/JSON evidence reports
├── third_party/            # vendored code at pinned commits, with LICENSE files
├── scripts/                # download_*.py, build_manifest.py, make_splits.py
├── tests/                  # unit tests, leakage test, fusion edge cases, smoke subset
├── results/                # leaderboard.json, experiments/, releases/
└── .github/                # workflows/, ISSUE_TEMPLATE/, pull_request_template.md
```

## 12. Seed lists (starting points only: verify everything)

**Benchmarks and evaluation papers:** AIGIBench ("Is AI-Generated Image Detection a Solved Problem?", NeurIPS 2025), the NTIRE 2026 Robust AI-Generated Image Detection in the Wild challenge report and dataset, Deepfake-Eval-2024 (TrueMedia), the 2026 zero-shot benchmark of 16 open detectors (arXiv 2602.07814), AIGI-26 (arXiv 2611.30236), GenImage, Chameleon (from AIDE), WildFake, Community Forensics, OpenFake, DF40.

**Ensembles and lessons:** HEDGE (NTIRE 2026, heterogeneous ensemble), FeatDistill (CLIP/SigLIP ensemble), QUORUM (negative results on ensemble fusion: abstention failures, correlated detectors, JPEG-table confounds), the 2026 fuzzy decision tree with large models.

**Detectors and methods (check code and weights; prefer ones with released weights):** SimLBR (CVPR 2026, frozen DINOv3 ViT-L/16 + MLP head, weights on Hugging Face `MVRL/SimLBR`), RA-Det (ICML 2026, DINOv3 + perturbation-robustness cues, `dongdongunique/RA-Det-Checkpoints`), FiSeR (DINOv3 ViT-L/16 backbone, `heyongxin233/FiSeR-DINOv3-ViT-L16`), DINO-Detect (blur-robust), Community Forensics, AIDE, DRCT, B-Free (bias-free training), DDA (dual data alignment), SPAI (any-resolution spectral learning), NPR, UnivFD, C2P-CLIP, CoSpy, SAFE, AEROBLADE, Effort (orthogonal subspace decomposition), LTD, IAPL, PPM-CLIP, RAW-RGB-alignment zero-shot detection, MIRROR (DINOv3 manifold), nonescape v0, PatchCraft, FreqNet, LGrad, FatFormer, D3.

**Backbones:** DINOv3 (ViT-S … ViT-7B; custom DINOv3 License), SigLIP2, MetaCLIP2, EVA-CLIP, C-RADIOv4, DINOv2 (Apache-2.0 fallback).

**Aggregators and toolkits:** DetectZoo (unified interface for many detectors), DeepFake-o-meter v2.0, TrueMedia.org `ml-models` (archived), Sherloq (GPL-3.0 forensics, inspiration only unless the licenses are compatible).

**Provenance and watermarks:** `c2pa-python` / `c2patool`, Adobe TrustMark (MIT), `invisible-watermark` (SD/SDXL), Meta Watermark Anything, `remove-ai-watermarks` (use only its `identify` logic as reference), `reverse-SynthID` (detection only), the SynthID-Image paper (arXiv 2510.09263) for background, and the Google Content Detection API (optional, needs access).

**Awesome lists to mine:** Awesome-AIGCDetection, nxZhai/Awesome-AI-generated-Image-Detection, and the related-work sections of the papers above.

## 13. Definition of "best"

We call a version the best open local detector only when it leads, on a *current* benchmark version, on the **unseen-generator, robust, pixels-only** track at TPR@1%FPR with non-overlapping confidence intervals, while keeping real-photo false positives within budget on every real-image source. Anything less is described accurately and modestly in the README.

---

**Start now with Phase 0.** Confirm you've read this brief, list the questions you need answered for Phase 0 (license, GitHub owner and visibility, data root, `gh` auth), then begin.
