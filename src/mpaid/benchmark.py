"""The benchmark version (docs/PLAN.md sections 4 and 6).

Every reported number carries it. Versions before 1.0.0 were drafts made while Phase 2 assembled
the data; 1.0.0 was frozen on 2026-12-08, when Phase 2 ended. From 1.0.0 the version changes with
every harness change (``CLAUDE.md`` rule 2), in its own PR:

- **major** when any number could change: the images in ``train``, ``calib``, ``val`` or
  ``test_sealed`` (split definitions, a dataset added or removed, a quota), the pixels of a track,
  or how a metric is computed. Numbers from different major versions are never compared without
  re-scoring. Adding batch C will make 2.0.0.
- **minor** for additions that leave every published number unchanged: a new metric or a new
  slice computed on the same images.
- **patch** for fixes that change no number (documentation, refactoring).

``manifests/benchmark.json`` records, for each version, the SHA-256 of the files that define it
(``scripts/freeze.py``); ``make test`` fails when they change without a new version.
"""

from typing import Final

VERSION: Final = "1.0.0"
