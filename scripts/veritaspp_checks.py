"""The two checks of the Veritas++ pass, on calib (``EXPERIMENTS.md``, 2026-12-18, rules).

Usage (from the repository root, with the ``mllm`` extra, on Apple silicon):

    uv run python scripts/veritaspp_checks.py conversion [--out FILE]
    uv run python scripts/veritaspp_checks.py reasoning [--n 100] [--out FILE]

``conversion``: 24 calib images (8 per track, seed 0), scored by the pass (8-bit MLX, float32
activations) and by the unconverted bf16 weights in MLX, one model at a time.

``reasoning``: a fixed sample of calib's clean track, main pool (``--n`` real and ``--n`` AI
images, seed 0). Each image is scored the pass's way (the verdict token after a prefilled
``<answer>``) and upstream's way: greedy generation of up to 2,048 tokens, then P(fake) read from
the distribution of the token after the generated ``<answer>`` (no tag: abstention). Prints the
ROC-AUC of both, how often they agree and the time per image, and writes every row to ``--out``.
"""

from __future__ import annotations

import argparse
import gc
import importlib
import json
import tempfile
import time
from collections.abc import Iterator
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image

from mpaid.eval import metrics, scoring, slices
from mpaid.image import load_image
from mpaid.passes import veritaspp as vp
from mpaid.passes.qwen3_vl import MAX_PIXELS, MIN_PIXELS

REPO = Path(__file__).resolve().parent.parent
TAG = "<answer>"
EOS = 151645


def _sample(track: str, per_label: int, seed: int = 0) -> tuple[slices.Table, list[int]]:
    table = slices.load(REPO / "manifests", "calib", track)
    rng = np.random.default_rng(seed)
    wanted: list[int] = []
    for label in (0, 1):
        pool = np.flatnonzero((table.labels == label) & table.main)
        wanted += sorted(rng.choice(pool, per_label, replace=False).tolist())
    return table, wanted


def _images(table: slices.Table, wanted: list[int]) -> Iterator[tuple[int, Image.Image]]:
    for i, data in scoring.image_bytes(table, wanted):
        yield i, Image.fromarray(load_image(data).rgb)


def _inputs(processor: Any, text: str, image: Image.Image) -> Any:
    return processor(
        text=[text],
        images=[image],
        return_tensors="np",
        images_kwargs={"size": {"shortest_edge": MIN_PIXELS, "longest_edge": MAX_PIXELS}},
    )


def _model(directory: Path, float32: bool) -> Any:
    mlx_vlm: Any = importlib.import_module("mlx_vlm.utils")
    mx: Any = importlib.import_module("mlx.core")
    model = mlx_vlm.load_model(directory)
    if float32:
        model.set_dtype(mx.float32)
    return model


def _auc(labels: Any, scores: Any) -> float:
    return metrics.Scored(scores, labels).roc_auc()


def _release() -> None:
    mx: Any = importlib.import_module("mlx.core")
    gc.collect()
    mx.clear_cache()


def conversion(out: Path) -> int:
    rows: dict[str, dict[str, Any]] = {}
    pending: list[tuple[str, Image.Image]] = []
    for track in ("robust", "clean", "metadata"):
        table, wanted = _sample(track, 4)
        pending += [(f"{track}:{table.image_id[i]}", img) for i, img in _images(table, wanted)]
    directory = vp.convert()
    processor = vp.load_processor(str(vp.processor_dir()))
    prompt = vp.VeritasPP().prompt(processor)
    staging = tempfile.TemporaryDirectory()
    for name, source, float32 in (
        ("8bit_fp32act", directory, True),
        ("bf16", vp.staged(Path(staging.name)), False),
    ):
        scorer = vp.mlx_scorer(_model(source, float32))
        for key, image in pending:
            p, mass = vp.verdict_probability(scorer(_inputs(processor, prompt, image)))
            rows.setdefault(key, {})[name] = {"p": p, "mass": mass}
        del scorer
        _release()
    a = np.array([r["8bit_fp32act"]["p"] for r in rows.values()])
    b = np.array([r["bf16"]["p"] for r in rows.values()])
    rank = np.corrcoef(np.argsort(np.argsort(a)), np.argsort(np.argsort(b)))[0, 1]
    summary = {"n": len(a), "max_abs_diff": float(np.abs(a - b).max()), "spearman": float(rank)}
    print(json.dumps(summary))
    out.write_text(json.dumps({"summary": summary, "rows": rows}, indent=1) + "\n")
    staging.cleanup()
    return 0


def reasoning(per_label: int, out: Path) -> int:
    generate: Any = importlib.import_module("mlx_vlm.generate")
    mx: Any = importlib.import_module("mlx.core")
    table, wanted = _sample("clean", per_label)
    directory = vp.convert()
    processor = vp.load_processor(str(vp.processor_dir()))
    tokenizer = processor.tokenizer
    model = _model(directory, True)
    scorer = vp.mlx_scorer(model)
    chat = str(
        processor.apply_chat_template(vp.messages(), add_generation_prompt=True, tokenize=False)
    )
    rows: list[dict[str, Any]] = []
    for done, (i, image) in enumerate(_images(table, wanted), start=1):
        start = time.perf_counter()
        fast, _ = vp.verdict_probability(scorer(_inputs(processor, chat + vp.PREFILL, image)))
        fast_s = time.perf_counter() - start
        inputs = _inputs(processor, chat, image)
        start = time.perf_counter()
        tokens: list[int] = []
        slow: float | None = None
        steps = generate.generate_step(
            mx.array(inputs["input_ids"]),
            model,
            mx.array(inputs["pixel_values"]),
            mx.array(inputs["attention_mask"]),
            max_tokens=2048,
            temperature=0.0,
            image_grid_thw=mx.array(inputs["image_grid_thw"]),
        )
        after_tag = False
        for token, logprobs in steps:
            if after_tag:
                values = np.array(logprobs.astype(mx.float32), dtype=np.float32)
                slow, _ = vp.verdict_probability(values)
                break
            tokens.append(int(token))
            if int(token) == EOS:
                break
            after_tag = tokenizer.decode(tokens[-4:]).endswith(TAG)
        slow_s = time.perf_counter() - start
        text = tokenizer.decode(tokens)
        _release()
        rows.append(
            {
                "image_id": str(table.image_id[i]),
                "label": int(table.labels[i]),
                "prefill": fast,
                "reasoning": slow,
                "tokens": len(tokens),
                "prefill_s": round(fast_s, 3),
                "reasoning_s": round(slow_s, 2),
                "text": text,
            }
        )
        print(f"{done}/{len(wanted)} label {rows[-1]['label']} prefill {fast:.3f} reasoning "
              f"{slow} tokens {len(tokens)} {slow_s:.1f} s", flush=True)  # fmt: skip
        out.write_text(json.dumps({"rows": rows}, indent=1) + "\n")
    labels = np.array([r["label"] for r in rows])
    decided = np.array([r["reasoning"] is not None for r in rows])
    fast_scores = np.array([r["prefill"] for r in rows])
    slow_scores = np.array([r["reasoning"] if r["reasoning"] is not None else 0.5 for r in rows])
    summary = {
        "n": len(rows),
        "auc_prefill": _auc(labels, fast_scores),
        "auc_reasoning": _auc(labels, slow_scores),
        "auc_prefill_where_reasoning_answered": _auc(labels[decided], fast_scores[decided]),
        "auc_reasoning_where_answered": _auc(labels[decided], slow_scores[decided]),
        "reasoning_answered": int(decided.sum()),
        "agreement_at_0.5": float(((fast_scores >= 0.5) == (slow_scores >= 0.5))[decided].mean()),
        "median_prefill_s": float(np.median([r["prefill_s"] for r in rows])),
        "median_reasoning_s": float(np.median([r["reasoning_s"] for r in rows])),
        "median_tokens": float(np.median([r["tokens"] for r in rows])),
    }
    print(json.dumps(summary))
    out.write_text(json.dumps({"summary": summary, "rows": rows}, indent=1) + "\n")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    parser.add_argument("check", choices=["conversion", "reasoning"])
    parser.add_argument("--n", type=int, default=100, help="images per label (reasoning)")
    parser.add_argument("--out", type=Path, default=Path("veritaspp-check.json"))
    args = parser.parse_args(argv)
    if args.check == "conversion":
        return conversion(args.out)
    return reasoning(args.n, args.out)


if __name__ == "__main__":
    raise SystemExit(main())
