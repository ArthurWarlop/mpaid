"""Build the Parquet manifest of each downloaded dataset (docs/PLAN.md section 4.2).

Usage (from the repository root):

    uv run python scripts/build_manifest.py list
    uv run python scripts/build_manifest.py build <id> [<id> ...] [--workers 8]
    uv run python scripts/build_manifest.py summary     # rewrite docs/datasets/manifests.md

Each adapter below reads one dataset as published in ``$MPAID_DATA_ROOT/raw/<id>/`` (files, zip
and tar members, Parquet or Arrow rows), labels every image from the dataset's own fields, and
hashes it. The manifest goes to ``manifests/<id>.parquet``; nothing is extracted or re-encoded.
Datasets of which only part is used (DomainNet, Rico, RVL-CDIP) take a fixed sample chosen by
the SHA-256 of each name (``mpaid.data.manifest.select``), so a rebuild picks the same images.
"""

from __future__ import annotations

import argparse
import collections
import csv
import io
import re
import sys
import time
from collections.abc import Callable, Iterator
from pathlib import Path
from typing import Any

from mpaid.data import download as dl
from mpaid.data import manifest as mf

REPO = Path(__file__).resolve().parent.parent
OUT = REPO / "manifests"
SUMMARY = REPO / "docs" / "datasets" / "manifests.md"
CHECKSUMS = REPO / "registry" / "checksums"
SOURCES = REPO / "scripts" / "sources"
MANIFEST_VERSION = "1"

Item = tuple[mf.Entry, bytes | None, str | None]  # entry, image bytes, published SHA-256
Adapter = Callable[[Path], Iterator[Item]]


def _rel(path: Path, root: Path) -> str:
    return path.relative_to(root).as_posix()


# --------------------------------------------------------------------------- generator names

OPENFAKE = {
    "aurora-20-1-25": "aurora",
    "ernie-image": "ernie-image",
    "ernie-image-turbo": "ernie-image-turbo",
    "flux.2-klein-9b": "flux.2-klein-9b",
    "frames-23-1-25": "frames",
    "gpt-image-1.5": "gpt-image-1.5",
    "gpt-image-2": "gpt-image-2",
    "halfmoon-4-4-25": "halfmoon",
    "ideogram-2.0": "ideogram-2",
    "illustrious": "illustrious",
    "lumina-17-2-25": "lumina",
    "midjourney-7": "midjourney-7",
    "nano-banana-pro": "nano-banana-pro",
    "recraft-v2": "recraft-2",
    "recraft-v3": "recraft-3",
    "seedream-v5.0": "seedream-5.0",
    "sora-2": "sora-2",
    "veo-3": "veo-3",
    "wan-video-2.5": "wan-2.5",
    "z-image-turbo": "z-image-turbo",
}
SOFAKE = {
    "FLUX_2": "flux.2",
    "Flux.1_pro": "flux.1-pro",
    "GPT-image-1.5": "gpt-image-1.5",
    "GPT-image-2": "gpt-image-2",
    "GPT4o": "gpt-4o",
    "Hidream": "hidream",
    "Ideogram2": "ideogram-2",
    "Ideogram3": "ideogram-3",
    "Imagen4": "imagen-4",
    "Recraftv3": "recraft-3",
    "Seedream3.0": "seedream-3.0",
    "imagen3": "imagen-3",
    "nano_banana": "nano-banana",
    "nano_banana_2": "nano-banana-2",
    "seedream4.5": "seedream-4.5",
}
COMMFOR = {
    "Dalle2": "dall-e-2",
    "Dalle3": "dall-e-3",
    "FLUX-dev": "flux.1-dev",
    "FLUX-schnell": "flux.1-schnell",
    "Firefly_Image2": "firefly-image-2",
    "Firefly_Image3": "firefly-image-3",
    "IdeogramV1": "ideogram-1",
    "IdeogramV2": "ideogram-2",
    "Imagen3": "imagen-3",
    "MidjourneyV5_2": "midjourney-5.2",
    "MidjourneyV6_1": "midjourney-6.1",
}
SYNTHBUSTER = {
    "dalle2": "dall-e-2",
    "dalle3": "dall-e-3",
    "firefly": "firefly",
    "glide": "glide",
    "midjourney-v5": "midjourney-5",
    "stable-diffusion-1-3": "stable-diffusion-1.3",
    "stable-diffusion-1-4": "stable-diffusion-1.4",
    "stable-diffusion-2": "stable-diffusion-2",
    "stable-diffusion-xl": "stable-diffusion-xl",
}
EVALGEN = {
    "Flux": "flux.1",
    "GoT": "got",
    "Infinity": "infinity",
    "NOVA": "nova",
    "OmniGen": "omnigen",
}
T2I = {"Nano-Banana-2": "nano-banana-2", "Nano-Banana-Pro": "nano-banana-pro"}


TREASURE = {
    "FLUX.2": "flux.2",
    "HunyuanImage-3.0": "hunyuanimage-3.0",
    "Imagen4": "imagen-4",
    "LongCat-Image": "longcat-image",
    "Midjourney V7": "midjourney-7",
    "Nano Banana": "nano-banana",
    "Nano-Banana-Pro": "nano-banana-pro",
    "Qwen-Image": "qwen-image",
    "Z-Image-Turbo": "z-image-turbo",
    "doubao-seedream-4.0": "seedream-4.0",
    "gpt-image-1.5": "gpt-image-1.5",
    "sora-image": "sora-image",
}


def _generator(table: dict[str, str], raw: str) -> str:
    if raw not in table:
        raise SystemExit(f"unknown generator name {raw!r}: add it to the table")
    return table[raw]


# --------------------------------------------------------------------------- adapters


def openfake(root: Path) -> Iterator[Item]:
    columns = ["label", "model", "type", "prompt", "row_id", "release_date", "image_sha256"]
    for path in sorted((root / "core").glob("*.parquet")):
        for row, meta, data in mf.iter_table(path, "image", columns):
            real = meta["label"] == "real"
            if meta["label"] not in {"real", "fake"}:
                raise SystemExit(f"{path.name} row {row}: label {meta['label']!r}")
            entry = mf.Entry(
                dataset="openfake-core-v2",
                container=_rel(path, root),
                row=row,
                label="real" if real else "fake",
                generator=None if real else _generator(OPENFAKE, meta["model"]),
                generator_raw=None if real else meta["model"],
                source=meta["model"] if real else None,
                prompt_key=mf.prompt_key(meta["prompt"]) if meta["prompt"] else None,
                attrs={
                    "row_id": meta["row_id"],
                    "type": meta["type"],
                    "release_date": meta["release_date"],
                },
            )
            yield entry, data, meta["image_sha256"] or None


def sofake(root: Path) -> Iterator[Item]:
    columns = ["id", "scope", "generator", "text"]
    for path in sorted((root / "data").glob("*.parquet")):
        rows = mf.iter_table(path, "image", columns, keep=lambda m: m["scope"] == "FULL_SYNTHETIC")
        for row, meta, data in rows:
            entry = mf.Entry(
                dataset="so-fake-ood-v3",
                container=_rel(path, root),
                row=row,
                label="fake",
                generator=_generator(SOFAKE, meta["generator"]),
                generator_raw=meta["generator"],
                prompt_key=mf.prompt_key(meta["text"]) if meta["text"] else None,
                attrs={"id": meta["id"]},
            )
            yield entry, data, None


def commfor(root: Path) -> Iterator[Item]:
    columns = ["image_name", "model_name", "label", "prompt", "real_source", "nsfw_flag"]
    for path in sorted((root / "data").glob("*.parquet")):
        for row, meta, data in mf.iter_table(path, "image_data", columns):
            fake = meta["label"] == 1
            gen = _generator(COMMFOR, meta["model_name"])
            attrs: dict[str, Any] = {"image_name": meta["image_name"], "nsfw": meta["nsfw_flag"]}
            if not fake:
                attrs["paired_generator"] = gen
            entry = mf.Entry(
                dataset="community-forensics-eval",
                container=_rel(path, root),
                row=row,
                label="fake" if fake else "real",
                generator=gen if fake else None,
                generator_raw=meta["model_name"] if fake else None,
                source=None if fake else str(meta["real_source"]).lower(),
                prompt_key=mf.prompt_key(meta["prompt"]) if meta["prompt"] else None,
                attrs=attrs,
            )
            yield entry, data, None


def genimage(root: Path) -> Iterator[Item]:
    folder = root / "data" / "test" / "stable_diffusion_v_1_4"
    for path in sorted(folder.glob("*.arrow")):
        for row, meta, data in mf.iter_table(path, "image", ["image_path", "label"]):
            fake = meta["label"] == 1
            entry = mf.Entry(
                dataset="genimage-sd14-test",
                container=_rel(path, root),
                row=row,
                label="fake" if fake else "real",
                generator="stable-diffusion-1.4" if fake else None,
                generator_raw="stable_diffusion_v_1_4" if fake else None,
                source=None if fake else "imagenet",
                attrs={"image_path": meta["image_path"]},
            )
            yield entry, data, None


def rvlcdip(root: Path) -> Iterator[Item]:
    path = root / "images_redact" / "test-00000-of-00008.parquet"
    chosen = set(mf.select(mf.table_column(path, "id"), 2000, "rvl-cdip-redact"))
    columns = ["id", "label_fixed", "rvlcdip_path"]
    for row, meta, data in mf.iter_table(path, "image", columns, keep=lambda m: m["id"] in chosen):
        entry = mf.Entry(
            dataset="rvl-cdip-redact",
            container=_rel(path, root),
            row=row,
            label="real",
            source="iit-cdip",
            hard_negative="scanned-document",
            attrs={"id": meta["id"], "class": meta["label_fixed"], "path": meta["rvlcdip_path"]},
        )
        yield entry, data, None


def ntire(root: Path) -> Iterator[Item]:
    parts = [
        ("val", "val/val_images.zip", "val/val_labels.csv"),
        ("val-hard", "val/val_images_hard.zip", "val/val_hard_labels.csv"),
        ("test-public", "test-public/test_images.zip", "test-public/test_labels.csv"),
    ]
    for part, archive, labels in parts:
        with (root / labels).open(newline="", encoding="utf-8") as handle:
            table = {r["image_name"]: r for r in csv.DictReader(handle)}
        seen = 0
        for member, data in mf.iter_zip(root / archive):
            name = member.rsplit("/", 1)[-1]
            if name not in table:
                raise SystemExit(f"{archive}: {member} has no label")
            meta = table[name]
            seen += 1
            entry = mf.Entry(
                dataset="ntire-2026-robust-aigi",
                container=archive,
                member=member,
                label="fake" if meta["label"] == "1" else "real",
                source=None if meta["label"] == "1" else "ntire-2026",
                attrs={
                    "part": part,
                    "distortions": meta["distortions"],
                    "distortion_scales": meta["distortion_scales"],
                    "is_distorted": meta["is_distorted"] == "1",
                },
            )
            yield entry, data, None
        if seen != len(table):
            raise SystemExit(f"{archive}: {seen} images for {len(table)} labels")


def synthbuster(root: Path) -> Iterator[Item]:
    archive = root / "synthbuster.zip"
    prompts_raw = next(mf.iter_zip(archive, keep=lambda n: n == "synthbuster/prompts.csv"))[1]
    reader = csv.reader(io.StringIO(prompts_raw.decode("utf-8")))
    next(reader)
    prompts = {r[0]: r[1] for r in reader}
    member_re = re.compile(r"synthbuster/([^/]+)/([^/]+)\.png")
    for member, data in mf.iter_zip(archive, keep=lambda n: n.endswith(".png")):
        match = member_re.fullmatch(member)
        if match is None:
            raise SystemExit(f"unexpected member {member}")
        folder, raise_id = match.groups()
        entry = mf.Entry(
            dataset="synthbuster",
            container="synthbuster.zip",
            member=member,
            label="fake",
            generator=_generator(SYNTHBUSTER, folder),
            generator_raw=folder,
            prompt_key=mf.prompt_key(prompts[raise_id]),
            attrs={"raise_id": raise_id},
        )
        yield entry, data, None


def evalgen(root: Path) -> Iterator[Item]:
    member_re = re.compile(r"EvalGEN/([^/]+)/(.+)_(\d+)\.jpg")
    for member, data in mf.iter_zip(root / "EvalGEN.zip", keep=lambda n: n.endswith(".jpg")):
        if ".ipynb_checkpoints" in member:
            continue
        match = member_re.fullmatch(member)
        if match is None:
            raise SystemExit(f"unexpected member {member}")
        folder, prompt, sample = match.groups()
        entry = mf.Entry(
            dataset="evalgen",
            container="EvalGEN.zip",
            member=member,
            label="fake",
            generator=_generator(EVALGEN, folder),
            generator_raw=folder,
            prompt_key=mf.prompt_key(prompt.replace("_", " ")),
            attrs={"sample": int(sample)},
        )
        yield entry, data, None


def t2i(root: Path) -> Iterator[Item]:
    member_re = re.compile(r"([^/]+)/([^/]+)/(([A-Z]-[A-Z]{2})-(\d+))-(\d+)\.png")
    for model in sorted(T2I):
        container = f"{model}.tar.gz"
        for member, data in mf.iter_tar(root / container, keep=lambda n: n.endswith(".png")):
            match = member_re.fullmatch(member)
            if match is None:
                raise SystemExit(f"unexpected member {member}")
            folder, dimension, prompt_id, _dim, _num, sample = match.groups()
            entry = mf.Entry(
                dataset="t2i-corebench-images",
                container=container,
                member=member,
                label="fake",
                generator=_generator(T2I, folder),
                generator_raw=folder,
                prompt_key=mf.prompt_key(f"t2i-corebench:{prompt_id}"),
                attrs={"dimension": dimension, "prompt_id": prompt_id, "sample": int(sample)},
            )
            yield entry, data, None


def rrdataset(root: Path) -> Iterator[Item]:
    member_re = re.compile(r"RRDataset_final/(original|redigital|transfer)/(ai|real)/([^/]+)")
    container = "RRDataset_test.tar.gz"
    for member, data in mf.iter_tar(root / container):
        match = member_re.fullmatch(member)
        if match is None:
            raise SystemExit(f"unexpected member {member}")
        condition, kind, name = match.groups()
        stem = name.rsplit(".", 1)[0].removeprefix(f"{condition}_")
        entry = mf.Entry(
            dataset="rrdataset",
            container=container,
            member=member,
            label="fake" if kind == "ai" else "real",
            source="rrdataset" if kind == "real" else None,
            attrs={"condition": condition, "item": stem},
        )
        yield entry, data, None


def hdrplus(root: Path) -> Iterator[Item]:
    for path in sorted(root.glob("*/final.jpg")):
        entry = mf.Entry(
            dataset="hdrplus-final",
            container=_rel(path, root),
            label="real",
            source="hdrplus",
            hard_negative="computational-photo",
            attrs={"burst": path.parent.name},
        )
        yield entry, path.read_bytes(), None


def fivek(root: Path) -> Iterator[Item]:
    for path in sorted((root / "tiff16_c").glob("*.tif")):
        entry = mf.Entry(
            dataset="mit-adobe-fivek",
            container=_rel(path, root),
            label="real",
            source="mit-adobe-fivek",
            hard_negative="retouched-photo",
            attrs={"expert": "C", "name": path.stem},
        )
        yield entry, path.read_bytes(), None


DOMAINNET_TAKE = 1950
"""Images per domain: 1,250 until benchmark 2.0.0, which added art to ``calib``. The selection is a
ranking, so a larger count only adds images."""


def domainnet(root: Path) -> Iterator[Item]:
    for domain in ("clipart", "painting"):
        container = f"{domain}.zip"
        names = [n for n in mf.zip_names(root / container) if n.endswith(".jpg")]
        chosen = set(mf.select(names, DOMAINNET_TAKE, f"domainnet-art:{domain}"))
        for member, data in mf.iter_zip(root / container, keep=chosen.__contains__):
            entry = mf.Entry(
                dataset="domainnet-art",
                container=container,
                member=member,
                label="real",
                source=f"domainnet-{domain}",
                hard_negative="human-art",
                attrs={"domain": domain, "class": member.split("/")[1]},
            )
            yield entry, data, None


def hypersim(root: Path) -> Iterator[Item]:
    for path in sorted(root.glob("*/images/*/frame.*.color.jpg")):
        scene, _images, camera, _name = _rel(path, root).split("/")
        entry = mf.Entry(
            dataset="hypersim",
            container=_rel(path, root),
            label="real",
            source="hypersim",
            hard_negative="render",
            attrs={"scene": scene, "camera": camera.removesuffix("_final_preview")},
        )
        yield entry, path.read_bytes(), None


def rico(root: Path) -> Iterator[Item]:
    container = "unique_uis.tar.gz"
    with (root / "ui_details.csv").open(newline="", encoding="utf-8") as handle:
        apps = {r["UI Number"]: r["App Package Name"] for r in csv.DictReader(handle)}
    names = [n for n in mf.tar_names(root / container) if n.endswith(".jpg")]
    chosen = set(mf.select(names, 1500, "rico"))
    for member, data in mf.iter_tar(root / container, keep=chosen.__contains__):
        number = member.rsplit("/", 1)[-1].removesuffix(".jpg")
        entry = mf.Entry(
            dataset="rico",
            container=container,
            member=member,
            label="real",
            source="rico",
            hard_negative="screenshot",
            attrs={"ui": int(number), "app": apps.get(number)},
        )
        yield entry, data, None


def wikiart(root: Path) -> Iterator[Item]:
    paths = sorted((root / "data").glob("*.parquet"))
    names = [f"{p.name}:{i}" for p in paths for i in range(mf.table_rows(p))]
    chosen = set(mf.select(names, 1600, "wikiart"))
    for path in paths:
        for row, meta, data in mf.iter_table(path, "image", ["genre", "style"]):
            if f"{path.name}:{row}" not in chosen:
                continue
            entry = mf.Entry(
                dataset="wikiart",
                container=_rel(path, root),
                row=row,
                label="real",
                source="wikiart",
                hard_negative="human-art",
                attrs={"genre": meta["genre"], "style": meta["style"]},
            )
            yield entry, data, None


def treasure(root: Path) -> Iterator[Item]:
    """The same numbered prompt gives files of the same name in several generators' folders."""
    for folder in sorted(TREASURE):
        for path in sorted((root / "fake" / folder).glob("*.png")):
            entry = mf.Entry(
                dataset="treasure-2026",
                container=_rel(path, root),
                label="fake",
                generator=_generator(TREASURE, folder),
                generator_raw=folder,
                prompt_key=mf.prompt_key(f"treasure-2026:{path.stem}"),
            )
            yield entry, path.read_bytes(), None


def aigi26(root: Path) -> Iterator[Item]:
    """The official training split, which does not say which generator made an image."""
    for folder, label in (("0_real", "real"), ("1_fake", "fake")):
        for path in sorted((root / "train" / "all" / folder).glob("*.png")):
            entry = mf.Entry(
                dataset="aigi-26",
                container=_rel(path, root),
                label="real" if label == "real" else "fake",
                source="laion-aesthetics" if label == "real" else None,
            )
            yield entry, path.read_bytes(), None


RAISE_CUT_SHORT = "r0bf7f938t.TIF"
"""The publishers' own copy ends in the middle of the picture."""


def raise1k(root: Path) -> Iterator[Item]:
    for path in sorted((root / "TIFF").glob("*.TIF")):
        if path.name == RAISE_CUT_SHORT:
            continue
        entry = mf.Entry(
            dataset="raise-1k", container=_rel(path, root), label="real", source="raise"
        )
        yield entry, path.read_bytes(), None


def scmi30(root: Path) -> Iterator[Item]:
    for path in sorted((root / "SCMI30-IITRPR" / "Random").glob("*/*.jpg")):
        entry = mf.Entry(
            dataset="scmi30-iitrpr",
            container=_rel(path, root),
            label="real",
            source="scmi30",
            hard_negative="phone-photo",
            attrs={"phone": path.parent.name},
        )
        yield entry, path.read_bytes(), None


def commons_photos(root: Path) -> Iterator[Item]:
    """Without the files whose metadata declares AI, or that no pass can read."""
    listed = (SOURCES / "commons-phone-photos-ai-labels.txt").read_text(encoding="utf-8")
    left_out = {
        line.split("\t")[0] for line in listed.splitlines() if line and not line.startswith("#")
    }
    for path in sorted(root.glob("*/*.jpg")):
        name = _rel(path, root)
        if name in left_out:
            continue
        entry = mf.Entry(
            dataset="commons-phone-photos",
            container=name,
            label="real",
            source="commons",
            hard_negative="phone-photo",
            attrs={"brand": path.parent.name},
        )
        yield entry, path.read_bytes(), None


FRONTIER = {
    "alibaba/qwen-image-3": "qwen-image-3",
    "blackforestlabs/flux-3": "flux.3",
    "bytedance/seedream/v5/pro": "seedream-5.0-pro",
    "flux-2": "flux.2-dev",
    "flux-2-pro": "flux.2-pro",
    "google/nano-banana-2.1": "nano-banana-2.1",
    "hidream-o1-image": "hidream-o1",
    "ideogram/v4.5": "ideogram-4.5",
    "kling-image/v3": "kling-image-3",
    "krea-2/turbo": "krea-2-turbo",
    "luma/agent/uni-1/v1": "luma-uni-1",
    "meta/muse-image": "muse-image",
    "microsoft/mai-image-2.5": "mai-image-2.5",
    "nano-banana-pro": "nano-banana-pro",
    "openai/gpt-image-2": "gpt-image-2",
    "qwen-image-2512": "qwen-image-2512",
    "recraft/v4.1": "recraft-4.1",
    "xai/grok-imagine-image/v2.0": "grok-imagine-2",
    "z-image/turbo": "z-image-turbo",
}


FRONTIER_TOO_LARGE = frozenset({"images/i66dfe571bf71.jpg", "images/i90bff65232d9.jpg"})
"""Two real JPEGs of 200 megapixels, over the decoder's safety limit: left out, not decoded."""


def frontier(root: Path) -> Iterator[Item]:
    """The public originals listed in metadata.csv; the social copies are not fetched.

    Every real image is a Wikimedia Commons file with its author and license, kept for
    attribution. The files carry no EXIF, XMP or C2PA: the publisher stripped them.
    """
    with (root / "metadata.csv").open(encoding="utf-8", newline="") as f:
        rows = [
            r for r in csv.DictReader(f) if r["media"] == "image" and r["variant"] == "original"
        ]
    for r in sorted(rows, key=lambda r: r["file"]):
        if r["file"] in FRONTIER_TOO_LARGE:
            continue
        fake = r["label"] == "ai"
        if not fake and r["label"] != "real":
            raise ValueError(f"{r['file']}: unknown label {r['label']!r}")
        entry = mf.Entry(
            dataset="frontier-2026-10",
            container=r["file"],
            label="fake" if fake else "real",
            generator=_generator(FRONTIER, r["generator"]) if fake else None,
            generator_raw=r["generator"] or None,
            source=None if fake else "wikimedia-commons",
            attrs={
                "id": r["id"],
                "license": r["license"],
                "author": r["author"],
                "source_url": r["source_url"],
            },
        )
        yield entry, (root / r["file"]).read_bytes(), None


ADAPTERS: dict[str, Adapter] = {
    "openfake-core-v2": openfake,
    "so-fake-ood-v3": sofake,
    "community-forensics-eval": commfor,
    "genimage-sd14-test": genimage,
    "ntire-2026-robust-aigi": ntire,
    "synthbuster": synthbuster,
    "evalgen": evalgen,
    "t2i-corebench-images": t2i,
    "rrdataset": rrdataset,
    "hdrplus-final": hdrplus,
    "mit-adobe-fivek": fivek,
    "domainnet-art": domainnet,
    "hypersim": hypersim,
    "rico": rico,
    "rvl-cdip-redact": rvlcdip,
    "treasure-2026": treasure,
    "aigi-26": aigi26,
    "raise-1k": raise1k,
    "scmi30-iitrpr": scmi30,
    "commons-phone-photos": commons_photos,
    "wikiart": wikiart,
    "frontier-2026-10": frontier,
}


# --------------------------------------------------------------------------- build


def build(dataset_id: str, workers: int) -> None:
    root = dl.raw_dir(dataset_id)
    if not root.is_dir():
        raise SystemExit(f"{root} does not exist: download {dataset_id} first")
    checksums = CHECKSUMS / f"{dataset_id}.sha256"
    if not checksums.is_file():
        raise SystemExit(f"{checksums} is missing: record the download first")
    pending: collections.deque[tuple[mf.Entry, str | None]] = collections.deque()

    def payloads() -> Iterator[bytes]:
        for entry, data, expected in ADAPTERS[dataset_id](root):
            pending.append((entry, expected))
            yield data or b""

    rows: list[dict[str, Any]] = []
    mismatches = 0
    start = time.monotonic()
    for facts in mf.map_ordered(mf.image_facts, payloads(), workers=workers):
        entry, expected = pending.popleft()
        if expected is not None and expected != facts.sha256:
            mismatches += 1
        rows.append(mf.record(entry, facts))
        if len(rows) % 5000 == 0:
            rate = len(rows) / (time.monotonic() - start)
            print(f"  {dataset_id}: {len(rows)} images ({rate:.0f}/s)", flush=True)
    if mismatches:
        raise SystemExit(f"{dataset_id}: {mismatches} images differ from the published SHA-256")
    meta = {
        "mpaid_manifest_version": MANIFEST_VERSION,
        "dataset": dataset_id,
        "registry_checksums": mf.sha256_file(checksums),
    }
    n = mf.write_manifest(rows, OUT / f"{dataset_id}.parquet", metadata=meta)
    errors = sum(1 for r in rows if r["error"])
    took = time.monotonic() - start
    print(f"  {dataset_id}: wrote {n} rows, {errors} undecodable, in {took:.0f} s", flush=True)


# --------------------------------------------------------------------------- summary


def _count(rows: list[dict[str, Any]], key: Callable[[dict[str, Any]], str]) -> str:
    counts = collections.Counter(key(r) for r in rows)
    return ", ".join(f"{k} {v:,}" for k, v in sorted(counts.items(), key=lambda kv: -kv[1]))


def summary() -> None:
    lines = [
        "# Dataset manifests",
        "",
        "_Generated by `uv run python scripts/build_manifest.py summary` from `manifests/*.parquet`;",
        "do not edit by hand._",
        "",
        "One row per image. Columns: `mpaid.data.manifest.COLUMNS`. Splits are in",
        "`manifests/splits.parquet` (`docs/datasets/splits.md`).",
        "",
        "| Dataset | Images | Real | Fake | Undecodable | Exact duplicates | Formats |",
        "|---|---|---|---|---|---|---|",
    ]
    details: list[str] = []
    for path in sorted(p for p in OUT.glob("*.parquet") if p.stem not in mf.NOT_DATASETS):
        rows = mf.read_manifest(path)
        real = sum(1 for r in rows if r["label"] == "real")
        errors = sum(1 for r in rows if r["error"])
        dupes = len(rows) - len({r["image_id"] for r in rows})
        formats = _count(rows, lambda r: r["format"] or "none")
        lines.append(
            f"| `{path.stem}` | {len(rows):,} | {real:,} | {len(rows) - real:,} | {errors:,} "
            f"| {dupes:,} | {formats} |"
        )
        fakes = [r for r in rows if r["label"] == "fake"]
        reals = [r for r in rows if r["label"] == "real"]
        details += ["", f"## `{path.stem}`", ""]
        if fakes:
            details.append(f"- Generators: {_count(fakes, lambda r: r['generator'] or 'unknown')}.")
        if reals:
            details.append(f"- Real sources: {_count(reals, lambda r: r['source'] or 'unknown')}.")
            hard = [r for r in reals if r["hard_negative"]]
            if hard:
                details.append(f"- Hard negatives: {_count(hard, lambda r: r['hard_negative'])}.")
        widths = sorted(r["width"] * r["height"] for r in rows if r["width"])
        if widths:
            mid = widths[len(widths) // 2] / 1e6
            details.append(f"- Median size {mid:.2f} megapixels.")
    SUMMARY.write_text("\n".join(lines + details) + "\n", encoding="utf-8")
    print(f"wrote {SUMMARY.relative_to(REPO)}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list", help="the datasets with an adapter")
    p_build = sub.add_parser("build", help="build manifests/<id>.parquet")
    p_build.add_argument("ids", nargs="+", choices=[*sorted(ADAPTERS), "all"], metavar="id")
    p_build.add_argument("--workers", type=int, default=8)
    sub.add_parser("summary", help="rewrite docs/datasets/manifests.md")
    args = parser.parse_args(argv)
    if args.command == "list":
        for name in ADAPTERS:
            print(name)
    elif args.command == "build":
        ids = list(ADAPTERS) if "all" in args.ids else args.ids
        for dataset_id in ids:
            print(f"{dataset_id}:", flush=True)
            build(dataset_id, args.workers)
    else:
        summary()
    return 0


if __name__ == "__main__":
    sys.exit(main())
