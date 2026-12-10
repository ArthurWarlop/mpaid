# CuRe, inference code (vendored)

- **Upstream:** <https://github.com/manic-cui/CuRe>, commit
  `5d87c92e7c2f5997f0f528a6971c23fbf59a95ee` (2026-10-20).
- **License:** Apache-2.0 (`LICENSE`, SHA-256
  `c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4`, and `NOTICE`, SHA-256
  `4c106198f8d3476a757c47d562a76e442c6ecf47eb244097a79c9b15efcf6f09`, both copied unchanged). The
  PE-Core code in `backbone.py` is adapted by the CuRe authors from Meta's Apache-2.0
  `perception_models`.
- **Files taken, unchanged:**
  - `cure/__init__.py` (SHA-256 `272b105b353c55c924da64818e6c704417beb7ecd92846a4da805f32b7bd83b0`)
  - `cure/backbone.py` (SHA-256 `cf03e3fe818bcea46a0ac094a1976b821e712fc09d40a419378e1ab3e6046e18`)
  - `cure/model.py` (SHA-256 `b58114b15b15b8b19a6212ba031e6b37d985e0e478915afb7496ab00df319e9e`)
  - `cure/preprocess.py` (SHA-256 `a4baa9687817d9de87253a8553aaf37c14a7fbfeb78aa9229f9bd19a9225e39b`)
- **Not taken:** `infer.py` (the command-line wrapper), the README files, the figures and the
  adapter weights. The weights are fetched at install time with their SHA-256
  (`scripts/fetch_weights.py cure`).
- **Used by:** `src/mpaid/passes/cure.py`, which re-implements the model with the LoRA merged into
  the input projections and the preprocessing with OpenCV and Pillow instead of albumentations.
  `tests/test_pass_cure.py` checks the model against `cure/backbone.py` and `cure/model.py`
  (slow test, random weights). These files are not shipped in the wheel and not imported at run
  time. `model.load_model` and `preprocess.preprocess_image` are never called: the first loads
  pickles without MPAID's SHA-256 check, the second needs albumentations.
