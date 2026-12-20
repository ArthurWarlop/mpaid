"""The ``mpaid`` command line: ``info``, ``profiles``, ``fetch`` and ``scan``.

``mpaid profiles`` lists the fusions to choose from, by download size and accuracy on the
benchmark; ``mpaid fetch`` downloads one profile's weights (the only command that uses the
network); ``mpaid scan`` then detects AI-generated images offline. Neither needs the
benchmark's datasets. Heavy modules are imported inside the commands, so ``mpaid --help`` stays
light.
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
import platform
import sys
from collections.abc import Sequence
from pathlib import Path
from typing import Any, cast

from mpaid import __version__, device, paths


def _collect_info(requested_device: str | None, check: bool) -> tuple[dict[str, object], bool]:
    """Gather environment facts. Returns them and whether everything looked healthy."""
    ok = True
    torch_version = device.torch_version()
    info: dict[str, object] = {
        "mpaid": __version__,
        "python": (
            f"{platform.python_version()} "
            f"({platform.python_implementation()}, {sys.platform}, {platform.machine()})"
        ),
        "torch": torch_version or "not installed (run `make install-ml`)",
        "devices": device.available_devices(),
    }
    try:
        selected = device.get_device(requested_device)
    except (ValueError, device.DeviceUnavailableError) as exc:
        info["device"] = f"error: {exc}"
        ok = False
    else:
        info["device"] = selected
        if check:
            try:
                info["device_check"] = device.check_device(selected)
            except Exception as exc:  # a health check reports every failure instead of crashing
                info["device_check"] = f"error: {type(exc).__name__}: {exc}"
                ok = False
    memory = device.total_memory_gb()
    info["memory_gb"] = None if memory is None else round(memory, 1)
    root = paths.data_root()
    info["data_root"] = str(root)
    info["data_root_exists"] = root.is_dir()
    return info, ok


def _cmd_info(args: argparse.Namespace) -> int:
    info, ok = _collect_info(args.device, check=bool(args.check))
    if args.json:
        print(json.dumps(info, indent=2))
    else:
        width = max(len(key) for key in info)
        for key, value in info.items():
            if isinstance(value, list):
                value = ", ".join(str(item) for item in cast(list[object], value))
            print(f"{key.replace('_', ' '):<{width}}  {value}")
    return 0 if ok else 1


def _fusion_of(args: argparse.Namespace, command: str) -> str | None:
    """The fusion a command uses: its profile's (``--profile``), unless ``--fusion`` names one."""
    from mpaid import profiles

    if args.fusion:
        return str(args.fusion)
    try:
        return profiles.get(args.profile).fusion_id
    except KeyError as exc:
        print(f"mpaid {command}: {exc.args[0]}", file=sys.stderr)
        return None


def _cmd_profiles(args: argparse.Namespace) -> int:
    from mpaid import profiles

    numbers = profiles.accuracy()
    rows: list[dict[str, object]] = []
    for p in profiles.profiles():
        n: dict[str, Any] = numbers.get(p.fusion_id) or {}
        rows.append(
            {
                "profile": p.name,
                "fusion": p.fusion_id,
                "download_gb": round(p.download_bytes() / 1e9, 3),
                "to_download_gb": round(p.missing_bytes() / 1e9, 3),
                "pixel_passes": p.passes(),
                "val": n,
            }
        )
    if args.json:
        print(json.dumps(rows, indent=2))
        return 0

    def pct(track: str, key: str = "macro_tpr_at_1pct_fpr") -> str:
        per: dict[str, Any] = val.get(track) or {}
        e: dict[str, Any] = per.get(key) or {}
        return "  n/a" if e.get("value") is None else f"{100 * float(e['value']):5.1f}"

    print(
        "Accuracy on the benchmark's validation split: the share of AI images caught when 1% of"
        "\nreal images are flagged, on small degraded copies (robust), small clean copies (clean)"
        "\nand the original files; then, on the original files, the share of real images that the"
        "\nverdict calls AI.\n"
    )
    print(
        f"{'profile':<10} {'download':>9} {'to fetch':>9} {'robust':>7} {'clean':>6} "
        f"{'originals':>9} {'real->AI':>8}  pixel detectors"
    )
    for row in rows:
        val = cast(dict[str, Any], row["val"])
        passes = ", ".join(cast(list[str], row["pixel_passes"]))
        print(
            f"{row['profile']!s:<10} {row['download_gb']:>6.2f} GB {row['to_download_gb']:>6.2f} GB"
            f" {pct('robust'):>7} {pct('clean'):>6} {pct('metadata'):>9}"
            f" {pct('metadata', 'ai_rate_real'):>8}  {passes}"
        )
    return 0


def _cmd_fetch(args: argparse.Namespace) -> int:
    from mpaid.detect import Detector
    from mpaid.passes.registry import weights_of
    from mpaid.weights import WeightFile, fetch_weights, models_dir

    if args.passes:
        files: list[WeightFile] = []
        for pass_id in args.passes:
            try:
                files.extend(w for w in weights_of(pass_id) if w not in files)
            except KeyError as exc:
                print(f"mpaid fetch: {exc.args[0]}", file=sys.stderr)
                return 2
    else:
        fusion = _fusion_of(args, "fetch")
        if fusion is None:
            return 2
        files = list(Detector(fusion).weights())
    total = sum(w.size for w in files)
    print(f"{len(files)} file(s), {total / 1e9:.2f} GB, into {models_dir()}")
    for w in files:
        path = fetch_weights(w)
        print(f"  ok {w.model_id}/{w.filename} -> {path}")
    return 0


def _write_report(path: Path, report: dict[str, Any], *, thumbnails: bool) -> None:
    from mpaid.report import html

    images = cast(list[dict[str, Any]], report["images"])
    thumbs = [
        html.thumbnail(str(i["path"]))
        if thumbnails and i.get("path") and not i.get("error")
        else None
        for i in images
    ]
    created = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
    path.write_text(html.render(report, created=created, thumbnails=thumbs), encoding="utf-8")


def _cmd_scan(args: argparse.Namespace) -> int:
    if args.device:
        os.environ[device.DEVICE_ENV_VAR] = args.device
    from mpaid.detect import Detector, image_files

    try:
        files = image_files(args.paths, recursive=args.recursive)
    except FileNotFoundError as exc:
        print(f"mpaid scan: {exc}", file=sys.stderr)
        return 2
    if not files:
        print("mpaid scan: no image files found", file=sys.stderr)
        return 2
    fusion = _fusion_of(args, "scan")
    if fusion is None:
        return 2
    detector = Detector(fusion)
    missing = detector.missing_weights()
    if missing:
        names = ", ".join(sorted({w.model_id for w in missing}))
        fetch = "mpaid fetch" + ("" if args.profile == "default" else f" --profile {args.profile}")
        print(
            f"mpaid scan: weights not downloaded yet ({names}); run `{fetch}` first",
            file=sys.stderr,
        )
        return 2
    found: list[dict[str, object]] = []
    errors = 0
    to_stdout = args.json == "-"
    for detection in detector.scan(files):
        found.append(detection.to_json())
        if detection.error is not None:
            errors += 1
        if to_stdout:
            continue
        score = "  n/a" if detection.score is None else f"{detection.score:.3f}"
        line = f"{detection.verdict:<13} {score}  {detection.path}"
        votes = detection.evidence.get("votes")
        if isinstance(votes, list) and votes:
            line += f"  (votes: {', '.join(str(v) for v in cast(list[object], votes))})"
        short = detection.evidence.get("short_circuit")
        if isinstance(short, list) and short:
            line += f"  (decided by: {', '.join(str(v) for v in cast(list[object], short))})"
        if detection.error is not None:
            line += f"  ({detection.error})"
        print(line, flush=True)
    report = {
        "mpaid": __version__,
        "fusion": {"id": detector.fusion.meta.id, "version": detector.fusion.meta.version},
        "images": found,
    }
    if to_stdout:
        print(json.dumps(report, indent=2))
    elif args.json:
        Path(args.json).write_text(json.dumps(report, indent=2) + "\n")
    if args.report:
        _write_report(Path(args.report), report, thumbnails=not args.no_thumbnails)
    if not to_stdout:
        counts = {v: sum(1 for d in found if d["verdict"] == v) for v in ("ai", "real")}
        other = len(found) - counts["ai"] - counts["real"] - errors
        print(
            f"{len(found)} image(s): {counts['ai']} ai, {counts['real']} real, "
            f"{other} inconclusive, {errors} unreadable",
            file=sys.stderr,
        )
    return 1 if errors else 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="mpaid",
        description=(
            "MPAID: Multi-Pass AI Image Detector. Run `mpaid fetch` once, then "
            "`mpaid scan IMAGE_OR_FOLDER`."
        ),
    )
    parser.add_argument("--version", action="version", version=f"mpaid {__version__}")
    commands = parser.add_subparsers(dest="command", required=True, metavar="COMMAND")

    info = commands.add_parser(
        "info",
        help="show version, compute device, memory and data root",
        description="Show version, compute device, memory and data root. Exits 1 on a device problem.",
    )
    info.add_argument(
        "--device",
        help=f"auto, cuda, mps or cpu (default: ${device.DEVICE_ENV_VAR}, else auto)",
    )
    info.add_argument(
        "--check", action="store_true", help="run a tiny bf16 computation on the device"
    )
    info.add_argument("--json", action="store_true", help="print JSON instead of text")
    info.set_defaults(handler=_cmd_info)

    listing = commands.add_parser(
        "profiles",
        help="list the profiles to choose from, by download size and accuracy",
        description=(
            "List the profiles: fusions of more or fewer detectors, with their download size, "
            "what is still to download, and their accuracy on the benchmark's validation split."
        ),
    )
    listing.add_argument("--json", action="store_true", help="print JSON instead of text")
    listing.set_defaults(handler=_cmd_profiles)

    fetch = commands.add_parser(
        "fetch",
        help="download the weights the detector needs (once; checked by SHA-256)",
        description=(
            "Download into the data root the weights of the default fusion's passes, or of the "
            "passes named, each checked against its SHA-256. Files already there are verified, "
            "not downloaded again; an interrupted download resumes."
        ),
    )
    fetch.add_argument(
        "passes", nargs="*", metavar="PASS", help="pass ids (default: the profile's passes)"
    )
    fetch.add_argument(
        "--profile", default="default", help="which profile to download (see `mpaid profiles`)"
    )
    fetch.add_argument("--fusion", help=argparse.SUPPRESS)
    fetch.set_defaults(handler=_cmd_fetch)

    scan = commands.add_parser(
        "scan",
        help="detect AI-generated images in files or folders",
        description=(
            "Detect AI-generated images, offline. Prints one line per image: the verdict (ai, "
            "real or inconclusive), the fused P(AI), the independent detector groups that voted "
            "for AI, and the signed manifest or watermark that decided, if any. Exits 1 if an "
            "image could not be read, 2 on a usage problem."
        ),
    )
    scan.add_argument("paths", nargs="+", metavar="PATH", help="image files or folders")
    scan.add_argument(
        "-r", "--recursive", action="store_true", help="also scan the folders inside folders"
    )
    scan.add_argument(
        "--json", metavar="FILE", help="also write every result as JSON (- for stdout only)"
    )
    scan.add_argument(
        "--report",
        metavar="FILE",
        help="also write an HTML evidence report, one self-contained file with thumbnails",
    )
    scan.add_argument(
        "--no-thumbnails",
        action="store_true",
        help="leave the images' thumbnails out of the HTML report",
    )
    scan.add_argument(
        "--device",
        help=f"auto, cuda, mps or cpu (default: ${device.DEVICE_ENV_VAR}, else auto)",
    )
    scan.add_argument(
        "--profile", default="default", help="which profile to use (see `mpaid profiles`)"
    )
    scan.add_argument("--fusion", help=argparse.SUPPRESS)
    scan.set_defaults(handler=_cmd_scan)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return int(args.handler(args))


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
