# MPAID: Multi-Pass AI Image Detector

*Open, local-first, multi-pass AI-image detection, with honest benchmarks.*

[![CI](https://github.com/ArthurWarlop/mpaid/actions/workflows/ci.yml/badge.svg)](https://github.com/ArthurWarlop/mpaid/actions/workflows/ci.yml)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)

> **Status: pre-alpha (Phase 0, repository bootstrap).** MPAID cannot detect anything yet: there
> are no detection passes and no benchmark numbers. Nothing on this page is a claim about accuracy
> until the leaderboard below says otherwise.

Given an image, MPAID will answer **AI**, **real** or **inconclusive**, with a calibrated
probability and a human-readable evidence report: which passes fired, what they found and how
confident they are.

## How it will work

- **Passes.** Every technique is a pass that returns a score or abstains, with its evidence:
  provenance (C2PA manifests, EXIF/XMP/IPTC tags), open watermarks (Stable Diffusion
  invisible-watermark, TrustMark, ...), classic forensics, and ready-made open-weight pixel detectors
  from several model families.
- **Fusion.** A calibrated stacker fitted on a calibration split. Abstentions are first-class,
  pixel evidence needs a quorum of independent detectors, and the three-way output is tuned to keep
  false positives on real photos at or below 1%.
- **Local-first.** Runs offline on a laptop (CPU or Apple-Silicon GPU). Online checks are optional
  plugins, off by default. No telemetry, ever.
- **Honest benchmarks.** Splits by generator and source so the numbers measure unseen generators, a
  sealed test set scored only at releases, format-normalized tracks so file formats cannot leak the
  label, a 95% bootstrap confidence interval on every number, and a merge gate in CI.
- **Detection only.** This project never contains watermark-removal, watermark-forging or
  detector-evasion code.

## Leaderboard

<!-- LEADERBOARD:START -->
No results yet. Baselines arrive in Phase 3; CI regenerates this section.
<!-- LEADERBOARD:END -->

## Quickstart (development)

Requires macOS or Linux, Python 3.11 or newer, and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/ArthurWarlop/mpaid.git
cd mpaid
make install          # dev environment and git hooks
make test             # lint, type checks, unit tests
uv run mpaid info     # version, compute device, memory, data root
```

`make install-ml` adds PyTorch, timm and safetensors, which the learned passes and `mpaid info
--check` need. `uv run python scripts/fetch_weights.py` then downloads the weights of the
registered passes into the data root, each checked against the SHA-256 in `registry/models.yaml`.

Datasets, checkpoints and the score cache live outside the repository, in `~/mpaid-data` by default
(set `MPAID_DATA_ROOT` to move it).

Planned command line (not implemented yet):

```bash
mpaid scan path/or/folder --profile standard --report out.html --json out.json
```

## Documentation

- [`docs/PLAN.md`](docs/PLAN.md): scope, architecture, data protocol, metrics, merge gate, roadmap.
- [`STATUS.md`](STATUS.md): where the project is right now.
- [`EXPERIMENTS.md`](EXPERIMENTS.md): every experiment, including the ones that failed.
- [`CLAUDE.md`](CLAUDE.md): the permanent working rules for this repository.
- [`docs/CHECKLIST.md`](docs/CHECKLIST.md): the technique checklist, generated from the technique
  issues, which are also on the [Project board](https://github.com/users/ArthurWarlop/projects/3).

## Contributing

`main` changes only through pull requests that pass CI. Read the working rules in
[`CLAUDE.md`](CLAUDE.md), use the issue forms to propose a technique or a dataset, and fill in the
pull request template.

## Limitations and responsible use

No AI-image detector is reliable enough to be the only evidence for a decision about a person.
MPAID is designed to say "inconclusive" rather than guess and to publish its error rates, but it
will make mistakes, especially on generators it has never seen and on heavily processed real photos.

## License

Apache-2.0 (see [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE)). Vendored code in `third_party/`
keeps its own license. MPAID is a non-commercial project, and some passes download code or weights
that are non-commercial, research-only or unlicensed: they are fetched from their authors at install
time, never redistributed here, and flagged in [`registry/`](registry/) and in every report. Check
those flags before any commercial use.
