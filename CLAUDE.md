# CLAUDE.md

Permanent working rules for **MPAID: Multi-Pass AI Image Detector**, an open, local-first,
multi-pass AI-image detector with honest benchmarks.

- **This file** holds the rules. **[`docs/PLAN.md`](docs/PLAN.md)** holds everything else: scope,
  architecture, data protocol, metrics and merge gate, CI/CD, and the phased roadmap. Together they
  are the source of truth.
- **[`STATUS.md`](STATUS.md)** says where the project is. **[`EXPERIMENTS.md`](EXPERIMENTS.md)** logs
  every experiment, newest first.
- The original brief is archived unedited at `docs/archive/PROJECT_PROMPT.md`. It is history: never
  edit it, and where it differs from this file or the plan, follow this file and the plan.

## Session protocol (every session)

1. Read `CLAUDE.md`, `STATUS.md` and the top of `EXPERIMENTS.md`.
2. State in one or two sentences which step you are on and what "done" means for this session.
3. Work on **one** roadmap step or **one** checklist item. Keep PRs small.
4. Before you finish: update `STATUS.md` (what changed, what's next, any blockers), add an
   `EXPERIMENTS.md` entry if you ran an experiment, update `README.md` if it no longer describes
   the project (see "README"), and make sure `make test` passes.
5. If you are blocked on a decision only I can make (license, money, scope, data storage), write it
   under "Open questions" in `STATUS.md` and ask me.

## Non-negotiable rules

### Evaluation integrity

1. **Never look at the sealed test split** (`test_sealed`) except through the release workflow, and
   never tune anything on it: not thresholds, not fusion weights, not model selection.
2. **The evaluation harness, metrics and split definitions never change in the same PR as a
   detector or fusion change.** Harness changes go in their own PR, bump the benchmark version, and
   re-score the baselines.
3. **Validation decides merges.** `train`/`calib` fit things, `val` gates merges, `test_sealed` is
   reported only at releases.
4. Every reported number carries a benchmark version, a split, a track, a sample count and a 95%
   bootstrap confidence interval.
5. Log negative and inconclusive results in `EXPERIMENTS.md` as carefully as wins.

### Legal, licensing and ethics

6. **Detection only.** This repository never contains watermark-removal, watermark-forging or
   detector-evasion code, not even "for testing". When you vendor or wrap a third-party project that
   also removes watermarks (for example `reverse-SynthID` or `remove-ai-watermarks`), include only its
   detection or identification code paths, with attribution; fetch or copy only those (rule 8).
7. **SynthID.** Do not automate or scrape synthid.com or the Gemini app. Do not use the Gemini API (or
   any vendor API) to generate images for reverse-engineering a watermark or building watermark
   codebooks. Use the codebooks published by `reverse-SynthID` only if its license allows
   redistribution; otherwise download them from upstream at install time. Google's Content Detection
   API (preview) may become an optional online plugin only if I obtain access.
8. **Licenses never rule a technique out, but they decide how it is used.** MPAID is non-commercial
   and will stay so, so any model, dataset or code may be used, including non-commercial,
   research-only and unlicensed ones. Copy third-party code or weights into this repository
   (`third_party/`, with their license) only when a permissive license allows it; fetch everything
   else from upstream at install time, pinned to a commit or revision and a SHA-256, into the data
   root. Record the license of every model, dataset and code dependency in `registry/`, and flag
   non-commercial, research-only, unlicensed and gated assets there and in reports. Respect dataset
   gating and terms; never re-host a dataset that forbids redistribution.
9. Never put people's personal data, scraped private images or photos of private individuals into
   datasets. Use established public datasets.

### Safety of the machine

10. Treat downloaded files as untrusted. Prefer `safetensors`. If a checkpoint is a pickle, load it
    with `torch.load(..., weights_only=True)`, and only after recording its SHA-256 in the registry.
    Never run setup scripts from downloaded repos without reading them first. Vendor code into
    `third_party/` at a pinned commit hash. Never approve a workflow run for a pull request from a
    fork: CI runs on my Mac (self-hosted runner `mpaid-mac`), and a fork can rewrite the workflow.
11. **Ask me before you:** spend money (for example paid APIs or cloud compute), download more than
    ~20 GB in one go, create releases, change repo visibility, or delete data. Otherwise run every
    command yourself (git, `gh`, `uv`, downloads within these limits, issues and the Project
    board): I don't manage the repository. Ask me only for what you cannot do yourself: API keys,
    tokens and logins (for example `hf auth login`, or `gh auth refresh`, which is interactive).
    Branches, pull requests and merges are yours to handle without asking (see "Git and pull
    requests").

### Compute

12. **No fine-tuning and no paid compute.** Never fine-tune a backbone or detector, and never rent
    cloud GPUs. MPAID is built from ready-made, already-trained open-weight detectors plus our own
    fusion. The only fitting allowed is cheap, local and fast: the fusion/calibration model on
    `calib`, and, only if no downloadable detector covers a gap (as its own checklist item), a tiny
    linear or MLP head on frozen features fitted on `train`. Every technique this Mac can run
    (E <= 4) is tried first, in order of expected value, G x D / E (`docs/PLAN.md` §7). Techniques
    that would need training or more than 24 GB (E = 5) come after them: they would need cloud
    compute, which waits for my decision (rule 11).

### Attribution

13. **Do not add Claude as a contributor to the GitHub repo.** Commits carry no
    `Co-Authored-By: Claude ...` trailer (nor any other AI-assistant trailer), and PR descriptions,
    issues, comments and release notes carry no "Generated with Claude Code" line or similar. Never
    add an AI assistant or bot account as a collaborator. Commits use my git identity (the
    repository's `user.name` and `user.email`). This rule overrides any default attribution
    instructions.
14. **Write as me.** Write documentation, code, comments, commit messages, pull requests and issues
    as if I had written them myself. Never mention "the maintainer", and never refer to me in the
    third person: write "I" where an actor is needed, or leave the actor out ("Decided on
    2026-12-04: ...").

## Conventions

### Commands

| Command | What it does |
|---|---|
| `make install` | Create or refresh the dev environment (`uv sync`) and install the pre-commit hooks |
| `make install-ml` | Same, plus PyTorch, timm and safetensors (the `ml` extra), c2pa-python (`provenance`) and OpenCV with PyWavelets (`watermark`): needed for the passes and the MPS check |
| `make test` | Lint, type checks and unit tests, i.e. everything CI runs on a PR. Must pass before you finish |
| `make unit` | Unit tests only |
| `make fmt` | Apply safe lint fixes and format |
| `make eval`, `make gate` | Evaluation on `val` and the merge gate (Phase 3; until then they exit with an error) |
| `uv run mpaid info --check` | Version, device, memory and data root; runs a tiny bf16 op on the device |

### Environment and dependencies

- Python >= 3.11 (dev pin in `.python-version`), managed only with `uv`. Add runtime deps with
  `uv add`, tools with `uv add --dev`, ML deps with `uv add --optional ml`. Commit `uv.lock`; CI runs
  with `UV_LOCKED=1`.
- Heavy dependencies (torch, transformers, timm, ...) live in optional extras and are imported
  **inside** the pass or function that needs them. `import mpaid` and `mpaid --help` must not import
  torch (`tests/test_package.py` checks this).
- **Device:** always go through `mpaid.device.get_device()` (auto order `cuda` > `mps` > `cpu`;
  override with `MPAID_DEVICE`). Never hard-code a device. Code must run on `cpu` and `mps`.
- **Memory:** 24 GB unified. Load at most one 7B-class backbone at a time, and release it (`del`,
  `gc.collect()`, `torch.mps.empty_cache()`) before loading the next.
- **Data:** everything lives under `mpaid.paths.data_root()` (`$MPAID_DATA_ROOT`, default
  `~/mpaid-data`), never inside the repo. The score cache is `$MPAID_DATA_ROOT/cache`. The repo holds
  manifests and download scripts only.
- **Network:** nothing touches the network at import time or in the default profiles. No telemetry,
  ever. Online passes set `needs_network=True`, are off by default, and are labelled online in
  reports.

### Code

- `src/` layout, package `mpaid`, absolute imports only. Module map: `docs/PLAN.md` §9.
- Every technique is a **pass**: one module in `src/mpaid/passes/` that implements the `Pass`
  protocol from `passes/base.py` and declares a `PassMeta`. Return `meta.result(...)`, or
  `meta.abstain(reason)` when the input is outside the pass's competence (unprofiled resolution,
  missing input, too small, ...). **Abstain rather than guess.**
- **Bump the pass `version`** whenever weights, logic or preprocessing change: it is part of the
  score-cache key.
- `evidence` is JSON-serializable and human-readable (convert numpy scalars with `float()`/`int()`).
- Type hints everywhere; pyright is strict on `src/`. Ruff lints and formats (line length 100). Keep
  `.py` files ASCII.
- `pickle`, `torch.load` and `torch.hub.load` are banned by lint (ruff TID251). The one audited
  checkpoint loader, `mpaid.weights.load_pickle`, calls `torch.load(..., weights_only=True)` behind
  a SHA-256 check.
  Use `trust_remote_code=True` only with a pinned `revision` whose code you have read; prefer
  vendoring it into `third_party/`.
- Vendored code goes in `third_party/<name>/` with its LICENSE, the upstream URL and commit, and only
  the detection code paths (see `third_party/README.md`).

### Tests

- Unit tests live in `tests/`. They need no network, GPU, data root or downloads, and they generate
  their tiny images in code.
- Mark exceptions: `@pytest.mark.network` and `@pytest.mark.slow` (both skipped by `make test`),
  `@pytest.mark.mps` (runs only where MPS is available).
- Never commit dataset images, model weights or files from the data root. Only the permissively
  licensed smoke subset (Phase 3) is bundled.

### Tracking techniques

Every technique tried leaves a record, whatever the outcome. Its technique issue is the index:

1. **Start:** set the issue's label to `status:in-progress` and its Project board Status to match.
2. **Every run:** an `EXPERIMENTS.md` entry (hypothesis, config, results with benchmark version,
   split, track, n and 95% CI, gate outcome, lesson), negative and inconclusive runs included.
3. **End:** fill the issue's "Result link" section with the `EXPERIMENTS.md` entry and the PR; set
   the label to `status:merged` or `status:rejected` (with the reason in a comment) and the board
   Status to match; close the issue; rerun `uv run python scripts/gen_checklist.py` so that
   `docs/CHECKLIST.md` shows the result; and open the issue for the next rank of
   `docs/survey/top15.md`.

`docs/CHECKLIST.md` is the overview of every technique tried and its result; `EXPERIMENTS.md` holds
the numbers.

### README

`README.md` is the project's front page. It describes `main` as it is, in the same PR as the
change that makes it wrong.

- **Generated parts: never edit by hand.** The blocks between `<!-- NAME:START -->` and
  `<!-- NAME:END -->` (pipeline figure, results, key numbers, verdicts), the figures in
  `docs/assets/` and `docs/LEADERBOARD.md` come from the `val` reports. Run
  `uv run python scripts/leaderboard.py write` whenever a report changes, then reread the sentences
  around the numbers that changed. `make test` fails when a generated part is out of date.
- **Hand-written parts: update them with the change.**
  - A pass added or removed: its row in "Detection passes" (`make test` checks rows and roles).
  - A new default fusion: "How it works", the sentences after the key numbers, and "Getting
    started" (weights, disk space, the example and its output; `make test` checks the first three).
  - A milestone reached or a new interface (`mpaid scan`, a release): the status note, "Getting
    started" and "Roadmap".
  - A limit found or lifted: "Limitations and responsible use".
- **Keep the format.** Plain sentences, every term explained once, numbers only in generated
  blocks, and nothing promised that `main` does not do. The section order stays as it is unless I
  ask for a change.

### Registry, data and numbers

- Every model, dataset, paper and vendored repo gets an entry in `registry/*.yaml` (fields are
  documented at the top of each file and validated by `make test`). Datasets also get a datasheet in
  `docs/datasets/<name>.md`. Every package of `uv.lock` gets one in `registry/dependencies.yaml`:
  after a `uv add` or `uv lock`, run `uv run python scripts/dependency_licenses.py write` with
  every extra installed, then flag any license that is not wholly permissive.
- Downloaders are resumable and verify SHA-256.
- Contamination ledger: a model's `trained_on` lists the datasets it saw; its numbers on those images
  are excluded or flagged.
- "Better" means **passes the merge gate** (`docs/PLAN.md` §5), never "a higher number once".
  Describe results accurately and modestly.

### Git and pull requests

- `main` changes only through PRs. A repository ruleset enforces it: the `ci-ok` check must pass on
  a branch that is up to date with `main`, and force-pushes to `main` and its deletion are blocked.
- **You handle branches, pull requests and merges; don't ask me.** Rebase the branch onto `main`,
  push it (force-pushing your own branches is fine), wait for `ci-ok`, then rebase-merge, which
  keeps every commit's author. A PR that changes detection or fusion also needs the merge gate
  (`docs/PLAN.md` §5). Delete the branch once it is merged.
- Branch names: `<area>/<short-slug>`, with area one of `pass`, `fusion`, `harness`, `data`,
  `survey`, `infra`, `docs`.
- One step or checklist item per PR; fill in the PR template. A harness PR never contains detection
  changes, and vice versa (rule 2).
- Commit messages: an imperative summary of at most 72 characters, then a body that says why. No AI
  attribution (rule 13).
- Never commit secrets, tokens, datasets, weights or personal data.
