# Scripts

Command-line scripts that are not part of the installed package: dataset downloaders
(`download_<dataset>.py`), `build_manifest.py`, `make_splits.py` and the checklist generator. They
arrive in Phases 1 and 2.

Downloaders are resumable, verify SHA-256 against `registry/`, write only under `$MPAID_DATA_ROOT`,
and ask before downloading more than ~20 GB.
