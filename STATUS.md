# Status

_Last updated: 2026-12-03_

## Current phase

**Phase 0 (bootstrap) is done**, pending the maintainer's check-in. **Next: Phase 1**, the
literature and repository survey.

Phase 0 exit criteria (`docs/PLAN.md` §8):

- [x] `make test` passes on the Mac: lint, pyright (strict on `src/`) and 83 unit tests, including
      the MPS check. The CI setup (Python 3.11, no PyTorch) also passes: 81 passed, 2 skipped.
- [x] The repo is pushed: <https://github.com/ArthurWarlop/mpaid> (public), initial commit
      `167af5d`. Its CI run on `main` passed on Python 3.11 and 3.12.
- [x] Branch protection is on for `main`: ruleset "Protect main" (id 28686744) requires a pull
      request (0 approvals) and the `ci-ok` check from GitHub Actions on an up-to-date branch, and
      blocks force-pushes and deletion, with no bypass actors.

## Last session (2026-12-03)

- Turned the brief into `CLAUDE.md` (rules) and `docs/PLAN.md` (everything else), and archived it
  unedited at `docs/archive/PROJECT_PROMPT.md`.
- Repo skeleton: `pyproject.toml` and `uv.lock` (uv, ruff, pyright, pytest), `Makefile`,
  pre-commit hooks, Apache-2.0 `LICENSE` and `NOTICE`, `README.md`, issue forms (technique, dataset,
  bug), PR template, and a CI workflow whose `ci-ok` job is the required check.
- Code: the pass contract (`passes/base.py`), image loading (`image.py`), the device helper,
  data-root paths, registry validation, and `mpaid info [--check] [--json]`.
- Recorded the maintainer's Phase 0 answers in the decision log of `docs/PLAN.md`.
- Created the public repo `ArthurWarlop/mpaid`, pushed `main`, turned on the ruleset above, and
  added the issue labels `technique`, `dataset` and `status:backlog|in-progress|merged|rejected`.

## Next steps

1. Phase 0 check-in: the maintainer reviews `CLAUDE.md`, `docs/PLAN.md` and the open questions
   below, and merges this status update.
2. Phase 1: literature and repository survey, producing `registry/papers.yaml`,
   `registry/repos.yaml`, `docs/survey/` and one technique issue per candidate. The Project board
   needs open question 2 answered first.

## Blockers

None.

## Open questions

1. **Which track is primary?** `docs/PLAN.md` §4.5 calls pixels-only/clean "the primary track",
   but the primary metric and merge gate (§5) and the definition of "best" (§11) use
   pixels-only/robust. Proposal: the gate and "best" use robust, and clean is the headline reference
   table in every report. Needed before Phase 3.
2. **`project` scope for `gh`** (Phase 1): the technique checklist lives on a GitHub Project board,
   which needs `gh auth refresh -s project`. It is interactive, so the maintainer runs it.
3. **Reserve the PyPI name?** (optional) `mpaid` was free on 2026-12-03. Reserving it means
   publishing a placeholder release from the maintainer's PyPI account. Not needed before v0.1.0.

## Environment (verified 2026-12-03)

- MacBook Pro, Apple M5, 24 GB unified memory, macOS 26.5.2; ~632 GiB free on the internal SSD.
- uv 0.13.10; development Python 3.12.16 (3.11 to 3.15 installed); PyTorch 2.15.0 with MPS: a bf16
  matmul runs on `mps` (`uv run mpaid info --check`).
- gh 2.106.0, logged in as ArthurWarlop (scopes: repo, workflow, read:org, gist).
- Data root: `~/mpaid-data` (not created yet; Phase 2 creates it). No remote mirror.
