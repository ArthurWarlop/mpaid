"""Run the leakage test on the built tracks (``mpaid.data.leakage``, docs/PLAN.md section 4.4).

Usage (from the repository root, after ``scripts/build_tracks.py run``):

    uv run python scripts/leakage.py run [--workers 8] [--pairs 1500]

Writes ``results/leakage.json`` and ``docs/datasets/leakage.md``. Only ``train``, ``calib`` and
``val`` are read; ``test_sealed`` is never touched.
"""

from __future__ import annotations

import argparse
import collections
import hashlib
import io
import json
import sys
import textwrap
from pathlib import Path
from typing import Any

import numpy as np
from numpy.typing import NDArray
from PIL import Image

from mpaid import benchmark, paths
from mpaid.data import download as dl
from mpaid.data import leakage as lk
from mpaid.data import manifest as mf
from mpaid.data import tracks as tr

REPO = Path(__file__).resolve().parent.parent
MANIFESTS = REPO / "manifests"
TRACKS = MANIFESTS / "tracks.parquet"
SPLITS = MANIFESTS / "splits.parquet"
RESULT = REPO / "results" / "leakage.json"
DOC = REPO / "docs" / "datasets" / "leakage.md"
LOCATION = ["dataset", "container", "member", "row"]
SPLIT_NAMES = ("train", "calib", "val")
HISTORY_CONDITIONS = ("clean", "robust", "aligned", "lossless")


def _key(r: dict[str, Any]) -> tuple[Any, ...]:
    return tuple(r[k] for k in LOCATION)


def _manifest_rows() -> dict[tuple[Any, ...], dict[str, Any]]:
    _pa, pq = mf.arrow()
    out: dict[tuple[Any, ...], dict[str, Any]] = {}
    datasets = sorted(
        {r["dataset"] for r in pq.read_table(TRACKS, columns=["dataset"]).to_pylist()}
    )
    for d in datasets:
        cols = [*LOCATION, "image_id", "label", "format", "mode", "width", "height", "bytes"]
        for r in pq.read_table(MANIFESTS / f"{d}.parquet", columns=cols).to_pylist():
            out[_key(r)] = r
    return out


def _split_rows() -> list[dict[str, Any]]:
    _pa, pq = mf.arrow()
    groups = {
        _key(r): r for r in pq.read_table(SPLITS, columns=[*LOCATION, "group", "role"]).to_pylist()
    }
    rows = pq.read_table(TRACKS, columns=[*LOCATION, "split", "image_id", "status"]).to_pylist()
    for r in rows:
        r["group"] = str(groups[_key(r)]["group"])
        r["role"] = groups[_key(r)]["role"]
    return rows


# --- File level ---------------------------------------------------------------------------------


def _file_job(data: bytes) -> dict[str, Any]:
    return lk.file_features(data)


def _derived(track: str, split: str) -> dict[str, bytes]:
    _pa, pq = mf.arrow()
    out: dict[str, bytes] = {}
    for path in sorted((paths.data_root() / "derived" / track / split).glob("*.parquet")):
        for r in pq.read_table(path).to_pylist():
            out[r["image_id"]] = r["data"]
    return out


def file_level(
    rows: list[dict[str, Any]], manifest: dict[tuple[Any, ...], dict[str, Any]], workers: int
) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for split in SPLIT_NAMES:
        in_split = [r for r in rows if r["split"] == split]
        y = np.array([float(manifest[_key(r)]["label"] == "fake") for r in in_split])
        x = lk.file_matrix([manifest[_key(r)] for r in in_split])
        result = lk.check(x, y, [r["group"] for r in in_split])
        out.append({"split": split, "track": "original", **result})
        print(f"file level, {split}, original: {result['auc']}", flush=True)
        ok = [r for r in in_split if r["status"] == "ok"]
        y = np.array([float(manifest[_key(r)]["label"] == "fake") for r in ok])
        for track in tr.TRACKS:
            files = _derived(track, split)
            feats = list(
                mf.map_ordered(_file_job, (files[r["image_id"]] for r in ok), workers=workers)
            )
            result = lk.check(lk.file_matrix(feats), y, [r["group"] for r in ok])
            out.append({"split": split, "track": track, **result})
            print(f"file level, {split}, {track}: {result['auc']}", flush=True)
    return out


# --- Compression history ------------------------------------------------------------------------


def _uniform(key: str, salt: str) -> float:
    digest = hashlib.sha256(f"mpaid-leakage:{salt}:{key}".encode()).digest()
    return int.from_bytes(digest[:8], "big") / 2**64


def _read(rows: list[dict[str, Any]]) -> list[bytes | None]:
    by_dataset: dict[str, list[int]] = collections.defaultdict(list)
    for i, r in enumerate(rows):
        by_dataset[r["dataset"]].append(i)
    out: list[bytes | None] = [None] * len(rows)
    for d, idx in by_dataset.items():
        for i, data in zip(idx, mf.read_images(dl.raw_dir(d), [rows[i] for i in idx]), strict=True):
            out[i] = data
    return out


def _quality_job(data: bytes | None) -> int:
    if data is None:
        return -1
    return int(lk.file_features(data)["quality"])


def _pair_job(job: tuple[str, bytes, int, int]) -> dict[str, Any] | None:
    key, data, side, quality = job
    try:
        with Image.open(io.BytesIO(data)) as im:
            im.load()
            rgb = mf.rgb_image(im)
    except mf.DECODE_ERRORS:
        return None
    scale = side / min(rgb.size)
    if scale >= 1:
        return None
    small = rgb.resize(
        (round(rgb.width * scale), round(rgb.height * scale)), Image.Resampling.LANCZOS
    )
    never = io.BytesIO()
    small.save(never, "PNG")
    once = tr.jpeg(small, quality)
    feats: dict[str, Any] = {"side": side, "quality": quality}
    for name, version in (("never", never.getvalue()), ("jpeg", once)):
        canon, _ = tr.canonical(version)
        with Image.open(io.BytesIO(version)) as v:
            aligned = v.convert("RGB").crop((0, 0, tr.SIZE, tr.SIZE))
        lossless = io.BytesIO()
        aligned.save(lossless, "PNG")
        stored = {
            "clean": tr.clean(canon),
            "robust": tr.robust(canon, tr.robust_plan(key)),
            "aligned": tr.clean(aligned),
            "lossless": lossless.getvalue(),
        }
        for condition, out in stored.items():
            feats[f"{condition}:{name}"] = lk.history_features(out)
    return feats


def history(
    manifest: dict[tuple[Any, ...], dict[str, Any]],
    rows: list[dict[str, Any]],
    pairs: int,
    workers: int,
) -> dict[str, Any]:
    pool = [r | manifest[_key(r)] for r in rows if r["split"] in ("train", "calib")]
    reals = [
        r
        for r in pool
        if r["role"] == "seen"
        and r["label"] == "real"
        and r["format"] == "JPEG"
        and min(r["width"], r["height"]) >= tr.MIN_SIDE
    ]
    sides = sorted(min(r["width"], r["height"]) for r in reals)
    sampled = sorted(reals, key=lambda r: _uniform(r["image_id"], "quality"))[:pairs]
    qualities = [q for q in mf.map_ordered(_quality_job, _read(sampled), workers=workers) if q > 0]
    sources = sorted(
        (
            r
            for r in pool
            if r["label"] == "fake" and r["format"] == "PNG" and min(r["width"], r["height"]) >= 512
        ),
        key=lambda r: _uniform(r["image_id"], "source"),
    )[:pairs]
    jobs: list[tuple[str, bytes, int, int]] = []
    for r, data in zip(sources, _read(sources), strict=True):
        if data is None:
            continue
        side = sides[int(_uniform(r["image_id"], "side") * len(sides))]
        quality = qualities[int(_uniform(r["image_id"], "q") * len(qualities))]
        jobs.append((r["image_id"], data, side, quality))
    made = [m for m in mf.map_ordered(_pair_job, jobs, workers=workers) if m is not None]
    groups = [str(i) for i, _ in enumerate(made) for _ in range(2)]
    y = np.array([0.0, 1.0] * len(made))
    out: dict[str, Any] = {
        "pairs": len(made),
        "sources": dict(collections.Counter(r["dataset"] for r in sources)),
        "real_quality": _quantiles(qualities),
        "real_side": _quantiles(sides),
        "conditions": {},
    }
    gentle = np.repeat(np.array([m["side"] < 384 for m in made]), 2)
    for condition in HISTORY_CONDITIONS:
        x: NDArray[np.float64] = np.stack(
            [m[f"{condition}:{v}"] for m in made for v in ("never", "jpeg")]
        )
        scores = lk.out_of_fold(x, y, groups)
        result = lk.check(x, y, groups)
        sub = [g for g, keep in zip(groups, gentle, strict=True) if keep]
        result["gentle"] = {
            "auc": round(lk.auc(y[gentle], scores[gentle]), 4),
            "ci": [round(v, 4) for v in lk.auc_ci(y[gentle], scores[gentle], sub)],
            "n": int(gentle.sum()),
        }
        out["conditions"][condition] = result
        print(f"history, {condition}: {result['auc']} (gentle {result['gentle']['auc']})")
    return out


def _quantiles(values: list[int]) -> dict[str, int]:
    v = sorted(values)
    return {f"p{p}": int(v[min(len(v) - 1, int(len(v) * p / 100))]) for p in (10, 50, 90)}


# --- Output -------------------------------------------------------------------------------------


def verdict(result: dict[str, Any]) -> dict[str, Any]:
    """Which checks fail; ``passed`` only if none does and the control has power."""
    failures = [
        f"file level, {c['split']}, {c['track']}"
        for c in result["file_level"]
        if c["track"] != "original" and c["auc"] > lk.MAX_AUC
    ]
    conditions = result["history"]["conditions"]
    failures += [
        f"compression history, {c}"
        for c in ("clean", "robust")
        if conditions[c]["auc"] > lk.MAX_AUC
    ]
    powered = conditions["lossless"]["auc"] >= lk.MIN_CONTROL_AUC
    return {"passed": not failures and powered, "failures": failures, "control_powered": powered}


def run(workers: int, pairs: int) -> None:
    manifest = _manifest_rows()
    rows = _split_rows()
    result: dict[str, Any] = {
        "benchmark_version": benchmark.VERSION,
        "parameters": lk.parameters(),
        "tracks_sha256": mf.sha256_file(TRACKS),
        "file_level": file_level(rows, manifest, workers),
        "history": history(manifest, rows, pairs, workers),
    }
    result["verdict"] = verdict(result)
    RESULT.parent.mkdir(parents=True, exist_ok=True)
    RESULT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(f"wrote {RESULT.relative_to(REPO)}: {result['verdict']}")
    write_doc()


def _cell(c: dict[str, Any]) -> str:
    return f"{c['auc']:.3f} [{c['ci'][0]:.3f}, {c['ci'][1]:.3f}]"


def write_doc() -> None:
    """Render ``docs/datasets/leakage.md`` from ``results/leakage.json``."""
    r = json.loads(RESULT.read_text())
    v = r["verdict"]
    h = r["history"]
    names = {
        "clean": "clean track",
        "robust": "robust track",
        "aligned": "control: aligned crop, saved as the clean JPEG",
        "lossless": "control: aligned crop, saved losslessly (power check)",
    }
    lines = [
        "# Leakage test",
        "",
        "_Generated by `uv run python scripts/leakage.py run`; do not edit by hand. Numbers:"
        " `results/leakage.json`._",
        "",
        f"Benchmark {r['benchmark_version']}. Method: `mpaid.data.leakage` and `docs/PLAN.md`"
        " §4.4. Every number is",
        "an out-of-fold ROC-AUC of an L2 logistic regression (5 folds; duplicates and prompt"
        " siblings,",
        "or the two copies of a pair, share a fold) with a 95% bootstrap interval over groups."
        " Chance is",
        f"0.5; a check fails above {r['parameters']['max_auc']}.",
        "",
        f"**Verdict: {'pass' if v['passed'] else 'FAIL'}.**"
        + (f" Failing: {', '.join(v['failures'])}." if v["failures"] else "")
        + ("" if v["control_powered"] else " The power check failed: inconclusive."),
        "",
        "## File level: real versus fake from what a file says about itself",
        "",
        "Format, pixel size and aspect ratio, colour mode, JPEG quantization tables and estimated"
        " quality,",
        "chroma subsampling, progressive coding, EXIF and ICC presence. `original` is the files as",
        "published, scored on the manifest's format, mode and size only, as a contrast; it is not"
        " gated.",
        "",
        "| Split | Track | n | Fakes | AUC [95% CI] |",
        "|---|---|---:|---:|---|",
    ]
    for c in r["file_level"]:
        lines.append(
            f"| {c['split']} | {c['track']} | {c['n']:,} | {c['n_positive']:,} | {_cell(c)} |"
        )
    lines += [
        "",
        "## Compression history: did this picture have a JPEG past?",
        "",
        f"{h['pairs']:,} never-compressed fakes from `train` and `calib` (PNG, short side at"
        " least 512 px;",
        f"{', '.join(f'{k} {n:,}' for k, n in sorted(h['sources'].items()))}) were downscaled to"
        " a real photo's",
        f"short side (median {h['real_side']['p50']} px) and kept twice: as is, and"
        " JPEG-compressed at a real",
        f"photo's quality (median {h['real_quality']['p50']}, 10th percentile"
        f" {h['real_quality']['p10']}). Both copies went",
        "through each condition below, and a classifier on compression-history features (DCT"
        " histograms on",
        "the stored grid, gradient periodicity) tried to tell which copy had the JPEG past. The",
        "picture is the same in both copies, so anything above chance is the history.",
        "",
        "| Condition | Pairs | AUC [95% CI] | Short side under 384 px |",
        "|---|---:|---|---|",
    ]
    for name, c in h["conditions"].items():
        lines.append(
            f"| {names.get(name, name)} | {c['n'] // 2:,} | {_cell(c)} | {_cell(c['gentle'])} |"
        )
    lines += [
        "",
        "A pass means a simple classifier finds no shortcut; a stronger one might. The test",
        "reruns whenever the tracks change.",
        "",
    ]
    out: list[str] = []
    for line in lines:
        wide = len(line) > 100 and not line.startswith("|")
        out.append(textwrap.fill(line, 100, break_on_hyphens=False) if wide else line)
    DOC.write_text("\n".join(out))
    print(f"wrote {DOC.relative_to(REPO)}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)
    p_run = sub.add_parser("run", help="run both checks and write the result")
    p_run.add_argument("--workers", type=int, default=8)
    p_run.add_argument("--pairs", type=int, default=1500)
    sub.add_parser("doc", help="rewrite docs/datasets/leakage.md from results/leakage.json")
    args = parser.parse_args(argv)
    if args.command == "run":
        run(args.workers, args.pairs)
    elif args.command == "doc":
        write_doc()
    return 0


if __name__ == "__main__":
    sys.exit(main())
