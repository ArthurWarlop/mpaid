"""The two checks of the autoencoder-distance pass, on calib (``EXPERIMENTS.md``, 2026-12-20, rules).

Usage (from the repository root, with the ``ml`` extra):

    uv run --with diffusers --with lpips python scripts/aeroblade_checks.py reference [--n 20]
    uv run python scripts/aeroblade_checks.py pilot [--n 1000] [--out FILE]

``reference``: ``--n`` calib images (clean track, main pool, half real, seed 0). Each distance of
the pass (on the default device) against diffusers' ``AutoencoderKL`` / ``AutoencoderKLFlux2``
and the ``lpips`` package (on the CPU), at the 256 px crop. diffusers and lpips are not MPAID
dependencies: ``uv run --with`` adds them for this run only. The VGG-16 weights are loaded into
``lpips`` from the same safetensors as the pass, so nothing else is downloaded but the
autoencoders' ``config.json``.

``pilot``: a fixed sample of calib's robust track and original files (main pool, ``--n`` real and
``--n`` AI images per track, seed 0), every autoencoder's distance at both crop sides (256 and
512). Rows are appended to ``--out`` as JSON lines, so an interrupted run resumes. At the end it
prints, per track and side, the TPR at 1% FPR and the ROC-AUC of the smallest distance and of each
autoencoder alone, and the rule's choice of side.
"""

from __future__ import annotations

import argparse
import importlib
import json
import tempfile
import time
import urllib.request
from pathlib import Path
from typing import Any

import numpy as np

from mpaid.eval import metrics, scoring, slices
from mpaid.image import load_image
from mpaid.passes import aeroblade as ab
from mpaid.weights import load_safetensors, verified_path

REPO = Path(__file__).resolve().parent.parent
SIDES = (256, 512)
TRACKS = ("robust", "metadata")
MARGIN = 1.0
"""Points of mean TPR at 1% FPR by which 512 px must beat 256 px to be chosen."""


def _sample(track: str, per_label: int, seed: int = 0) -> tuple[slices.Table, list[int]]:
    table = slices.load(REPO / "manifests", "calib", track)
    rng = np.random.default_rng(seed)
    wanted: list[int] = []
    for label in (0, 1):
        pool = np.flatnonzero((table.labels == label) & table.main)
        wanted += sorted(rng.choice(pool, per_label, replace=False).tolist())
    return table, wanted


def _diffusers_model(name: str, directory: Path) -> Any:
    weights = ab.BANK[name]
    base = weights.url.rsplit("/", 1)[0]
    (directory / "config.json").write_bytes(urllib.request.urlopen(f"{base}/config.json").read())  # noqa: S310
    (directory / weights.filename).symlink_to(verified_path(weights))
    diffusers: Any = importlib.import_module("diffusers")
    cls = diffusers.AutoencoderKLFlux2 if name == "flux2" else diffusers.AutoencoderKL
    return cls.from_pretrained(directory).float().eval()


def _lpips_model() -> Any:
    lpips: Any = importlib.import_module("lpips")
    model = lpips.LPIPS(net="vgg", pretrained=True, pnet_rand=True, verbose=False).eval()
    vgg = load_safetensors(ab.VGG)
    for index, slice_name in ((0, "slice1"), (2, "slice1"), (5, "slice2"), (7, "slice2")):
        layer = getattr(model.net, slice_name)._modules[str(index)]
        layer.weight.data.copy_(vgg[f"features.{index}.weight"])
        layer.bias.data.copy_(vgg[f"features.{index}.bias"])
    return model


def reference(n: int) -> int:
    import torch

    table, wanted = _sample("clean", n // 2)
    crops = [ab.crop(load_image(data).rgb) for _, data in scoring.image_bytes(table, wanted)]
    mine = ab.Aeroblade()
    ours = [mine.distances(load_image(data)) for _, data in scoring.image_bytes(table, wanted)]
    lp = _lpips_model()
    worst = 0.0
    for name in ab.BANK:
        with tempfile.TemporaryDirectory() as tmp:
            vae = _diffusers_model(name, Path(tmp))
            diffs: list[float] = []
            for crop, dist in zip(crops, ours, strict=True):
                x = torch.from_numpy(crop[None])
                with torch.inference_mode():
                    z = vae.encode(x).latent_dist.mode()
                    rec = vae.decode(z).sample.clamp(-1.0, 1.0)
                    _, layers = lp(x, rec, retPerLayer=True, normalize=False)
                theirs = float(layers[1].flatten()[0])
                diffs.append(abs(dist[name] - theirs))
            del vae
        print(
            f"{name}: largest |difference| {max(diffs):.2e}, median {np.median(diffs):.2e} "
            f"(distances {min(d[name] for d in ours):.4f} to {max(d[name] for d in ours):.4f})"
        )
        worst = max(worst, max(diffs))
    print(f"largest difference over the bank: {worst:.2e} on {len(crops)} images")
    return 0


def _done(out: Path) -> set[tuple[str, int]]:
    if not out.exists():
        return set()
    rows = [json.loads(line) for line in out.read_text().splitlines() if line.strip()]
    return {(r["track"], r["row"]) for r in rows}


def pilot(per_label: int, out: Path) -> int:
    out.parent.mkdir(parents=True, exist_ok=True)
    done = _done(out)
    model = ab.Aeroblade()
    for track in TRACKS:
        table, wanted = _sample(track, per_label)
        todo = [i for i in wanted if (track, i) not in done]
        start = time.monotonic()
        with out.open("a") as handle:
            for k, (i, data) in enumerate(scoring.image_bytes(table, todo), 1):
                image = load_image(data)
                row: dict[str, Any] = {"track": track, "row": i, "label": int(table.labels[i])}
                if min(image.width, image.height) >= ab.MIN_SIDE:
                    for side in SIDES:
                        row[str(side)] = model.distances(image, side)
                handle.write(json.dumps(row) + "\n")
                if k % 100 == 0:
                    handle.flush()
                    rate = k / (time.monotonic() - start)
                    print(f"{track}: {k}/{len(todo)} ({rate:.2f}/s)", flush=True)
    return report(out)


def report(out: Path) -> int:
    rows = [json.loads(line) for line in out.read_text().splitlines() if line.strip()]
    mean_tpr: dict[int, float] = {}
    for side in SIDES:
        tprs: list[float] = []
        for track in TRACKS:
            scored = [r for r in rows if r["track"] == track and str(side) in r]
            labels = np.array([r["label"] for r in scored])
            columns = {"min": [min(r[str(side)].values()) for r in scored]}
            columns |= {name: [r[str(side)][name] for r in scored] for name in ab.BANK}
            for name, distances in columns.items():
                s = metrics.Scored(-np.array(distances), labels)
                tpr = 100 * s.tpr_at_fpr(0.01)
                if name == "min":
                    tprs.append(tpr)
                print(
                    f"{side} px {track:8s} {name:5s} TPR@1% {tpr:5.1f}  ROC-AUC {s.roc_auc():.3f}"
                    f"  (n = {len(scored)})"
                )
        mean_tpr[side] = float(np.mean(tprs))
        print(f"{side} px: mean TPR at 1% FPR over {', '.join(TRACKS)}: {mean_tpr[side]:.2f}")
    chosen = 512 if mean_tpr[512] > mean_tpr[256] + MARGIN else 256
    print(f"chosen side: {chosen} px")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)
    ref = sub.add_parser("reference")
    ref.add_argument("--n", type=int, default=20)
    pil = sub.add_parser("pilot")
    pil.add_argument("--n", type=int, default=1000)
    pil.add_argument("--out", type=Path, default=Path("aeroblade-pilot.jsonl"))
    rep = sub.add_parser("report")
    rep.add_argument("--out", type=Path, default=Path("aeroblade-pilot.jsonl"))
    args = parser.parse_args(argv)
    if args.command == "reference":
        return reference(args.n)
    if args.command == "pilot":
        return pilot(args.n, args.out)
    return report(args.out)


if __name__ == "__main__":
    raise SystemExit(main())
