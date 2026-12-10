"""List the files of a downloaded dataset whose metadata declares AI, or that cannot be checked.

Usage (from the repository root):

    uv run python scripts/ai_label_check.py <dataset id>

Runs the provenance passes ``c2pa`` and ``unsigned_metadata`` on every image listed in the
dataset's ``SHA256SUMS`` and writes the files they score as AI (P(AI) >= 0.5) to
``scripts/sources/<id>-ai-labels.txt``, one ``path<TAB>pass<TAB>score<TAB>evidence`` per line,
with the files a pass could not read at all (score ``-``): unchecked is not clean. Those files are
left out before the dataset enters any split. Made for real-photo sets that are
not established datasets (Wikimedia Commons, ``docs/datasets/download-plan.md``): a photo that
says it was made or edited with AI is not a real photo for MPAID.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

from mpaid.data import download as dl
from mpaid.image import ImageLoadError, LoadedImage, load_image
from mpaid.passes.base import Input
from mpaid.passes.registry import load_pass

REPO = Path(__file__).resolve().parent.parent
SOURCES = REPO / "scripts" / "sources"
PASSES = ("c2pa", "unsigned_metadata")
IMAGES = (".jpg", ".jpeg", ".png", ".tif", ".tiff", ".webp", ".heic")


def _bytes_only(path: Path) -> LoadedImage:
    """The file's bytes with no pixels, for passes that read only the bytes."""
    data = path.read_bytes()
    rgb = np.zeros((1, 1, 3), dtype=np.uint8)
    rgb.setflags(write=False)
    sha = hashlib.sha256(data).hexdigest()
    return LoadedImage(data, sha, format=None, mode="", n_frames=1, rgb=rgb, path=path)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    parser.add_argument("id")
    args = parser.parse_args(argv)
    root = dl.raw_dir(args.id)
    sums = (root / dl.SUMS_NAME).read_text(encoding="utf-8").splitlines()
    paths = sorted(
        line.split("  ", 1)[1] for line in sums if line.lower().endswith(IMAGES) and "  " in line
    )
    passes = [load_pass(p) for p in PASSES]
    if any(p.meta.inputs != {Input.FILE_BYTES} for p in passes):
        raise SystemExit("every pass here must read only the file bytes")
    flagged: list[str] = []
    seen: Counter[str] = Counter()
    for i, rel in enumerate(paths, 1):
        try:
            image = load_image(root / rel)
        except ImageLoadError as exc:  # too large to decode here (200 MP); the bytes are enough
            seen[f"not decoded ({str(exc).rsplit(': ', 1)[-1][:40]})"] += 1
            image = _bytes_only(root / rel)
        for p in passes:
            result = p.run(image)
            seen[f"{result.pass_id}: {result.abstain_reason or 'scored'}"] += 1
            if result.score is not None and result.score >= 0.5:
                evidence = json.dumps(result.evidence, sort_keys=True)[:300]
                flagged.append(f"{rel}\t{result.pass_id}\t{result.score:.2f}\t{evidence}")
            elif result.abstain_reason == "unreadable file":
                why = json.dumps({"unchecked": result.abstain_reason})
                flagged.append(f"{rel}\t{result.pass_id}\t-\t{why}")
        if i % 250 == 0 or i == len(paths):
            files = len({line.split("\t", 1)[0] for line in flagged})
            print(f"  {i}/{len(paths)} checked, {files} files listed")
    out = SOURCES / f"{args.id}-ai-labels.txt"
    files = len({line.split("\t", 1)[0] for line in flagged})
    header = (
        f"# {args.id}: files whose metadata declares AI, or that a pass could not read "
        f"(scripts/ai_label_check.py, passes "
        f"{', '.join(f'{p.meta.id} v{p.meta.version}' for p in passes)}); "
        f"{files} of {len(paths)} images, left out of every split\n"
    )
    out.write_text(header + "".join(f"{line}\n" for line in sorted(flagged)), encoding="utf-8")
    for outcome, n in sorted(seen.items()):
        print(f"  {outcome}: {n}")
    print(f"  wrote {out.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
