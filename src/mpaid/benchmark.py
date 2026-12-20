"""The benchmark version (docs/PLAN.md sections 4 and 6).

Every reported number carries it. Versions before 1.0.0 were drafts made while Phase 2 assembled
the data; 1.0.0 was frozen on 2026-12-08, when Phase 2 ended. From 1.0.0 the version changes with
every harness change (``CLAUDE.md`` rule 2), in its own PR:

- **major** when any number could change: the images in ``train``, ``calib``, ``val`` or
  ``test_sealed`` (split definitions, a dataset added or removed, a quota), the pixels of a track,
  or how a metric is computed. Numbers from different major versions are never compared without
  re-scoring. Adding batch C made 2.0.0.
- **minor** for additions that leave every published number unchanged: a new metric or a new
  slice computed on the same images. Letting the release workflow build ``test_sealed``'s pixel
  tracks made 2.1.0; adding the first ``fresh`` set, which moves no other image, made 2.2.0.
- **patch** for fixes that change no number (documentation, refactoring).

``manifests/benchmark.json`` records, for each version, the SHA-256 of the files that define it
(``scripts/freeze.py``); ``make test`` fails when they change without a new version.
"""

import json
from pathlib import Path
from typing import Final

VERSION: Final = "2.2.0"
RECORD: Final = Path(__file__).resolve().parents[2] / "manifests" / "benchmark.json"


def same_data(version: str, record: Path = RECORD) -> bool:
    """Whether ``version`` is defined by the same files as :data:`VERSION`.

    Files built for one version (the splits, the tracks, the leakage result) record that
    version; a minor or patch release keeps them, so they stay valid when their recorded SHA-256
    is the current version's.
    """
    if version == VERSION:
        return True
    versions = json.loads(record.read_text())["versions"]
    if version not in versions or VERSION not in versions:
        return False
    return bool(versions[version]["sha256"] == versions[VERSION]["sha256"])
