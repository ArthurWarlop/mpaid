# C2PA Trust List (vendored)

- **Upstream:** <https://github.com/c2pa-org/conformance-public>, commit
  `dd91e6860a3328e400e9988bc6511915907ae43f` (2026-12-03).
- **License:** CC-BY-4.0 (`LICENSE`, copied unchanged). Attribution: the C2PA Trust List and TSA
  Trust List are published by the Coalition for Content Provenance and Authenticity (C2PA).
- **Files taken, unchanged:**

  | File | Upstream path | SHA-256 |
  |---|---|---|
  | `C2PA-TRUST-LIST.pem` | `trust-list/C2PA-TRUST-LIST.pem` | `62673a9e68e30f953eda65b4171e980ee111e1f12385989b1230fdfe787bfae8` |
  | `C2PA-TSA-TRUST-LIST.pem` | `trust-list/C2PA-TSA-TRUST-LIST.pem` | `eca8347ee71e31d226e00c85b15aca356116fefe6c26ed8c0ee1f954115b1990` |
  | `LICENSE` | `LICENSE` | `9e5f1b3c610b9c2da5c313bf81d577a7d1acec686bdb0384edefa6df0f90cd94` |

- **Used by:** the `c2pa` pass (`src/mpaid/passes/c2pa_manifest.py`), as the trust anchors of
  offline C2PA validation. Shipped in the wheel as `mpaid/_third_party/c2pa-trust-list`
  (`pyproject.toml`).
- **No code** is vendored: these are certificate lists only.
