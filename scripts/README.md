# Scripts

Command-line scripts that are not part of the installed package: the dataset downloader
(`download.py`), `build_manifest.py`, `make_splits.py` and the checklist generator. They arrive in
Phases 1 and 2.

`gen_checklist.py` renders `docs/CHECKLIST.md` from the GitHub issues labelled `technique` (through
`gh`); `--check` exits 1 when the committed file is out of date. Run it after opening, relabelling
or closing a technique issue. CI takes it over in Phase 4.

`download.py` fetches the datasets of `docs/datasets/download-plan.md` into
`$MPAID_DATA_ROOT/raw/<id>/`: `list`, `fetch <id> [--record]`, `select <id>`. Downloads resume, are
checked against the publisher's checksum where one exists, and `--record` pins each dataset's
`SHA256SUMS` in `registry/checksums/` and `registry/datasets.yaml`. Fixed file selections live in
`sources/`. It only fetches what the plan lists; anything over ~20 GB needs my go-ahead first
(`CLAUDE.md` rule 11). The library behind it is `mpaid.data.download`.
