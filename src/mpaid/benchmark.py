"""The benchmark version (docs/PLAN.md sections 4 and 6).

Every reported number carries it. It follows semantic versioning and changes with any harness
change: split definitions, tracks, metrics or the evaluation code (``CLAUDE.md`` rule 2). Numbers
from different versions are never compared without re-scoring. Versions before 1.0.0 are drafts
made while Phase 2 assembles the data; 1.0.0 is frozen when Phase 2 ends.
"""

from typing import Final

VERSION: Final = "0.1.0"
