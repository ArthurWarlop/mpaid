# Status

_Last updated: 2026-12-04_

## Current phase

**Phase 1 (literature and repository survey) is in review.** The survey is written and split into
five pull requests, and the top 15 are technique issues on a GitHub Project board. The phase exit
(`docs/PLAN.md` §8) is the maintainer's review of `docs/survey/top15.md` and its questions.

Phase 1 deliverables:

- [x] One page per family in `docs/survey/`, plus `ensembles.md` (fusion and evaluation lessons,
      negative results included) and an index (`README.md`).
- [x] Registry entries for everything surveyed: 202 papers and 158 repositories, all
      `usage: reference`, validated by `make test`. No id is duplicated across the five PRs.
- [x] `docs/survey/top15.md`: 15 techniques ranked by G x D / E, with license flags and questions.
- [ ] The maintainer reviews `top15.md` and answers its questions (phase exit). The maintainer
      approved the issues and the board on 2026-12-04.
- [x] One technique issue per top-15 entry: #7 to #21, opened in rank order (rank r is issue r + 6)
      with the labels `technique` and `status:backlog`.
- [x] The GitHub Project "MPAID technique checklist"
      (<https://github.com/users/ArthurWarlop/projects/3>), linked to the repository and private
      for now. Its Status field mirrors the `status:*` labels; it also has Rank, Score, Family and
      Ships fields, a table view and a board view.
- [x] `docs/CHECKLIST.md`, generated from the issues by `scripts/gen_checklist.py` (with tests):
      PR #22.

## Last session (2026-12-04)

- Surveyed the nine families and the fusion and evaluation literature. Every link was opened and
  every license read on 2026-12-03/04. Every recorded commit was checked against the GitHub API, and
  weights metadata against the Hugging Face API. Publisher DOIs that block automated requests were
  confirmed through Crossref. No weights or datasets were downloaded.
- Found that arXiv 2602.07814, an out-of-the-box benchmark of 16 open detectors that the seed list
  pointed to, is unreliable: its tables duplicate whole columns and its reference list is
  fabricated. No verdict rests on it.
- Opened the survey PRs:
  - #2 provenance and watermark;
  - #3 artifact and vfm;
  - #4 reconstruction, zero_shot and mllm;
  - #5 forensic and frequency;
  - #6 ensembles, the top-15 and this status update.
- The `project` scope is now on the `gh` token (checked 2026-12-04), which closes the former open
  question 2.
- With the maintainer's approval, opened the 15 technique issues (#7 to #21) and created the Project
  board. Every link in the issues was checked again on 2026-12-04 (53 URLs, all HTTP 200). Opened
  #22: the checklist generator, its tests and the generated `docs/CHECKLIST.md`.

## Next steps

1. Maintainer: review `docs/survey/top15.md` and answer the open questions below; merge the survey
   PRs and #22 (see the merge notes).
2. When an issue's `status:*` label changes, set the project's Status field to match and rerun
   `uv run python scripts/gen_checklist.py`, until a CI job does both (Phase 4).
3. Phase 2: datasets. The survey's benchmark notes (`docs/survey/ensembles.md`) list candidates with
   2025-26 generators, their licenses and their sizes.

## Merge notes for the survey PRs

- Each survey PR appends its own block at the same place in `registry/papers.yaml` and
  `registry/repos.yaml`. After the first one merges, each of the others conflicts there; the
  resolution is always to keep both blocks.
  - With squash merges: merge `main` into the next branch, keep both blocks, push (no force-push),
    then squash-merge.
  - With rebase merges, which keep each commit's noreply author: the branch has to be rebased onto
    the new `main` and force-pushed, which needs the maintainer's go-ahead. Merging `main` into the
    branch does not help a rebase merge.
- PR #3 contains one broken intermediate commit: `d274f62` drops the survey papers from
  `registry/papers.yaml` and `46f2dcd` restores them. A squash merge keeps it off `main`; a rebase
  merge would not. Alternatively, allow a force-push to rewrite the branch.
- Pages cite registry ids that another survey PR adds (for example `safe-2025` from #3, cited in
  `frequency.md`). The validator does not check references, so the merge order does not matter, but
  every reference resolves only once all five are merged.
- #22 touches only `scripts/`, `tests/` and `docs/CHECKLIST.md`, so it merges independently of the
  survey PRs. Its link to `docs/survey/top15.md` resolves once #6 is merged.

## Blockers

None. The phase exit waits on the maintainer's review.

## Open questions

1. **Which track is primary?** `docs/PLAN.md` §4.5 calls pixels-only/clean "the primary track",
   but the primary metric and merge gate (§5) and the definition of "best" (§11) use
   pixels-only/robust. Proposal: the gate and "best" use robust, and clean is the headline reference
   table in every report. Needed before Phase 3.
2. **Reserve the PyPI name?** (optional) `mpaid` was free on 2026-12-03. Reserving it means
   publishing a placeholder release from the maintainer's PyPI account. Not needed before v0.1.0.
3. **DINOv3 License.** Gated with manual approval, custom terms that flow down to fine-tunes,
   trade-control clauses, and Meta may change it with immediate effect. May MPAID use DINOv3
   weights for local evaluation only, or in shipped passes too? Decides top-15 #5 (SimLBR) and
   several "next in line" entries.
4. **Local-evaluation-only passes.** May non-commercial or unlicensed assets run as non-default
   passes that never ship: FSD (CC BY-NC-SA 4.0), B-Free (GRIP non-profit license), CLIDE (CC BY-NC
   4.0 with patent rights reserved), SPAI (non-commercial terms inherited from MFM), and the
   unlicensed weights of Aligned Datasets? Should the authors of FSD and Aligned Datasets be asked
   to relicense?
5. **AIDE as a Phase 3 baseline.** PLAN §8 names AIDE, but its released weights have no license, sit
   near chance on 2025-26 generators (AIGI-26) and score 53-58 in most independent in-the-wild
   tests. Keep it as a reference baseline only, and add DDA (Apache-2.0, the strongest independent
   record) as a baseline?
6. **MLLM runtime.** The 8B MLLM pass (top-15 #15) needs 8-bit inference to fit the memory budget:
   MLX or llama.cpp (GGUF), as a new optional dependency?
7. **Camera signatures in C2PA.** May signed capture (Leica, Sony, Nikon, Pixel Camera, ...) count
   as positive evidence of capture, given that its absence must never mean "real"?
8. **reverse-SynthID is blocked** by its license (custom non-commercial with a revenue share;
   pickled codebooks; self-reported results only). PLAN Phase 5 item 3 cannot go ahead as written:
   drop it, or ask its author?
9. **Clean-track normalization** (a harness decision, rule 2). Re-encoding both classes leaves
   camera JPEGs double-compressed and PNG-born fakes single-compressed, which a detector can learn.
   Choose the normalization before the Phase 3 baselines (`docs/survey/forensic.md`, open
   questions).
10. **Evaluation-only data for calibration.** Can the stacker or a calibrator be fitted on data
    whose terms say "evaluation only" (Deepfake-Eval-2024) or "research and educational use, no
    redistribution" (NTIRE 2026)?
11. **Issues for the "next in line" entries.** Open technique issues for the next-in-line candidates
    of `top15.md` now, or only once the top 15 have been tried?
12. **Project visibility.** The Project board is private, while the repository is public. Make the
    board public, so that the README and `docs/CHECKLIST.md` can link to it?

The family pages list further, narrower questions under "Open questions".

## Environment (verified 2026-12-03)

- MacBook Pro, Apple M5, 24 GB unified memory, macOS 26.5.2; ~632 GiB free on the internal SSD.
- uv 0.13.10; development Python 3.12.16 (3.11 to 3.15 installed); PyTorch 2.15.0 with MPS: a bf16
  matmul runs on `mps` (`uv run mpaid info --check`).
- gh 2.106.0, logged in as ArthurWarlop (scopes: repo, workflow, read:org, gist, project; `project`
  checked 2026-12-04).
- Data root: `~/mpaid-data` (not created yet; Phase 2 creates it). No remote mirror.
