# Scripts

Command-line scripts that are not part of the installed package: dataset downloaders
(`download_<dataset>.py`), `build_manifest.py`, `make_splits.py` and the checklist generator. They
arrive in Phases 1 and 2.

`gen_checklist.py` renders `docs/CHECKLIST.md` from the GitHub issues labelled `technique` (through
`gh`); `--check` exits 1 when the committed file is out of date. Run it after opening, relabelling
or closing a technique issue. CI takes it over in Phase 4.

Downloaders are resumable, verify SHA-256 against `registry/`, write only under `$MPAID_DATA_ROOT`,
and ask before downloading more than ~20 GB.
