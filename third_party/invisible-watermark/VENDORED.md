# invisible-watermark, dwtDct decode path (vendored)

- **Upstream:** <https://github.com/ShieldMnt/invisible-watermark>, commit
  `68d0376d94a4701ed240af0841ec12e00676e325` (2023-08-25; unmaintained).
- **License:** MIT (`LICENSE`, copied unchanged, SHA-256
  `fb12dda69d231690bd725fea224fd6016d4492465a9e8dcafadec162b2243474`).
- **File taken:** `imwatermark/maxDct.py` (SHA-256
  `b7f024cd525b793116f6b7ae461ddcb12be0c6004e2ada8a32c7f8fdae398cc3`), decode path only, as
  `maxdct_decode.py`: `__init__`, `decode`, `decode_frame` and `infer_dct_matrix`.
- **Local changes:** the class is renamed `MaxDctDecoder`, and a module docstring is added. The
  embedding methods (`encode`, `encode_frame`, `diffuse_dct_matrix`, `diffuse_dct_svd`) and
  `infer_dct_svd` are not copied: MPAID is detection-only (rule 6). The rest of the package
  (`watermark.py`, `dwtDctSvd.py`, `rivaGan.py`, which imports torch) is not copied either.
- **Used by:** `src/mpaid/passes/dwt_dct_watermark.py`, which decodes with a vectorized numpy
  version of the same steps. `tests/test_pass_dwt_dct_watermark.py` checks that version against
  this file, bit for bit. The file is not shipped in the wheel and not imported at run time.
