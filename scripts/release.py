"""Score a release on its sealed splits and build its notes and bundle (``docs/release.md``).

Usage (from the repository root):

    uv run python scripts/release.py score --tag vX.Y.Z --out DIR
    uv run python scripts/release.py score --rehearse --out DIR

Run by the release workflow (``.github/workflows/release.yml``) on a tag push, after I approve
the protected ``release`` environment. That job is the only place that sets
``MPAID_RELEASE_WORKFLOW=1``, without which ``test_sealed`` refuses to load (``CLAUDE.md``
rule 1). Nothing is tuned here: the released system is scored exactly as it is on ``main``.

``score``:

1. checks that the tag names the package version (``v`` + ``pyproject.toml``'s version) and
   that ``results/releases/<tag>/`` does not exist yet: each release is scored once;
2. scores the default fusion and the passes it reads on every sealed split that exists
   (``test_sealed``; ``fresh`` once it exists), on every track built for that split, through
   the score cache, with each detector's variant, abstention score and contamination exclusions
   taken from its committed ``val`` reports;
3. writes ``DIR/<split>/<detector>/<split>-<track>.json`` and ``.md`` (the usual reports),
   ``DIR/summary.json``, ``DIR/notes.md`` (the release notes) and
   ``DIR/mpaid-<tag>-bundle.tar.gz``: the fusion's parameters, the weight files it needs with
   their URLs and SHA-256, the benchmark definition and the summary.

``--rehearse`` runs the same steps on ``val`` instead of the sealed splits, with tag
``rehearsal``, and skips the tag check: a way to test the workflow without reading a sealed
image. The workflow never passes it.
"""

from __future__ import annotations

import argparse
import io
import json
import os
import sys
import tarfile
import tomllib
from collections.abc import Sequence
from pathlib import Path
from typing import Any

import pyarrow.parquet as pq

from mpaid import benchmark
from mpaid.eval import slices
from mpaid.fusion import registry as fusions
from mpaid.passes import registry as passes

sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_eval

REPO = Path(__file__).resolve().parent.parent
SEALED = ("test_sealed", "fresh")
"""The splits a release is scored on, in order; one that does not exist yet is skipped."""
PIXEL_TRACKS = ("robust", "clean")
REHEARSAL_TAG = "rehearsal"


def package_version() -> str:
    data = tomllib.loads((REPO / "pyproject.toml").read_text(encoding="utf-8"))
    return str(data["project"]["version"])


def check_tag(tag: str, version: str, releases: Path) -> None:
    """Refuse a tag that is not ``v<version>``, or a release already scored."""
    if tag != f"v{version}":
        raise SystemExit(f"tag {tag!r} does not name the package version {version!r}")
    if (releases / tag).exists():
        raise SystemExit(f"{releases / tag} exists: release {tag} was already scored")


def splits_to_score(rehearse: bool) -> list[str]:
    if rehearse:
        return ["val"]
    return [s for s in SEALED if s in slices.SPLITS]


def tracks_of(split: str, manifests: Path) -> list[str]:
    """The tracks built for ``split``: the original files always, the pixel tracks if built."""
    record = slices.tracks_record(manifests, split)
    built: set[str] = set()
    if record.exists():
        built = set(pq.read_table(record, columns=["split"]).column("split").to_pylist())
    return [*(PIXEL_TRACKS if split in built else ()), "metadata"]


def track_counts(split: str, manifests: Path) -> dict[str, int]:
    """Images of ``split`` in the pixel tracks, and those left out, by reason."""
    rows = pq.read_table(slices.tracks_record(manifests, split), columns=["split", "status"])
    counts: dict[str, int] = {}
    for s, status in zip(rows.column(0).to_pylist(), rows.column(1).to_pylist(), strict=True):
        if s == split:
            counts[str(status)] = counts.get(str(status), 0) + 1
    return dict(sorted(counts.items()))


def detectors() -> list[str]:
    """The default fusion's passes, in the order they must be scored, then the fusion."""
    out: list[str] = []
    for fusion_id in fusions.DEFAULT:
        fusion = fusions.load_fusion(fusion_id)
        for c in fusion.meta.components:
            if c.pass_id not in out:
                out.append(c.pass_id)
        out.append(fusion_id)
    return out


def settings(detector: str, results: Path) -> dict[str, Any]:
    """Variant, abstention score and exclusions of a detector, from its committed val reports."""
    path = results / "eval" / detector / "val-metadata.json"
    report = json.loads(path.read_text(encoding="utf-8"))
    return {
        "variant": str(report.get("variant") or ""),
        "abstain_as": report.get("abstain_as"),
        "exclude": [str(d) for d in report.get("excluded_datasets") or []],
        "version": str(report.get("pass_version")),
    }


def current_version(detector: str) -> str:
    if fusions.is_fusion(detector):
        return fusions.load_fusion(detector).meta.version
    return passes.load_pass(detector).meta.version


def run_eval_args(
    detector: str, split: str, tracks: Sequence[str], conf: dict[str, Any], out: Path
) -> list[str]:
    args = ["--pass", detector, "--split", split, "--track", *tracks, "--out", str(out)]
    if conf["variant"]:
        args += ["--variant", conf["variant"]]
    if conf["abstain_as"] is not None:
        args += ["--abstain-as", str(conf["abstain_as"])]
    if conf["exclude"]:
        args += ["--exclude", *conf["exclude"]]
    return args


def _metric(report: dict[str, Any], key: str) -> dict[str, float]:
    m = report["summary"][key]
    return {k: float(m[k]) for k in ("value", "low", "high")} | {"n": int(m["n"])}


def summarize(
    out: Path, split_tracks: dict[str, list[str]], names: Sequence[str]
) -> dict[str, Any]:
    rows: list[dict[str, Any]] = []
    for split, tracks in split_tracks.items():
        for detector in names:
            for track in tracks:
                path = out / split / detector / f"{split}-{track}.json"
                report = json.loads(path.read_text(encoding="utf-8"))
                row: dict[str, Any] = {
                    "split": split,
                    "track": track,
                    "detector": detector,
                    "version": report.get("pass_version"),
                    "macro_tpr_at_1pct_fpr": _metric(report, "macro_tpr_at_1pct_fpr"),
                    "roc_auc": _metric(report, "roc_auc"),
                    "excluded_datasets": report.get("excluded_datasets", []),
                }
                if "tri_state" in report:
                    tri = report["tri_state"]
                    row["ai_rate_fake"] = {
                        k: float(tri["ai_rate_fake"][k]) for k in ("value", "low", "high")
                    }
                    row["ai_rate_real"] = {
                        k: float(tri["ai_rate_real"][k]) for k in ("value", "low", "high")
                    }
                rows.append(row)
    return {"benchmark_version": benchmark.VERSION, "rows": rows}


def _pct(m: dict[str, float]) -> str:
    return f"{100 * m['value']:.1f}% [{100 * m['low']:.1f}, {100 * m['high']:.1f}]"


def notes(tag: str, summary: dict[str, Any], fusion_id: str, skipped: Sequence[str]) -> str:
    """The release notes: the default fusion's numbers per sealed split and track."""
    lines = [
        f"# MPAID {tag}",
        "",
        f"Scored once by the release workflow on benchmark {summary['benchmark_version']}.",
        f"Default fusion: `{fusion_id}`. Every number has a 95% bootstrap interval; the operating",
        "threshold is each detector's own 1% FPR on the real images of the split's main pool.",
        "",
    ]
    by_split: dict[str, list[dict[str, Any]]] = {}
    ordered = sorted(summary["rows"], key=lambda r: r["detector"] != fusion_id)  # fusion first
    for row in ordered:
        by_split.setdefault(row["split"], []).append(row)
    for split, rows in by_split.items():
        lines += [
            f"## `{split}`",
            "",
            "| Detector | Track | Macro TPR at 1% FPR | ROC-AUC | n |",
            "|---|---|---|---|---|",
        ]
        for r in rows:
            auc = r["roc_auc"]
            lines.append(
                f"| `{r['detector']}` v{r['version']} | {r['track']} | "
                f"{_pct(r['macro_tpr_at_1pct_fpr'])} | "
                f"{auc['value']:.3f} [{auc['low']:.3f}, {auc['high']:.3f}] | "
                f"{r['macro_tpr_at_1pct_fpr']['n']:,} |"
            )
        verdicts = [r for r in rows if "ai_rate_fake" in r]
        if verdicts:
            lines += ["", 'Verdicts of the default fusion (share called "AI"):', ""]
            for r in verdicts:
                lines.append(
                    f"- {r['track']}: AI images {_pct(r['ai_rate_fake'])}, "
                    f"real images {_pct(r['ai_rate_real'])}"
                )
        excluded = sorted({d for r in rows for d in r["excluded_datasets"]})
        if excluded:
            lines += ["", f"Left out (contamination): {', '.join(excluded)}."]
        counts = summary.get("track_images", {}).get(split)
        if counts:
            ok = counts.get("ok", 0)
            out = ", ".join(f"{n:,} {status}" for status, n in counts.items() if status != "ok")
            lines += ["", f"Pixel tracks: {ok:,} images" + (f"; left out: {out}." if out else ".")]
        lines.append("")
    for item in skipped:
        lines += [f"- Not scored: {item}.", ""]
    return "\n".join(lines).rstrip() + "\n"


def bundle(path: Path, fusion_id: str, summary: dict[str, Any]) -> None:
    """The fusion's parameters, the weights it needs (URL, SHA-256, size) and the benchmark."""
    fusion = fusions.load_fusion(fusion_id)
    weights: list[dict[str, Any]] = []
    for c in fusion.meta.components:
        for w in passes.weights_of(c.pass_id):
            weights.append(
                {"pass_id": c.pass_id, "model_id": w.model_id, "file": w.filename,
                 "url": w.url, "sha256": w.sha256, "size": w.size}
            )  # fmt: skip
    files: dict[str, bytes] = {
        "weights.json": json.dumps(weights, indent=1).encode(),
        "summary.json": json.dumps(summary, indent=1).encode(),
        "benchmark.json": (REPO / "manifests" / "benchmark.json").read_bytes(),
    }
    params = getattr(getattr(fusion, "design", None), "params_path", None)
    if isinstance(params, Path) and params.exists():
        files[f"fusion/{params.name}"] = params.read_bytes()
    with tarfile.open(path, "w:gz") as tar:
        for name, data in sorted(files.items()):
            info = tarfile.TarInfo(f"{path.name.removesuffix('.tar.gz')}/{name}")
            info.size = len(data)
            info.mtime = 0
            tar.addfile(info, io.BytesIO(data))


def score(tag: str | None, out: Path, rehearse: bool) -> int:
    if rehearse:
        tag = REHEARSAL_TAG
    elif tag is None:
        raise SystemExit("--tag is required")
    else:
        check_tag(tag, package_version(), REPO / "results" / "releases")
        if os.environ.get(slices.RELEASE_ENV_VAR) != "1":
            raise SystemExit(f"{slices.RELEASE_ENV_VAR}=1 is set only by the release workflow")
    if out.exists() and any(out.iterdir()):
        raise SystemExit(f"{out} is not empty")
    out.mkdir(parents=True, exist_ok=True)
    names = detectors()
    conf = {d: settings(d, REPO / "results") for d in names}
    for d in names:
        if conf[d]["version"] != current_version(d):
            raise SystemExit(f"{d}: committed val reports are v{conf[d]['version']}, code is newer")
    split_tracks: dict[str, list[str]] = {}
    skipped: list[str] = []
    track_images: dict[str, dict[str, int]] = {}
    for split in SEALED if not rehearse else ():
        if split not in slices.SPLITS:
            skipped.append(f"`{split}` (no such split yet)")
    for split in splits_to_score(rehearse):
        tracks = tracks_of(split, REPO / "manifests")
        if tracks == ["metadata"]:
            raise SystemExit(
                f"the pixel tracks of {split} are not built: scripts/build_tracks.py sealed"
            )
        record = slices.tracks_record(REPO / "manifests", split)
        if split in slices.SEALED_TRACKS:
            (out / record.name).write_bytes(record.read_bytes())
        track_images[split] = track_counts(split, REPO / "manifests")
        split_tracks[split] = tracks
        for d in names:
            code = run_eval.main(run_eval_args(d, split, tracks, conf[d], out / split))
            if code:
                return code
    summary = summarize(out, split_tracks, names)
    summary["tag"] = tag
    summary["skipped"] = skipped
    summary["track_images"] = track_images
    (out / "summary.json").write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8")
    fusion_id = fusions.DEFAULT[0]
    (out / "notes.md").write_text(notes(tag, summary, fusion_id, skipped), encoding="utf-8")
    bundle(out / f"mpaid-{tag}-bundle.tar.gz", fusion_id, summary)
    print(f"wrote {out}/summary.json, notes.md and mpaid-{tag}-bundle.tar.gz")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)
    sc = sub.add_parser("score")
    sc.add_argument("--tag", default=None)
    sc.add_argument("--out", type=Path, required=True)
    sc.add_argument("--rehearse", action="store_true")
    args = parser.parse_args(argv)
    return score(args.tag, args.out, args.rehearse)


if __name__ == "__main__":
    raise SystemExit(main())
