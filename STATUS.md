# Status

_Last updated: 2026-12-04_

## Current phase

**Phase 1 (literature and repository survey) is done.** I reviewed `docs/survey/top15.md` on
2026-12-04, and the decisions are in the decision log of `docs/PLAN.md`. **Next: Phase 2,
datasets.**

Phase 1 deliverables:

- [x] One page per family in `docs/survey/`, plus `ensembles.md` (fusion and evaluation lessons,
      negative results included) and an index (`README.md`).
- [x] Registry entries for everything surveyed: 202 papers and 158 repositories, all
      `usage: reference`, validated by `make test`.
- [x] `docs/survey/top15.md`: all 51 candidates this Mac can run, in order of expected value
      (G x D / E), with license flags; plus the candidates that would need cloud compute or have
      no downloadable weights.
- [x] One technique issue per checklist rank, 1 to 22: #7 to #21 and #24 to #30, each with a Rank
      section, labelled `technique` and `status:backlog`.
- [x] The public GitHub Project "MPAID technique checklist"
      (<https://github.com/users/ArthurWarlop/projects/3>). Its Status field mirrors the
      `status:*` labels; it also has Rank, Score, Family and Flag fields.
- [x] `docs/CHECKLIST.md`, generated from the issues in rank order by `scripts/gen_checklist.py`.

## Last session (2026-12-04)

- Surveyed the nine families and the fusion and evaluation literature. Every link was opened and
  every license read on 2026-12-03/04; recorded commits were checked against the GitHub API and
  weights metadata against the Hugging Face API. No weights or datasets were downloaded.
- Found that arXiv 2602.07814, an out-of-the-box benchmark of 16 open detectors, is unreliable: its
  tables duplicate whole columns and its reference list is fabricated. No verdict rests on it.
- Reviewed the top 15 and decided:
  - no license rules a technique out; non-permissive and unlicensed assets are fetched at install
    time and flagged (`CLAUDE.md` rule 8);
  - the checklist is ordered by effort on this Mac first (`docs/PLAN.md` §7), which adds PROBE,
    RINE and ClipDet (#24 to #26) and re-scores the MLLM pass as its zero-shot model (2/4/2);
  - later the same day, replaced that order: every technique this Mac can run comes first, by
    expected value G x D / E. RINE and ClipDet move to ranks 21 and 22, and the four ranks above
    them without issues (OmniAID, FiSeR, an autoencoder-distance pass, Gemma 4) get #27 to #30;
  - DINOv3 may be used with each user's own access; the MLLM pass runs 8-bit on MLX; C2PA camera
    signatures are reported only; reverse-SynthID is used through its detection path only;
  - ranks 23 to 51 get an issue one at a time, as checklist items are merged or rejected;
  - every technique tried is tracked, whatever the result: its issue, an `EXPERIMENTS.md` entry
    and the Result column of `docs/CHECKLIST.md` (`CLAUDE.md`, "Tracking techniques");
  - the agent runs every repository command itself and asks me only for keys and logins
    (`CLAUDE.md` rule 11).
- Wrote the working rules into `CLAUDE.md` (rules 8, 11, 12 and 14, and the Git section).
- Merged #23 (working rules), #22 (checklist generator), the survey PRs #2 to #5, #6 (ranking and
  index) and the value-order PR.

## Next steps

1. Phase 2: datasets. The survey's benchmark notes (`docs/survey/ensembles.md`) list candidates with
   2025-26 generators, their licenses and their sizes. Write a download plan with sizes first;
   anything over ~20 GB needs my go-ahead.
2. Track every technique as `CLAUDE.md` "Tracking techniques" says: status label and project
   Status at the start; an `EXPERIMENTS.md` entry for every run; at the end the Result link, the
   merged or rejected label, a closed issue, a regenerated `docs/CHECKLIST.md`
   (`uv run python scripts/gen_checklist.py`) and the issue for the next rank of `top15.md`.

## Blockers

None.

## Open questions

1. **Which track is primary?** `docs/PLAN.md` §4.5 calls pixels-only/clean "the primary track",
   but the primary metric and merge gate (§5) and the definition of "best" (§11) use
   pixels-only/robust. Proposal: the gate and "best" use robust, and clean is the headline reference
   table in every report. Needed before Phase 3.
2. **Reserve the PyPI name?** (optional) `mpaid` was free on 2026-12-03. Reserving it means
   publishing a placeholder release from my PyPI account. Not needed before v0.1.0.
3. **AIDE as a Phase 3 baseline.** PLAN §8 names AIDE, but its released weights have no license, sit
   near chance on 2025-26 generators (AIGI-26) and score 53-58 in most independent in-the-wild
   tests. Keep it as a reference baseline only, and add DDA (Apache-2.0, the strongest independent
   record) as a baseline?
4. **Clean-track normalization** (a harness decision, rule 2). Re-encoding both classes leaves
   camera JPEGs double-compressed and PNG-born fakes single-compressed, which a detector can learn.
   Choose the normalization before the Phase 3 baselines (`docs/survey/forensic.md`, open
   questions).
5. **Evaluation-only data for calibration.** Can the stacker or a calibrator be fitted on data
   whose terms say "evaluation only" (Deepfake-Eval-2024) or "research and educational use, no
   redistribution" (NTIRE 2026)?

The family pages list further, narrower questions under "Open questions".

## Environment (verified 2026-12-03)

- MacBook Pro, Apple M5, 24 GB unified memory, macOS 26.5.2; ~632 GiB free on the internal SSD.
- uv 0.13.10; development Python 3.12.16 (3.11 to 3.15 installed); PyTorch 2.15.0 with MPS: a bf16
  matmul runs on `mps` (`uv run mpaid info --check`).
- gh 2.106.0, logged in as ArthurWarlop (scopes: repo, workflow, read:org, gist, project; `project`
  checked 2026-12-04).
- Data root: `~/mpaid-data` (not created yet; Phase 2 creates it). No remote mirror.
