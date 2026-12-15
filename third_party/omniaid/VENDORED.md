# OmniAID, inference model (vendored)

- **Upstream:** <https://github.com/yunncheng/OmniAID>, commit
  `5217acb525892c33f5a30cdf96d37f08f008a164` (2026-10-27).
- **License:** MIT (`LICENSE`, SHA-256
  `f38739daf8e8ad4669425ae6a3caf0b335335aa3963effe22926f977fb029858`, copied unchanged).
- **File taken, unchanged:** `reward/omniaid.py`, the authors' self-contained inference model of the
  CLIP variant, saved as `omniaid/model.py` (SHA-256
  `0280750b22d1d60815b89d6d35cff8ee6a474a5615a3f8d95a3db9998d028596`).
- **Not taken:** the training code, the reward-model wrapper `reward/clean_test.py` (it loads
  pickles with `weights_only=False`), the DINOv3 variant, the data and reconstruction scripts, the
  figures and the weights. The weights are fetched at install time with their SHA-256
  (`scripts/fetch_weights.py omniaid`).
- **Used by:** `src/mpaid/passes/omniaid.py`, which re-implements the same computation with the gated
  experts merged into each projection. `tests/test_pass_omniaid.py` checks it against `model.py`
  with random weights. This file is not shipped in the wheel and not imported at run time; its
  constructor downloads CLIP from Hugging Face, so the test builds it with a patched loader.
