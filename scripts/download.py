"""Download the datasets of docs/datasets/download-plan.md into ``$MPAID_DATA_ROOT/raw/<id>/``.

Usage (from the repository root):

    uv run python scripts/download.py list
    uv run python scripts/download.py fetch <id> [<id> ...] [--workers 4] [--record]
    uv run python scripts/download.py select <id>      # rebuild scripts/sources/<id>.txt

Every recipe is pinned: a Hugging Face commit, a Zenodo record, or a fixed list of files in
``scripts/sources/``. Files are checked against their publisher's checksum where one exists, and
``--record`` writes the dataset's SHA256SUMS to ``registry/checksums/<id>.sha256`` and pins its
digest in ``registry/datasets.yaml``. Batches B and C exceed 20 GB or need a login: run them only
when the plan says they are approved (CLAUDE.md rule 11).
"""

from __future__ import annotations

import argparse
import csv
import dataclasses
import hashlib
import html
import random
import re
import shutil
import sys
import urllib.parse
from collections.abc import Callable, Iterable
from dataclasses import dataclass
from pathlib import Path

from mpaid.data import commons
from mpaid.data import download as dl

REPO = Path(__file__).resolve().parent.parent
SOURCES = REPO / "scripts" / "sources"
CHECKSUMS = REPO / "registry" / "checksums"
REGISTRY = REPO / "registry" / "datasets.yaml"


def _prefixed(files: Iterable[dl.RemoteFile], prefix: str) -> list[dl.RemoteFile]:
    return [dataclasses.replace(f, path=f"{prefix}/{f.path}") for f in files]


def _hf(repo: str, rev: str, path: str, keep: Callable[[str], bool]) -> list[dl.RemoteFile]:
    return [f for f in dl.hf_files(repo, rev, path) if keep(f.path)]


def _selection(dataset_id: str) -> list[str]:
    lines = (SOURCES / f"{dataset_id}.txt").read_text(encoding="utf-8").splitlines()
    return [line.split("\t")[0] for line in lines if line and not line.startswith("#")]


# --------------------------------------------------------------------------- recipes


def ntire() -> list[dl.RemoteFile]:
    def data(path: str) -> bool:
        return path.endswith((".zip", ".csv"))

    val = _hf("deepfakesMSU/NTIRE-RobustAIGenDetection-val", NTIRE_VAL, "", data)
    test = _hf("deepfakesMSU/NTIRE-RobustAIGenDetection-test-public", NTIRE_TEST, "", data)
    return _prefixed(val, "val") + _prefixed(test, "test-public")


NTIRE_VAL = "e067bdd40b973d7daff741de20b86bf551760d3f"
NTIRE_TEST = "7446d42c0ce38305cedc12e1a8ae7925ce2133dd"
OPENFAKE_V2 = "07c07365d4d399677af6e918f809a9bf7992f06e"  # tag v2.0
SOFAKE = "b4b34d16fda2020c2923a21d431d1ab3acbdbaff"
T2I = "2350e0f664d849626df392cb93954b66019c18ee"
SYNTHID_RESEARCH = "af707a1b8823b277f260a1ebfbae3c9877d3d897"
QWEN_BENCH = "d2493deb153b020cf169c7e3f57d15e4dd697038"
QWEN_BENCH_GOOGLE = ("nano-banana-pro", "nano-banana-2.0", "Imagen-4.0", "Imagen-4.0-Ultra")
EVALGEN = "9477ec39a78f37620f560b44dd8f8c3080e1bc33"
GENIMAGE = "3f4b9f921a673be09a93b335ed728cea0c6ecf33"
RVLCDIP = "a1f0f0406f9c146340713f03f06898ccfff4c073"
COMMFOR = "7d4a74a88d2cac93b513c0853bf92c260eaceea0"
HDRPLUS_BUCKET, HDRPLUS_PREFIX = "hdrplusdata", "20171106/results_20171023/"
RICO_BUCKET, RICO_PREFIX = "crowdstf-rico-uiuc-4540", "rico_dataset_v0.1/"
FIVEK = "https://data.csail.mit.edu/graphics/fivek/"
DOMAINNET = "https://csr.bu.edu/ftp/visda/2019/multi-source/groundtruth/"
RAISE_TIFF = "http://193.205.194.113/RAISE/TIFF/"  # the RAISE server has no HTTPS
RAISE_CSV = "RAISE_1k.csv"  # from the RAISE download form, saved into raw/raise-1k/ by hand
SCMI30, SCMI30_VERSION = "goyalpuneet/sci30iitrpr", 2
HYPERSIM_LIST = (
    "https://raw.githubusercontent.com/apple/ml-hypersim/"
    "3463c5c4a75f3cbfc65ed31cfd6e87204b3a2254/contrib/99991/download.py"
)


def openfake() -> list[dl.RemoteFile]:
    return _hf("ComplexDataLab/OpenFake", OPENFAKE_V2, "core", lambda p: "/test-" in p)


def sofake() -> list[dl.RemoteFile]:
    shards = {f"data/test_image-0000{i}-of-00046.parquet" for i in range(3)}
    data = _hf("saberzl/So-Fake-OOD", SOFAKE, "data", lambda p: p in shards)
    return data + _hf("saberzl/So-Fake-OOD", SOFAKE, "manifests", lambda _p: True)


def t2i() -> list[dl.RemoteFile]:
    wanted = {"Nano-Banana-2.tar.gz", "Nano-Banana-Pro.tar.gz"}
    return _hf("lioooox/T2I-CoReBench-Images", T2I, "", lambda p: p in wanted)


def t2i_google() -> list[dl.RemoteFile]:
    """The other Google models of T2I-CoReBench, outside the benchmark (issue #125)."""
    wanted = {"Gemini-2.0-Flash.tar.gz", "imagen-4.tar.gz"}
    return _hf("lioooox/T2I-CoReBench-Images", T2I, "", lambda p: p in wanted)


def synthid_research() -> list[dl.RemoteFile]:
    """bigdatamark's same-prompt set: Gemini 3.1 Flash Image originals and clean controls."""
    return _hf("bigdatamark/synthid-research", SYNTHID_RESEARCH, "", lambda _p: True)


def qwen_bench_google() -> list[dl.RemoteFile]:
    """The Google generators of Qwen-Image-Bench and its prompt file, outside the benchmark."""
    files = [
        f
        for m in QWEN_BENCH_GOOGLE
        for f in dl.hf_files("Qwen/Qwen-Image-Bench", QWEN_BENCH, f"images/{m}")
    ]
    meta = {"qwen_image_bench_hf_v0518.jsonl", "README.md"}
    return files + _hf("Qwen/Qwen-Image-Bench", QWEN_BENCH, "", lambda p: p in meta)


def evalgen() -> list[dl.RemoteFile]:
    return _hf("Junwei-Xi/EvalGEN", EVALGEN, "", lambda p: p.endswith(".zip"))


def genimage() -> list[dl.RemoteFile]:
    path = "data/test/stable_diffusion_v_1_4"
    return _hf("nebula/GenImage-arrow", GENIMAGE, path, lambda _p: True)


def rvlcdip() -> list[dl.RemoteFile]:
    shard = "images_redact/test-00000-of-00008.parquet"
    return _hf("stefan-hf/rvlcdip-redact", RVLCDIP, "images_redact", lambda p: p == shard)


def commfor() -> list[dl.RemoteFile]:
    wanted = set(_selection("community-forensics-eval"))
    files = _hf("OwensLab/CommunityForensics-Eval", COMMFOR, "data", lambda p: p in wanted)
    if len(files) != len(wanted):
        raise dl.DownloadError(f"expected {len(wanted)} files, the repository lists {len(files)}")
    return files


def zenodo(record: int, names: set[str]) -> Callable[[], list[dl.RemoteFile]]:
    def recipe() -> list[dl.RemoteFile]:
        return [f for f in dl.zenodo_files(record) if f.path in names]

    return recipe


def hdrplus() -> list[dl.RemoteFile]:
    wanted = {f"{burst}/final.jpg" for burst in _selection("hdrplus-final")}
    files = [f for f in dl.gcs_objects(HDRPLUS_BUCKET, HDRPLUS_PREFIX) if f.path in wanted]
    if len(files) != len(wanted):
        raise dl.DownloadError(f"expected {len(wanted)} files, the bucket lists {len(files)}")
    return files


def rico() -> list[dl.RemoteFile]:
    wanted = {"unique_uis.tar.gz", "ui_details.csv"}
    return [f for f in dl.gcs_objects(RICO_BUCKET, RICO_PREFIX) if f.path in wanted]


def fivek() -> list[dl.RemoteFile]:
    files = [
        dl.RemoteFile(
            url=f"{FIVEK}img/tiff16_c/{urllib.parse.quote(name)}.tif", path=f"tiff16_c/{name}.tif"
        )
        for name in _selection("mit-adobe-fivek")
    ]
    legal = ["LicenseAdobe.txt", "LicenseAdobeMIT.txt", "filesAdobe.txt", "filesAdobeMIT.txt"]
    return files + [dl.RemoteFile(url=f"{FIVEK}legal/{n}", path=f"legal/{n}") for n in legal]


def domainnet() -> list[dl.RemoteFile]:
    return [
        dl.RemoteFile(url=f"{DOMAINNET}{n}.zip", path=f"{n}.zip") for n in ("clipart", "painting")
    ]


# --------------------------------------------------------------------------- hypersim


def _hypersim_urls() -> list[str]:
    raw = dl.get_text(HYPERSIM_LIST)
    return re.findall(r'"(https://docs-assets\.developer\.apple\.com/[^"]+\.zip)"', raw)


def fetch_hypersim(root: Path, workers: int) -> dict[str, str]:
    by_zip: dict[str, list[str]] = {}
    for line in _selection("hypersim"):
        zip_name, member = line.split(":", 1)
        by_zip.setdefault(zip_name, []).append(member)
    base = "https://docs-assets.developer.apple.com/ml-research/datasets/hypersim/v1/scenes/"
    sums = dl.Checksums(root)
    done: dict[str, str] = {}

    def one_zip(zip_name: str) -> None:
        members = by_zip[zip_name]
        missing = [m for m in members if sums.known(m) is None]
        if missing:
            with dl.open_remote_zip(base + zip_name) as archive:
                for member in missing:
                    sums.add(member, dl.extract_member(archive, member, root / member))
        for member in members:
            sha = sums.known(member)
            if sha is None:
                raise dl.DownloadError(f"{member}: not verified")
            done[member] = sha

    root.mkdir(parents=True, exist_ok=True)
    from concurrent.futures import ThreadPoolExecutor

    with ThreadPoolExecutor(max_workers=workers) as pool:
        for i, future in enumerate([pool.submit(one_zip, z) for z in sorted(by_zip)], 1):
            future.result()
            if i % 15 == 0 or i == len(by_zip):
                print(f"  hypersim: {i}/{len(by_zip)} scenes")
    return done


def raise1k() -> list[dl.RemoteFile]:
    """The 1,000 TIFFs listed in the CSV that the RAISE form gives (it is not in the repository)."""
    listing = dl.raw_dir("raise-1k") / RAISE_CSV
    if not listing.is_file():
        raise SystemExit(f"fill in the RAISE form and save {RAISE_CSV} as {listing}")
    with listing.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    files: list[dl.RemoteFile] = []
    for row in rows:
        name, url = row["File"], row["TIFF"]
        if not re.fullmatch(r"r[0-9a-f]{8}t", name) or url != f"{RAISE_TIFF}{name}.TIF":
            raise dl.DownloadError(f"{RAISE_CSV}: unexpected row {name!r} -> {url!r}")
        files.append(dl.RemoteFile(url=url, path=f"TIFF/{name}.TIF", plain_http=True))
    if len(files) != 1000:
        raise dl.DownloadError(f"{RAISE_CSV}: {len(files)} rows, expected 1,000")
    return files


def scmi30_files() -> list[dl.RemoteFile]:
    wanted = set(_selection("scmi30-iitrpr"))
    files = [f for f in dl.kaggle_files(SCMI30, SCMI30_VERSION) if f.path in wanted]
    if len(files) != len(wanted):
        raise dl.DownloadError(f"expected {len(wanted)} files, the dataset lists {len(files)}")
    return files


def fetch_scmi30(root: Path, workers: int) -> dict[str, str]:
    from concurrent.futures import ThreadPoolExecutor

    items = scmi30_files()
    print(f"  {len(items)} files, {sum(f.size or 0 for f in items) / 1e9:.2f} GB listed")
    root.mkdir(parents=True, exist_ok=True)
    sums = dl.Checksums(root)
    done: dict[str, str] = {}

    def one(item: dl.RemoteFile) -> None:
        sha = sums.known(item.path)
        if sha is None:
            sha = dl.fetch_kaggle(item, root)
            sums.add(item.path, sha)
        done[item.path] = sha

    with ThreadPoolExecutor(max_workers=workers) as pool:
        for i, future in enumerate([pool.submit(one, item) for item in items], 1):
            future.result()
            if i % 100 == 0 or i == len(items):
                print(f"  scmi30-iitrpr: {i}/{len(items)} files verified")
    return done


TREASURE, TREASURE_REV = "ThreeLiu/Treasure", "99a2cc53b314c72791b4dbb3eda2903630d16539"
# Images per generator folder of fake/. Nano-Banana-Pro and Seedream 4.0 (5.6 and 8.5 MB a file)
# bring the dataset to 25.6 GB, which I approved on 2026-12-10 (CLAUDE.md rule 11). Every folder
# is shuffled whatever its count, so a larger count only extends the list.
TREASURE_TAKE: dict[str, int] = {
    "FLUX.2": 800,
    "HunyuanImage-3.0": 800,
    "Imagen4": 800,
    "LongCat-Image": 800,
    "Midjourney V7": 800,
    "Nano Banana": 800,
    "Nano-Banana-Pro": 800,
    "Qwen-Image": 800,
    "Z-Image-Turbo": 800,
    "doubao-seedream-4.0": 800,
    "gpt-image-1.5": 800,
    "sora-image": 800,
}
TREASURE_DOCS = ("LICENSE", "README.md", "metadata.csv", "dataset_index.json")


def treasure() -> list[dl.RemoteFile]:
    wanted = set(_selection("treasure-2026"))
    files = [
        f
        for name, take in TREASURE_TAKE.items()
        if take
        for f in dl.hf_files(TREASURE, TREASURE_REV, f"fake/{name}")
        if f.path in wanted
    ]
    if len(files) != len(wanted):
        raise dl.DownloadError(f"expected {len(wanted)} files, the repository lists {len(files)}")
    docs = [f for f in dl.hf_files(TREASURE, TREASURE_REV) if f.path in TREASURE_DOCS]
    return files + docs


WIKIART, WIKIART_REV = "huggan/wikiart", "d559852d2b232e0fcf195e775866964f0564f2b5"


def wikiart() -> list[dl.RemoteFile]:
    shards = {f"data/train-000{i}-of-00072.parquet" for i in ("00", "36")}
    return _hf(WIKIART, WIKIART_REV, "data", lambda p: p in shards)


AIGI26, AIGI26_REV = "Kingsun250/AIGI-26", "d9ea5b208e26b80d566baab94cc6b3795225a9da"


def aigi26() -> list[dl.RemoteFile]:
    """The official training split only: the test split is kept for the release reports.

    Nothing of ``test/`` may feed a fit, a design choice or the merge gate (docs/PLAN.md 5).
    """
    docs = [f for f in dl.hf_files(AIGI26, AIGI26_REV) if f.path == "README.md"]
    return [f for f in dl.hf_files(AIGI26, AIGI26_REV, "train") if f.path.endswith(".png")] + docs


FRONTIER = "wasitaigeneratedcom/frontier-image-video-bench-2026-10"
FRONTIER_REV = "e6a8b83d15fab1da958848368fcd07e943afafd0"


def frontier() -> list[dl.RemoteFile]:
    """The public originals and the metadata; not the social copies or the videos."""
    docs = [
        f for f in dl.hf_files(FRONTIER, FRONTIER_REV) if f.path in {"README.md", "metadata.csv"}
    ]
    return list(dl.hf_files(FRONTIER, FRONTIER_REV, "images")) + docs


COMMONS = "commons-phone-photos"


def commons_photos() -> list[dl.RemoteFile]:
    """The fixed list of scripts/sources (the Commons rule is not a pin: categories change)."""
    rows = (SOURCES / f"{COMMONS}.txt").read_text(encoding="utf-8").splitlines()
    files: list[dl.RemoteFile] = []
    for line in rows:
        if not line or line.startswith("#"):
            continue
        cells = dict(zip(commons.COLUMNS, line.split("\t"), strict=True))
        if not cells["url"].startswith("https://upload.wikimedia.org/"):
            raise dl.DownloadError(f"{cells['path']}: not a Commons upload URL")
        files.append(
            dl.RemoteFile(
                url=cells["url"], path=cells["path"], size=int(cells["size"]), sha1=cells["sha1"]
            )
        )
    return files


@dataclass(frozen=True)
class Recipe:
    batch: str
    files: Callable[[], list[dl.RemoteFile]] | None  # None: the recipe has its own fetcher
    note: str
    fetcher: Callable[[Path, int], dict[str, str]] | None = None
    local: tuple[str, ...] = ()  # files placed in the raw directory by hand, checksummed too


RECIPES: dict[str, Recipe] = {
    "ntire-2026-robust-aigi": Recipe("A", ntire, "val, val-hard, test-public"),
    "openfake-core-v2": Recipe("A+B", openfake, "core/test, all 13 shards"),
    "so-fake-ood-v3": Recipe("A", sofake, "3 of 46 shards and the manifests"),
    "t2i-corebench-images": Recipe("A", t2i, "Nano-Banana-2 and Nano-Banana-Pro"),
    "t2i-corebench-google": Recipe("E", t2i_google, "Gemini-2.0-Flash and imagen-4"),
    "synthid-research-2026": Recipe("E", synthid_research, "every file at the pinned revision"),
    "qwen-image-bench-google": Recipe("E", qwen_bench_google, "4 Google generators, 1,000 each"),
    "evalgen": Recipe("A", evalgen, "the zip"),
    "synthbuster": Recipe("A", zenodo(10066460, {"synthbuster.zip"}), "the zip"),
    "genimage-sd14-test": Recipe("A", genimage, "data/test/stable_diffusion_v_1_4"),
    "hdrplus-final": Recipe("A", hdrplus, "2,000 final.jpg (scripts/sources)"),
    "domainnet-art": Recipe("A", domainnet, "clipart and painting zips"),
    "rico": Recipe("A", rico, "unique_uis.tar.gz and ui_details.csv"),
    "hypersim": Recipe(
        "A", None, "1,500 preview JPEGs by range read (scripts/sources)", fetcher=fetch_hypersim
    ),
    "rvl-cdip-redact": Recipe("A", rvlcdip, "one test shard"),
    "community-forensics-eval": Recipe("B", commfor, "11 commercial generators (scripts/sources)"),
    "rrdataset": Recipe("B", zenodo(14963880, {"RRDataset_test.tar.gz"}), "the test archive"),
    "mit-adobe-fivek": Recipe("B", fivek, "2,000 expert-C TIFFs without people (scripts/sources)"),
    "raise-1k": Recipe(
        "B+C", raise1k, "1,000 TIFFs from the form's RAISE_1k.csv (plain HTTP)", local=(RAISE_CSV,)
    ),
    "treasure-2026": Recipe("C", treasure, "800 PNGs from each of 12 generators (scripts/sources)"),
    "aigi-26": Recipe("C", aigi26, "the official training split, 12,660 PNGs (not the test split)"),
    "wikiart": Recipe("E", wikiart, "2 of 72 shards: the second source of human art"),
    "frontier-2026-10": Recipe("F", frontier, "the 747 public originals and metadata.csv"),
    COMMONS: Recipe("D", commons_photos, "1,500 phone photos of 2023-26 (scripts/sources)"),
    "scmi30-iitrpr": Recipe(
        "C", None, "1,500 'Random' photos, 50 per phone (scripts/sources)", fetcher=fetch_scmi30
    ),
}


# --------------------------------------------------------------------------- selections


def select(dataset_id: str) -> list[str]:
    """Rebuild a fixed selection (seed 0). The Community Forensics list is built differently."""
    rng = random.Random(0)  # noqa: S311 - a reproducible sample, not a secret
    if dataset_id == "hdrplus-final":
        bursts = sorted(
            f.path.removesuffix("/final.jpg")
            for f in dl.gcs_objects(HDRPLUS_BUCKET, HDRPLUS_PREFIX)
            if f.path.endswith("/final.jpg")
        )
        return sorted(rng.sample(bursts, 2000))  # its first 1,000 draws are the 2026-12-04 set
    if dataset_id == "mit-adobe-fivek":
        page = dl.get_text(FIVEK)
        rows = re.findall(r'img/tiff16_c/([^"]+)\.tif".*?Subject:<br>([^<]+)</td>', page, re.S)
        pool = sorted(
            name for name, subject in rows if html.unescape(subject) not in {"person(s)", "unknown"}
        )
        return sorted(rng.sample(pool, 2000))  # its first 800 draws are the 2026-12-04 set
    if dataset_id == "hypersim":
        member = re.compile(r"[^/]+/images/scene_cam_\d+_final_preview/frame\.\d+\.color\.jpg")
        urls = sorted(_hypersim_urls())
        chosen: list[str] = []
        for url in rng.sample(urls, len(urls)):
            if len(chosen) >= 1500:
                break
            with dl.open_remote_zip(url) as archive:
                names = sorted(n for n in archive.namelist() if member.fullmatch(n))
            zip_name = urllib.parse.urlsplit(url).path.rsplit("/", 1)[1]
            take = rng.sample(names, min(10, len(names), 1500 - len(chosen)))
            chosen += [f"{zip_name}:{n}" for n in sorted(take)]
            print(f"  {zip_name}: {len(take)} of {len(names)} ({len(chosen)} total)")
        return sorted(chosen)
    if dataset_id == "scmi30-iitrpr":
        by_phone: dict[str, list[str]] = {}
        for f in dl.kaggle_files(SCMI30, SCMI30_VERSION):
            parts = f.path.split("/")
            if len(parts) == 4 and parts[1] == "Random" and parts[3].lower().endswith(".jpg"):
                by_phone.setdefault(parts[2], []).append(f.path)
        chosen = [p for phone in sorted(by_phone) for p in rng.sample(sorted(by_phone[phone]), 50)]
        return sorted(chosen)  # 30 phones x 50 'Random' photos
    if dataset_id == "treasure-2026":
        chosen = []
        for name in sorted(TREASURE_TAKE):
            folder = f"fake/{name}"
            pngs = sorted(f.path for f in dl.hf_files(TREASURE, TREASURE_REV, folder))
            rng.shuffle(pngs)  # shuffled even when its count is 0, to keep the others fixed
            chosen += pngs[: TREASURE_TAKE[name]]
        return sorted(chosen)
    if dataset_id == COMMONS:
        photos = commons.select(commons.Api(), per_brand=500, per_user=10, seed=0)
        return ["# " + "\t".join(commons.COLUMNS), *sorted(p.row() for p in photos)]
    raise SystemExit(f"no selection rule for {dataset_id}")


# --------------------------------------------------------------------------- registry


def record(dataset_id: str, sums_file: Path) -> str:
    CHECKSUMS.mkdir(parents=True, exist_ok=True)
    target = CHECKSUMS / f"{dataset_id}.sha256"
    shutil.copyfile(sums_file, target)
    digest = hashlib.sha256(target.read_bytes()).hexdigest()
    text = REGISTRY.read_text(encoding="utf-8")
    start = text.index(f"  - id: {dataset_id}\n")
    end = text.find("\n  - id: ", start + 1)
    end = len(text) if end < 0 else end
    block = text[start:end]
    new_block, n = re.subn(
        r"(?m)^    sha256: .*$",
        f"    sha256: {{registry/checksums/{dataset_id}.sha256: {digest}}}",
        block,
        count=1,
    )
    if n != 1:
        raise SystemExit(f"{dataset_id}: no sha256 line in its registry entry")
    REGISTRY.write_text(text[:start] + new_block + text[end:], encoding="utf-8")
    return digest


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawTextHelpFormatter
    )
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list")
    p_fetch = sub.add_parser("fetch")
    p_fetch.add_argument("ids", nargs="+")
    p_fetch.add_argument("--workers", type=int, default=4)
    p_fetch.add_argument("--record", action="store_true")
    p_select = sub.add_parser("select")
    p_select.add_argument("id")
    args = parser.parse_args(argv)

    if args.command == "list":
        for name, recipe in RECIPES.items():
            print(f"{name:28s} batch {recipe.batch:4s} {recipe.note}")
        return 0
    if args.command == "select":
        lines = select(args.id)
        SOURCES.mkdir(parents=True, exist_ok=True)
        header = f"# {args.id}: fixed selection made by `scripts/download.py select {args.id}` (seed 0)\n"
        (SOURCES / f"{args.id}.txt").write_text(header + "\n".join(lines) + "\n", encoding="utf-8")
        print(f"{len(lines)} entries")
        return 0
    for dataset_id in args.ids:
        if dataset_id not in RECIPES:
            raise SystemExit(f"unknown dataset {dataset_id}; see `list`")
        recipe = RECIPES[dataset_id]
        root = dl.raw_dir(dataset_id)
        print(f"{dataset_id} -> {root}")
        if recipe.fetcher is not None:
            sums = recipe.fetcher(root, args.workers)
        elif recipe.files is None:
            raise SystemExit(f"{dataset_id}: the recipe has no files")
        else:
            items = recipe.files()
            total = sum(f.size or 0 for f in items)
            print(f"  {len(items)} files, {total / 1e9:.2f} GB listed")
            sums = dl.fetch_all(items, root, workers=args.workers)
        checksums = dl.Checksums(root)
        for rel in recipe.local:
            sha = hashlib.sha256((root / rel).read_bytes()).hexdigest()
            checksums.add(rel, sha)
            sums[rel] = sha
        sums_file = dl.Checksums(root).write_sums(sums)
        print(f"  wrote {sums_file}")
        if args.record:
            print(f"  registry: {record(dataset_id, sums_file)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
