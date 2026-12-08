"""The score cache (docs/PLAN.md section 6).

Every pass result is stored once, keyed by ``(pass_id, pass_version, image_sha256,
preprocessing)``:

- ``pass_version`` changes whenever a pass's weights, logic or preprocessing change
  (``CLAUDE.md``, "Code"), so an old result is never reused for a new pass;
- ``image_sha256`` is the SHA-256 of the exact bytes the pass saw: a track's file, or the
  original file on the with-metadata track;
- ``preprocessing`` (:func:`preprocessing_id`) covers what happens between those bytes and the
  pass: the image loader's version, and a variant the caller names, such as the device and
  precision a learned pass ran with.

So a fusion-only change is re-evaluated without running any pass, and only new or changed passes
need inference. The cache is an SQLite file in ``$MPAID_DATA_ROOT/cache`` (never in the
repository). Results are whole :class:`~mpaid.passes.base.PassResult` records, abstentions and
evidence included.
"""

from __future__ import annotations

import hashlib
import json
import sqlite3
from collections.abc import Iterable, Iterator, Sequence
from pathlib import Path
from types import TracebackType
from typing import Final, Self

from mpaid.image import LOADER_VERSION
from mpaid.passes.base import Family, PassResult
from mpaid.paths import cache_dir

FILE_NAME: Final = "scores.sqlite"
SCHEMA: Final = """
CREATE TABLE IF NOT EXISTS results (
    pass_id TEXT NOT NULL,
    pass_version TEXT NOT NULL,
    image_sha256 TEXT NOT NULL,
    preprocessing TEXT NOT NULL,
    family TEXT NOT NULL,
    score REAL,
    abstain_reason TEXT,
    evidence TEXT NOT NULL,
    runtime_ms REAL NOT NULL,
    PRIMARY KEY (pass_id, pass_version, preprocessing, image_sha256)
) WITHOUT ROWID;
"""
_BATCH: Final = 500
_SELECT: Final = (
    "SELECT image_sha256, family, score, abstain_reason, evidence, runtime_ms"
    " FROM results WHERE pass_id = ? AND pass_version = ? AND preprocessing = ?"
)


def preprocessing_id(variant: str = "") -> str:
    """The preprocessing part of the key: the loader version and the caller's variant."""
    text = json.dumps({"loader": LOADER_VERSION, "variant": variant}, sort_keys=True)
    return hashlib.sha256(text.encode()).hexdigest()[:16]


def _batches(items: Sequence[str]) -> Iterator[Sequence[str]]:
    for start in range(0, len(items), _BATCH):
        yield items[start : start + _BATCH]


class ScoreCache:
    """Pass results on disk. Use as a context manager, or call :meth:`close`."""

    def __init__(self, path: Path | None = None) -> None:
        self.path: Path = path if path is not None else cache_dir() / FILE_NAME
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._db = sqlite3.connect(self.path)
        self._db.execute("PRAGMA journal_mode=WAL")
        self._db.executescript(SCHEMA)

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        self.close()

    def close(self) -> None:
        self._db.close()

    def get(
        self, pass_id: str, pass_version: str, preprocessing: str, shas: Iterable[str]
    ) -> dict[str, PassResult]:
        """The cached results of one pass version for the given image hashes, by hash."""
        wanted = sorted(set(shas))
        out: dict[str, PassResult] = {}
        for batch in _batches(wanted):
            # only "?" placeholders are formatted in; every value is bound as a parameter
            marks = ",".join("?" * len(batch))
            query = _SELECT + f" AND image_sha256 IN ({marks})"
            cursor = self._db.execute(query, (pass_id, pass_version, preprocessing, *batch))
            for sha, family, score, reason, evidence, runtime_ms in cursor:
                out[str(sha)] = PassResult(
                    pass_id=pass_id,
                    version=pass_version,
                    family=Family(str(family)),
                    score=None if score is None else float(score),
                    abstain_reason=None if reason is None else str(reason),
                    evidence=json.loads(str(evidence)),
                    runtime_ms=float(runtime_ms),
                )
        return out

    def put(self, preprocessing: str, results: Iterable[tuple[str, PassResult]]) -> int:
        """Store ``(image_sha256, result)`` pairs; a result already stored is replaced."""
        rows = [
            (
                r.pass_id,
                r.version,
                sha,
                preprocessing,
                r.family.value,
                r.score,
                r.abstain_reason,
                json.dumps(dict(r.evidence), sort_keys=True, allow_nan=False),
                r.runtime_ms,
            )
            for sha, r in results
        ]
        with self._db:
            self._db.executemany(
                "INSERT OR REPLACE INTO results VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)", rows
            )
        return len(rows)

    def count(self, pass_id: str | None = None) -> int:
        """Stored results, of one pass or of all."""
        if pass_id is None:
            row = self._db.execute("SELECT COUNT(*) FROM results").fetchone()
        else:
            row = self._db.execute(
                "SELECT COUNT(*) FROM results WHERE pass_id = ?", (pass_id,)
            ).fetchone()
        return int(row[0])
